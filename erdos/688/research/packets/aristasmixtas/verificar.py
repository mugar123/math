"""C-13. Controles exactos de las fibras, del módulo 6 y de las preimágenes."""
import argparse
from collections import Counter
from fractions import Fraction as F
from math import gcd


def exigir(ok, caso):
    if not ok:
        print("VIOLATION:", caso)
        raise SystemExit(10)


def formas(tipo, a, b):
    if tipo in (-1, 1):
        return dict(p=a, h=b, q=a+tipo*b, u=a-tipo*b)
    return dict(x=a, **{tipo: b}, P=a+b)


def fibras(tipo, l, mutar):
    mixto = tipo in (-1, 1)
    primas = set("pq" if mixto else "Pq" if tipo == "q" else "P")
    nombres = formas(tipo, 0, 0)
    lisas = nombres.keys() - primas
    ordinaria = (F((l-1)*(l-2), l*(l-3)) if mixto else
                 F((l-1)**2, l*(l-2)) if tipo == "q" else F(1))
    perdida = F(1, l-2 if mixto else l-1) if len(primas) == 2 else F(0)
    if mutar and mixto:
        perdida = F(1, l-1)
    normal = F(l, l-1)
    masa, raices = Counter(), Counter()
    for a in range(l):
        for b in range(l):
            z = {v: x % l for v, x in formas(tipo, a, b).items()}
            vivas = all(z[v] for v in primas)
            correccion = ordinaria * (1-perdida)**sum(z[v] == 0 for v in lisas)
            if vivas and len(primas) == 2:
                num, den = (z["q"], z["p"]) if mixto else (z["P"], z["q"])
                excepcional = num == den or (mixto and (num-2*den) % l == 0)
                exigir(correccion == (F(l-1, l) if excepcional else ordinaria),
                       (tipo, l, a, b, "corrección por razón", correccion))
            for v, x in z.items():
                if v in primas and not x:
                    continue
                clave = v, x
                masa[clave] += vivas * correccion * normal**(len(primas)-(v in primas))
                if not vivas or (perdida and any(not z[j] for j in lisas-{v})):
                    raices[clave] += 1
    for v in nombres:
        for x in range(int(v in primas), l):
            exigir(masa[v,x] == l and raices[v,x] <= 3,
                   (tipo, l, v, x, masa[v,x], raices[v,x]))
    return len(masa)


def modulo_seis(tipo):
    mixto = tipo in (-1, 1)
    primas = set("pq" if mixto else "Pq" if tipo == "q" else "P")
    clases = {0: (0,), 1: (1,5), 2: (2,4), 3: (3,)}
    grupos = {}
    for a in range(6):
        for b in range(0 if mixto else 1, 6, 2):
            z = {v: x % 6 for v, x in formas(tipo, a, b).items()}
            if not all(z[v] in clases[1] for v in primas):
                continue
            r = tuple(min(x, 6-x) for x in z.values())
            grupos.setdefault(r, []).append(z)
    exigir(len(grupos) == (3 if tipo == "z" else 2), (tipo, grupos))
    for r, filas in grupos.items():
        for v, t in zip(filas[0], r):
            c = Counter(z[v] for z in filas)
            exigir(set(c) == set(clases[t]) and len(set(c.values())) == 1, (tipo, r, v, c))
            peso = F(36, 3**len(primas)) * 3**(len(primas)-(v in primas))
            exigir(peso/6 == F(6, 3 if v in primas else 1), (v, peso))
    return sum(map(len, grupos.values()))


def preimagenes(m, q, b):
    cuenta = Counter(m*q//gcd(b+j*q, m*q) for j in range(m))
    for r, n in cuenta.items():
        exigir(r//gcd(r, m) == q and n <= r//q, (m,q,b,r,n))
    suma = sum(F(n,r) for r,n in cuenta.items())
    tau = sum(m % d == 0 for d in range(1, m+1))
    exigir(q*suma <= tau, (m,q,b,suma))
    return q*suma/tau


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    tipos = (-1, 1, "q", "z")
    nf = sum(fibras(t, l, args.self_test) for t in tipos
             for l in range(5, 48) if all(l % d for d in range(2, l)))
    n6 = sum(modulo_seis(t) for t in tipos)
    ratios = [preimagenes(m,q,b) for m in range(1, 97) for q in range(1, 25)
              for b in range(q) if gcd(b,q) == 1]
    print("CONTROL_OK", "fibras", nf, "pares6", n6, "proyecciones", len(ratios),
          "máx q*suma/tau", max(ratios), float(max(ratios)))


if __name__ == "__main__":
    main()
