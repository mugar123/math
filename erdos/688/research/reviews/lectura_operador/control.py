#!/usr/bin/env python3
"""B-266. Cálculo exacto con raíces de la unidad y autocorrelaciones."""
from argparse import ArgumentParser
from collections import Counter
from itertools import permutations, product


class Fallo(Exception):
    pass


def check(ok, *info):
    if not ok:
        raise Fallo(" ".join(map(str, info)))


# Valor en z = exp(2 pi i / M), M potencia de p. Los exponentes son
# índices módulo M. Un vector reducido se anula si sus coeficientes son
# constantes en cada fibra módulo M/p, por el polinomio ciclotómico.
def residuo(poly, m, p):
    h = m // p
    for i in range(h, m):
        gap = poly.get(i, 0) - poly.get(i % h, 0)
        if gap:
            return i, gap
    return None


def agregar(destino, fuente, m, factor=1, giro=0):
    for j, valor in fuente.items():
        destino[(j+giro) % m] += factor*valor


def multiplicar(a, b, m, signo=1):
    out = Counter()
    for i, u in a.items():
        for j, v in b.items():
            out[(i+signo*j) % m] += u*v
    return out


def espectro(datos, k, m, factor):
    out = Counter()
    for x, u, fase in datos:
        out[(fase-k*x) % m] += factor*u
    return out


def sumas(datos, m, factor):
    resultado = {}
    for ter in product(*datos):
        t = sum(x for x, _, _ in ter)
        fase = sum(g for _, _, g in ter) % m
        valor = factor
        for _, u, _ in ter:
            valor *= u
        resultado.setdefault(t, Counter())[fase] += valor
    return resultado


