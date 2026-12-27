"""Control independiente de B-59. No importa ni copia el verificador recibido.
Enumera paseos cerrados con racionales y compara, par de posiciones a par de posiciones,
cada peso de conflicto con E. Incluye mutaciones que deben fallar."""
import random, sys
from fractions import Fraction as Q
from itertools import combinations

def grafo(n, p, rng):
    while True:
        E = [e for e in combinations(range(n), 2) if rng.random() < p]
        if E and len({x for e in E for x in e}) == n:
            return E

def vecinos(n, E):
    A = [set() for _ in range(n)]
    for x, y in E:
        A[x].add(y); A[y].add(x)
    return A

def etiquetar(n, A, rng):
    """Dos símbolos por vértice, al azar, reutilizando siempre que la hipótesis lo permite."""
    port, S = [], [set() for _ in range(n)]
    for x in rng.sample(range(n), n):
        for _ in range(2):
            op = [i for i, c in enumerate(port) if x not in c
                  and all(y not in A[x] and not (A[x] & A[y]) for y in c)]
            if op and rng.random() < .85:
                i = rng.choice(op)
            else:
                port.append(set()); i = len(port) - 1
            port[i].add(x); S[x].add(i)
    for v in range(n):                      # hipótesis, comprobada tal como está enunciada
        for a, b in combinations(sorted(A[v] | {v}), 2):
            assert_(not S[a] & S[b], "hipótesis de símbolos")
    assert_(all(len(s) == 2 for s in S), "dos símbolos")
    return S

def colorear(E, rng):
    col, usados = {}, {}
    for x, y in rng.sample(E, len(E)):
        c = 0
        while c in usados.setdefault(x, set()) | usados.setdefault(y, set()) or rng.random() < .1:
            c += 1
        usados[x].add(c); usados[y].add(c); col[x, y] = col[y, x] = c
    return col

