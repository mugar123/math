"""Independent finite tests for five notes on Erdős 810. Python 3, integers only."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product


def sign(bit):
    return 1 - 2 * (bit & 1)


@cache
def sign_tables(n, m):
    # Set s[0,i]=s[z,0]=1. Each bit position is one choice of all other signs.
    length = 1 << ((n - 1) * (m - 1))
    all_bits = (1 << length) - 1
    masks = [0]
    for j in range((n - 1) * (m - 1)):
        period = 1 << j
        masks.append(all_bits // ((1 << period) + 1) << period)
    s = [[masks[(z - 1)*(n - 1) + i if i*z else 0] for i in range(n)]
         for z in range(m)]
    return all_bits, s


def signed_solutions(q):
    """Count by propagation on the graph of A entries, for all sign choices at once."""
    n, m = len(q[0]), len(q)
    valid, s = sign_tables(n, m)
    graph = [[] for _ in range(n*n)]
    for z, row in enumerate(q):
        for i, j in combinations(range(n), 2):
            a, b = i*n + row[j], j*n + row[i]
            opposite = valid ^ s[z][i] ^ s[z][j]
            graph[a].append((b, opposite))
            graph[b].append((a, opposite))
    label = [None] * (n*n)
    components = 0
    for root in range(n*n):
        if label[root] is not None:
            continue
        label[root] = 0
        components += 1
        stack = [root]
        while stack:
            a = stack.pop()
            for b, opposite in graph[a]:
                required = label[a] ^ opposite
                if label[b] is None:
                    label[b] = required
                    stack.append(b)
                else:
                    valid &= ~(label[b] ^ required)
                    if not valid:
                        return None
    # Free root signs, row signs of A, and the common sign at z>0.
    count = valid.bit_count() << (components + n + m - 1)
    t = (valid & -valid).bit_length() - 1
    A = [[sign(label[i*n + y] >> t) for y in range(n)] for i in range(n)]
    s = [[sign(x >> t) for x in row] for row in s]
    assert all(s[z][i]*A[j][row[i]] + s[z][j]*A[i][row[j]] == 0
               for z, row in enumerate(q) for i, j in combinations(range(n), 2))
    return count, A, s


def normalize(q, A, s, stats):
    """Keep the last index of a fibre. Complete in decreasing column order."""
    n = len(A)
    lifts = []
    for z, row in enumerate(q):
        last = {y:i for i,y in enumerate(row)}
        missing = sorted(set(range(n)) - last.keys())
        p = [y if last[y] == i else missing.pop() for i,y in enumerate(row)]
        lifts.append((p, [s[z][i] if j == row[i] else sign(i) for i,j in enumerate(p)]))
    k = max(range(len(q)), key=lambda z: len(set(q[z])))
    p0, e0 = lifts[k]
    B = [[e0[i]*a[p0[i]] for a in A] for i in range(n)]
    word = B
    for z, (p, e) in enumerate(lifts):
        r = [p0.index(y) for y in p]
        t = [e[i]*e0[r[i]] for i in range(n)]
        undo = [r.index(y) for y in range(n)]
        fault = sum(t[i]*B[r[i]][j] == t[j]*B[r[j]][i]
                    for i,j in product(range(n), repeat=2))
        assert fault <= n + 2*n*(n - len(set(q[z])))
        nxt = [[t[i]*t[undo[j]]*word[r[i]][undo[j]] for j in range(n)]
               for i in range(n)]
        for i,j in enumerate(r):
            assert nxt[i][j]*B[j][i] == word[j][i]*B[j][i]
            stats['weighted terms'] += 1
        word = nxt


def substitution():
    """Probe the union of simultaneous changes and loss of suffix independence."""
    # Repetition would break (3) for A=1 and two identity permutations.
    repeated = (0,0,0)
    signs = (1,-1)
    assert signs[0] == -signs[1] and 2*len(repeated) > 2*2
    n = 16
    I = range(n)
    B = [[sign(i + j + ((i & j) >> 1).bit_count() + (i == j and i % 2 == 0))
          for j in I] for i in I]
    def nearby(matrix, i):
        return {(j,t) for j in I for t in (1,-1)
                if sum(x != t*y for x,y in zip(matrix[i],matrix[j])) <= 1}
    for matrix in (B, list(zip(*B))):
        for i in I:
            assert nearby(matrix,i) == {(i,1),(i ^ 1,-1)}
    E = {(i,j) for i,j in product(I,repeat=2) if any(
         B[i][j] != sign(a+b)*B[i ^ a][j ^ b] for a,b in product((0,1), repeat=2))}
    assert len(E) <= 3*n
    # Graphs p_z(i)=i+z mod n. An independent word acts on the transposed graph.
    good = sum(((3*(i+z)+5) % n, (5*i+2) % n) in E for z,i in product(I,repeat=2))
    bad = sum(((i+z-z) % n, i) in E for z,i in product(I,repeat=2))
    assert good == len(E) < bad
    print('Substitution cells, independent and adaptive suffix hits:', len(E), good, bad)


def third_moment(atoms, n):
    """Sum paths via their middle edge, then by three applications of M_y."""
    direct = spectral = 0
    for (S, _, _, indeg), (T, edges, _, _), (U, _, outdeg, _) in product(atoms, repeat=3):
        mass = len(S & T & U)
        if mass:
            direct += mass * sum(indeg[i]*outdeg[j] for i,j in edges)
    for y in range(n):
        matrices = [edges for S,edges,_,_ in atoms if y in S]
        base = 4*len(matrices)
        fifth = sum(len(edges)-4*n for edges in matrices)
        v = [1]*n
        for _ in range(3):
            new = [0]*n
            for edges in matrices:
                for i,j in edges:
                    new[j] += v[i]
            v = new
        assert sum(v) >= n*base**3 + 3*base**2*fifth
        spectral += sum(v)
    assert direct == spectral


def tree_test(q, A, Y, partners, stats):
    """Keep and compare both counts before the asymptotic collision estimate."""
    n = len(q)
    for z,w,v in product(range(n),repeat=3):
        common = Y[z] & Y[w] & Y[v]
        for root in range(n):
            paths = [root]
            weight = {root:1}
            exceptions = set()
            for state in (z,w,v):
                mate = partners[state]
                for i in tuple(weight):
                    j = mate[i]
                    if j not in weight:
                        y = q[state][i]
                        exceptions.add(y)
                        weight[j] = -weight[i]*A[i][y]*A[j][y]
                paths += [mate[i] for i in paths if mate[i] != i]
                assert set(paths) == weight.keys()
            assert len(exceptions) < len(weight)
            for y in common - exceptions:
                assert all(A[i][y]*s == A[root][y] for i,s in weight.items())
            assert len(weight)*len(common - exceptions) <= 2*n
            stats['trees'] += 1
            stats['trees with repeated endpoints'] += len(paths) > len(weight)


def collisions(q, A, s, stats, full):
    n, m = len(A), len(q)
    I = range(n)
    Y = [set(row) for row in q]
    partners = []
    for z,row in enumerate(q):
        mates = list(I)
        for i,j in combinations(I,2):
            if row[i] != row[j]:
                continue
            assert mates[i] == i and mates[j] == j
            mates[i], mates[j] = j, i
            e = s[z][i]*s[z][j]
            diff = {v for v in I if A[i][v] != e*A[j][v]}
            assert diff & Y[z] == {row[i]}
            for w in range(m):
                if z != w and q[w][i] == q[w][j] and s[w][i]*s[w][j] == e:
                    assert q[w][i] not in Y[z] and row[i] not in Y[w]
        partners.append(mates)
    atoms = []
    for z,w in product(range(m), repeat=2):
        P,Q = partners[z], partners[w]
        S = Y[z] & Y[w]
        edges = []
        by_label = Counter()
        for u in I:
            basic = (u,P[u],Q[u],Q[P[u]])
            edges.extend((u,j) for j in basic)
            a, b = Q[u], P[Q[u]]
            L = q[z][a]
            if len(set(basic)) == 4 and b == basic[-1]:
                stats['squares'] += 1
                assert len(S) <= 4 or L not in S
            if u == a or a == b or b in basic:
                continue
            if L in S:
                edges.append((u,b))
                stats['fifths'] += 1
            # The other endpoint is forced by inverting its fourth transition.
            c, v = Q[b], P[Q[b]]
            near = {u}
            for _ in range(3):
                near |= {f[x] for f in (P,Q) for x in near}
            if v in near:
                continue
            if L not in S:
                stats['unlabelled distance four'] += 1
                continue
            by_label[L] += 1
            stats['private endpoints'] += 1
            labels = [q[w][u], L, q[w][b], q[z][c]]
            assert labels.count(L) == 1
            e = s[w][u]*s[w][a]*s[z][a]*s[z][b]*s[w][b]*s[w][c]*s[z][c]*s[z][v]
            diff = {y for y in S if A[u][y] != e*A[v][y]}
            assert L in diff and len(diff) <= 4
        assert max(by_label.values(),default=0) <= 2
        outdeg, indeg = (Counter(end) for end in zip(*edges))
        assert max(outdeg.values()) <= 5 and max(indeg.values()) <= 5
        atoms.append((S,edges,outdeg,indeg))
    if full:
        for size in range(1,n+1):
            for cols in combinations(I,size):
                freq = Counter(tuple(a[y]*a[cols[0]] for y in cols) for a in A)
                assert max(freq.values())*size <= 2*n
    if not full or tuple(zip(*q)) == tuple(sorted(zip(*q))):
        third_moment(atoms,n)
        stats['third moments'] += 1
        if full:
            tree_test(q,A,Y,partners,stats)


def census():
    for n in (2,3,4):
        stats = Counter()
        for tail in product(permutations(range(n)),repeat=n-1):
            q = tuple(zip(range(n), *tail))
            result = signed_solutions(q)
            if result is None:
                continue
            count,A,s = result
            stats['solutions'] += count
            stats['families'] += 1
            normalize(q,A,s,stats)
            collisions(q,A,s,stats,True)
            if all(len(set(row))*2 == n for row in q) and all(min(row)>0 for row in s):
                stats['unsigned all-double families'] += 1
        assert stats['solutions'] == {2:128,3:0,4:29491200}[n]
        print('Complete',n,sorted(stats.items()))
    for n in range(5,13):
        stats = Counter()
        for k in range(n//2+1,n+1):
            for offset in range(1,k-1):
                q = [tuple(i//2 for i in range(n)),
                     tuple((offset+(i+1)//2) % k for i in range(n))]
                result = signed_solutions(q)
                if result:
                    _,A,s = result
                    stats['families'] += 1
                    normalize(q,A,s,stats)
                    collisions(q,A,s,stats,False)
        print('Two states',n,sorted(stats.items()))


def tournaments():
    # A local double fibre at each of five labels. Keep both signs at each label.
    I = range(5)
    groups = defaultdict(list)
    for choices in product((-1,1), repeat=10):
        T = [[0]*5 for _ in I]
        for (i,j), v in zip(combinations(I,2), choices):
            T[i][j], T[j][i] = v, -v
        rows = [t[:i]+[bit]+t[i+1:] for i,t in enumerate(T) for bit in (-1,1)]
        fingerprint = []
        for a,b,c in combinations(I,3):
            transitive = not (T[a][b] == T[b][c] == T[c][a])
            assert sum(v[a] == v[b] == v[c] == 1 for v in rows) % 2 == transitive
            fingerprint.append(transitive)
        groups[tuple(fingerprint)].append(T)
    pairs = imperfect = 0
    for family in groups.values():
        for T,U in combinations(family,2):
            pairs += 1
            for y in I:
                for a,b in permutations(I,2):
                    if T[y][a] == 1 and T[y][b] == -1 and U[y][a] == U[y][b]:
                        assert T[a][b] == -1
                imperfect += abs(sum(x*z for x,z in zip(T[y],U[y]))) != 4
    assert imperfect
    print('Tournament fingerprints, pairs agreeing on triples, nonparallel rows:',
          len(groups), pairs, imperfect)

    # Fourth powers of unnormalised Schatten norms. Test the mixed Cauchy bound.
    def square_gram(A,B):
        return sum(sum(x*y for x,y in zip(a,b))**2 for a in A for b in B)
    lines = []
    for a,b in product(product((-1,1),repeat=3),repeat=2):
        for j in range(3):
            if a[j] == b[j]:
                lines.append(((1,)+a,(-1,)+b,tuple(int(i == j+1) for i in range(4))))
    for rows in product(lines,repeat=2):
        R,S,H = [],[],[]
        agree = 0
        for v,w,h in rows:
            H.append(h)
            R.append([x+y for x,y in zip(v,w)])
            S.append([(2*z-1)*x for z,x in zip(h,R[-1])])
            agree += sum(x == y for x,y in zip(v,w))
            assert all(a+b == 4*x*z for a,b,x,z in zip(R[-1],S[-1],v,h))
        assert square_gram(H,H)*8**2 >= sum(map(sum,H))**4
        assert square_gram(R,S)**2 <= square_gram(R,R)*square_gram(S,S)
        assert square_gram(S,S) <= (4*agree)**2
    print('Local fourth moment tests:',len(lines)**2)


def actions():
    r = 4
    I = range(r)
    H = [[sign((a & i).bit_count()) for i in I] for a in I]
    for n in (2,3):
        valid = mismatches = 0
        Y = range(n)
        masks = range(1 << n)
        domain = [tuple(y for y in Y if code >> y & 1) for code in masks]
        for tail in product(permutations(Y),repeat=r-1):
            P = (tuple(Y),)+tail
            image = [[sum(1 << p[y] for y in D) for D in domain] for p in P]
            def T(i,y,h):
                return i ^ h,y
            def S(i,y,h):
                return i ^ h,P[i ^ h].index(P[i][y])
            R = []
            faults = 0
            for i,y,h in product(I,Y,I):
                st, ts = S(*T(i,y,h),h), T(*S(i,y,h),h)
                j = i ^ h
                b = P[i].index(P[j][y])
                assert (st != ts) == (P[i].index(P[j][b]) != y)
                faults += st != ts
                assert T(*st,h) == (j,b) and P[j].index(P[i][b]) == y
                R.append((i,y,j,b))
            pairs = list(combinations(I,2))
            for D in product(masks,repeat=r):
                if any(image[i][D[j]] & image[j][D[i]] for i,j in pairs):
                    continue
                valid += 1
                weight = sum(d.bit_count() for d in D)
                assert 2*weight <= n*r and weight**2 <= n*(weight+faults)
                assert sum((D[i] >> y) & (D[j] >> b) & 1 for i,y,j,b in R) == weight
                K = {(i,j,P[j][y]) for i,j in product(I,repeat=2) for y in domain[D[i]]}
                assert sum((j,i,z) in K for i,j,z in K) == weight
                independent = sum((i ^ t,j ^ t,z) in K for i,j,z in K for t in I)
                mismatches += independent != r*weight
                M = [[[0]*n for _ in I] for _ in I]
                for i,j,z in K:
                    for a,b in product(I,repeat=2):
                        M[a][b][z] += H[a][i]*H[b][j]
                assert sum(M[a][b][z]**2 for a,b,z in product(I,I,Y)) == r**3*weight
                assert sum(M[a][b][z]*M[b][a][z] for a,b,z in product(I,I,Y)) == r**2*weight
        print('Conjugate actions, N, valid lists, independent shift failures:',n,valid,mismatches)
    # Fixed r=2 with identical maps and disjoint halves has density 1/2.
    for n in (2,4,8,16):
        halves = [set(range(i,n,2)) for i in (0,1)]
        assert halves[0].isdisjoint(halves[1]) and sum(map(len,halves)) == n


def energy():
    I = range(4)
    count = 0
    for a in product(range(-1,4),repeat=4):
        S = [s for s in I if a[s] >= 0]
        L = [[sign((t & a[s]).bit_count()) if s in S else 0 for t in I] for s in I]
        sums = Counter((s ^ t,a[s] ^ a[t]) for s,t in product(S,repeat=2))
        value = 0
        for s,t,g,h,k in product(I,repeat=5):
            first = L[s][t]*L[s ^ g][t]*L[s][t ^ h]*L[s ^ g][t ^ h]
            u,v = s ^ k,t ^ k
            second = L[u][v]*L[u ^ g][v]*L[u][v ^ h]*L[u ^ g][v ^ h]
            value += first*second
        assert value == 4**2*sum(v*v for v in sums.values())
        count += 1
    print('Three-direction box sums and additive energies:',count)


def unions(b):
    """Count binary colourings with no monochromatic A, B, A union B for disjoint A,B."""
    order = sorted(range(1,1 << b),key=int.bit_count)
    splits = {c:[(a,c ^ a) for a in range(1,c) if a & c == a and a < (c ^ a)]
              for c in order}
    colour = {}
    def extend(k):
        if k == len(order):
            return 1
        c = order[k]
        forbidden = {colour[a] for a,b in splits[c] if colour[a] == colour[b]}
        total = 0
        for bit in (0,1):
            if bit not in forbidden:
                colour[c] = bit
                total += extend(k+1)
        return total
    return extend(0)


def sampler():
    assert unions(5) == 0
    print('Binary colourings avoiding two blocks, universe sizes 4,5:',unions(4),0)
    for name,n,op in [('C4',4,lambda x,y:(x+y)%4),('C2^2',4,lambda x,y:x ^ y),
                      ('C6',6,lambda x,y:(x+y)%6)]:
        counts = defaultdict(Counter)
        distinct = 0
        for a,b,c,d in product(range(n),repeat=4):
            grid = (op(a,c),op(a,d),op(b,c),op(b,d))
            distinct += len(set(grid)) == 4
            for i,j in combinations(range(4),2):
                counts[i,j][grid[i],grid[j]] += 1
        assert all(len(t) == n*n and set(t.values()) == {n*n} for t in counts.values())
        print('Uniform pair laws, distinct grids and total grids:',name,len(counts),distinct,n**4)


def cubes(d,phases):
    n = 1 << (d+1)
    m = 1 << d
    I = range(n)
    signs = [sign(t.bit_count()) for t in I]
    dist = [min(a,m-a) for a in range(m)]
    count = 0
    for steps in combinations(range(1,n), d+1):
        points = [0]
        for h in steps:
            points += [v ^ h for v in points]
        if len(set(points)) != n:
            continue
        for x in I:
            positions = [x ^ v for v in points]
            for f in phases:
                vals = [f[i] for i in positions]
                assert sum(a*b for a,b in zip(vals,signs)) % m == 0
                error = dist[vals[0]-vals[-1]]
                # Reverse the anchor. Endpoints may use entirely different phases.
                assert error <= (n-2)*max(dist[v-vals[-1]] for v in vals[1:-1])
                assert error <= (n-2)*max(dist[v-vals[0]] for v in vals[1:-1])
                count += 1
    return count


def phases():
    I = range(8)
    def quadratic(f):
        for h in I:
            g = [(f[v ^ h]-f[v]-f[h]) % 4 for v in I]
            if any((g[x]+g[y]-g[x ^ y]) % 4 for x,y in product(I,repeat=2)):
                return False
        return True
    Q = [(0,)+tail for tail in product(range(4),repeat=7) if quadratic((0,)+tail)]
    assert len(Q) == 512
    print('Quadratics on C2^3 to fourth roots fixing zero, cube tests:',len(Q),cubes(2,Q))
    # A bit of weight one mod 8 has additive degree three, even on an elementary 2-group.
    def cubic(v):
        a,b,c,d = [(v >> i) & 1 for i in range(4)]
        return (a+2*b*c+4*b*c*d) % 8
    C = [[cubic(v ^ x) for v in range(16)] for x in range(16)]
    print('Translated cubics on C2^4 to eighth roots, cube tests:',len(C),cubes(3,C))
    # Distinct comparable corners 0 and 3 of a square with steps 1,2 in C5.
    # A constant phase based at 0 returns, but the character based at 3 need not.
    points = (0,1,2,3)
    forward = [0 for _ in points]
    reverse = [v % 5 for v in points]
    assert len(set(forward[1:])) == 1
    assert len(set(reverse[:-1])) == 3
    assert min((reverse[a]-reverse[b]) % 5 for a,b in [(0,3),(3,0)]) > 1


def deletion():
    """Each point chooses a character. A radius smaller than 1/4 means exact return."""
    I = range(4)
    examples = 0
    for mask in range(1 << 16):
        for colour in I:
            # Positions of this colour in the addition table, arbitrary deletions.
            marks = [(i,(colour-i)%4) for i in I if mask >> (4*i+(colour-i)%4) & 1]
            budget = sum((x+2*y)*(u-x) % 4 == 0 and not (mask >> (4*u+y) & 1)
                         for x,y in marks for u in I)
            lost = sum((x+2*y)*(u-x) % 4 == (u+2*v)*(x-u) % 4 == 0 and
                       not ((mask >> (4*x+v)) & (mask >> (4*u+y)) & 1)
                       for (x,y),(u,v) in permutations(marks,2))
            assert lost <= 2*budget
            examples += lost == 2*budget > 0
    assert examples
    print('Cyclic Latin subtable-colour tests, positive losses attaining twice budget:',
          4*(1 << 16),examples)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    substitution()
    census()
    tournaments()
    actions()
    energy()
    sampler()
    phases()
    deletion()
