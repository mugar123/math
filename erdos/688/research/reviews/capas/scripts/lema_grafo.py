# Test independiente de las cotas del lema de hexagonos (B-69 §3) en instancias pequenas.
# Modelo: colores con portadores S_x, |S_x ∩ S_y| <= 1, aristas de color x = emparejamiento en S_x.
# Pesos exactos con Fraction; enumera paseos cerrados de longitud 6.
import random, sys, itertools
from fractions import Fraction as Fr
import math

def instancia(N, ncol, rng):
    S, edges = [], {}
    for _ in range(ncol*20):
        if len(S) >= ncol: break
        k = rng.choice([2,2,3,3,4,5])
        s = set(rng.sample(range(N), k))
        if any(len(s & t) > 1 for t in S): continue
        lst = list(s); rng.shuffle(lst)
        m = rng.randint(1, len(lst)//2)
        ok = True
        pairs = [(lst[2*i], lst[2*i+1]) for i in range(m)]
        for u, v in pairs:
            if (min(u,v), max(u,v)) in edges: ok = False
        if not ok: continue
        x = len(S); S.append(s)
        for u, v in pairs: edges[(min(u,v), max(u,v))] = x
    return S, edges

def test(N, ncol, seed):
    rng = random.Random(seed)
    S, edges = instancia(N, ncol, rng)
    adj = {u: {} for u in range(N)}
    for (u, v), x in edges.items(): adj[u][v] = x; adj[v][u] = x
    Vs = [u for u in range(N) if adj[u]]
    if not Vs: return None
    deg = {u: len(adj[u]) for u in Vs}
    d = min(deg.values()); n = len(Vs)
    import numpy as np
    idx = {u: i for i, u in enumerate(Vs)}
    B = np.zeros((n, n))
    for (u, v) in edges: B[idx[u], idx[v]] = B[idx[v], idx[u]] = 1/math.sqrt(deg[u]*deg[v])
    lam = np.linalg.eigvalsh(B)
    T2, T3 = float(sum(lam**4)), float(sum(lam**6))
    B2, B4 = B@B, np.linalg.matrix_power(B, 4)
    Ep = float(sum(B2[i,i]*B4[i,i] for i in range(n)))
    assert T3 >= 1 - 1e-9 and T2/T3 <= (n/T3)**(1/3) + 1e-9 and Ep <= T2/d + 1e-9
    # enumerar paseos cerrados
    vp = {k: 0.0 for k in [(i,j) for i in range(6) for j in range(i+2, 6) if not (i==0 and j==5)]}
    cp = {k: 0.0 for k in itertools.combinations(range(6), 2)}
    conf = {(i, sgn): 0.0 for i in range(6) for sgn in (1, -1)}
    valid = 0.0; total = 0.0; validcount = 0
    def walks(path):
        if len(path) == 6:
            if path[0] in adj[path[-1]]: yield path
            return
        for w in adj[path[-1]]: yield from walks(path + [w])
    hexes = set()
    for u in Vs:
        for w in walks([u]):
            wt = 1.0
            for v in w: wt /= deg[v]
            total += wt
            cols = [adj[w[i]][w[(i+1)%6]] for i in range(6)]
            bad = False
            for (i, j) in vp:
                if w[i] == w[j]: vp[(i,j)] += wt; bad = True
            for (i, j) in cp:
                if cols[i] == cols[j]: cp[(i,j)] += wt; bad = True
            if bad: continue
            # simple, colores distintos: vecinos a distancia 1 no portan (estructural)
            for i in range(6):
                for sgn in (1, -1):
                    # arista "segunda desde i": (i+sgn, i+2sgn)
                    e1 = cols[i % 6] if sgn == 1 else cols[(i-2) % 6]
                    e1 = cols[(i+1) % 6] if sgn == 1 else cols[(i-2) % 6]
                    assert w[i] not in S[e1], "portador a distancia 1"
                    e2 = cols[(i+2) % 6] if sgn == 1 else cols[(i-3) % 6]
                    if w[i] in S[e2]: conf[(i, sgn)] += wt; bad = True
            # comprobar tambien portadores en todas las aristas no incidentes
            exact = all(set(w) & S[cols[i]] == {w[i], w[(i+1)%6]} for i in range(6))
            assert exact == (not bad)
            if not bad:
                valid += wt; hexes.add(frozenset(zip(w, w[1:]+w[:1])) | frozenset(zip(w[1:]+w[:1], w)))
    assert abs(total - T3) < 1e-6 * max(1, T3), (total, T3)
    worst = 0
    for k, val in vp.items(): assert val <= Ep + 1e-9, ("vertice", k, val, Ep); worst = max(worst, val/Ep if Ep else 0)
    for k, val in cp.items(): assert val <= Ep + 1e-9, ("color", k, val, Ep); worst = max(worst, val/Ep if Ep else 0)
    cb = math.sqrt(T2*T3)/d
    for k, val in conf.items(): assert val <= cb + 1e-9, ("conflicto", k, val, cb)
    assert valid >= T3 - 30*Ep - 12*cb - 1e-9
    assert len(hexes) >= valid * d**6 / 12 - 1e-6 if False else True
    # cada hexagono: 12 paseos de peso <= d^-6
    assert len(hexes)*12/d**6 >= valid - 1e-9
    return n, len(edges), d, len(hexes), worst

seen = 0; nhex = 0
for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 300):
    N = 6 + seed % 6
    res = test(N, 3*N, seed)
    if res: seen += 1; nhex += res[3]
print("CONTROL lema_grafo OK instancias", seen, "hexagonos validos totales", nhex)
