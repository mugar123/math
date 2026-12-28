#!/usr/bin/env python3
"""B-384 A. Pruebas exactas de trazas, márgenes y reconstrucción parcial."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations
from math import prod


def exige(ok, texto):
    if not ok:
        print("VIOLATION:", texto)
        raise SystemExit(10)


def trazas(fallo):
    # B y la transición P se relacionan por la misma semejanza diagonal
    # para cada marca. Las trazas se calculan con P, que es racional.
    n = 18
    vertices = range(n)
    edges = [tuple(sorted((i, (i+1) % n))) for i in vertices]
    edges += [(i, i+5) for i in (0, 3, 7, 10)]
    adj = [{v for u, v in edges if u == i} |
           {u for u, v in edges if v == i} for i in vertices]
    grados = [len(v) for v in adj]
    delta = min(grados)
    labels = [{100+i, 200+i} for i in vertices]
    labels[8] = {100, 208}
    labels[13] = {102, 213}
    if fallo:
        labels[2] = {100, 202}
    for v in vertices:
        exige(all(not (labels[v] & labels[u]) for u in adj[v]), "etiquetas vecinas")
        for a, b in combinations(adj[v], 2):
            exige(not labels[a] & labels[b], "primo repetido a distancia dos")
    marks = {}
    for j, (u, v) in enumerate(edges):
        marca = j % 9 if j < n else j
        marks.setdefault(marca, []).extend([(u, v), (v, u)])
    for links in marks.values():
        exige(len({u for u, v in links}) == len(links), "marca ajena a emparejamiento")

    pw = [[[F(i == j) for j in vertices] for i in vertices]]
    for _ in range(16):
        w = pw[-1]
        pw.append([[sum(w[k][j] for k in adj[i]) / grados[i]
                    for j in vertices] for i in vertices])
    tr = [sum(w[i][i] for i in vertices) for w in pw]
    groups = [[i for i in vertices if pi in labels[i]]
              for pi in set().union(*labels)]

    comprobados = 0
    for m in (7, 8):
        s = 2*m
        exige(1 <= tr[s] and tr[2]*delta <= n, "trazas extremas")
        exige(tr[s-2]**(m-1) <= tr[2]*tr[s]**(m-2), "interpolación")
        for group in groups:
            valores = [sum(pw[j][u][v]*pw[s-j][v][u]
                           for u in group for v in group)
                       for j in range(1, s)]
            exige(valores[0] == valores[-1] == 0, "extremos adyacentes")
            exige(max(valores) == valores[1], "repetición de etiqueta")
            exige(valores[1] == sum(pw[2][u][u]*pw[s-2][u][u] for u in group),
                  "traza a distancia dos")
            comprobados += len(valores)
        acum = F(0)
        for links in marks.values():
            valores = [sum(pw[j][v][a]*pw[s-2-j][b][u]/(grados[u]*grados[a])
                           for u, v in links for a, b in links)
                       for j in range(s-1)]
            exige(max(valores) == valores[0], "repetición de marca")
            acum += valores[0]
            comprobados += len(valores)
        exige(acum == sum(pw[2][u][u]*pw[s-2][u][u] for u in vertices),
              "suma de emparejamientos")
        exige(delta*acum <= tr[s-2], "coste de conflictos")
    return comprobados


def potencias():
    # Diezmilésimas. El último error en el exponente debe ser menor que
    # -90 unidades al multiplicar por el tamaño del grupo.
    for m, derecha in ((8, 8800), (7, 7410)):
        exige(1190 + max(8800, derecha) < 10000-2, "poda insuficiente")
        exige((derecha - 1190) < (m-1)*(1190-90), "coste de las repeticiones")
    exige(5020 > 3*1670 and 5020 > 1420 + 2*1670, "segundo momento")
    exige(6300 + 3690 < 10000 and 5020 + 4975 < 10000, "masa podada")
    exige(3690 - (6300-2640-540) == 570, "número de componentes")



def reconstruccion():
    # Dos ternas iniciales y un tercer centro que reutiliza q y r.
    n = 500
    centros = [(41, 31, 23, (7, 11, 13, 17)),
               (470, 67, 29, (11, 13, 19)),
               (202, 67, 23, (7, 37, 41))]
    tabla = {}
    clases = {}
    for x, r, q, ciclo in centros:
        for p in (r, q, *ciclo):
            exige(clases.setdefault(p, x % p) == x % p, "clases incompatibles")
        for p, otro in zip(ciclo, ciclo[1:]+ciclo[:1]):
            tabla[(p, r, q)] = otro
    conocidas = {p: clases[p] for p in (7, 11, 13, 19)}

    def sitio(terna):
        exige(len(set(terna)) == 3 and prod(terna) > n, "terna insuficiente")
        xs = [i for i in range(1, n+1)
              if all(i % p == conocidas[p] for p in terna)]
        exige(len(xs) == 1, "sitio ambiguo")
        return xs[0]

    for (p, r, q), a in tabla.items():
        b = tabla[a, r, q]
        if {p, a, b} <= conocidas.keys():
            x = sitio((p, a, b))
            conocidas[r], conocidas[q] = x % r, x % q
    exige({31, 67, 23, 29} <= conocidas.keys(), "familias altas")
    for _ in range(len(tabla)):
        for (p, r, q), a in tabla.items():
            if p in conocidas:
                conocidas[a] = sitio((p, q, r)) % a
    exige(conocidas == clases, "reconstrucción")
    for x, r, q, ciclo in centros:
        for p in ciclo:
            exige(sitio((p, q, r)) == x, "sitio incorrecto")
    return len(tabla)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    potencias()
    print("CONTROL_OK", trazas(args.self_test), "trazas y", reconstruccion(), "arcos")


if __name__ == "__main__":
    main()
