"""R151. Dos listas en las que un primo distinto por intruso agotaría la reserva."""
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path
import sys

# Reutilizo los diez puntos y la enumeración del óptimo del control de R147.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.reviews.reservacritica.control_revisor import ACTIVOS, clase, exigir, optimos, primos


def ensayo(n, y, trampa):
    D, w = n//2, 160
    lo, hi = 1-D, n-D
    prim = primos(n)
    P = {p for p in prim if 2*p > n}
    R = {p for p in prim if n+4*w < 4*p and 2*p < n-60*w}
    protegidos = ACTIVOS | R | {-p for p in R}
    vivos = set(range(lo, hi+1))
    lisos = set(range(1, hi+1))
    clases = {}
    for p in prim:
        if p > y:
            lisos.difference_update(range(p, hi+1, p))
            if p not in P and p not in R:
                d = next(k for k in range(17) if all((t-k) % p for t in ACTIVOS))
                clases[p] = d
                vivos.difference_update(clase(d, p, lo, hi))
    B = vivos - protegidos
    R1 = {q for q in R if q in vivos and -q in vivos}
    exigir(ACTIVOS <= vivos and 0 not in vivos and len(B) > len(R1), "premisas")
    r1 = min(q for q in R1 if 28*n < 100*q < 29*n)
    r2 = min(q for q in R1 if 40*n < 100*q < 41*n)
    libres = R1 - {r1, r2}
    candidatos = {t for t in B if abs(t) in lisos}
    i, j, q = 173745, 350336, 176591
    blanco = i-2*q
    exigir({i, j} <= candidatos and {q, -blanco} <= libres and j-i == q and
           protegidos.intersection(clase(i, q, lo, hi)) == {blanco}, "testigo")
    parejas = []
    if trampa:
        # Una única arista que tolera el segundo salto negativo.
        candidatos.difference_update((i, j))
        libres.remove(q)
        parejas.append((i, j, q))

    # Los dos papeles geométricos comparten vértices. Como q es impar, en este
    # ejemplo finito se puede buscar por paridad con una sola lista por punto.
    pares = sorted((t for t in candidatos if not t % 2), key=lambda t: (abs(t), t))
    impares = sorted((t for t in candidatos if t % 2), key=lambda t: (-abs(t), t))
    for x in impares:
        for k in range(bisect_left(pares, n//4-abs(x), key=abs), len(pares)):
            z = pares[k]
            q = abs(x-z)
            if q in libres and protegidos.isdisjoint(clase(x, q, lo, hi)):
                parejas.append((x, z, q))
                libres.remove(q)
                del pares[k]
                break
    M2 = len(parejas)
    usados = {v for x, z, q in parejas for v in (x, z)}
    especiales = {q for x, z, q in parejas}
    exigir(len(usados) == 2*M2 and len(especiales) == M2, "reutilización")
    for x, z, q in parejas:
        clases[q] = x % q
    resto = sorted(libres, reverse=True)
    for t in sorted(B-usados):
        for k in range(len(resto)-1, -1, -1):
            q = resto[k]
            if protegidos.isdisjoint(clase(t, q, lo, hi)):
                clases[q] = t % q
                especiales.add(resto.pop(k))
                break
        else:
            exigir(False, "reserva agotada", t)
    s = len(especiales)
    exigir(s == len(B)-M2, "coste")
    h = len(P)+5  # g = a_0 = 1
    f = h-len(ACTIVOS)-2*s
    e = f % 2
    k = (f-3*e)//2
    exigir(0 <= k <= len(resto), "ajuste")
    # Conservar el par del testigo incluso si no resultó especial.
    resto.sort(key=lambda q: q != -blanco)
    soltar = set(resto[:k])
    if e:
        soltar.update((r1, r2))
    for q in R-especiales:
        clases[q] = int(q in soltar)
    if e:
        clases[r1] = r2 % r1
    aislados = especiales | soltar
    esperado = ACTIVOS | aislados | {-q for q in aislados}
    if e:
        esperado.remove(r2)
    exigir(len(esperado) == h and blanco in esperado, "lista prevista")
    exigir(set(clases) == {p for p in prim-P if y < p}, "dominio")

    # Recalcular desde cero en las coordenadas originales para cada corte.
    H = set(range(1, n+1))
    for p, d in clases.items():
        H.difference_update(clase(D+d, p, 1, n))
    diferencia = {i-D for i in H} ^ esperado
    exigir(not diferencia, "diferencia en la lista", n, sorted(diferencia)[:10])
    for p in sorted(prim-P-clases.keys()-{2}, reverse=True):
        H.difference_update(clase(D, p, 1, n))
        exigir(len(H) == h, "corte", p)
    F, I = optimos(n, esperado, P)
    print(f"n={n} y={y} completos={len(R1)} B={len(B)} parejas={M2} s={s} f={f} F={F} I={I}")
    return e


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    pruebas = [(700701, 23), (700702, Fraction(47, 2))]
    exigir({ensayo(n, y, len(sys.argv) > 1) for n, y in pruebas} == {0, 1}, "paridades")
    print("CONTROL_REVISOR_OK")
