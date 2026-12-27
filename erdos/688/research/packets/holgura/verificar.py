"""B-108. Cálculo racional autónomo de la penalización conjunta."""
from fractions import Fraction as Q
import sys

def require(test, label):
    if not test:
        print("VIOLATION:", label)
        raise SystemExit(10)

X = [Q(i, 100) for i in (0, 1, 2, 3, 4, 5, 6, 33, 38, 50)]
Y = [120, 183, 240, 292, 338, 380, 417, 1372, 1432, 1432]
S = [(v-u)/(b-a) for a,b,u,v in zip(X,X[1:],Y,Y[1:])]
J = [(1-2*x, l-r) for x,l,r in zip(X[1:],S,S[1:])]
A = sum((b-a)*(u+v) for a,b,u,v in zip(X,X[1:],Y,Y[1:]))
U = Q(41,4000)
B = 600
mass = B*U**2

def logs(x):
    require(x>=1, "dominio log")
    def series(v):
        z = (v-1)/(v+1)
        low = 2*sum(z**i/i for i in range(1,40,2))
        return low, low+2*z**41/(41*(1-z*z))
    k = 0
    while x>2:
        x /= 2
        k += 1
    return tuple(a+k*b for a,b in zip(series(x),series(Q(2))))

scaled = [(int(z*100),int(c*27)) for z,c in J]

