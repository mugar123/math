"""B-383 D. Contraste finito de los dos saltos y del redondeo del tercero."""
from fractions import Fraction as F
import sys


def exigir(ok, texto):
    if not ok:
        print("VIOLATION:", texto)
        raise SystemExit(10)


def producto(v, w):
    return sum(a*b for a, b in zip(v, w))


def main():
    n = 137
    primos = (11, 13, 17, 19, 23, 29, 31)
    i = range(n)
    h = n // max(primos)
    p0 = primos[0]
    centros = list(range(0, n, p0))
    residuos = dict(zip(primos[1:], centros[1:]))
    residuos[p0] = 0
    pesos = {}
    for y in centros:
        usados = [p for p in primos if p != p0 and (y-residuos[p]) % p == 0]
        if "--self-test" in sys.argv:
            usados = [p0]
        v = [F(0)]*n
        for p in usados:
            fila = [x for x in i if (x-y) % p == 0]
            for x in fila:
                v[x] += F(1, len(usados)*len(fila))
        pesos[y] = v
    for y in centros:
        for t in centros:
            exigir(producto(pesos[y], pesos[t]) <= F(1, h if y == t else h*h),
                   "intersección en dos saltos")
    eta = [sum(v[j] for v in pesos.values())/len(centros) for j in i]
    exigir(0 < sum(eta) < 1 and producto(eta, eta) <= F(2, h*h), "masa dispersa")
    partes = [[u if j % 3 == c else F(0) for j, u in enumerate(eta)] for c in range(3)]
    exigir(sum(producto(v, v) for v in partes) == producto(eta, eta), "mensajes")
    exacta = [F(0)]*n
    aprox = [F(0)]*n
    nucleo = [F(0)]*n
    for c, v in enumerate(partes):
        ley = [F(1+((p+c) % 3), p) for p in primos]
        total = sum(ley)
        for p, masa in zip(primos, ley):
            lam = masa / total
            for z, peso in enumerate(v):
                if not peso:
                    continue
                fila = range(z % p, n, p)
                for j in fila:
                    exacta[j] += peso * lam / len(fila)
                    aprox[j] += peso * lam * p / n
            for j in i:
                nucleo[j] += lam * (p*sum(v[z] for z in i if (j-z) % p == 0) - sum(v))/n
    exigir(sum(exacta) == sum(eta), "conservación de masa")
    exigir(all(nucleo[j] == aprox[j]-sum(eta)/n for j in i), "núcleo centrado")
    exigir(sum(abs(a-b) for a, b in zip(exacta, aprox))
           <= F(max(primos), n)*sum(eta), "redondeo")
    exigir(F(5025, 20000)+F(1335-3690, 10000) == F(1575, 100000), "margen")
    print("CONTROL_OK", len(centros)**2, "pares, masa", sum(eta), "y núcleo exacto")


if __name__ == "__main__":
    main()
