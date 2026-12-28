"""Independent finite checks for the line notes. Integer arithmetic throughout."""
from collections import Counter, defaultdict
from itertools import product
from math import lcm


def tetrahedra(m, n):
    """Compare coefficients as multilinear polynomials in all allowed marks."""
    G = range(m*n)
    plus = [[((x//n+y//n) % m)*n + (x+y) % n for y in G] for x in G]
    neg = [plus[x].index(0) for x in G]
    sub = [[plus[x][neg[y]] for y in G] for x in G]
    zero = other = 0
    for mask in range(1, 1 << len(G)):
        B = [x for x in G if mask >> x & 1]
        B2 = {plus[x][y] for x in B for y in B}
        B4 = {plus[x][y] for x in B2 for y in B2}
        allowed = {(x, plus[x][b]) for x in B for b in B}
        # Generate the faces from cells, by solving for the other two vertices.
        f0, f1, f2, f3 = {}, {}, {}, {}
        for x, y in allowed:
            for d in B:
                c, b = neg[plus[x][d]], neg[plus[y][d]]
                f0[b,c,d] = f1[sub[y][c],c,d] = f2[sub[x][b],b,d] = (x, y)
            for a in B4:
                f3[a,sub[x][a],sub[y][a]] = (x, y)
        actual, expected, used = Counter(), Counter(), set()
        for b,c,d in f0:
            for a in B4:
                faces = (b,c,d), (a,c,d), (a,b,d), (a,b,c)
                if faces[1] not in f1 or faces[2] not in f2 or faces[3] not in f3:
                    continue
                cells = frozenset(f[key] for f, key in zip((f0,f1,f2,f3), faces))
                actual[cells] += 1
                if plus[plus[a][b]][plus[c][d]] == 0:
                    assert len(cells) == 1 and used.isdisjoint(enumerate(faces))
                    used.update(enumerate(faces))
                    zero += 1
                else:
                    assert len(cells) == 4
                    other += 1
        for x,y in allowed:
            for t in G:
                cells = frozenset(product((x,plus[x][t]), (y,plus[y][t])))
                if cells <= allowed:
                    expected[cells] += len(B)
        assert actual == expected
    print(f"Z/{m} x Z/{n} subsets={mask} zero={zero} nonzero={other}")


def field(p, c, d):
    """Represent F_(p^2) in the basis 1,w with w^2 = c + d*w."""
    q, G = p*p, range(p*p)
    def elt(x, y):
        return x % p + p*(y % p)
    def mul(x, y):
        a, b = x % p, x//p
        e, f = y % p, y//p
        return elt(a*e+b*f*c, a*f+b*e+b*f*d)
    A = [[elt(x+y,x//p+y//p) for y in G] for x in G]
    M = [[mul(x,y) for y in G] for x in G]
    inv = [None] + [M[a].index(1) for a in G[1:]]
    # Trace of the multiplication matrix, read on its two basis vectors.
    tr = [(M[x][1] % p + M[x][p]//p) % p for x in G]
    H = [[tr[M[x][y]] for y in G] for x in G]
    assert all(H[x].count(0) == p for x in G[1:])
    # Compare additive energy to the fourth powers of character sums.
    # On F25 use all affine prime-field lines and their one-point changes.
    if q <= 9:
        family = [tuple(x for x in G if mask >> x & 1) for mask in range(1,1 << q)]
    else:
        lines = {frozenset(A[b][M[a][j]] for j in range(p))
                 for a,b in product(G[1:],G)}
        family = lines | {line ^ {x} for line in lines for x in G}
    for B in family:
        pairs = Counter(A[x][y] for x,y in product(B,repeat=2))
        energy = sum(w*w for w in pairs.values())
        poly = [-q*energy]+[0]*(p-1)
        for k in G:
            hist = Counter(H[k][x] for x in B)
            modsq = [sum(hist[i]*hist[(i+j) % p] for i in range(p)) for j in range(p)]
            for i,j in product(range(p),repeat=2):
                poly[(i+j) % p] += modsq[i]*modsq[j]
        assert len(set(poly)) == 1
    print(f"F{q} fourth moments={len(family)}")

    def spectrum(B):
        # Unnormalized autocorrelation, then its transform in the second shift.
        h = [[sum(B[x][y]*B[A[x][u]][y]*B[x][A[y][v]]*B[A[x][u]][A[y][v]]
                  for x,y in product(G,repeat=2)) for v in G] for u in G]
        freq = []
        for row in h:
            polynomials = []
            for k in G:
                poly = [0]*p
                for v in G:
                    poly[H[k][v]] += row[v]
                polynomials.append(poly)
            freq.append(polynomials)
        return h, freq

    h, f = spectrum([[((3*x*x+5*x*y+2*y*y+7) % 11) % 3-1 for y in G] for x in G])
    g, t = spectrum([[((x*x+2*x*y+5*y+3) % 13) % 3-1 for y in G] for x in G])
    wrong = 0
    for a,u in product(G[1:], G):
        base = q*sum(h[u][v]*g[M[a][u]][M[inv[a]][v]] for v in G)
        for scale in (a, inv[a]):
            poly = [-base]+[0]*(p-1)
            for k in G:
                for i,x in enumerate(f[u][k]):
                    for j,y in enumerate(t[M[a][u]][M[scale][k]]):
                        poly[(i+j) % p] += x*y
            # A polynomial of degree <p vanishes at a primitive pth root
            # precisely when all coefficients are equal.
            if scale == a:
                assert len(set(poly)) == 1
            else:
                wrong += len(set(poly)) > 1
    assert wrong
    print(f"F{q} invariant pairings={q*(q-1)} failures with inverse scale={wrong}")
    if q > 9:
        return

    maps = [tuple(A[M[x % p][i]][M[x//p][j]] for x in G)
            for i,j in product(G,repeat=2)]
    adj = {}
    for L in maps:
        adj[L], = [N for N in maps if all(H[L[x]][y] == H[x][N[y]]
                                          for x,y in product(G,repeat=2))]
    ranks, mismatches = Counter(), 0
    for a,L in product(G[1:], maps):
        partner = tuple(M[inv[a]][adj[L][M[a][x]]] for x in G)
        assert tuple(M[inv[a]][adj[partner][M[a][x]]] for x in G) == L
        mismatches += partner != adj[L]
        for N in maps:
            nullity_size = sum(adj[L][M[a][u]] == M[a][N[u]] for u in G)
            rank = {1:2, p:1, q:0}[nullity_size]
            ranks[rank] += 1
            assert (rank == 0) == (N == partner)
            coeff = [0]*p
            for x,u in product(G,repeat=2):
                coeff[(H[L[x]][M[a][u]]-H[N[u]][M[a][x]]) % p] += 1
            assert len(set(coeff[1:])) == 1 and coeff[0]-coeff[1] == q*q//p**rank
        for b in G:
            line = [A[M[a][x]][b] for x in G]
            for x,u in product(G,repeat=2):
                assert (H[L[x]][line[u]]-H[partner[u]][line[x]]
                        - H[L[x]][b]+H[partner[u]][b]) % p == 0
    assert mismatches
    print(f"F{q} mixed ranks 0/1/2={ranks[0]}/{ranks[1]}/{ranks[2]}"
          f" failures with plain adjoint={mismatches} corrected pairs={ranks[0]*q**3}")


def projections():
    """Test conditional Fourier coefficients on every low fibre in a finite model."""
    G = list(product(range(3), repeat=3))
    size = len(G)
    zero = G[0]
    add = {(x,y):tuple((a+b) % 3 for a,b in zip(x,y)) for x,y in product(G,repeat=2)}
    dot = {(x,y):sum(a*b for a,b in zip(x,y)) % 3 for x,y in product(G,repeat=2)}
    def span(*generators):
        S = {zero}
        for g in generators:
            S = {add[x,y] for x in S for y in (zero,g,add[g,g])}
        return frozenset(S)
    subgroups = {span(x,y) for x,y in product(G,repeat=2)} | {frozenset(G)}
    assert len(subgroups) == 28
    ann = {S:[u for u in G if all(dot[u,s] == 0 for s in S)] for S in subgroups}
    def average(S, f):
        # Return |G| times the projection.
        return {x:len(S)*sum(f[add[x,u]] for u in ann[S]) for x in G}
    chain = [span(), span(G[1]), span(G[1],G[3]), frozenset(G)]
    flag = [span(), span(G[9]), span(G[9],G[4]), frozenset(G)]
    def maximal(sets, f):
        projections = [average(S,f) for S in sets]
        return {x:max(p[x] for p in projections) for x in G}
    h = {x:int(i in (0,1,7,10)) for i,x in enumerate(G)}
    D = maximal(flag,maximal(chain,h))
    assert sum(v*v for v in D.values()) <= 16*size**4*sum(v*v for v in h.values())
    for K,F in product(chain,flag):
        composite = average(F,average(K,h))
        assert composite == {x:size*v for x,v in average(K & F,h).items()}
        assert all(composite[x] <= D[x] for x in G)
    W = {x:int(i in (0,7,11,12,22)) for i,x in enumerate(G)}
    pairs = tests = late = 0
    for K,J in product(chain,subgroups):
        if K & J != {zero}:
            continue
        pairs += 1
        Z = {x:int(w == 0) for x,w in average(J,W).items()}
        for n in G:
            js = [j for j in J if add[n,j] in K]
            assert len(js) <= 1
            k = add[n,js[0]] if js else None
            first = next(F for F in flag if n in F)
            for x in G:
                # Direct fibre integral minus the predicted single Fourier term.
                coeff = [0]*3
                for u in ann[K]:
                    y = add[x,u]
                    coeff[dot[n,y]] += len(K)*Z[y]
                if js:
                    for y in G:
                        coeff[(dot[k,x]-dot[js[0],y]) % 3] -= Z[y]
                assert len(set(coeff)) == 1
                tests += 1
            if js and k not in first:
                values = Counter(dot[js[0],y] for y in G if Z[y])
                late += len({values[i] for i in range(3)}) > 1
    assert late > 0
    print(f"projection pairs={pairs} pointwise coefficients={tests} outputs past input stage={late}")


def returns():
    """Integer grid model, including the reciprocal weights of unequal marked parts."""
    n = 29
    def point(a,b):
        return a % n,b % n
    def add(x,y):
        return point(x[0]+y[0],x[1]+y[1])
    def sub(x,y):
        return point(x[0]-y[0],x[1]-y[1])
    def R(x):
        return point(x[0]+2*x[1],-x[1])
    # In coordinates (a+b,b), R is reflection and the integer lattice is unchanged.
    def sq(x):
        return sum(min(k,n-k)**2 for k in ((x[0]+x[1]) % n,x[1]))
    def label(a,b):
        return point(a-b,b)
    def cell(x):
        return (x[0]+x[1]) % n // 2, x[1] // 2
    grid = list(product(range(n),repeat=2))
    small = [t for t in grid if sq(t) < 8**2]
    large = [t for t in grid if sq(t) < 11**2]
    assert len(large) <= 2*len(small)
    assert all(R(R(t)) == t and sq(R(t)) == sq(t) for t in grid)
    # Five parameter values. Each marked measure is a subprobability in units of 1/128.
    endpoints = []
    for s in range(5):
        for h,i in product(range(1+s % 3),range(8)):
            b = 2*((3*s+h) % 14)+(i >> 2)
            theta = label(2*((s+4*h) % 14)+i % 2,b)
            correction = label(2*((5*s+h+1) % 14)+(i//2) % 2,b)
            assert R(sub(theta,correction)) == sub(theta,correction)
            endpoints.append((s,(5*i+s) % 8,(h+3*i+s) % 11,theta,correction,1+(s+2*i+h) % 3))
    assert all(sum(e[-1] for e in endpoints if e[0] == s) < 128 for s in range(5))
    trials = misses = 0
    for level in range(4):
        parts = defaultdict(list)
        for s,row,col,t,c,m in endpoints:
            parts[s,row % (2**level),cell(t),cell(c)].append((col,t,c,m))
        unit = lcm(*(sum(e[-1] for e in part) for part in parts.values()))
        left, right, goal, bound = Counter(), Counter(), Counter(), Counter()
        for (s,row,_,_),part in parts.items():
            total = sum(e[-1] for e in part)
            for col,t,c,m in part:
                for delta in small:
                    goal[row,col,add(t,delta)] += unit*m
                for delta in large:
                    bound[row,col,add(t,delta)] += unit*m
            for (col,t,c,m),(col2,u,d,k) in product(part,repeat=2):
                weight = m*k*(unit//total)
                assert sq(sub(t,u)) <= 2 and sq(sub(c,d)) <= 2
                for delta in small:
                    first = add(u,delta)
                    second = add(d,R(sub(first,c)))
                    assert sub(first,R(second)) == sub(c,R(d))
                    dist = sq(sub(second,t))
                    assert dist < 11**2
                    misses += dist >= 8**2
                    trials += 1
                    left[row,col2,first] += weight
                    right[row,col,second] += weight
        assert left == goal and left.total() == right.total()
        assert left.total() == unit*len(small)*sum(e[-1] for e in endpoints)
        assert all(w*len(large) <= 2*bound[x]*len(small) for x,w in right.items())
    assert misses > 0
    print(f"grid={n} ball sizes={len(small)}/{len(large)} weighted trials={trials}"
          f" equal-radius failures={misses}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for a,b in ((2,2),(2,4),(3,3)):
        tetrahedra(a,b)
    for params in ((2,1,1),(3,-1,0),(5,2,0)):
        field(*params)
    projections()
    returns()
