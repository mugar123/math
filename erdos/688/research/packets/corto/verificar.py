#!/usr/bin/env python3
"""B-54 · comprobaciones elementales del lema de ciclo corto (informe.md).

Modo normal: instancias aleatorias pequeñas que cumplen las hipótesis
(etiquetas disjuntas en cada N[v], coloración propia). Se comprueban con
aritmética entera exacta y valores propios en coma flotante:
  (N1) cotas de norma  ||sum_s P_s A^g P_s|| <= 2 sqrt(D) L^(g-1),
       ||sum_v E_v A^g E_v|| <= sqrt(D) L^(g-1), ||sum_c A_c A^(g-1) A_c|| <= D L^(g-1);
  (N2) cotas de conteo D_g <= (norma) * S(b) y simetría D_g = D_(2k-g);
  (N3) S(b) <= L^(b-2m) T_m para b >= 2m;
  (N4) conteo exhaustivo de paseos cerrados de longitud 6 (k=3, m=1):
       malos <= suma de D_g <= 4k(2k-1) eps L^(2k-2m) T_m, y los paseos
       buenos son ciclos con etiquetas disjuntas y colores distintos;
  (N5) reducción a un subgrafo bipartito: e_B >= e/(4 L2^2) y
       Lambda_B^2/Delta_B > dmedio/(256 L2^4) en grafos irregulares.
Con --self-test se ejecutan las mismas cotas (N1) sobre K_{16,16} con una
hipótesis deliberadamente falsa (un símbolo común en todo un lado y todas las
aristas del mismo color); debe aparecer VIOLATION: y código 10.
Sin dependencias salvo numpy. Determinista (semillas fijas).
"""
import sys, math, random, itertools
import numpy as np

TOL = 1e-7

