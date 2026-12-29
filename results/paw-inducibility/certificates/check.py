"""Exact verification of the marked triangle inequality. Python 3.10+, no dependencies."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from json import loads
from math import comb
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def positive_definite(M):
    """Symmetric rational Schur complements, accepting strictly positive pivots."""
    n = len(M)
    require(all(len(row) == n for row in M), "matrix shape")
    require(M == list(map(list, zip(*M))), "asymmetric")
    A = [row.copy() for row in M]
    for i in range(n):
        p = A[i][i]
        require(p > 0, "nonpositive pivot")
        for j in range(i+1, n):
            for k in range(i+1, n):
                A[j][k] -= A[j][i]*A[i][k]/p


def matrix(n, code):
    A = [[0]*n for _ in range(n)]
    for b, (i, j) in enumerate(combinations(range(n), 2)):
        A[i][j] = A[j][i] = code >> b & 1
    return A


def code_of(A, positions):
    return sum(A[i][j] << b for b, (i, j) in enumerate(combinations(positions, 2)))


def classes(n, m):
    """Lexicographic pair bits. The first m vertices form a marked clique."""
    orders = [p+q for p in permutations(range(m)) for q in permutations(range(m,n))]
    reps, index = [], {}
    for code in range(1 << comb(n, 2)):
        if code in index:
            continue
        A = matrix(n, code)
        if not all(A[i][j] for i, j in combinations(range(m), 2)):
            continue
        for p in orders:
            index[code_of(A,p)] = len(reps)
        reps.append(A)
    require(len(index) == 2**(comb(n,2)-comb(m,2)), "orbit coverage")
    return reps, index


def prod(p,q):
    """Product in Bernstein coordinates, keeping the sum of the two degrees."""
    m, n = len(p)-1, len(q)-1
    out = [Q(0)]*(m+n+1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            out[i+j] += Q(comb(m,i)*comb(n,j),comb(m+n,i+j))*x*y
    return out


def quadratic(a,b,c):
    """From values at 0, 1/2, 1 to degree-two Bernstein coefficients."""
    return [a, 2*b-(a+c)*Q(1,2), c]


def dot(x,M,y):
    return sum(p*M[i][j]*q for i,p in enumerate(x) if p
               for j,q in enumerate(y) if q)


def one(u,v,w,r,j):
    g = 2*u*v-Q(u+v,2)+Q(1,8)
    a,b,c,d = g-r/4, w*Q(1,2)-Q(1,8)-g, Q((u+v)*w,2)-u*v, u*v*w
    if j == 0:
        return (a-d,b+Q(d,2),c)
    if j == 1:
        return (a,b,c,d)
    return (1,a,b,c,d)


def three(t,u,v,w,j):
    a,b,c,d,e,f,g,h = [int(i == u+2*v+4*w) for i in range(8)]
    if t == 1:
        return (c-b,e-a,f,g,h) if j==0 else (c-b,d,e-a,f,g,h)
    if t == 3:
        return (c+g-b,d,e+g-b,f,h) if j==0 else (c,d,e,f,g-b,h)
    return (b,c,d,e,f,g) if j==0 else (a,b,c,d,e,f,g,h)


def ambient(A,k,matrices,single):
    """Average over 120 orders, returning a degree-four vector or a scalar."""
    blocks = [2] if single else [0,1,2]
    rs = [Q(1,k)] if single else [Q(0),Q(1,2*k),Q(1,k)]
    val = [Q(0)]*len(rs)
    S = [[Q(0)]*len(rs) for _ in blocks]
    for p in permutations(range(5)):
        a,b,c,d,t,f,h,j,l,m = [A[u][v] for u,v in combinations(p,2)]
        W = Q(a*b*(1-c)*(1-t)*(1-f)*(1-j),2)
        J = Q(a*(1-b)*(1-t),2)
        typ = a+2*b+4*t
        for i,r in enumerate(rs):
            val[i] += (1-2*r)**2/64-r*r/32-W+r*J
        for u,q in enumerate(blocks):
            mat = matrices[4*u:4*u+4]
            T = 0
            if typ in (1,3,7):
                T = dot(three(typ,c,f,j,q),mat[{1:1,3:2,7:3}[typ]],three(typ,d,h,l,q))
            for i,r in enumerate(rs):
                S[u][i] += dot(one(a,b,t,r,q),mat[0],one(c,d,m,r,q))+T
    if single:
        return [((1-2*rs[0])*val[0]-S[0][0])/120]
    result = prod(prod([1,1-Q(2,k)],quadratic(*val)),[1,1])
    for i,v in enumerate(S):
        t = prod([int(i == j) for j in range(3)],quadratic(*v))
        result = [x-y for x,y in zip(result,t)]
    return [x/120 for x in result]


def transfer(A,law,indices):
    """Coefficients of the signed marginal identities."""
    t = [Q(0)]*31
    def add(code,marked,weight):
        t[indices[marked][code]+(0 if marked else 20)] += weight
    if law == 2:
        for u in range(3):
            add(code_of(A,(u,3,4,5)),1,Q(1,3))
    elif law == 1:
        for q in combinations(range(1,5),3):
            add(code_of(A,(0,)+q),1,Q(-1,4))
        add(code_of(A,range(1,5)),0,1)
    else:
        for q in combinations(range(5),4):
            add(code_of(A,q),0,Q(-1,5))
    return t


def conditional(A,matrices):
    v = Q(0)
    for p in permutations(range(3)):
        def mask(i):
            return sum(A[i][s] << b for b,s in enumerate(p))
        for x,y,w in permutations(range(3,6)):
            m = mask(x)
            if m in (0,1,3,7):
                M = matrices[{0:0,1:1,3:2,7:3}[m]]
                v += M[mask(y)+8*A[x][y]][mask(w)+8*A[x][w]]
    return v/36


def projection(A,i,Am,index):
    if i < 2:
        return Am[index[code_of(A,range(5))]]
    hist = Counter(index[code_of(A,p+q)] for p in product(range(3),repeat=i)
                   for q in combinations(range(3,6),5-i))
    return [sum(c*Am[j][l] for j,c in hist.items())/sum(hist.values())
            for l in range(len(Am[0]))]


def verify(k,laws,indices):
    obj = loads(Path(__file__).with_name(f"tri{k}.json").read_text())
    require(obj["k"] == k and Q(obj["margin"]) == Q(1,32), "threshold")
    single = k in (11,12)
    mats = [[[Q(c) for c in row] for row in M] for M in obj["matrices"]]
    vs = [[Q(c) for c in v] for v in obj["transport"]]
    dims = [5,6,6,8,16,16,16,16] if single else [3,5,5,6,4,6,6,8,5,6,6,8]+[16]*8
    require([len(m) for m in mats] == dims, "blocks")
    require([len(v) for v in vs] == [31]*(1 if single else 8), "transfers")
    for M in mats:
        positive_definite(M)
    Am = [ambient(A,k,mats,single) for A in laws[0][0]]
    r = Q(1,k)
    weights = []
    for i in range(6):
        if single:
            weights.append([comb(5,i)*(3*r)**i*(1-3*r)**(5-i)])
        else:
            weights.append([0 if j<i else comb(j,i)*(3*r)**i*(1-3*r)**(j-i)
                            for j in range(6)])
    minima = []
    for law,(reps,_) in enumerate(laws):
        low = None
        for h,A in enumerate(reps):
            values = [Q(0)]*(1 if single else 10)
            for i in ([law] if law<2 else range(2,6)):
                V = projection(A,i,Am,laws[0][1])
                values = [a+b for a,b in zip(values,prod(weights[i],V))]
            t = transfer(A,law,indices)
            cond = [Q(0)]*(1 if single else 2)
            if law == 2:
                cond = [conditional(A,mats[b:b+4]) for b in ([4] if single else [12,16])]
            for j,vsj in enumerate(vs):
                avg = cond[0] if single else ((7-j)*cond[0]+j*cond[1])/7
                shift = avg + sum(a*b for a,b in zip(t,vsj) if a)
                i = 0 if single else j+2
                values[i] -= r*r*(1 if single else Q(comb(i,2),36))*shift
            for i,c in enumerate(values):
                require(c >= 0 and (c > 0 or (i < 2 and not single)),
                        ("negative or missing strictness",k,law,h,i,c))
            w = min(values if single else values[2:])
            low = w if low is None else min(low,w)
        minima.append(low)
    print(k,"PASS",len(mats),"positive definite matrices, 344 types, minima",*minima)


if __name__ == "__main__":
    laws = [classes(5,0), classes(5,1), classes(6,3)]
    require([len(x[0]) for x in laws] == [34,90,220], "sample counts")
    aux = [classes(4,m) for m in (0,1)]
    require([len(x[0]) for x in aux] == [11,20], "marginal counts")
    indices = [x[1] for x in aux]
    for k in (11,12,13):
        verify(k,laws,indices)
