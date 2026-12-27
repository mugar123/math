"""Comprobaciones finitas de B-156. No comprueban las estimaciones asintóticas."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
import sys


def require(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def geometry():
    # Coordenadas en doceavos. Cada parámetro v recorre (0,1).
    density = [F(0)] * 12
    steps = 0
    for i, weight in ((0, 2), (5, 1)):
        for sign in (1, -1):
            steps += weight
            for origin, width in ((i, 2), (i + 2, 3)):
                for j in range(origin, origin + width):
                    cell = j if sign == 1 else 11 - j
                    density[cell] += F(weight, width)
            for v in (F(0), F(1, 2), F(1)):
                x, z = (i + 2 * v) / 12 - F(1, 2), (i + 2 + 3*v) / 12 - F(1, 2)
                if sign == -1:
                    x, z = -z, -x
                require(z-x == (2+v)/12, "paso", i, sign, v)
    require(min(density) == max(density) == 1 and steps == 6, "doceavos", density, steps)
    require(F(1, 2) + F(2, 18*12) == F(55, 108), "frontera")
    corners = 0
    for delta in (F(1, 10**k) for k in range(3, 10)):
        a, r = delta/100, delta/400
        for c, t, h in product((1, 2), (F(1, 6)+delta, F(3, 16)-delta,
                                      F(3, 16)+delta, F(1, 4)-delta), (-r, r)):
            s = c*t/3
            x, z, d = s-F(1, 2)-2*h, 2*s-F(1, 4)-h, F(1, 4)+s+h
            require(a <= s <= F(1, 4)-a and abs(s-F(1, 8)) >= a, "soporte")
            require(-F(1, 2) < x < -F(1, 4) < z < F(1, 4), "extremos")
            require(z-x == d and z+d == c*t and x-d < -F(1, 2), "vecinos")
            require(abs(z+2*d-F(1, 2)) >= delta, "borde")
            require(F(1, 4) < d < F(1, 2) and (2*r)/(12*r*3) == F(1, 18), "sección")
            corners += 1
    return corners


def margins():
    cases = 0
    for j in range(1000):
        e = F(j, 108000)
        gamma = (max(0, 2*e-F(1,108))+e)/2
        kappa = F(1, 2)+e
        slack = F(1, 216)+gamma/2-e
        require(slack > 0 and gamma <= e and 6*gamma < F(1,18), "margen", j)
        # En (8), recortar extremos a distancia 2δ de 0, ±1/2
        # pierde a lo sumo 12γδ por la densidad total. Se usa una
        # cota más amplia para admitir todos los bordes de la malla.
        delta = slack/100
        tau_h = F(1, 4)-4*delta/100
        len_i = F(1, 12)-4*delta
        tau_l = gamma/2-6*gamma*4*delta-24*gamma*delta
        require(2*tau_h+len_i/18+tau_l > kappa, "recorte", j)
        cases += 1
    return cases


def coupling():
    # Mínimo común, cuatro brazos de distribuciones desiguales
    # y un quinto puesto que admite dejar el primo para una posición.
    parts = [[F(1, 48), F(1, 40), F(1, 90)], [F(1, 50), F(1, 40)],
             [F(1, 20), F(1, 42)], [F(1, 25), F(1, 60)]]
    mass = min([F(1, 18)] + [sum(part) for part in parts])
    targets = [[x * mass / sum(part) for x in part] for part in parts]
    optional = [mass/5, 3*mass/10]
    targets.append(optional+[mass-sum(optional)])
    actual = [[F(0)]*len(row) for row in targets]
    total = score = F(0)
    count = 0
    for choice in product(*(range(len(row)) for row in targets)):
        weight = mass * prod(row[k]/mass for row, k in zip(targets, choice))
        for row, k in zip(actual, choice):
            row[k] += weight
        total += weight
        score += (9 + int(choice[-1] < len(optional))) * weight
        count += 1
    require(actual == targets and total == mass, "acoplamiento")
    require(score == 9*mass+sum(optional), "valor")
    return count


def is_prime(k):
    return k > 1 and all(k % i for i in range(2, isqrt(k)+1))


def smooth(i, y):
    i = abs(i)
    if i == 0:
        return False
    for d in range(2, y+1):
        while i % d == 0:
            i //= d
    return i == 1


def actual_rows(drop):
    # Ejemplo local con y=59. No se usa un régimen asintótico para este y.
    n, ell, y = 50021, 9833, 59
    d = n//2

    def row(b, p):
        return set(range(1-d+(b-1+d) % p, n-d+1, p))

    require(is_prime(ell) and n < 6*ell and 4*ell < n, "primo bajo")
    marks = {j*ell for j in (-2, -1, 1, 2)}
    require(row(0, ell) == marks | {0}, "múltiplos")
    labels, used, covered = set(), set(), set()
    for c, p in ((1, 15761), (-1, 15817), (2, 19037), (-2, 19081)):
        sign = 1 if c > 0 else -1
        require(is_prime(p) and n < 4*p and 2*p < n and p not in labels, "paso", p)
        labels.add(p)
        positions = {c*ell-sign*p, c*ell-2*sign*p}
        require(not used.intersection(positions) and all(smooth(i, y) for i in positions), "lisos")
        used.update(positions)
        hits = row(c*ell, p)
        require(hits == positions | {c*ell}, "tercer impacto", p)
        if not drop or c != -2:
            covered.update(hits)
    pair = {-22100, -12267}
    require(not used.intersection(pair) and all(smooth(i, y) for i in pair), "pareja adicional")
    used.update(pair)
    new = row(min(pair), ell)
    require(pair <= new and not any(n < 4*abs(i) and 2*abs(i) < n and is_prime(abs(i))
                                    for i in new | covered), "signos protegidos")
    # El cero queda cubierto por un primo ordinario. La nueva clase de ell
    # no cubre ninguno de los cuatro múltiplos de la clase que se libera.
    require(new.isdisjoint(marks), "clase nueva")
    require(marks <= covered | new, "múltiplos reaparecidos", sorted(marks-covered-new))
    require(len(used) == 10 and used <= covered | new, "diez posiciones")
    return len(used)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    a, b, c = geometry(), margins(), coupling()
    d = actual_rows(len(sys.argv) > 1)
    print(f"CONTROL_OK esquinas={a} márgenes={b} grupos={c} lisos={d} frontera=55/108")
