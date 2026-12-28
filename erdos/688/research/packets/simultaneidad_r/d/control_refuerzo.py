"""B-383. Comprobaciones de los márgenes y de la retirada de alternativas."""
import sys
from collections import Counter


def check(ok, text):
    if not ok:
        print("VIOLATION:", text)
        raise SystemExit(10)


def main():
    # Unidades de 1/10000. D varía desde uno al máximo del recorte de A.
    margins = {6: [], 8: []}
    for d in range(541):
        length = 6 if d >= 145 else 8
        z = 40 + max(145, d)
        check(40+145 <= z and 40+2*d <= 2*z and 40+d <= z, "inducción")
        lower = (length//2)*(1200+95) + length*d
        upper = 3825 + (length-1)*z
        margins[length].append(lower-upper)
    check(min(margins[8]) == 60 and min(margins[6]) == 5, "márgenes")
    # Un bloque de un primo p con dos etiquetas derechas por visita.
    qlist = (41, 43, 47, 53, 59, 61, 67, 71)
    sites = [1+7*17*j for j in range(4)]
    edges = [(x, q) for j, x in enumerate(sites) for q in qlist[2*j:2*j+2]]
    lists = {q: {x % q, sites[0] % q} for x, q in edges}
    arcs = [(e, g) for e in edges for g in edges
            if e != g and g[0] % e[1] in lists[e[1]]]
    incoming = Counter(g for _, g in arcs)
    outgoing = Counter(e for e, _ in arcs)
    check(max(outgoing.values()) <= 2*2 < max(incoming.values()), "conflicto dirigido")
    selected = edges[2::2]
    if "--self-test" in sys.argv:
        residual = [e for e in edges if e not in selected]
    else:
        residual = [e for e in edges if e[0] not in {x for x, _ in selected}]
    check(residual == edges[:2], "visita retirada con opciones supervivientes")
    print("CONTROL_OK 541 exponentes, márgenes 60 y 5 sobre 10000, conflictos", len(arcs))


if __name__ == "__main__":
    main()
