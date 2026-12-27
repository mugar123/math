"""Controles finitos de B-101. Solo biblioteca estándar."""
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm
from argparse import ArgumentParser


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def row_case(n, primes, origins, mods, planted):
    weights = [F(1,p) for p in primes]
    a = [v/sum(weights) for v in weights]
    cells = [(i,r) for i,m in enumerate(mods) for r in range(m)]
    # Masa por nivel en unidades de 1/n, sin dividir por n.
    t = {c:[0]*(len(primes)+1) for c in cells}
    u = {c:[0]*(len(primes)+1) for c in cells}
    levels = [0]*(len(primes)+1)
    w = 0
    data = []
    for x in range(1,n+1):
        hits = [i for i,p in enumerate(primes) if x%p==origins[i]]
        d = len(hits)
        if d<2:
            continue
        w += d-1
        levels[d] += d*(d-1)
        data.append((x,hits,d))
        for i,m in enumerate(mods):
            t[i,x%m][d] += (d-1)*(i in hits)
            u[i,x%m][d] += d*(d-1)
    mass = sum(levels)
    # La cota usada en el informe usa N^2 por el máximo mcm.
    delta = len(primes)**2 * max(lcm(m,b) for m in mods for b in mods)
    energy = 8*w+4*delta
    diff = {(i,r):[x-a[i]*y for x,y in zip(t[i,r],u[i,r])] for i,r in cells}
    distances = {c:max(abs(sum(diff[c][j:])) for j in range(len(primes)+1)) for c in cells}
    maximal = sum(distances.values())
    # Una coordenada por nivel exacto, con todas las máscaras de signo escaladas por 1/sqrt(k).
    k = len(primes)-1
    total = sum(abs(z) for v in diff.values() for z in v)
    check(total**2 <= (0 if planted else k*mass*energy),
          "variacion por niveles", n, primes, origins, mods, total, "limite2", 0 if planted else k*mass*energy)
    masks = {c:tuple((z>0)-(z<0) for z in diff[c][2:]) for c in cells}
    den = lcm(*(v.denominator for v in a))
    wt = [int(v*den) for v in a]
    square = pair = dual = 0
    for x,hits,d in data:
        for j in range(k):
            vals = [masks[i,x%m][j] for i,m in enumerate(mods)]
            avg = sum(b*y for b,y in zip(wt,vals))
            v = [den*vals[i]-avg for i in hits]
            square += sum(v)**2
            pair += sum(v)**2-sum(y*y for y in v)
            if j+2==d:
                dual += (d-1)*sum(v)
    check(dual==den*total and square<=den**2*k*energy and pair<=4*den**2*k*delta,
          "dual y energia",n,origins,mods,dual,square,pair)
    # Para K=4 contrastamos la cota maximal con lambda=1/2.
    # (x+y)^2 <= 2(x^2+y^2) se evita mediante comparación exacta.
    def roots(z,b,c):
        return z<=0 or z*z<=b+c or (z*z-b-c)**2<=4*b*c
    check(roots(maximal-F(mass,4),9*3*mass*energy,mass*(F(mass,2)+4*delta)),
          "maximal",n,origins,mods)
    if len(set(mods))==1:
        check(roots(maximal-F(mass,4),9*mass*energy,0),"comun",n,origins)
    # Proyección global de niveles en módulos de carga pequeña.
    light = {m for m in mods if sum(a[i] for i,b in enumerate(mods) if b==m)<=F(1,2)}
    z = sum(a[i]*abs(F(u[i,r][j])-F(levels[j],mods[i]))
            for i,r in cells if mods[i] in light for j in range(2,k+2))
    check(z*z<=k*mass*(F(mass,2)+4*delta),"auxiliares",z)
    return F(maximal,n)


def model(q,b):
    # Plano afín, b primo >= q. Cada etiqueta tiene marginal 1/(4tb).
    points = list(product(range(q),repeat=2))
    t = q*q
    lines = [[(x,(h*x+r)%q) for x in range(q)] for h in range(q) for r in range(q)]
    lines += [[(r,y) for y in range(q)] for r in range(q)]
    m = len(lines)
    # Se escoge denominador divisible por el número de rectas.
    p = 4*m*b
    labels = list(product(points,range(b)))
    quota = {(i,r):p//m for i in labels for r in range(m)}
    pairs = set()
    sizes = [0]*m
    def add(r,block):
        sizes[r] += 1
        for i in block:
            quota[i,r] -= 1
        for i,j in combinations(sorted(block),2):
            check((i,j) not in pairs,"pareja repetida",i,j)
            pairs.add((i,j))
    for r,line in enumerate(lines):
        for x,y in product(range(b),repeat=2):
            add(r,[(pt,(x+h*y)%b) for h,pt in enumerate(line)])
    for pt in points:
        for i,j in combinations(range(b),2):
            add(0,[(pt,i),(pt,j)])
    for (i,r),left in quota.items():
        check(left>=0,"marginal",i,r)
        sizes[r]+=left
    check(max(sizes)<=p*p//m and len(pairs)*2==len(labels)*(len(labels)-1),
          "capacidad o pares",q,b)
    # Masa de contactos en recta propia frente al producto de marginales.
    high = m*b*b*q*(q-1)
    gap = F(high,p*p)-F(q,t)*F(2*len(pairs),p*p)
    check(gap>0,"separacion",q,b,gap)
    return gap


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    cases = 0
    worst = F(0)
    for primes,ns,choices in [((5,7,11),(76,77,78,385,386),product(range(5),range(7),range(2))),
                              ((5,7,11,13),(1001,5005,50050),[(1,1,1,1),(3,2,4,0)])]:
        for origins in choices:
            for n in ns:
                for mods in [(2,)*len(primes),(3,)*len(primes),tuple(2+i%2 for i in range(len(primes)))]:
                    worst=max(worst,row_case(n,primes,origins,mods,args.self_test))
                    cases+=1
    gaps=[model(q,b) for q,b in [(2,3),(3,5),(5,7)]]
    print("CONTROL_OK",cases,"filas, discrepancia maxima",worst,float(worst),
          "margenes del modelo",[(str(v),float(v)) for v in gaps])


if __name__=="__main__":
    main()
