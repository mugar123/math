"""B-192. Comprobaciones finitas exactas de los pasos de la transferencia."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def powerset(A):
    return [frozenset(s) for j in range(len(A)+1) for s in combinations(A, j)]


def exponents():
    # 1/e < 0,368 y e < 2,72. Para la cola, cada nueva razón es ≤ 1/12.
    low = sum(F(1, factorial(j)) for j in range(11))
    high = low + F(12, 11*factorial(11))
    check(F(368, 1000)*low > 1 and high-2 < F(72, 100), "e")
    split, small, large, light = (F(x, 100) for x in [59, 20, 12, 26])
    check(2*large < 1-F(72, 100) and 2*small < 1-split, "absorción")
    check(4*light > 1 and light < 1-F(72, 100), "nivel ligero")
    check(3*small > split and large > (2-3*split)/2, "bloques")
    for a in [small, large]:
        check(a*F(9, 4) < F(1, 2), "suma diádica", a)
    bands = [(3680, 3681, 51993), (3800, 3801, 69993),
             (3680, 4720, 44572), (3800, 4990, 61501)]
    for l, h, cap in bands:
        u, v = F(l, 10000), F(h, 10000)
        tau, d0 = (1-v)/2, (3*u-1)/2
        gain = u-tau-F(4, 7)*(v-u)
        check(u*low > 1 and v < F(1, 2) and 4*u >= 1+v, "banda", u, v)
        check(gain == d0-(v-u)/14 and gain < F(cap, 10**6), "semilla", u, v)
        check(d0+(v-u)/2 == u-tau and v-tau == 1-3*tau, "escala", u)
        # Ejemplo explícito con margen para el logaritmo de las muestras.
        gamma = F(0)
        for _ in range(8):
            prev, gamma = gamma, F(1, 2)+gamma/8
            for counts in product([0, 1, 2], repeat=4):
                marks = sum(counts)
                pairs = sum(x > 0 for x in counts)
                parent = int(2 in counts)
                check(pairs+prev*parent >= gamma*marks, "propagación", counts)
        b, sigma = u+F(1, 10**8), F(1, 10**8)
        check(u < b < v and sigma < gamma*(v-b) and
              b-tau-gamma*(v-b)+sigma < F(cap, 10**6), "árbol", u, v)
        check((4*b+v < 2) == (h != 4990), "margen del filtro", b, v)
        if l == 3680 and h == 3681:
            check(3-8*v > F(55, 1000), "tres parejas")
        if l == 3800 and h == 3801:
            check(2-5*v > F(99, 1000), "dos parejas")
    return len(bands)


def fourier():
    # Verifica la inversión sin redondear raíces. El coeficiente de X^0
    # menos el de X^1 evalúa la suma si los no constantes son iguales.
    total = 0
    for r in [13, 17, 23, 31]:
        f = {x: 1+(x*x+2*x) % 4 for x in range(1, r) if x % 3}
        energy = Counter()
        for x, y in product(f, repeat=2):
            for h in range(r):
                energy[h*(x-y) % r] += f[x]*f[y]
        check(len({energy[a] for a in range(1, r)}) == 1, "Parseval", r)
        check(energy[0]-energy[1] == r*sum(w*w for w in f.values()), "norma", r)
        for B in [2, r//4, r//2]:
            I = [i for i in range(-B, B+1) if i]
            vals = {}
            cube = Counter(x*y*z % r for x, y, z in product(I, repeat=3))
            six = sum(c*c for c in cube.values())
            for z in range(1, r):
                y = sum(w for x, w in f.items() if z*x % r in (i % r for i in I))
                vals[z] = y
                coeff = Counter()
                for x, w in f.items():
                    for k in I:
                        for h in range(r):
                            coeff[h*(z*x-k) % r] += w
                check(len({coeff[h] for h in range(1, r)}) == 1 and
                      coeff[0]-coeff[1] == r*y, "inversión", r, B, z)
                total += 1
            for cut in sorted(set(vals.values())):
                Z = [z for z in vals if vals[z] >= cut]
                hits = Counter(h*z % r for h in I for z in Z)
                energy_m = sum(t*t for t in hits.values())
                check(energy_m**3 <= len(Z)**4*six, "Hölder", r, B, Z)
    return total


def V(n, r, e, b):
    p, q = e
    start = b[p]+p*((b[q]-b[p])*pow(p, -1, q) % q)
    return {x % r for x in range(start or p*q, n+1, p*q)}


def shifts(n, r, e):
    L = n//prod(e)
    return {k*prod(e) % r for k in range(-L, L+1) if k}


def arithmetic():
    n, r = 150000, 59
    P = [61, 67, 71, 73, 79, 83, 89, 97, 101, 109, 127]
    edges = list(combinations(P, 2))
    K = n//prod(edges[0])
    check(min(P)**3 > n and K < r, "dominio de las parejas")
    T = {e: shifts(n, r, e) for e in edges}
    count = 0
    for v in range(1, r):
        length, a, b = min((max(abs(i), abs(j)), i, j)
                           for i in range(1, r) for j in range(1-r, r)
                           if j and (i*v-j) % r == 0)
        pairs = [(k, l) for k in range(-K, K+1) for l in range(-K, K+1)
                 if k and l and (k*v-l) % r == 0]
        check(len(pairs) <= (1+2*K//length)*(1+2*(2*K*length//r)), "retícula", v)
        if 2*K*length < r:
            check(all(a*l == b*k for k, l in pairs), "recta", v)
        # Solo desplazamientos que usan un múltiplo del vector mínimo.
        groups = [set() for _ in range(r)]
        for e in edges:
            pq = prod(e)
            L = n//(length*pq)
            for m in range(-L, L+1):
                if not m:
                    continue
                t = m*pq
                z = a*t % r
                check({z, v*z % r} <= T[e], "desplazamientos", e)
                check(t not in groups[z], "producto ambiguo", t, e)
                groups[z].add(t)
        for z in range(1, r):
            seen = groups[z]
            check(len(seen) <= 1+2*n//(r*length), "multiplicidad pequeña", v, z)
            count += 1
    return count


def translation():
    n, r, H = 150000, 59, 10000
    E = [(61, 109), (97, 89), (71, 73), (67, 127)]
    positions = [95644, 83313, 40479, 26850]
    check(all(H < x <= n-2*H for x in positions), "margen")
    common = set.intersection(*(shifts(n, r, e) for e in E))
    answers = []
    for h in [0, 3999]:
        b = {p: (x+h) % p for e, x in zip(E, positions) for p in (r, *e)}
        for e, x in zip(E, positions):
            check({p for p in b if (x+h) % p == b[p]} == {r, *e}, "grado al trasladar")
        inter = set.intersection(*(V(n, r, e, b) for e in E))
        offsets = {(z-b[r]) % r for z in inter}
        check(0 in offsets and offsets-{0} <= common, "protección")
        answers.append(sorted(offsets))
    check(answers == [[0], [0, 46]], "la unicidad literal cambia", answers)
    return answers


def exterior():
    # Enumeración desde los residuos exteriores, dos centros sobre una terna común.
    n, a, c, t = 90000, 59, 61, 173
    E = [(a, c, t), (a, 67, 151), (a, 163, 181), (a, 101, 191),
         (c, 139, 179), (c, 73, 127), (c, 83, 103)]
    outside = {173: 82, 67: 3, 151: 0, 163: 147, 181: 107, 101: 84, 191: 117,
               139: 29, 179: 56, 73: 53, 127: 41, 83: 46, 103: 86}
    for r in (a, c):
        check(not set.intersection(*(shifts(n, r, tuple(p for p in e if p != r))
                                     for e in E if r in e)), "protección exterior", r)
    check(all(all(p % j for j in range(2, isqrt(p)+1)) for p in (a, c, *outside)), "primos")
    lists = {r: set.intersection(*(V(n, r, e[1:], outside)
                                   for e in E[1:] if e[0] == r)) for r in (a, c)}
    out = []
    for u, v in product(sorted(lists[a]), sorted(lists[c])):
        b = dict(outside)
        b.update({a: u, c: v})
        if any(lists[r] & V(n, r, (s, t), b) != {b[r]} for r, s in [(a, c), (c, a)]):
            continue
        xs = []
        for e in E:
            ws = [x for x in range(b[e[0]] or e[0], n+1, e[0])
                  if all(x % p == b[p] for p in e)]
            check(len(ws) == 1, "testigo", e, b)
            x = ws[0]
            check({p for p in b if x % p == b[p]} == set(e), "grado conjunto", b, e)
            xs.append(x)
        check(len(set(xs)) == len(E) and min(xs) > 3000 and max(xs) <= n-6000, "interior")
        out.append((u, v))
    check(out == [(33, 13), (39, 20)], "conteo acoplado", out)
    return out


def thinning(force_eight=False):
    # Ya se ha condicionado en retener el centro r, sin condicionar en las hojas.
    n, r = 150000, 59
    E = [(61, 109), (97, 89), (71, 73), (67, 127), (61, 89), (109, 71)]
    T = {e: shifts(n, r, e) for e in E}
    g = {e: F(1+i, 8) for i, e in enumerate(E)}
    P = sorted(set().union(*E))
    beta = F(1, 2)
    samples = powerset(P)
    ndisjoint = overlap = 0
    for S in combinations(E, 4):
        leaves = set().union(*S)
        mult = len(set.intersection(*(T[e] for e in S)))
        weight = prod(g[e] for e in S)
        actual = sum(mult*weight for C in samples if all(set(e) <= C for e in S))/len(samples)
        power = 8 if force_eight else len(leaves)
        check(actual == mult*weight*beta**power, "exponente de hojas", len(leaves), actual,
              mult*weight*beta**power)
        if mult:
            ndisjoint += len(leaves) == 8
            overlap += len(leaves) < 8
    check(ndisjoint > 0 and overlap > 0, "ensayo degenerado")
    return ndisjoint, overlap


def symmetrization():
    # Tres matrices de dos por dos. Máximo simultáneo sobre todos los cortes.
    A = ((1, 0, 0, 1), (0, 1, 1, 0), (1, 1, 1, 0))
    tests = [tuple(2*i+j for i in S for j in T)
             for S in powerset(range(2)) for T in powerset(range(2))]

    def norm(w):
        return max(abs(sum(w[i] for i in e)) for e in tests)

    def mix(coeff):
        return [sum(c*M[i] for c, M in zip(coeff, A)) for i in range(4)]

    masks = list(product([0, 1], repeat=3))
    signs = list(product([-1, 1], repeat=3))
    centered = F(sum(norm(mix([2*x-1 for x in v])) for v in masks), 16)
    independent = sum(norm(mix([x-y for x, y in zip(v, u)]))
                      for v, u in product(masks, repeat=2))
    symm = sum(norm(mix([x*y for x, y in zip(v, s)])) for v, s in product(masks, signs))
    check(0 < centered*64 <= independent <= 2*symm, "simetrización")
    return len(masks)**2


def three_groups():
    # Cada grupo tiene dos etiquetas. Se prueba (17c) para todas las máscaras
    # de los otros dos grupos, y la reposición por Jensen en los tres órdenes.
    masks = list(product([0, 1], repeat=2))
    signs = list(product([-1, 1], repeat=2))
    coords = list(product(range(2), repeat=3))
    full = (1, 1)
    ntests = 0
    for tensor in [(2, -1, 3, 0, -5, 2, 1, -3), (0, 2, 1, 0, 0, 0, -2, 3),
                   (0, 0, 1, -1, 0, 1, 1, 3), (1, -1, -1, 1, -1, 1, 1, -1)]:
        norms = {}
        rad = {}
        for M in product(masks, repeat=3):
            block = [(c, val) for c, val in zip(coords, tensor)
                     if val and all(M[i][c[i]] for i in range(3))]
            vals = {z: sum(val*z[0][i]*z[1][j]*z[2][k] for (i, j, k), val in block)
                    for z in product(signs, repeat=3)}
            norms[M] = max(vals.values())
            for i in range(3):
                rad[M, i] = F(sum(max(v for z, v in vals.items() if z[i] == e)
                                  for e in signs), len(signs))
        for i in range(3):
            for M in norms:
                if M[i] != full:
                    continue
                new = [M[:i]+(w,)+M[i+1:] for w in masks]
                lhs = sum(norms[m] for m in new)
                rhs = 2*norms[M]+2*sum(rad[m, i] for m in new)
                check(lhs <= rhs, "contracción", tensor, M, i)
                ntests += 1
        for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            check(2*sum(rad[M, j] for M in norms if M[i] == full)
                  <= sum(rad[M, j] for M in norms), "reponer una máscara", i, j)
            check(4*sum(rad[M, k] for M in norms if M[i] == M[j] == full)
                  <= sum(rad[M, k] for M in norms), "reponer dos máscaras", i, j, k)
        check(sum(norms.values()) <= 8*norms[full, full, full]+2*sum(rad.values()),
              "tres grupos", tensor)
    return ntests


def signed_walks():
    # Colores propios en un grafo bipartito, con grados y capacidades no constantes.
    edges = [(i, 4+j, (i+j) % 4) for i in range(4) for j in range(4) if j != i or i == 0]
    D = [4, 5, 6, 4, 4, 6, 4, 7]
    adj = [[] for _ in D]
    for x, y, color in edges:
        adj[x].append((y, color))
        adj[y].append((x, color))
    for i, row in enumerate(adj):
        check(len(set(c for y, c in row)) == len(row) <= D[i], "emparejamiento", i)
    # Ponderar cada salida por 1/D da la misma traza por semejanza diagonal.
    for j in (1, 2, 3):
        trace = F(0)
        for signs in product([-1, 1], repeat=4):
            for x in range(len(D)):
                f = [F(int(x == y)) for y in range(len(D))]
                for _ in range(2*j):
                    f = [sum(signs[c]*f[y] for y, c in row)/D[i] for i, row in enumerate(adj)]
                trace += f[x]/16
        even = F(0)
        for x in range(len(D)):
            states = {(x, 0): F(1)}
            for _ in range(2*j):
                new = Counter()
                for (i, bits), weight in states.items():
                    for y, c in adj[i]:
                        new[y, bits ^ (1 << c)] += weight/D[i]
                states = new
            even += states[x, 0]
        check(trace == even and 0 < even <= len(D)*4**j*F(2*j, min(D))**j,
              "traza normalizada", j, trace, even)
    return len(edges)


def pruning():
    # Plano afín de orden tres. 12 ternas. Seis etiquetas forman el tramo inicial.
    A = range(9)
    L = set(range(6))
    Vlow = [1 if x in L else 3 for x in A]
    lines = [frozenset(e) for e in combinations(A, 3)
             if sum(x % 3 for x in e) % 3 == sum(x//3 for x in e) % 3 == 0]
    check(len(lines) == 12 and len({frozenset(pair) for e in lines
                                   for pair in combinations(e, 2)}) == 36, "plano afín")
    runs = groups = 0
    for edges in powerset(lines):
        active = set(A)
        live = set(edges)
        removed = set()
        # La capacidad secundaria depende del punto, la principal es 4.
        deficit = sum(4-sum(x in e for e in edges)+
                      Vlow[x]-sum(x in e and e-{x} <= L for e in edges) for x in A)
        # También se intenta un borrado en bloque, antes de los borrados individuales.
        B = set(range(4))
        inside = sum(len(e & B)*(len(e & B)-1) for e in edges)
        if inside > 2*len(B):
            removed.update(B)
            active -= B
            live = {e for e in live if not e & B}
            groups += 1
            check(len(B) <= 2*(deficit+inside), "prefijo denso")
        while active:
            bad = [x for x in active if 2*sum(x in e for e in live) < 4 or
                   2*sum(x in e and e-{x} <= L for e in live) < Vlow[x]]
            if not bad:
                break
            x = min(bad)
            removed.add(x)
            active.remove(x)
            live = {e for e in live if x not in e}
            M = sum(len(e & removed)*(len(e & removed)-1) for e in edges)
            check(len(removed) <= 2*(deficit+M), "déficit de prefijo", edges, removed)
            runs += 1
    check(groups > 0 and runs > groups, "tipos de poda")
    return runs, groups


def compression():
    # El diccionario contiene repeticiones. Solo comparamos las clases activas.
    words = [tuple((a*x+b+c*x*x) % 7 for x in range(7)) for a, b, c in product(range(4), repeat=3)]
    words += words[::3]
    count = longest = 0
    for support in [range(7), [0, 3, 5], [1, 2, 3, 6], []]:
        for target in words:
            seed = {}
            while True:
                live = [w for w in words if all(w[i] == b for i, b in seed.items())]
                check(live and len(live)*2**len(seed) <= len(words), "coste de selección")
                pred = []
                for i in range(7):
                    counts = Counter(w[i] for w in live)
                    pred.append(min(counts, key=lambda a: (-counts[a], a)))
                errors = [i for i in support if target[i] != pred[i]]
                if not errors:
                    break
                seed[errors[0]] = target[errors[0]]
            check(set(seed) <= set(support), "semilla inactiva")
            longest = max(longest, len(seed))
            count += 1
    return count, longest


def negative_control():
    thinning(force_eight=True)


def main():
    if sys.argv[1:] == ["--self-test"]:
        negative_control()
    check(len(sys.argv) == 1, "opciones")
    print("CONTROL_OK", "bandas=", exponents(), "Fourier=", fourier(),
          "alturas=", arithmetic(), "traslado=", translation(), "exterior=", exterior(),
          "cuaternas=", thinning(), "signos=", symmetrization(), "cajas=", three_groups(), "aristas=", signed_walks(),
          "podas=", pruning(), "perfiles=", compression())


if __name__ == "__main__":
    main()
