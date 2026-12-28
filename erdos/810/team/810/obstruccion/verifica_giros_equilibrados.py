"""Verificación exacta de giros_equilibrados.md. Sólo biblioteca estándar."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

SEED = 81028506
rng = Random(SEED)
PERM10 = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 8, 7, 6, 5, 3, 2, 9, 0, 4],
    [2, 7, 5, 4, 1, 0, 9, 3, 6, 8],
    [3, 2, 4, 9, 6, 8, 0, 5, 7, 1],
]
T10 = {(x, y): i for i, p in enumerate(PERM10) for x, y in enumerate(p)}
T7 = {(x, y): (y - 2*x) % 7 for x, y in product(range(7), repeat=2)
      if (y - x) % 7 in (0, 1, 2, 4)}

# Certificados primal y dual en unidades de 1/1231. Hallados con HiGHS.
PRIMAL = [
    591,266,361,306,801,124,547,663,21,370,100,761,343,479,409,559,198,474,
    572,659,0,672,89,470,100,722,409,284,314,633,272,326,633,535,430,266,
    403,639,189,692,0,539,380,348,503,295,338,598,619,612,0,474,490,267,
    640,327,264,316,296,619,600,33,598,659,0,572,0,736,495,470,4,757,439,
    305,474,140,629,462,572,659,0,0,652,579,495,539,197,431,631,169,639,
    552,40,535,0,696,592,165,474,535,322,374,423,313,495,404,74,753,0,
    606,612,292,182,757,245,394,592,486,443,302,
]
DUAL = {
    1:523,2:390,3:434,11:994,17:528,18:451,24:526,25:556,33:394,34:420,
    39:394,44:867,45:570,46:570,50:225,53:857,55:586,58:679,60:676,62:211,
    66:749,73:236,75:610,79:146,80:344,87:17,88:12,91:994,94:679,98:661,
    99:323,101:330,102:659,103:496,112:25,117:479,122:390,124:316,125:341,
    127:582,133:496,134:837,136:94,139:749,144:661,145:364,146:302,150:374,
    153:552,158:286,162:185,166:179,169:268,173:350,175:277,177:621,179:528,
    180:511,186:324,187:749,188:511,191:100,198:188,199:237,200:376,201:237,
    202:752,203:88,212:345,217:890,222:841,224:62,225:271,227:703,233:374,
    234:364,236:297,239:808,241:49,244:315,245:93,246:482,250:287,253:467,
    258:470,262:511,275:359,277:703,279:908,280:454,286:214,287:735,288:333,
    291:212,298:178,299:341,305:630,310:708,314:570,321:390,330:423,352:285,
    356:276,363:735,367:138,368:720,372:138,381:447,384:180,385:219,396:717,
    397:123,
}


def rectangles(t):
    out = []
    for (x, v), (u, y) in product(t, repeat=2):
        if (x, v) == (u, y) or t[x, v] != t[u, y]:
            continue
        assert x != u and y != v
        if (x, y) in t:
            assert (u, v) not in t
            out.append(((x, y), (x, v), (u, y), (u, v)))
    for i, j in combinations(range(4), 2):
        assert len({(e[i], e[j]) for e in out}) == len(out)
    return out


def check10():
    edges = rectangles(T10)
    assert len(edges) == len(PRIMAL) == 120
    assert min(PRIMAL) >= 0 and min(DUAL.values()) >= 0
    use = Counter()
    for w, e in zip(PRIMAL, edges):
        nodes = [100*i + 10*x + y for i, (x, y) in enumerate(e)]
        assert sum(DUAL.get(v, 0) for v in nodes) >= 1231
        for v in nodes:
            use[v] += w
    assert max(use.values()) <= 1231
    assert sum(PRIMAL) == sum(DUAL.values()) == 49201 < 1231 * len(T10)
    print("Orden 10, 40 marcas. Óptimo fraccionario certificado", F(sum(PRIMAL), 1231))


def random_test(n, t):
    ts = {e: col for e, col in t.items() if rng.randrange(5)}
    types = {e: rng.randrange(2) for e in ts}
    all_cells = list(product(range(n), repeat=2))
    A = {p: int(p in ts) for p in all_cells}
    a, b, c = [{p: F(rng.randrange(9), 8) * A[p] for p in all_cells} for _ in range(3)]
    g = {p: F(rng.randrange(9), 8) * (1-A[p]) for p in all_cells}
    P = [rng.randrange(2) for _ in range(n)]
    classes = {i: [x for x in range(n) if P[x] == i] for i in set(P)}

    def average(f):
        return {(x, y): F(sum(f[u, y] for u in classes[P[x]]), len(classes[P[x]]))
                for x, y in all_cells}

    d = average(A)
    groups = defaultdict(list)
    for (x, y), col in ts.items():
        # Intervalos de longitud 1/8 a partir de tau=1/4.
        if d[x, y] >= F(1, 4):
            beta = F(int(8*d[x, y]), 8)
            assert 1 <= d[x, y]/beta <= F(3, 2)
            groups[P[x], beta, col, types[x, y]].append((x, y))
    weights = {}
    kept = set()
    for (cl, beta, col, typ), M in groups.items():
        if 4 * len(M) < len(classes[cl]):
            continue
        kept.update(M)
        for e, f in product(M, repeat=2):
            weights[e, f] = 1/(beta * len(M))

    # W y W_i, con rho=tau=1/4. Los pesos no se han recortado por tamaño de clase.
    W = Counter()
    Wi = defaultdict(Counter)
    sumflip = 0
    for (e, f), w in weights.items():
        h, h1 = (e[0], f[1]), (f[0], e[1])
        W[h] += w
        Wi[ts[e]][h] += w
        sumflip += w * g[h1]
        assert weights[f, e] == w
        xi = max(F(), 1-a[h]-b[e]-c[f]-g[h1]) if e != f and A[h] else F()
        assert A[h] <= a[h]+A[h]*(b[e]+c[f])+g[h1]+xi+(e==f)
    assert max(W.values(), default=0) <= 16
    for v in Wi.values():
        assert sum(w*w for w in v.values()) <= len(classes)*8*2*16

    def phi(F0, b0=A, c0=A):
        return sum(w*F0[e[0], f[1]]*b0[e]*c0[f] for (e, f), w in weights.items())

    assert sumflip == phi(g)
    assert phi(d) >= len(kept)
    for v in [a, g]:
        assert phi(average(v)) <= F(3, 2) * sum(v.values())
    assert phi(d, b) <= F(3, 2)*sum(b.values())
    assert phi(d, A, c) <= F(3, 2)*sum(c.values())

    # Cada clase de una coloración voraz da una inyección de h en h' y la otra tabla propia.
    edges = rectangles(ts)
    rng.shuffle(edges)
    packs = []
    for e in edges:
        for nodes, family in packs:
            if all(p not in nodes[i] for i, p in enumerate(e)):
                break
        else:
            nodes, family = [set() for i in range(4)], []
            packs.append((nodes, family))
        family.append(e)
        for i, p in enumerate(e):
            nodes[i].add(p)
    for nodes, family in packs:
        assert all(len(s) == len(family) for s in nodes)
        new = {h: ts[e] for h, e, f, h1 in family}
        assert all(ts[h] != q for h, q in new.items())
        assert len({(h[0], q) for h, q in new.items()}) == len(new)
        assert len({(h[1], q) for h, q in new.items()}) == len(new)
        assert Counter(h[0] for h in nodes[3]) == Counter(h[0] for h in nodes[2])
        assert Counter(h[1] for h in nodes[3]) == Counter(h[1] for h in nodes[1])
    return len(edges), len(weights), len(packs)


def regularize():
    total = 0
    for n, t in [(7, T7), (10, T10)]:
        edges = rectangles(t)
        parts = [{e[i] for e in edges} for i in range(4)]
        ids = {(i, p): j for j, (i, p) in enumerate((i, p) for i in range(4) for p in sorted(parts[i]))}
        original = [[ids[i, p] for i, p in enumerate(e)] for e in edges]
        deg = Counter(v for e in original for v in e)
        Delta, p = max(deg.values())+1, 31
        assert p > 3*Delta+3
        lifted = [[(j, z, v) for v in e] for e in original for j in range(4) for z in range(p)]
        for v, d in deg.items():
            for a in range(Delta-d):
                for b in range(p):
                    lifted.append([(j, (a*j+b) % p, v) for j in range(4)])
        assert set(Counter(u for e in lifted for u in e).values()) == {Delta}
        assert len({tuple(sorted(pair)) for e in lifted for pair in combinations(e, 2)}) == 6*len(lifted)
        total += len(lifted)
    return total


if __name__ == "__main__":
    print("Semilla", SEED)
    check10()
    for n, t in [(7, T7), (10, T10)]:
        trials = [random_test(n, t) for _ in range(25)]
        print("Orden", n, "en 25 restricciones. Rectángulos, pesos positivos, familias voraces")
        print(*(sum(k) for k in zip(*trials)))
    print("Aristas de los hipergrafos regularizados", regularize())
    print("Linealidad, pesos, papeles y certificado verificados con aritmética exacta.")
