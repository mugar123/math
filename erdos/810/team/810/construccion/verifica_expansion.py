"""Verificación exacta para expansion_por_choques y antisimetria_completa.

Python 3, biblioteca estándar, sin sorteos. Las pruebas asintóticas están
en las notas. Los casos con dos estados sólo prueban identidades locales.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def solve(q, n):
    """q[z][i] es la columna de llegada. Resolver (1) por eliminación binaria."""
    r, m = len(q[0]), len(q)
    pivots = {}
    for z, row in enumerate(q):
        for i, j in combinations(range(r), 2):
            cols = [j*n+row[i], i*n+row[j], r*n+z*r+i, r*n+z*r+j]
            v = 1 + sum(2 << a for a in cols)
            while v > 1:
                k = v.bit_length()-1
                if k not in pivots:
                    pivots[k] = v
                    break
                v ^= pivots[k]
            if v == 1:
                return None
    sol = 1
    for k in sorted(pivots):
        if (pivots[k] & sol).bit_count() % 2:
            sol ^= 1 << k
    sign = lambda a: -1 if (sol & (2 << a)) else 1
    A = [[sign(i*n+y) for y in range(n)] for i in range(r)]
    s = [[sign(r*n+z*r+i) for i in range(r)] for z in range(m)]
    assert all(s[z][i]*A[j][q[z][i]] == -s[z][j]*A[i][q[z][j]]
               for z in range(m) for i, j in combinations(range(r), 2))
    return A, s, 2**(r*(n+m)-len(pivots))


def involution(row):
    fibers = defaultdict(list)
    R = list(range(len(row)))
    for i, y in enumerate(row):
        fibers[y].append(i)
    for indices in fibers.values():
        assert len(indices) <= 2
        if len(indices) == 2:
            i, j = indices
            R[i], R[j] = j, i
    return R


def local_tests(q, A, s):
    n, m = len(A), len(q)
    R = [involution(row) for row in q]
    Y = [set(row) for row in q]
    stats = Counter()
    for z in range(m):
        for i, j in enumerate(R[z]):
            if i < j:
                e = s[z][i]*s[z][j]
                assert {y for y in Y[z] if A[i][y] != e*A[j][y]} == {q[z][i]}
    transitions = []
    for z, w in product(range(m), repeat=2):
        S = Y[z] & Y[w]
        K = []
        for i in range(n):
            a, b = R[z][i], R[w][i]
            c, d = R[w][a], R[z][b]
            destinations = [i, a, b, c]
            if len({i, a, b, c}) == 4 and d == c:
                stats["cuadrados"] += 1
                assert len(S) <= 4 or q[z][b] not in S
            if i != b and b != d and q[z][b] in S and d not in destinations:
                destinations.append(d)
                stats["quintas"] += 1
            for j in destinations:
                assert min(sum(A[i][y] != e*A[j][y] for y in S)
                           for e in [-1, 1]) <= 2
            K.append(destinations)
        for i in range(n):
            near = {i}
            for _ in range(3):
                near |= {R[t][v] for v in near for t in (z, w)}
            for j in set(range(n)) - near:
                common = set(K[i]) & set(K[j])
                if common:
                    assert len(K[i]) == 5 or len(K[j]) == 5
                    for u, v in [(i, j), (j, i)]:
                        if len(K[u]) == 5 and K[u][4] in common:
                            stats["privadas"] += 1
                            path = [u, R[w][u], K[u][4], R[z][v], v]
                            assert len(set(path)) == 5 and K[u][4] == K[v][3]
                            e = 1
                            labels = []
                            for a, b, t in zip(path, path[1:], [w,z,w,z]):
                                assert R[t][a] == b
                                labels.append(q[t][a])
                                e *= s[t][a]*s[t][b]
                            assert labels.count(labels[1]) == 1
                            D = {y for y in S if A[i][y] != e*A[j][y]}
                            assert labels[1] in D and len(D) <= 4
        transitions.append((S, K))
    return stats, transitions


def verify_paths(transitions, n):
    """La identidad entre el momento y los caminos con multiplicidades, t=2."""
    direct = 0
    for (S, K), (T, L) in product(transitions, repeat=2):
        direct += len(S & T)*sum(len(L[j]) for row in K for j in row)
    moment = 0
    for y in range(n):
        M = [[0]*n for _ in range(n)]
        for S, K in transitions:
            if y in S:
                for i, row in enumerate(K):
                    for j in row:
                        M[i][j] += 1
        moment += sum(sum(row)*sum(col) for row, col in zip(M, zip(*M)))
    assert direct == moment


def transpose(A):
    return [list(row) for row in zip(*A)]


def multiply(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def discrepancy(A, B):
    return sum(a != b for row, col in zip(A,B) for a,b in zip(row,col))


def verify_signed(q, A, s):
    n = len(A)
    P = []
    defects = []
    for z, row in enumerate(q):
        p = [[0]*n for _ in range(n)]
        for j in range(n):
            if j in row:
                i = row.index(j)
                p[i][j] = s[z][i]
        holes = [i for i in range(n) if not any(p[i])]
        defects.append(len(holes))
        for i,j in zip(holes, sorted(set(range(n))-set(row))):
            p[i][j] = (-1)**(z+i)
        P.append(p)
    normalizer = transpose(P[defects.index(min(defects))])
    A = multiply(A, normalizer)
    P = [multiply(p, normalizer) for p in P]
    B = transpose(A)
    neg_A = [[-x for x in row] for row in A]
    tests = 0
    for z,p in enumerate(P):
        X = multiply(multiply(p,B),p)
        U = multiply(p,B)
        V = multiply(neg_A,transpose(p))
        assert discrepancy(X,neg_A) == discrepancy(U,V) <= n+2*defects[z]*n
        for w in P:
            W = multiply(multiply(w,B),w)
            X = multiply(multiply(p,W),p)
            for i, row in enumerate(p):
                j = next(j for j,v in enumerate(row) if v)
                assert X[i][j] == W[j][i]
                tests += 1
    return tests


def exhaustive():
    for n in range(2,5):
        cases = Counter()
        for other in product(permutations(range(n)), repeat=n-1):
            q = list(zip(tuple(range(n)),*other))
            result = solve(q,n)
            cases["familias"] += 1
            if result is None:
                continue
            A,s,count = result
            cases["factibles"] += 1
            cases["soluciones"] += count
            for mask in range(1,2**n):
                rows = [i for i in range(n) if mask >> i & 1]
                profiles = Counter(tuple(A[i][y]*A[rows[0]][y] for i in rows)
                                   for y in range(n))
                assert max(profiles.values())*len(rows) <= 2*n
            stats, transitions = local_tests(q,A,s)
            cases += stats
            verify_paths(transitions,n)
            cases["sondas"] += verify_signed(q,A,s)
        print("q_0 identidad, r=N",n,sorted(cases.items()))


def alternating_paths():
    for n in range(5,13):
        total = Counter()
        for k in range(n//2+1,n+1):
            for d in range(1,k-1):
                q = [tuple(i//2 for i in range(n)),
                     tuple(((i+1)//2+d)%k for i in range(n))]
                assert all(a != b for a,b in zip(*q))
                sol = solve(q,n)
                if sol:
                    A,s,_ = sol
                    stats, transitions = local_tests(q,A,s)
                    verify_paths(transitions,n)
                    total += stats
                    total["factibles"] += 1
                    total["sondas"] += verify_signed(q,A,s)
        print("caminos, dos estados, r=N",n,sorted(total.items()))


if __name__ == "__main__":
    exhaustive()
    alternating_paths()
