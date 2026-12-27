"""Control independiente (R63) del lema de §2 con portadores adicionales.
Grafos aleatorios: cada color tiene portadores S_x (2 a 5 vértices), un emparejamiento
dentro de S_x y unicidad de pares de portadores entre colores. Aritmética exacta.
Comprueba por separado: 9 repeticiones de vértice <= E, 15 repeticiones de color <= E,
12 conflictos de portador <= sqrt(T2 T3)/delta, cobertura de los paseos malos,
E <= T2/delta, T3 >= 1, T2^3 <= N T3^2 y la cota final del número de hexágonos.
Uso: python3 lema_traza.py [semillas] | --plant (rompe la unicidad y debe fallar)."""
import sys, random
from fractions import Fraction as F
from itertools import combinations

def fail(*m):
    print("VIOLATION:", *m); raise SystemExit(10)

def build(rng, N, ncol, unique=True):
    used = set(); carriers = []; col = {}
    for _ in range(ncol):
        k = rng.choice((2, 2, 3, 3, 4, 5))
        S = rng.sample(range(N), k)
        prs = {tuple(sorted(p)) for p in combinations(S, 2)}
        if unique and prs & used: continue
        rng.shuffle(S)
        ms = [(S[i], S[i+1]) for i in range(0, len(S)-1, 2) if rng.random() < .85]
        if not ms: continue
        if any(tuple(sorted(e)) in col for e in ms): continue
        c = len(carriers); carriers.append(set(S)); used |= prs
        for u, v in ms: col[(min(u,v), max(u,v))] = c
    adj = [dict() for _ in range(N)]
    for (u, v), c in col.items(): adj[u][v] = c; adj[v][u] = c
    return adj, carriers

def run(seed, unique=True):
    rng = random.Random(seed)
    N = rng.randint(7, 11)
    adj, car = build(rng, N, rng.randint(20, 70), unique)
    keep = [u for u in range(N) if adj[u]]
    if len(keep) < 3: return None
    idx = {u: i for i, u in enumerate(keep)}; N = len(keep)
    adj = [{idx[v]: c for v, c in adj[u].items()} for u in keep]
    car = [{idx[v] for v in S if v in idx} for S in car]
    d = [len(a) for a in adj]; delta = min(d)
    # Paseo cerrado: peso producto 1/d_v (= producto de entradas de B).
    import math
    def mpow(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
    # B no es racional; usamos P = D^-1 A (semejante), cuyas diagonales y trazas coinciden.
    P = [[F(1, d[u]) if v in adj[u] else F(0) for v in range(N)] for u in range(N)]
    P2 = mpow(P, P); P3 = mpow(P2, P); P4 = mpow(P2, P2); P6 = mpow(P3, P3)
    T2 = sum(P4[i][i] for i in range(N)); T3 = sum(P6[i][i] for i in range(N))
    E = sum(P2[i][i]*P4[i][i] for i in range(N))
    if not (T3 >= 1 and T2**3 <= N*T3**2 and E*delta <= T2): fail("espectral", seed)
    vrep = [F(0)]*9; crep = [F(0)]*15; conf = [F(0)]*12
    good = F(0); goodcycles = set(); bad_total = F(0)
    vpairs = [(i, (i+g) % 6) for g in (2, 3) for i in range(6 if g == 2 else 3)]
    epairs = [(i, (i+g) % 6) for g in (1, 2, 3) for i in range(6 if g < 3 else 3)]
    confs = [(i, s) for i in range(6) for s in (2, 3)]  # vértice i porta la arista (i+s,i+s+1)
    def walk(v, w):
        nonlocal good, bad_total
        if len(v) == 6:
            if v[0] not in adj[v[5]]: return
            w = w * F(1, d[v[5]])
            C = [adj[v[i]][v[(i+1) % 6]] for i in range(6)]
            isbad = False
            for t, (i, j) in enumerate(vpairs):
                if v[i] == v[j]: vrep[t] += w; isbad = True
            for t, (i, j) in enumerate(epairs):
                if C[i] == C[j]: crep[t] += w; isbad = True
            simple = len(set(v)) == 6 and len(set(C)) == 6
            for t, (i, s) in enumerate(confs):
                e = (i+s) % 6
                if v[i] in car[C[e]] and v[i] not in (v[e], v[(e+1) % 6]):
                    conf[t] += w; isbad = True
            if simple:
                # La segunda arista desde cada vértice nunca debe estar portada.
                for i in range(6):
                    for e in ((i+1) % 6, (i-2) % 6):
                        if v[i] in car[C[e]] and v[i] not in (v[e], v[(e+1) % 6]):
                            fail("segunda arista portada", seed, v, C)
            if not isbad:
                if not simple: fail("cobertura", seed, v)
                good += w; goodcycles.add(frozenset(zip(v, v[1:]+v[:1])) | frozenset(zip(v[1:]+v[:1], v)))
            else:
                bad_total += w
            return
        for y in adj[v[-1]]:
            walk(v+[y], w*F(1, d[v[-1]]))
    for i in range(N): walk([i], F(1))
    if good + bad_total != T3: fail("suma", seed)
    if max(vrep + crep) > E: fail("repetición > E", seed)
    for c in conf:
        if (c*delta)**2 > T2*T3: fail("conflicto", seed, c)
    # Cota del lema (con 30E) frente al recuento real.
    lhs = len(goodcycles)
    bound_weight = T3 - 30*E  # restamos además 12 sqrt(T2 T3)/delta de forma segura:
    s = math.sqrt(float(T2*T3)) / delta
    if lhs * 12 < float(delta**6 * (bound_weight)) - 12*float(delta**6)*s - 1e-9: fail("cota final", seed)
    return lhs, float(bad_total / T3)

def main():
    if sys.argv[1:] == ["--plant"]:
        for seed in range(400):
            run(seed, unique=False)
        fail("no saltó el control plantado")
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    tot = cnt = hx = 0
    for seed in range(n):
        r = run(seed)
        if r: cnt += 1; hx += r[0]
    print("LEMA_OK grafos", cnt, "hexágonos buenos", hx)
main()