def fast(k,t):
    a,b = t.numerator,t.denominator
    v = k*Y[-1]*2700*b
    for z,c in scaled:
        h = max(0,(k-z*b//(100*a))//2)
        v -= c*h*(100*a*(k-h)-z*b)
    return Q(v,2700*b)

def center(k,t):
    v = k*Y[-1]
    for z,c in J:
        h = max(0,(k-z//t)//2)
        v -= c*h*(t*(k-h)-z)
    return v

def pieces(m):
    a,b = Q(1,m),Q(1,m-1)
    cuts = {a,b}
    for z,c in J:
        d = int(m*z)
        if d and a<z/d<b:
            cuts.add(z/d)
    return sorted(cuts)

def dual(N, shifts):
    scale = 10**14
    total = dict.fromkeys(shifts,0)
    for m in range(2,N+1):
        vals = [(t,fast(m,t),fast(m-1,t)) for t in pieces(m)]
        for (u,p,q),(v,r,s) in zip(vals,vals[1:]):
            for a in shifts:
                g,h = p-q-a,r-s-a
                avg = (q+s+max(0,g)+max(0,h))/2-a*(m-1)
                if g*h<0:
                    avg -= abs(g*h)/(2*abs(g-h))
                total[a] += int((v-u)*avg*scale)+1
    return {a: Q(total[a],scale)+Q(Y[0]-a,2*N)*(1+Q(1,N))+S[0]/(4*N*N)
            -(A-a)*logs(Q(N))[0] for a in shifts}

def lower(shifts, subdivisions, rows):
    total = dict.fromkeys(shifts,0)
    for m in range(2,121):
        k = m if m%2 else m-1
        cuts = sorted(set(pieces(m)) | {x for x in (2*U,U) if Q(1,m)<x<Q(1,m-1)})
        for left,right in zip(cuts,cuts[1:]):
            for i in range(subdivisions):
                dt = (right-left)/subdivisions
                a = left+i*dt
                b = a+dt
                mid = (a+b)/2
                width = lambda t: min(U,abs(U-t))
                pairs = [(abs(z-j*mid)/2,z,j,c)
                         for z,c in J for j in range(max(2,2*int((z-2*U)/(2*mid))+2),min(k,2*int((z+2*U)/(2*mid))+1),2)
                         if abs(z-j*mid)<2*U]
                pairs.append(((1-(k-1)*mid)/2,Q(1),k-1,B))
                remain = B
                p = q = 0
                for d,z,j,c in sorted(pairs):
                    if d>=width(mid) or remain==0:
                        break
                    take = min(remain,c)
                    p += take*(width(a)-abs(z-j*a)/2)
                    q += take*(width(b)-abs(z-j*b)/2)
                    remain -= take
                if remain==B:
                    continue
                other = 2*m-1-k
                g = fast(k,a)-fast(other,a)
                h = fast(k,b)-fast(other,b)
                for r in shifts:
                    e = r*(k-other)
                    va, vb = min(p,g-e), min(q,h-e)
                    total[r] += dt*max(0,va+vb)/2
                    if r==6:
                        rows.setdefault(m,[]).append((a,b,va,vb))
    return total

def example():
    # Cada semilla induce cuatro clases completas. Sus marginales son uniformes.
    from math import isqrt
    n, primes, size = 2003, (401,503,601,701), 300
    hist = [[0]*size for _ in primes]
    for i,p in enumerate(primes):
        require(all(p%d for d in range(2,isqrt(p)+1)), "primo")
        require(8*((n+p-1)//p)*(len(primes)-1)<=size, "conflicto")
    for seed in range(size):
        used = set()
        for i,p in enumerate(primes):
            a = (seed+i)%size
            hist[i][a] += 1
            points = set(range(a+1,n+1,p))
            require(used.isdisjoint(points), "cruce")
            used.update(points)
    require(all(v==1 for h in hist for v in h), "marginales")

def probe(rows):
    # Evaluación directa en todas las clases, sin fórmula de sumas centradas.
    count = 0
    for n in (37,101,503,10007):
        def raw(x):
            y = min(x,1-x)
            j = next(i for i in range(len(S)) if X[i+1]>=y)
            return Y[j]+S[j]*(y-X[j])
        def tent(d):
            return B*max(0,U-abs(d))
        vals = [raw(Q(j,n))-6-tent(Q(j,n)-Q(1,2)) for j in range(n+1)]
        for p in (range(1,n) if n<=101 else
                  sorted({1,2,3,n//120,n//100,n//97,n//49,n//7,n//6,n//5,n//4,n//2,n-1})):
            t = Q(p,n)
            m = (n+p-1)//p
            if n%p==0:
                m += 1
            high = max(center(k,t)-6*k for k in (m,m-1))
            for k in (m,m-1):
                direct = sum(raw((1+(2*j+1-k)*t)/2) for j in range(k))
                require(direct==center(k,t)==fast(k,t), "centro")
            base = 2*sum(tent((i+Q(1,2))*t) for i in range(int(U/t)+1))
            chord = max([0]+[(v*(b-t)+w*(t-a))/(b-a)
                             for a,b,v,w in rows.get(m,[]) if a<=t<=b])
            for start in range(1,p+1):
                require(sum(vals[start::p])+base+chord<=high, f"fila {n} {p} {start}")
                count += 1
    print("clases",count)

def main():
    require(sys.argv[1:] in ([],["--self-test"]), "opciones")
    require(A==Q(50047,50) and S[-1]==0 and all(c>0 for z,c in J), "perfil")
    require(1<=120*U<Q(3,2) and B*U<Y[-1]-Y[0], "soporte")
    require(all((z*100,c*27)==s for (z,c),s in zip(J,scaled)), "escala")
    shifts = (0,6)
    rows = {}
    costs = dual(820,shifts)
    forced = lower(shifts,12,rows)
    gamma = sum(Q(1,j) for j in range(1,101))-logs(Q(100))[1]-Q(1,200)
    example()
    probe(rows)
    for r in shifts:
        top = costs[r]-forced[r]+mass*(logs(1/(4*U))[1]+Q(3,2)-gamma)
        bound = top/(A-r-mass)
        limit = Q(149462 if not r else 149446,10**6)
        if r and "--self-test" in sys.argv:
            limit -= Q(1,10**5)
        print("r",r,"dual",float(costs[r]/(A-r)), "aporte",float(forced[r]),
              "cota",float(bound),"margen",float(limit-bound),flush=True)
        require(bound<limit, f"cota conjunta r={r}, límite {limit}")
    print("CONTROL_OK")

if __name__=="__main__":
    main()
