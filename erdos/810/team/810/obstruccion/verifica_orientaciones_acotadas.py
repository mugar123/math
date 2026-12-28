"""Comprobación finita de orientaciones_acotadas.md, sólo biblioteca estándar."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

SEED = 81028195
rng = Random(SEED)
n = 7
X = range(n)
xx = list(product(X, repeat=2))
xxi = list(product(X, repeat=3))


def board(prob):
    r, c, k = [rng.sample(X, n) for _ in range(3)]
    p = [{} for _ in X]
    for x, y in xx:
        if (y - x) % n in (0, 1, 2, 4) and rng.random() < prob:
            p[k[(y - 2*x) % n]][r[x]] = c[y]
    return p


def check(p):
    edge = {(x, y) for q in p for x, y in q.items()}
    assert len(edge) == sum(map(len, p))
    assert all(len(q) == len(set(q.values())) for q in p)
    U = {(x, u, i): int(x in p[i] and (x, p[i].get(u)) in edge) for x, u, i in xxi}
    assert all(U[x, u, i] * U[u, x, i] == int(x == u and x in p[i])
               for x, u, i in xxi)
    # La partición adicional prescribe también el valor en el gráfico de phi.
    phi = rng.sample(X, n)
    parts = [
        {(x, i): (x in p[i],) for x, i in xx},
        {(x, i): (x in p[i], U[x, phi[x], i], U[phi[x], x, i]) for x, i in xx},
    ]
    parts.append({(x, i): parts[-1][x, i]+(rng.randrange(2),) for x, i in xx})
    inv = [{y: x for x, y in q.items()} for q in p]
    energies = []
    boxes = []
    for z, chi in enumerate(parts):
        def key(x, u, i):
            return x, u, chi[x, i], chi[u, i]

        V = defaultdict(int)
        W = defaultdict(int)
        for t in xxi:
            V[key(*t)] += U[t]
            W[key(*t)] += 1
        # Cálculo independiente, tratando u como etiqueta de (i,y).
        projection = defaultdict(int)
        for x, i, y in xxi:
            if x in p[i] and y in inv[i] and (x, y) in edge:
                u = inv[i][y]
                projection[x, u, chi[x, i], chi[u, i]] += 1
        assert {k: v for k, v in V.items() if v} == projection
        B = {t: F(V[key(*t)], W[key(*t)]) for t in xxi}
        R = {t: U[t]-B[t] for t in xxi}
        assert all(0 <= b <= 1 for b in B.values())
        assert all(B[x, x, i] == int(x in p[i]) for x, i in xx)
        assert all(B[x, u, i]+B[u, x, i] <= 1 for x, u, i in xxi if x != u)
        if z:
            assert all(not R[x, phi[x], i] and not R[phi[x], x, i] for x, i in xx)
        sums = defaultdict(int)
        for t in xxi:
            sums[key(*t)] += R[t]
        assert not any(sums.values())
        energy = sum(b*b for b in B.values())
        if z:
            assert energy - energies[-1] == sum((B[t]-old[t])**2 for t in xxi)
        energies.append(energy)
        old = B
        # Verificación de la cota para denominadores pequeños.
        eta = F(1, 1000)
        err = sum((B[t]-V[key(*t)]/(W[key(*t)]+n*eta))**2 for t in xxi)
        assert err / n**3 <= len(set(chi.values()))**2 * eta
        fourth = defaultdict(F)
        for (x, u, i), val in R.items():
            if val:
                for v in X:
                    if R[x, v, i]:
                        for y in X:
                            fourth[x, y, u, v] += val*R[x, v, i]*R[y, u, i]*R[y, v, i]
        box = sum((t*t for t in fourth.values()), F()) / n**6
        assert 0 <= box <= 1
        boxes.append(box)
    return energies, boxes


if __name__ == "__main__":
    print(f"Semilla {SEED}. Orden {n}.")
    for prob in (1, 0.9, 0.7, 0.4, 0):
        size = 8
        data = [check(board(prob)) for _ in range(size)]
        print(f"Retención {prob}. {size} tableros.")
        for z, tag in enumerate(("incidencia", "más permutación", "más bit")):
            energy = sum(e[z] for e, _ in data)/(size*n**3)
            box = sum(b[z] for _, b in data)/size
            print(f"  {tag:16s} media B² {float(energy):.6f}  media caja^8 {float(box):.8g}")
    print("Todas las identidades y desigualdades comprobadas con fracciones exactas.")
