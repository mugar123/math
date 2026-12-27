"""B-63. Certificados racionales y controles finitos, sin dependencias."""
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm

def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)

S = 10**14
def logbounds(p, q):
    # Serie de 2 atanh. Los términos positivos se redondean hacia abajo.
    a, b = p-q, p+q
    check(0 <= a < b, p, q)
    u, v, s = a, b, 0
    for j in range(1, 42, 2):
        s += 2*S*u//(v*j)
        u *= a*a
        v *= b*b
    return s, s+22+2*S*u*b*b//(43*v*(b*b-a*a))

def mass(z, k):
    # z en diezmilésimas. Rectángulos interiores y exteriores.
    lo = hi = 0
    i = 3600
    while (2*k+1)*i < z*k:
        left, right = logbounds(i+1,i)
        low = max(k*(i+1), k*z-(k+1)*(i+1))
        lo += left*logbounds(low,k*(i+1))[0]
        hi += right*logbounds(k*z-(k+1)*i,k*i)[1]
        i += 1
    print("z,k", z,k,"masa",lo/S**2,hi/S**2)
    return F(lo,S**2), F(hi,S**2)

def check_cost(z, exponent):
    # El coste es z/10000 + 0,011 + 5/3 veces el exponente de caminos.
    budget = F(z,10000)+F(11,1000)+F(5,3)*exponent
    check(budget < 1, "poda", z, exponent, budget)
    return budget

def margins():
    a,b = logbounds(25,9)
    r = F(b,S)-1+F(1,50000)
    check(r < F(21672,10**6),r)
    for z,lower,bound in [(9670,2180391,6633),(9680,2211704,22290),(9800,2601213,217044)]:
        m,hi = mass(z,3)
        check(m > F(lower,10**8) and (z!=9680 or hi<F(23,1000)),z,m,hi)
        if z <= 9680:
            cut = check_cost(z,F(12,1000))
            check(cut <= F(999,1000), "margen de poda", cut)
        print("margen inferior aristas",float((m-r)/2))
        check((m-r)/2 > F(bound,10**8),z,m)
    _,upper = mass(10000,2)
    check(upper < F(1325,100000) < F(a,S)-1,upper)
    for t in range(101):
        check(2*t*(max(0,t-1)//2) >= t*(t-1)-2*max(0,t-1),t)
    for t in range(1,8):
        for ds in product(*(range(j+1) for j in range(t))):
            check(2*sum(d//2 for d in ds) >= sum(ds)-(t-1),ds)

def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def tr(A):
    return sum(row[i] for i,row in enumerate(A))

def graph(n, blocks, planted=False):
    # Cada bloque contiene todos los aciertos del color, emparejados de dos en dos.
    D = [dict() for _ in range(n)]
    seen = set()
    for c,block in enumerate(blocks):
        for a,b in combinations(sorted(block),2):
            check((a,b) not in seen,blocks)
            seen.add((a,b))
        for a,b in zip(block[::2],block[1::2]):
            D[a][b]=D[b][a]=c
    d = list(map(len,D))
    if min(d)==0:
        return 0
    L = lcm(*d)
    A = [[L//d[x] if y in D[x] else 0 for y in range(n)] for x in range(n)]
    A2 = mul(A,A)
    A3 = mul(A,A2)
    A4 = mul(A2,A2)
    t2,t3 = tr(A4),tr(mul(A3,A3))
    E = sum(A2[i][i]*A4[i][i] for i in range(n))
    if planted:
        check(E==0,"retroceso plantado",E)
    check(E*min(d)<=L**2*t2 and t3>=L**6 and t2**3<=n*t3**2,blocks)
    bad = [0]*6
    def walk(v,w):
        if len(v)==6:
            if v[0] not in D[v[-1]]:
                return
            w *= A[v[-1]][v[0]]
            C = [D[v[i-1]][v[i]] for i in range(6)]
            for j in range(1,4):
                bad[j-1] += w*(C[0]==C[j])
            bad[3] += w*(v[0]==v[2])
            bad[4] += w*(v[0]==v[3])
            bad[5] += w*(v[0] in blocks[C[3]] and v[0] not in v[2:4])
            return
        for y in D[v[-1]]:
            walk(v+[y],w*A[v[-1]][y])
    for i in range(n):
        walk([i],1)
    check(max(bad[:5])<=E and (bad[5]*min(d))**2<=L**2*t2*t3,blocks,bad)
    return 1

def main():
    if sys.argv[1:]==["--self-test-cost"]:
        check_cost(9680,F(13,1000))
        raise SystemExit(4)
    if sys.argv[1:]==["--self-test"]:
        graph(2,[(0,1)],True)
        check(False,"no saltó el control")
    check(len(sys.argv)==1,"uso")
    margins()
    count = 0
    for n in range(2,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            count += graph(n,[p for i,p in enumerate(pairs) if mask>>i&1])
    for block in [(0,1,2),(0,1,2,3),(0,1,2,3,4)]:
        pairs=[p for p in combinations(range(6),2) if p[1]>=len(block)]
        for mask in range(0,1<<len(pairs),7):
            count += graph(6,[block]+[p for i,p in enumerate(pairs) if mask>>i&1])
    print("CONTROL_OK grafos",count)
if __name__=="__main__":
    main()