def filas(p, q, banda, n, m, caso):
    primos = (p, q)+banda
    a = {r: 1+(caso*(r//2+2)) % r for r in primos}
    locales = [[], [], []]
    globales = [[], []]
    for x in range(1, n+1):
        da = sum((x-a[r]) % r == 0 for r in (p, q))
        db = sum((x-a[r]) % r == 0 for r in banda)
        # Ambos pesos multiplicados por (p+q)s_B, con s_A=(p+q)/(pq).
        if not db:
            continue
        for i in range(3):
            fase = ((i+1)*x*x+(caso+1)*x+i) % m
            if (x-a[p]) % p == 0:
                locales[i].append((x, (p+q)*db, fase))
            if i < 2 and da and da+db <= 4:
                globales[i].append((x, p*q*da*db, fase))
    return a[p], locales, globales


def parseval(p, q, banda, n, m, caso, mutante):
    h = m // p
    a, f, g = filas(p, q, banda, n, m, caso)
    # Para j módulo h elijo una réplica j+l h. Omega ocupa solo una
    # parte de estos representantes. La malla completa no envuelve las sumas.
    reps = [(j, j+h*((j*j+caso+1) % p)) for j in range(h)]
    omega = {k for j, k in reps if (j+caso) % 4 < 2}
    check(m > 3*n and len({k % h for _, k in reps}) == h, "malla", m)
    cp = sumas(f[:2], m, p)
    triple = sumas(f, m, p*p)
    w, v, w3 = {}, {}, {}
    for k in range(m):
        w[k] = multiplicar(*(espectro(datos, k, m, p) for datos in f[:2]), m)
        if k in omega:
            v[k] = multiplicar(*(espectro(datos, k, m, 1) for datos in g), m)
    for _, k in reps:
        w3[k] = multiplicar(w[k], espectro(f[2], k, m, p), m)

    # La energía en la progresión se calcula a partir de las parejas
    # directas y de la proyección global, sin usar el espectro local.
    izq, der = Counter(), Counter()
    externos = 0
    for t in range(m):
        completo = Counter()
        for k, valor in w.items():
            agregar(completo, valor, m, giro=k*t)
        agregar(completo, cp.get(t, {}), m, factor=-p*m)
        check(residuo(completo, m, p) is None, "inversión total", p, t)
        if (t-2*a) % p:
            acortado = Counter()
            for _, k in reps:
                agregar(acortado, w[k], m, giro=k*t)
            externos += residuo(acortado, m, p) is not None
        else:
            d = Counter()
            agregar(d, cp.get(t, {}), m, factor=m)
            for k, valor in v.items():
                agregar(d, valor, m, factor=-1, giro=k*t)
            agregar(izq, multiplicar(d, d, m, -1), m)
        if (t-3*a) % p == 0:
            suma = Counter()
            for k, valor in w3.items():
                agregar(suma, valor, m, giro=k*t)
            agregar(suma, triple.get(t, {}), m, factor=-m)
            check(residuo(suma, m, p) is None, "inversión triple", p, t)

    for j, k in reps:
        # El mutante supone que el producto de transformadas locales es
        # periódico como su módulo. Mantiene la proyección en la rama k.
        z = w[j if mutante else k].copy()
        agregar(z, v.get(k, {}), m, factor=-1)
        agregar(der, multiplicar(z, z, m, -1), m, factor=h)
    agregar(izq, der, m, factor=-1)
    fallo = residuo(izq, m, p)
    check(fallo is None, "Parseval con fase", "p", p, "a", a, "M", m, "resto", fallo)
    return externos


def frecuencias():
    # Para cada residuo y cada t se separan los caracteres según su
    # denominador reducido. Se modula por 1/p en una vuelta completa.
    resonancias = 0
    for p, q in permutations((3, 5, 7, 11), 2):
        m = p*q
        for z in range(m):
            partes = [Counter() for _ in range(3)]
            for t in range(m):
                cp = p*((t-z) % p == 0)-1
                cq = q*((t-z) % q == 0)-1
                check(cp+cq+cp*cq == m*(t == z)-1, "caracteres", p, q, z, t)
                for a, dato in zip(partes, (cp, cq, cp*cq)):
                    a[t % p] += dato
            check(all(residuo(x, p, p) is None for x in partes[1:]),
                  "resonancia espuria", p, q, z)
            partes[0][z % p] -= m
            check(residuo(partes[0], p, p) is None, "resonancia propia", p, q, z)
            resonancias += 1
    return resonancias


def enteros():
    # Compara el segundo momento en d de la suma 2+1 con la suma de
    # autocorrelaciones a desplazamientos múltiples de pq, con signos.
    objetivos = 0
    for p, q in permutations((3, 5, 7, 11), 2):
        for caso in range(4):
            n = 135+caso
            f = {x: 1+(x*x+caso) % 3 for x in range(1, n+1) if (x-caso) % p == 0}
            g = {x: (-1)**(x+caso)*(1+x % 2) for x in range(1, n+1)
                 if (x-2*caso-1) % q == 0}
            c, r = Counter(), Counter()
            for x, y in product(f, repeat=2):
                c[x+y] += f[x]*f[y]*(-1)**y
                for z in g:
                    r[x+y+z] += f[x]*f[y]*(-1)**y*g[z]
            suma = 0
            for b in range(1-n, n):
                if b % (p*q) == 0:
                    suma += (sum(u*c[t-b] for t, u in c.items()) *
                             sum(v*g.get(t-b, 0) for t, v in g.items()))
            check(suma == sum(u*u for u in r.values()), "autocorrelación", p, q, n)
            for d in range(3, 3*n+1):
                inversa = sum(c[d-z]*u for z, u in g.items() if (z-d+2*caso) % p == 0)
                check(inversa == r[d], "tercer residuo", p, q, n, d)
                objetivos += 1
    return objetivos


def compartir():
    # Tres filas distintas. Una etiqueta exterior común a las dos primeras
    # deja, fijados el primer sitio y la suma, a lo sumo una pareja ordenada.
    n, primos = 337, (7, 11, 13, 17, 19)
    recuentos = 0
    for caso in range(3):
        filas = {p: [x for x in range(1, n+1) if (x-169-caso*(p//2)**2) % p == 0]
                 for p in primos}
        for p, q, r, otro in permutations(primos, 4):
            sx = set(filas[p]) & set(filas[otro])
            sy = set(filas[q]) & set(filas[otro])
            tests = Counter((x, x+y+z) for x, y, z in product(sx, sy, filas[r]))
            check(max(tests.values(), default=0) <= 1, "etiqueta compartida", p, q, r, otro)
            recuentos += sum(tests.values())
    return recuentos


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        extra = 0
        ensayos = [(3, 5, (7, 11, 13), 26, 81), (5, 3, (7, 11, 13), 41, 125),
                   (7, 3, (5, 11, 13), 16, 49)]
        for parametros in ensayos:
            for caso in range(5):
                extra += parseval(*parametros, caso, args.self_test)
        check(extra > 0, "ninguna objeción al dominio de inversión")
        resonancias = frecuencias()
        objetivos = enteros()
        cruces = compartir()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    if args.self_test:
        print("Mutación no detectada")
        return 1
    print("CONTROL_OK", "mallas", len(ensayos)*5, "fuera", extra,
          "resonancias", resonancias, "objetivos", objetivos, "cruces", cruces)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
