"""Verifica certificados de clases reales de la franja fija con aritmética entera."""
from math import isqrt
from pathlib import Path
import lzma

ROOT = Path(__file__).resolve().parent
# Para cada L=2^k, número de primos, incidencias y enteros cubiertos.
CASOS = {
    16: (5369, 15716, 4586),
    20: (68713, 260270, 79053),
    22: (247856, 1054452, 309245),
    24: (899555, 4257663, 1268048),
}


def corte(L, u, v):
    """Calcula el suelo de L^(u/v), sin utilizar aritmética de coma flotante."""
    inferior, superior = 0, L + 1
    potencia = L**u
    while superior - inferior > 1:
        medio = (inferior + superior) // 2
        if medio**v <= potencia:
            inferior = medio
        else:
            superior = medio
    assert inferior**v <= potencia < (inferior + 1)**v
    return inferior


def primos(inferior, superior):
    marca = bytearray([1]) * (superior + 1)
    marca[:2] = bytes(2)
    for p in range(2, isqrt(superior) + 1):
        if marca[p]:
            marca[p*p::p] = bytes(1 + (superior - p*p)//p)
    return (q for q in range(inferior + 1, superior + 1) if marca[q])


def verificar(k, residuos):
    L = 2**k
    inferior, superior = corte(L, 3, 4), corte(L, 99, 100)
    union = bytearray(L + 1)
    total = incidencias = 0
    for q, r in zip(primos(inferior, superior), residuos, strict=True):
        assert 0 <= r < q
        total += 1
        # r=0 da la primera posición q en [1,L].
        for i in range(r or q, L + 1, q):
            union[i] = 1
            incidencias += 1
    cubiertos = union.count(1)
    print(f"L={L}, primos={total}, incidencias={incidencias}, "
          f"unión={cubiertos} ({100*cubiertos/L:.6f} %), octavo={L//8}", flush=True)
    assert 8 * cubiertos < L
    assert (total, incidencias, cubiertos) == CASOS[k]


if __name__ == "__main__":
    for k in CASOS:
        with lzma.open(ROOT / f"residuos-{k}.txt.xz", "rt", encoding="ascii") as archivo:
            verificar(k, map(int, archivo))
