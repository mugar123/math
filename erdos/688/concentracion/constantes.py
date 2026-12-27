"""Desigualdades racionales para las constantes asintóticas. No usa flotantes como prueba."""
from fractions import Fraction as F


def log_bounds(x, terms=15):
    """Serie de atanh, para x ≥ 1, con resto mayorado por la serie geométrica."""
    assert x >= 1
    t = (x-1)/(x+1)
    lo = 2*sum(t**i/i for i in range(1,2*terms,2))
    return lo, lo + 2*t**(2*terms+1)/((2*terms+1)*(1-t**2))


def triangular_lower(c, D, degree=7):
    """Integral de una minorante polinómica de 2 log((1+u)/(1-u))/(1-u)."""
    u = 1-2*c/D
    assert 0 < u < 1
    return sum(4*u**(i+j+1)/(i*(i+j+1))
               for i in range(1,degree,2) for j in range(degree))


def oriented_lower(c, b, steps=512):
    """Rectángulos interiores y redondeo hacia abajo a múltiplos de 10⁻¹²."""
    scale = 10**12
    dx = (F(1,2)-c)/steps
    assert b-F(1,2) > c > 0 and dx > 0
    mass = 0
    for i in range(steps):
        x = c + dx*i
        y = x + dx
        log_p = int(scale * log_bounds(y/x, 12)[0])
        log_q = int(scale * log_bounds((b-y)/c, 12)[0])
        mass += log_p * log_q
    return F(mass, scale**2)


if __name__ == '__main__':
    c, D = F(9,25), F(624,625)
    Llo, Lhi = log_bounds(F(25,18))
    waste = log_bounds(1/c)[1]-1
    assert waste < F(21652,10**6)
    Imin = triangular_lower(c,D)
    assert Imin > F(194905,10**6)
    assert Imin - 9*waste > F(37,10**6)
    A = (1-c)*log_bounds((1-c)/c)[0] - (1-2*c)
    assert A - 4*waste > F(16,10000)
    E = Lhi**2 - (1-2*c)*Llo
    assert E < F(15934,10**6)
    for name,value in [('I mínimo',Imin),('I mínimo menos 9W',Imin-9*waste),
                       ('A menos 4W',A-4*waste),('E máximo estructurado',E)]:
        print(name, f'{float(value):.12f}')

    Aor = oriented_lower(c, F(999,1000))
    assert Aor > F(15167,100000)
    assert F(15167,100000) - 7*F(2166,100000) == F(1,20000)
    print("Masa orientada, cota inferior", f"{float(Aor):.12f}")