def rand_graph(rng, n, p):
    adj = [set() for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if rng.random() < p:
                adj[u].add(v); adj[v].add(u)
    return adj

def assign_labels(rng, adj):
    """Asigna a cada vértice un par de símbolos reutilizando al máximo:
    prohibidos los símbolos de vértices a distancia <= 2 (condición N[v])."""
    n = len(adj); lab = [None] * n; pool = []
    order = list(range(n)); rng.shuffle(order)
    for v in order:
        near = set(adj[v]) | {v}
        for w in list(adj[v]):
            near |= adj[w]
        forb = set()
        for u in near:
            if lab[u] is not None:
                forb |= lab[u]
        avail = [s for s in pool if s not in forb]
        rng.shuffle(avail)
        chosen = avail[:2]
        while len(chosen) < 2:
            s = len(pool); pool.append(s); chosen.append(s)
        lab[v] = frozenset(chosen)
    return lab

def labels_ok(adj, lab):
    for w in range(len(adj)):
        cl = [w] + sorted(adj[w])
        for a, b in itertools.combinations(cl, 2):
            if lab[a] & lab[b]:
                return False
    return all(len(l) == 2 for l in lab)

def greedy_colors(rng, adj):
    edges = [(u, v) for u in range(len(adj)) for v in adj[u] if u < v]
    rng.shuffle(edges); col = {}
    used = [set() for _ in adj]
    for u, v in edges:
        c = 0
        while c in used[u] or c in used[v]:
            c += 1
        col[(u, v)] = c; used[u].add(c); used[v].add(c)
    return col

def colors_ok(adj, col):
    for w in range(len(adj)):
        cs = [col[(min(w, x), max(w, x))] for x in adj[w]]
        if len(cs) != len(set(cs)):
            return False
    return True

def adjmat(adj):
    n = len(adj); A = np.zeros((n, n), dtype=np.int64)
    for u in range(n):
        for v in adj[u]:
            A[u, v] = 1
    return A

def mpow(A, e):
    R = np.eye(A.shape[0], dtype=np.int64)
    for _ in range(e):
        R = R @ A
    return R

def opnorm(M):
    M = np.asarray(M, dtype=float)
    return float(np.max(np.abs(np.linalg.eigvalsh((M + M.T) / 2)))) if M.size else 0.0

def structures(adj, lab, col):
    n = len(adj); A = adjmat(adj)
    syms = sorted(set().union(*lab)) if n else []
    P = {s: np.diag([1 if s in lab[v] else 0 for v in range(n)]).astype(np.int64) for s in syms}
    Ac = {}
    for (u, v), c in col.items():
        Ac.setdefault(c, np.zeros((n, n), dtype=np.int64))
        Ac[c][u, v] = 1; Ac[c][v, u] = 1
    return A, P, Ac

def norm_checks(adj, lab, col, gmax, tag, out):
    """(N1) cotas de norma; devuelve el número de violaciones."""
    A, P, Ac = structures(adj, lab, col)
    n = len(adj); Dl = max(len(a) for a in adj)
    lam = np.linalg.eigvalsh(A.astype(float)); L = float(np.max(np.abs(lam)))
    bad = 0
    for g in range(1, gmax + 1):
        Ag = mpow(A, g); Ag1 = mpow(A, g - 1)
        Ml = sum(P[s] @ Ag @ P[s] for s in P)
        Me = np.diag(np.diag(Ag))
        Mc = sum(Ac[c] @ Ag1 @ Ac[c] for c in Ac)
        for name, M, bnd in (("simbolos", Ml, 2 * math.sqrt(Dl) * L ** (g - 1)),
                             ("igualdad", Me, math.sqrt(Dl) * L ** (g - 1)),
                             ("colores", Mc, Dl * L ** (g - 1))):
            v = opnorm(M)
            if v > bnd * (1 + TOL) + TOL:
                bad += 1
                out.append(f"VIOLATION: {tag} norma {name} g={g}: {v:.3f} > {bnd:.3f}")
    return bad

def count_checks(adj, lab, col, kset, tag, out):
    """(N2),(N3) cotas de conteo con enteros exactos."""
    A, P, Ac = structures(adj, lab, col)
    n = len(adj); Dl = max(len(a) for a in adj)
    lam = np.linalg.eigvalsh(A.astype(float)); L = float(np.max(np.abs(lam)))
    S = lambda b: float(np.sum(np.abs(lam) ** b))
    T = lambda j: int(np.trace(mpow(A, 2 * j)))
    bad = 0; nchk = 0
    for k in kset:
        Dlab, Deq, Dcol = {}, {}, {}
        for g in range(1, 2 * k):
            Ag, Ab = mpow(A, g), mpow(A, 2 * k - g)
            Dlab[g] = int(sum(np.sum((P[s] @ Ag @ P[s]) * Ab) for s in P))
            Deq[g] = int(np.sum(np.diag(Ag) * np.diag(Ab)))
            Ag1, Ab1 = mpow(A, g - 1), mpow(A, 2 * k - g - 1)
            Dcol[g] = int(sum(np.trace(Ac[c] @ Ag1 @ Ac[c] @ Ab1) for c in Ac))
        for g in range(1, 2 * k):
            for nm, Dd in (("lab", Dlab), ("eq", Deq), ("col", Dcol)):
                nchk += 1
                if Dd[g] != Dd[2 * k - g]:
                    bad += 1; out.append(f"VIOLATION: {tag} simetria {nm} k={k} g={g}")
            nchk += 3
            if Dlab[g] > 2 * math.sqrt(Dl) * L ** (g - 1) * S(2 * k - g) * (1 + TOL):
                bad += 1; out.append(f"VIOLATION: {tag} conteo lab k={k} g={g}")
            if Deq[g] > math.sqrt(Dl) * L ** (g - 1) * S(2 * k - g) * (1 + TOL):
                bad += 1; out.append(f"VIOLATION: {tag} conteo eq k={k} g={g}")
            if Dcol[g] > Dl * L ** (g - 1) * S(2 * k - g - 1) * (1 + TOL):
                bad += 1; out.append(f"VIOLATION: {tag} conteo col k={k} g={g}")
        for m in range(0, k + 1):
            for b in range(2 * m, 2 * k + 2):
                nchk += 1
                if S(b) > L ** (b - 2 * m) * T(m) * (1 + TOL) + TOL:
                    bad += 1; out.append(f"VIOLATION: {tag} espectral b={b} m={m}")
    return bad, nchk

def brute_k3(adj, lab, col, tag, out):
    """(N4) paseos cerrados de longitud 6, enumeración exhaustiva."""
    A, P, Ac = structures(adj, lab, col)
    n = len(adj); Dl = max(len(a) for a in adj); k, m = 3, 1
    lam = np.linalg.eigvalsh(A.astype(float)); L = float(np.max(np.abs(lam)))
    total = good = badw = 0; cyc = None
    for x0 in range(n):
        stack = [(x0,)]
        while stack:
            w = stack.pop()
            if len(w) == 6:
                if x0 in adj[w[-1]]:
                    total += 1
                    vs = list(w); es = [col[(min(vs[i], vs[(i + 1) % 6]), max(vs[i], vs[(i + 1) % 6]))] for i in range(6)]
                    okv = len(set(vs)) == 6 and all(not (lab[a] & lab[b]) for a, b in itertools.combinations(vs, 2))
                    if okv and len(set(es)) == 6:
                        good += 1; cyc = cyc or tuple(vs)
                    else:
                        badw += 1
                continue
            for y in adj[w[-1]]:
                stack.append(w + (y,))
    Tk = int(np.trace(mpow(A, 6))); Tm = int(np.trace(mpow(A, 2)))
    eps = math.sqrt(Dl) / L
    bound = 4 * k * (2 * k - 1) * eps * L ** (2 * k - 2 * m) * Tm
    errs = 0
    if total != Tk:
        errs += 1; out.append(f"VIOLATION: {tag} traza {total} != {Tk}")
    if badw > bound * (1 + TOL):
        errs += 1; out.append(f"VIOLATION: {tag} malos {badw} > {bound:.1f}")
    if bound < Tk and good == 0:
        errs += 1; out.append(f"VIOLATION: {tag} cota < T_k pero sin ciclo bueno")
    if cyc is not None:  # recomprobación independiente del ciclo hallado
        vs = list(cyc)
        if not all(vs[(i + 1) % 6] in adj[vs[i]] for i in range(6)):
            errs += 1; out.append(f"VIOLATION: {tag} ciclo no es ciclo")
    return errs, total, good, badw, bound

def reduction(adj):
    """(N5) poda a grado >= d/4, clases diádicas, corte máximo local."""
    n = len(adj); e = sum(len(a) for a in adj) // 2; d = 2 * e / n
    cur = [set(a) for a in adj]; alive = set(range(n))
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if len(cur[v]) < d / 4:
                for w in cur[v]:
                    cur[w].discard(v)
                cur[v] = set(); alive.discard(v); changed = True
    deg = {v: len(cur[v]) for v in alive}
    cls = {v: int(math.floor(math.log2(deg[v]))) for v in alive}
    L2 = math.floor(math.log2(n)) + 1
    cnt = {}
    for u in alive:
        for v in cur[u]:
            if u < v:
                key = tuple(sorted((cls[u], cls[v]))); cnt[key] = cnt.get(key, 0) + 1
    (i, j), _ = max(cnt.items(), key=lambda t: t[1])
    if i != j:
        X = {v for v in alive if cls[v] == i}; Y = {v for v in alive if cls[v] == j}
    else:
        Vi = sorted(v for v in alive if cls[v] == i); side = {v: (k % 2) for k, v in enumerate(Vi)}
        improved = True
        while improved:  # búsqueda local: cada cambio aumenta el corte
            improved = False
            for v in Vi:
                same = sum(1 for w in cur[v] if w in side and side[w] == side[v])
                other = sum(1 for w in cur[v] if w in side and side[w] != side[v])
                if same > other:
                    side[v] ^= 1; improved = True
        X = {v for v in Vi if side[v] == 0}; Y = {v for v in Vi if side[v] == 1}
    BE = [(u, v) for u in X for v in cur[u] if v in Y]
    eB = len(BE)
    idx = {v: t for t, v in enumerate(sorted(X | Y))}
    M = np.zeros((len(idx), len(idx)))
    for u, v in BE:
        M[idx[u], idx[v]] = 1; M[idx[v], idx[u]] = 1
    LB = float(np.max(np.abs(np.linalg.eigvalsh(M))))
    DB = int(M.sum(axis=1).max())
    return e, d, L2, eB, LB, DB

def control():
    out = []; viol = 0; nchk = 0
    rng = random.Random(54)
    for t in range(6):
        n = 9 + t; p = 0.3 + 0.07 * t
        adj = rand_graph(rng, n, p)
        if min(len(a) for a in adj) == 0:
            adj[0].add(1); adj[1].add(0)
        lab = assign_labels(rng, adj); col = greedy_colors(rng, adj)
        if not (labels_ok(adj, lab) and colors_ok(adj, col)):
            out.append(f"VIOLATION: generador inst{t} no cumple hipótesis"); viol += 1; continue
        viol += norm_checks(adj, lab, col, 5, f"inst{t}", out); nchk += 15
        b, c = count_checks(adj, lab, col, (2, 3), f"inst{t}", out); viol += b; nchk += c
        if t < 4:
            e, tot, good, badw, bnd = brute_k3(adj, lab, col, f"inst{t}", out); viol += e; nchk += 3
            print(f"inst{t}: n={n} T_3={tot} buenos={good} malos={badw} cota_malos={bnd:.0f}")
    # Un ejemplo donde la cota es efectiva: ciclo C_6 aislado con todo distinto.
    adj = [set() for _ in range(6)]
    for i in range(6):
        adj[i].add((i + 1) % 6); adj[(i + 1) % 6].add(i)
    lab = [frozenset({2 * i, 2 * i + 1}) for i in range(6)]
    col = {(min(i, (i + 1) % 6), max(i, (i + 1) % 6)): i for i in range(6)}
    e, tot, good, badw, bnd = brute_k3(adj, lab, col, "C6", out); viol += e
    if good != 12:
        viol += 1; out.append(f"VIOLATION: C6 debería dar 12 paseos buenos, da {good}")
    # Reducción en grafos irregulares (estrella + núcleo denso + ruido).
    for t in range(3):
        n = 60 + 20 * t
        adj = rand_graph(rng, n, 0.05)
        for v in range(1, n):
            adj[0].add(v); adj[v].add(0)
        core = list(range(n - 15, n))
        for u, v in itertools.combinations(core, 2):
            adj[u].add(v); adj[v].add(u)
        e, d, L2, eB, LB, DB = reduction(adj); nchk += 2
        if eB < e / (4 * L2 ** 2):
            viol += 1; out.append(f"VIOLATION: reduccion{t} e_B={eB} < e/(4L^2)")
        if not LB ** 2 / DB > d / (256 * L2 ** 4):
            viol += 1; out.append(f"VIOLATION: reduccion{t} Lambda^2/Delta")
        print(f"reduccion{t}: n={n} e={e} e_B={eB} Lambda_B^2/Delta_B={LB**2/DB:.2f} d/(256L^4)={d/(256*L2**4):.5f}")
    # Umbral explícito del teorema: 2^(4J+18) L^4 N^(2/J) <= N^eta, J=ceil(4/eta).
    for eta in (0.5, 0.25):
        J = math.ceil(4 / eta); lg = 1.0
        while (4 * J + 18) + 4 * math.log2(math.floor(lg) + 1) + (2 / J) * lg > eta * lg:
            lg *= 1.01
        print(f"eta={eta}: J={J}, longitud <= 2^(J+2)={2**(J+2)}, basta log2 N >= {lg:.0f}")
    for line in out:
        print(line)
    if viol:
        return 10
    print(f"CONTROL_OK comprobaciones={nchk}")
    return 0

def self_test():
    """Hipótesis falsas a propósito en K_{16,16}: el lado izquierdo comparte el
    símbolo 0 y todas las aristas tienen el color 0. Deben fallar las cotas."""
    D = 16; n = 2 * D
    adj = [set() for _ in range(n)]
    for u in range(D):
        for v in range(D, n):
            adj[u].add(v); adj[v].add(u)
    lab = [frozenset({0, 1 + u}) if u < D else frozenset({100 + u, 200 + u}) for u in range(n)]
    col = {(u, v): 0 for u in range(D) for v in range(D, n)}
    out = []
    hyp = labels_ok(adj, lab), colors_ok(adj, col)
    print(f"hipotesis etiquetas={hyp[0]} coloracion={hyp[1]} (ambas deberían ser False)")
    bad = norm_checks(adj, lab, col, 3, "planted", out)
    for line in out:
        print(line)
    if bad and not any(hyp):
        return 10
    print("FALLO: el control negativo no detectó la condición falsa")
    return 1

if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv[1:] else control())
