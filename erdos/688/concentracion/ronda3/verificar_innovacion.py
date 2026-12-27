"""Verifica en aritmética exacta el certificado para kappa = 1."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path

datos = json.loads(Path(__file__).with_name("innovacion.json").read_text())
N = 40
a = defaultdict(F)
uso = defaultdict(F)
mixtas = libres = F()

def cargar(tipo, x, y, masa):
    lo, hi = sorted((x, y))
    li, ls = {"A": (10, 20), "I": (10, 20), "P": (20, 40)}.get(tipo, (0, 20))
    assert li <= lo < hi <= ls
    for j in range(lo, hi):
        uso[tipo, j] += masa / (hi - lo)

for clase, *args, valor in datos:
    masa = F(valor)
    assert masa > 0
    if clase == "a":
        i, = args
        assert 10 <= i < 20
        a[i] += masa
    elif clase == "mixed":
        p, h, d, i, j, r = args
        assert d in (-1, 1) and r in (0, 2)
        cargar("I", p, p+i, masa)
        cargar(r, h, h+j, masa)
        cargar("A", p+d*h, p+i+d*(h+j), masa)
        cargar(r+1, p-d*h, p+i-d*(h+j), masa)
        mixtas += masa
    else:
        assert clase == "free"
        i, j, r, s = args
        assert (r, s) in [(0,1), (2,1), (2,3), (0,"A"), (2,"A")]
        cargar(r, i, i+1, masa)
        cargar(s, j, j+1, masa)
        cargar("P", i+j, i+j+2, masa)
        libres += masa

for i in range(10,20):
    assert 0 <= a[i] <= 1
    assert uso["I", i] <= a[i] and uso["A", i] <= 2*a[i]
for i in range(20):
    for r, k in enumerate([1, 2, 2, 1]):
        assert uso[r, i] <= F(k, 3)
for i in range(20,40):
    assert uso["P", i] <= 1
A = sum(a.values())
assert mixtas == A and mixtas + libres == N//2
assert N + 2*A - 3*mixtas - libres == N//2
print(len(datos), A/N, mixtas/N, libres/N, (N + 2*A - 3*mixtas - libres)/N)
