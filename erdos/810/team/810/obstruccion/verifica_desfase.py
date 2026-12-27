"""Prueba determinista para desfase.md en F_7[t]/(t^3-2)."""

import os

os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
from collections import defaultdict
import numpy as np

p = 7
Q = p**3
field = np.arange(Q, dtype=np.int64)
assert set(pow(i, 3, 7) for i in range(7)) == {0, 1, 6}
digits = np.array([field // p**j % p for j in range(3)])
a, b, c = digits[:, :, None]
u, v, w = digits[:, None, :]
plus = (a + u) % p + p * ((b + v) % p) + p**2 * ((c + w) % p)
minus = (a - u) % p + p * ((b - v) % p) + p**2 * ((c - w) % p)
mult = (a * u + 2 * (b * w + c * v)) % p
mult += p * ((a * v + b * u + 2 * c * w) % p)
mult += p**2 * ((a * w + b * v + c * u) % p)
frob = np.ones(Q, dtype=np.int64)
for _ in range(p):
    frob = mult[frob, field]
trace = plus[field, plus[frob, frob[frob]]]
assert np.array_equal(trace, (3 * field) % p)
L = minus[mult[:, frob], frob[frob[mult]]]
assert np.all((L[1:] == 0).sum(axis=1) == p)
assert np.all((L[:, 1:] == 0).sum(axis=0) == p)
S = {0, 1, 3}
assert not any((s + h) % p in S and (s - h) % p in S for s in S for h in range(1, p))
X = field[trace != 0]
Y = set(range(p, p + len(X)))
# Primera forma coordenada no nula en cada recta núcleo.
psi = np.zeros(Q, dtype=int)
for z in range(1, Q):
    k = next(x for x in range(1, Q) if L[z, x] == 0)
    psi[z] = next(j for j in range(3) if digits[j, k] != 0)
by_color = defaultdict(list)
active = set()
for x in X:
    t = int(trace[x])
    z_by_value = {}
    for z in range(1, Q):
        z_by_value.setdefault(L[z, x], z)
    for s in sorted(S):
        k = s * pow(t, -1, p) % p
        for value, z in z_by_value.items():
            y = int(plus[value, k])
            if y not in Y:
                continue
            assert trace[mult[x, y]] == s
            assert (x, y) not in active
            active.add((x, y))
            by_color[t, s, z, digits[psi[z], x]].append((int(x), y))
assert active == {(x, y) for x in X for y in Y if trace[mult[x, y]] in S}
counts = [0, 0, 0]
for (t, s, z, j), pairs in by_color.items():
    assert len({x for x, _ in pairs}) == len({y for _, y in pairs}) == len(pairs)
    if len(pairs) == 1:
        continue
    x, y = np.array(pairs, dtype=int).T
    rows, cols = np.where(~np.eye(len(x), dtype=bool))
    first = trace[mult[x[rows], y[cols]]]
    second = trace[mult[x[cols], y[rows]]]
    h = trace[mult[x[rows], L[z, x[cols]]]]
    assert np.array_equal(first, (s + h) % p)
    assert np.array_equal(second, (s - h) % p)
    cross = np.isin(first, sorted(S)).astype(int) + np.isin(second, sorted(S))
    assert np.array_equal(cross == 2, h == 0)
    counts = [a + int(b) for a, b in zip(counts, np.bincount(cross, minlength=3))]
print('orden', len(X), 'celdas', len(active), 'colores', len(by_color))
print('parejas ordenadas distintas con 0, 1, 2 cruces activos', counts)
print('fracción de dos cruces en esta tabla', counts[2] / sum(counts))
