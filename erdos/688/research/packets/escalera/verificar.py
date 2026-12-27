"""B-65. Decisiones racionales. Solo se redondean los datos de pantalla."""
import argparse
from fractions import Fraction as Q
from math import factorial
from itertools import combinations


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def log_intervalo(t):
    # Primeros tres términos de 2 atanh(z), más mayorante geométrica.
    exigir(t >= 1, "argumento fuera del dominio")
    z = (t - 1) / (t + 1)
    lo = 2 * (z + z**3 / 3 + z**5 / 5)
    return lo, lo + 2 * z**7 / (7 * (1 - z*z))


def primitiva(k):
    return Q(k * (k - 1) * (2*k + 719), 6)


def primitiva_momento(k):
    u = Q(k*(k-1), 2)
    return u*u - 22*u*(2*k-1) + 1089*u


def escalera(n):
    a = Q(9, 25)
    h = Q(15, 100*n)
    lo = hi = Q(0)
    for k in range(n):
        b = a + (n-k)*h
        c = a + k*h
        exigir(b + c == Q(87, 100) and b-h >= a, f"esquina {n=} {k=}")
        u, U = log_intervalo(b/(b-h))
        v, V = log_intervalo(c/a)
        lo += u*v
        hi += U*V
        if n == 50:
            x, y = 339-2*k, 240+k
            exigir(h/(b-h/2) == Q(2, x) <= u and k*h/(a+k*h/2) == Q(2*k, y) <= v,
                   f"cota de los logaritmos {k=}")
            exigir(273**3-x*y*y == (k-33)**2*(753+2*k) >= 0, f"cúbica {k=}")
            exigir(primitiva(k+1)-primitiva(k) == k*y, f"telescopado {k=}")
            exigir(primitiva_momento(k+1)-primitiva_momento(k) == k*(k-33)**2,
                   f"telescopado del momento {k=}")
            exigir(Q(1,x*y) >= Q(2*273**2-x*y,273**4)
                   == Q(273*y+2*(k-33)**2,273**4), f"segundo momento {k=}")
    return lo, hi


def diagonales():
    # Pesos sintéticos en celdas, dos etiquetas distintas en la misma celda.
    for n in (2, 3, 20, 50):
        indices = [*range(1, n+1), 1]
        pesos = [Q(1, 101+i) for i in range(len(indices))]
        pares = [(i,j) for i,r in enumerate(indices) for j,s in enumerate(indices)
                 if r+s <= n]
        bruto = sum(pesos[i]*pesos[j] for i,j in pares)
        diag = sum(pesos[i]**2 for i,j in pares if i == j)
        exigir(diag <= max(pesos)*sum(pesos), f"diagonal {n=}")
        for borrar in ((), (0,), (0,n), (n-1,), tuple(range(n+1))):
            neto = 2*sum(pesos[i]*pesos[j] for i,j in combinations(range(n+1), 2)
                         if indices[i]+indices[j] <= n and i not in borrar and j not in borrar)
            perdida = bruto-diag-neto
            exigir(0 <= perdida <= 2*sum(pesos[i] for i in borrar)*sum(pesos),
                   f"orientaciones y exclusiones {n=} {borrar=}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    inferior, superior = log_intervalo(Q(5,3))
    t = Q(10217,20000)
    exigir(sum(t**j/factorial(j) for j in range(6)) > Q(5,3), "Taylor de exp")
    umbral = lambda l: 3*(2*l-1+Q(1,50000))
    exigir(superior < t and umbral(t) == Q(6516,100000), "umbral superior")
    lo20, hi20 = escalera(20)
    exigir(hi20 < umbral(inferior), "la calibración gruesa no descarta el umbral")
    lo, hi = escalera(50)
    base = 4*(primitiva(50)-primitiva(0))/273**3
    momento = sum(k*(k-33)**2 for k in range(50))
    mejora = base + Q(8*momento,273**4)
    exigir(base == Q(100,1521) and momento == 166600 and base < mejora <= lo,
           "suma racional")
    diagonales()
    perdida = 2*Q(1,5000)*Q(5,12)
    saldo = base-perdida-umbral(t)
    exigir(saldo == Q(31907,76050000) > Q(4,10000), "margen de aristas")
    # Se cambia únicamente la escalera a la que se exige superar el umbral.
    masa = hi20 if args.self_test else base
    exigir(masa > umbral(inferior), f"masa insuficiente N={20 if args.self_test else 50}, "
           f"masa={float(masa):.10f}, umbral inferior={float(umbral(inferior)):.10f}")
    for n, l, u in [(20, lo20, hi20), (50, lo, hi)]:
        print(f"N={n} masa entre {float(l):.10f} y {float(u):.10f} (redondeo visual)")
    print(f"base={base} ({float(base):.10f}) con momento={float(mejora):.10f}")
    print(f"saldo={saldo} ({float(saldo):.10f}) saldo/4={float(saldo/4):.10f}")
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
