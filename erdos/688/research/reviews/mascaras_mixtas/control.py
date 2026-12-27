"""R155. Controles racionales de la criba, los grados y los límites de las máscaras."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod


def exigir(ok, *datos):
    if not ok:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def es_primo(r):
    return r >= 2 and all(r % a for a in range(2, isqrt(r) + 1))


def criba(r):
    # Cada fila recupera b, h a partir de la forma distinguida j y su complemento t.
    cartas = {"b": lambda j, t: (j, t), "q": lambda j, t: (j-t, t),
              "h": lambda j, t: (t, j), "u": lambda j, t: (t, t-j)}
    filas = 0
    for v, carta in cartas.items():
        fijo_primo = v in ("b", "q")
        lisos_restantes = 2 if fijo_primo else 1
        den = (r - 2) ** lisos_restantes
        for j in range(int(fijo_primo), r):
            c = F((r-1)*(r-2), r*(r-3)) * F(r, r-1) ** (2-fijo_primo)
            if not fijo_primo and j == 0:
                c *= F(r-3, r-2)
            total = activas = 0
            for t in range(r):
                b, h = carta(j, t)
                q, u = b+h, b-h
                # Numerador de 1-R, sin el peso ni la corrección del papel fijado.
                num = den if b % r and q % r else 0
                if num and v != "h" and h % r == 0:
                    num = num // (r-2) * (r-3)
                if num and v != "u" and u % r == 0:
                    num = num // (r-2) * (r-3)
                total += num
                activas += num < den
            exigir(c * total == r * den and activas <= 3,
                   "criba", v, r, j, c, total, activas)
            if not fijo_primo and j == 0:
                exigir(activas == 1, "raíces coincidentes", v, r)
            filas += 1
    return filas


def periodo(m, c, mutar):
    # En coordenadas p, ell, quitamos el peso m/phi(m) de p. Los enteros
    # de la tabla son pesos multiplicados por den para no perder exactitud.
    unidades = [p for p in range(m) if gcd(p, m) == 1]
    phi = len(unidades)
    primos = [r for r in range(5, m+1) if m % r == 0 and es_primo(r)]
    den = 4 * prod(r-3 for r in primos)
    exigir(m % 60 == 0, "módulo", m)
    filas = {(a, b): [Counter() for _ in range(7)] for a in (1, 5) for b in (1, 5)}
    dos = tres = doble = mixta_doble = 0
    for p in unidades:
        for ell in range(m // c):
            x, z = (c*ell-2*p) % m, (c*ell-p) % m
            if ell % 2 == 0:
                dos += ell % 3 != 0
                exigir((x % 2 == 0 if c == 1 else x % 4 == 2),
                       "subclase perdida en dos", m, x)
                continue
            saldo = (x % 3 == 0) + (z % 3 == 0) - 1
            exigir(saldo == -(ell % 3 == 0), "saldo en tres", m, x, z)
            if ell % 3 == 0:
                tres -= saldo
                continue
            b, q = (p, ell) if c == 1 else (ell, p)
            nuevo = 0
            if gcd(ell, m) == 1:
                # En razón q/b = 1,2 el peso nuevo coincide con el ordinario.
                nuevo = 4
                for r in primos:
                    if mutar and r == 5:
                        nuevo = nuevo * 5 * (r-3) // 4
                    else:
                        nuevo *= (r-3 if (q-b)*(q-2*b) % r == 0 else r-2)
            if (x % 5, z % 5) == (2, 1):
                doble += 1
                mixta_doble += nuevo
            px, pz, pp, nx, nz, np, ne = filas[p % 6, ell % 6]
            px[x] += den
            pz[z] += den
            pp[p] += den
            nx[x] += nuevo
            nz[z] += nuevo
            np[p] += nuevo
            ne[ell] += nuevo
    exigir(dos * 3*c == tres * 6*c == doble * 60*c == phi*m and mixta_doble == 0,
           "cortes", m, c, dos, tres, doble, mixta_doble)
    # Primero se examinan las dos proyecciones primas. El negativo conserva
    # ambas y la masa. Solo se detecta al pedir una marginal lisa.
    for (a, b), (_, _, pp, _, _, np, ne) in filas.items():
        for j in range(m):
            tp = den*m//(6*c) if gcd(j, m) == 1 and j % 6 == a else 0
            te = den*m//6 if j < m//c and gcd(j, m) == 1 and j % 6 == b else 0
            exigir(pp[j] == np[j] == tp and ne[j] == te, "primos", m, c, a, b, j)
    for (a, b), (px, pz, _, nx, nz, _, _) in filas.items():
        for j in range(m):
            tx = den*phi//2 if (j-c*b+2*a) % (6*c) == 0 else 0
            tz = den*phi//(2*c) if (j-c*b+a) % 6 == 0 else 0
            for nombre, u, v, meta in (("x", px[j], nx[j], tx), ("z", pz[j], nz[j], tz)):
                exigir(u == v == meta, "mod", m, "c", c, "par", a, b, nombre, j,
                       "ordinaria", F(u, den), "mixta", F(v, den), "meta", F(meta, den))
    return len(filas) * (3*m + m//c)


def geometria(n, c, d0):
    # W=1 en un rectángulo de (t,d), no en (x,z). Unidades módulo 60.
    # Con d0=426 y c=2 se tiene z=u<0. Longitudes a escala de los enteros.
    tl, tr = F(n*198, 1000), F(n*202, 1000)
    dl, dr = F(n*d0, 1000), F(n*(d0+4), 1000)
    x0, x1 = c*tl-2*dr, c*tr-2*dl
    z0, z1 = c*tl-dr, c*tr-dl
    exigir(-F(n, 2) < x0 < x1 < z0 < z1 < F(n, 2) and z0*z1 > 0,
           "signos", c, d0)
    exigir(x1-dl < -F(n, 2) and c*tl+dl > F(n, 2), "saltos", c, d0)
    anteriores = [Counter() for _ in range(3)]
    nuevas = [Counter() for _ in range(4)]
    desde, hasta = 1-n//2, n-n//2
    for p in range(int(dl), int(dr)+1):
        if p < dl or p >= dr or gcd(p, 60) > 1:
            continue
        for ell in range(int(tl), int(tr)+1):
            if ell < tl or ell >= tr or gcd(ell, 6) > 1:
                continue
            x, z = c*ell-2*p, c*ell-p
            for signo in (1, -1):
                clase = range(desde + (signo*x-desde) % p, hasta+1, p)
                exigir(set(clase) == {signo*x, signo*z, signo*c*ell},
                       "clase", n, p, ell, signo)
            # En octavos, cada p admisible pesa 60/phi(60)=15/4.
            valor = 0 if ell % 5 == 0 else (30 if x*z % 5 == 0 else 45)
            for fila, j in zip(anteriores, (x, z, p)):
                fila[j] += 30
            for fila, j in zip(nuevas, (x, z, p, ell)):
                fila[j] += valor
    # Comparar TODAS las filas, incluidas las que no han recibido ningún peso.
    peor = F(0)
    cantidad = 0
    for i, (izq, der) in enumerate(((x0, x1), (z0, z1), (dl, dr), (tl, tr))):
        for j in range(ceil(izq), ceil(der)):
            k = 1 + (j % 3 == 0)
            if i == 0:
                ancho = min(dr, (c*tr-j)/2)-max(dl, (c*tl-j)/2)
                meta = ancho * k/2 if (j % 2 if c == 1 else j % 4 == 0) else F(0)
            elif i == 1:
                ancho = min(dr, c*tr-j)-max(dl, c*tl-j)
                meta = ancho * k/(2*c) if (j+c) % 2 else F(0)
            else:
                ancho = tr-tl if i == 2 else dr-dl
                meta = ancho*F(15, 4)/3 if gcd(j, 60) == 1 else F(0)
            for tablas in (nuevas, anteriores) if i < 3 else (nuevas,):
                error = abs(F(tablas[i][j], 8)-meta)
                # En un tramo real de longitud 60 cada fila tiene media exacta.
                exigir(error <= F(60*45, 8), "resto de periodo", n, c, i, j, error)
                if ancho % 60 == 0:
                    exigir(error == 0, "periodos completos", n, c, i, j, error)
                peor = max(peor, error)
                cantidad += 1
    return cantidad, peor


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    mutar = parser.parse_args().self_test
    modulos = (60, 120, 180, 300, 420, 660, 840)
    filas = sum(periodo(m, c, mutar and c == 2) for m in modulos for c in (1, 2))
    cribas = sum(criba(r) for r in range(5, 194) if es_primo(r))
    casos = [geometria(n, c, d0) for n in (60000, 60239)
             for c, d0 in ((1, 314), (2, 382), (2, 426))]
    print("CONTROL_OK proyecciones", filas, "cortes", 6*len(modulos), "criba", cribas,
          "grados", sum(a for a, _ in casos), "mayor error", max(b for _, b in casos))


if __name__ == "__main__":
    main()