def assert_(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def prueba(n, E, k, rng, est):
    m = 2 * k; A = vecinos(n, E); d = [len(a) for a in A]; delta = min(d)
    S, col = etiquetar(n, A, rng), colorear(E, rng)
    arist = {}; vert = {}; T = malo = Q(0); buenos = 0; ciclos = set()
    def rec(p, w):
        nonlocal T, malo, buenos
        if len(p) < m:
            for y in A[p[-1]]:
                rec(p + [y], w / d[p[-1]])
            return
        if p[0] not in A[p[-1]]:
            return
        w /= d[p[-1]]; T += w; mal = False
        c = [col[p[i], p[(i + 1) % m]] for i in range(m)]
        for i, j in combinations(range(m), 2):
            g = min(j - i, m - j + i)
            if c[i] == c[j]:
                arist[i, j] = arist.get((i, j), Q(0)) + w; mal = True
            r = len(S[p[i]] & S[p[j]])
            if r:
                assert_(g != 1, "conflicto a distancia 1")
                if g == 2:
                    assert_(p[i] == p[j], "distancia 2 con vértices distintos")
                    assert_(any(c[t % m] == c[(t + 1) % m] for t in range(m)), "retroceso sin color")
                vert[i, j] = vert.get((i, j), Q(0)) + r * w; mal = True
                if p[i] != p[j]: est["compartidos"] += 1
        if mal:
            malo += w
        else:
            buenos += 1
            assert_(len(set(p)) == m, "bueno no simple")
            ciclos.add(frozenset(frozenset((p[i], p[(i + 1) % m])) for i in range(m)))
    for x in range(n):
        rec([x], Q(1))
    # E y T_{k-1} calculados aparte con potencias de Q^{-1}A
    I = [[Q(i == j) for j in range(n)] for i in range(n)]
    def paso(M): return [[sum(M[y][j] for y in A[i]) / d[i] for j in range(n)] for i in range(n)]
    pot = [I]
    for _ in range(m): pot.append(paso(pot[-1]))
    Ex = sum(pot[2][x][x] * pot[m - 2][x][x] for x in range(n))
    T1 = sum(pot[m - 2][x][x] for x in range(n))
    assert_(T == sum(pot[m][x][x] for x in range(n)) and T >= 1, "traza")
    assert_(Ex * delta <= T1 and T1 ** k <= n * T ** (k - 1), "momentos")
    for v in arist.values(): assert_(v <= Ex, "arista > E")
    for v in vert.values(): assert_(v <= 2 * Ex, "símbolo > 2E")
    C = m * (m - 1) // 2 + m * max(0, m - 5)
    assert_(malo <= C * Ex, "unión")
    assert_(buenos == 2 * m * len(ciclos), "factor 2m")
    est["max_arista"] = max(est["max_arista"], max(arist.values(), default=0) / Ex)
    lej = [v for (i, j), v in vert.items() if min(j - i, m - j + i) >= 3]
    est["max_simb_lejos"] = max(est["max_simb_lejos"], max(lej, default=0) / Ex)
    est["ciclos"] += len(ciclos); est["casos"] += 1

def interpolacion(rng, mutar=False):
    """F_M(a) <= F_M(r) con B simétrica entera arbitraria (autovalores negativos y nulos)."""
    n = rng.randint(1, 4)
    def sim():
        M = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n): M[i][j] = M[j][i] = rng.randint(-3, 3)
        return M
    mul = lambda X, Y: [[sum(X[i][h] * Y[h][j] for h in range(n)) for j in range(n)] for i in range(n)]
    B, M = sim(), sim()
    if rng.random() < .4: B = mul([[1] * n] * n, [[rng.choice((0, 1)) * (i == j) for j in range(n)] for i in range(n)]); B = [[B[i][j] * B[j][i] for j in range(n)] for i in range(n)]
    s = rng.choice((2, 4, 6, 8, 12)); pot = [[[int(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(s): pot.append(mul(pot[-1], B))
    F = [sum(mul(mul(M, pot[a]), mul(M, pot[s - a]))[i][i] for i in range(n)) for a in range(s + 1)]
    for r in range(1 if mutar else 0, s // 2 + 1, 2):
        for a in range(r, s - r + 1):
            if F[a] > F[r]: return False
    return True

def main():
    rng = random.Random(59014)
    est = dict(casos=0, compartidos=0, ciclos=0, max_arista=Q(0), max_simb_lejos=Q(0))
    for k, n, p, rep in ((2, 7, .35, 60), (2, 8, .5, 25), (3, 7, .3, 50), (3, 8, .3, 25), (3, 9, .22, 25), (4, 8, .2, 12)):
        for _ in range(rep): prueba(n, grafo(n, p, rng), k, rng, est)
    for m in (6, 8, 10):                    # ciclos largos: portadores compartidos a distancia >= 3
        for _ in range(10): prueba(m, [(i, (i + 1) % m) for i in range(m)], 3, rng, est)
    print({a: str(b) for a, b in est.items()})
    assert_(all(interpolacion(rng) for _ in range(20000)), "interpolación")
    print("interpolación par: 20000 casos sin fallo")
    assert_(not all(interpolacion(rng, True) for _ in range(20000)), "la mutación r impar no falla")
    print("mutación r impar: falla, como debe")
    # K_{2^q} con color x xor y: colores muy reutilizados y cota positiva para k=2.
    for q in (3, 4, 8):
        N = 2 ** q
        exacto = N * (N - 1) * (N - 2) * (N - 4) // 8
        if q < 8:
            # Extremos 0 y b (b>0) de cada diagonal, multiplicados por N traslaciones.
            cuenta = 0
            for a in range(1, N):
                for b in range(1, N):
                    for c in range(1, N):
                        v = (0, a, a ^ b, a ^ b ^ c)
                        if len(set(v)) == 4 and len({a, b, c, a ^ b ^ c}) == 4: cuenta += 1
            assert_(cuenta * N == 8 * exacto, "xor")
        cota = Q((N - 1) ** 4, 8) * max(Q(0), 1 - Q(6 * 2 ** (q // 2), N - 1)) if q % 2 == 0 else Q(0)
        assert_(exacto >= cota, "cota xor")
        print("K", N, "xor: ciclos", exacto, "cota mínima de grado", float(cota))
    # Aritmética del ejemplo y de los corolarios
    assert_([2*k*(2*k-1)//2 + 2*k*max(0, 2*k-5) for k in (2, 3, 7)] == [6, 21, 217], "C_k")
    assert_(Q(13, 100) - Q(87, 700) == Q(1, 175) and 14 * Q(13, 100) == Q(91, 50), "exponentes")
    assert_(Q(434 * 10**6, 10**9) == Q(434, 1000), "error")
    for L in range(1, 400):
        p = Q(1, L + 1); assert_(p * (1 - p) ** L * (L + 1) * Q(2718281829, 10**9) >= 1, "rho")
    print("CONTROL_INDEPENDIENTE_OK")

main()
