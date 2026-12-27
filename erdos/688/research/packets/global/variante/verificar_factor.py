"""Finite, exact sanity checks. No search or certificate for the asymptotic W."""
from fractions import Fraction as R
from itertools import product
from math import isqrt, prod
import json
from pathlib import Path
from hashlib import sha256
import subprocess
import sys


def require(good, name, **detail):
    if not good:
        print("VIOLATION:", json.dumps(dict(case=name, **detail), sort_keys=True, default=str))
        raise SystemExit(10)


def arithmetic(n, primes, residues):
    d = [0] * (n + 1)
    rows = {}
    for p, r in zip(primes, residues):
        for b in range(p):
            rows[p, b] = tuple(range(b or p, n + 1, p))
        for x in rows[p, r]:
            d[x] += 1
    w = R(sum(max(a - 1, 0) for a in d), n)
    return rows, d, w


def ceil_ratio(x, y):
    return (x + y - 1) // y


def logarithmic(n, primes, residues, planted=False):
    rows, d, w = arithmetic(n, primes, residues)
    M = len(primes)
    Q = max(primes)
    s = sum(R(1,p) for p in primes)
    require(Q**2 <= n < min(primes)**3 or (Q**2 <= n and n < prod(sorted(primes)[:3])), "regimen", n=n)
    t = (24*(n+1)**3-1).bit_length()
    delta = R(1,t)
    B = R(Q**3,n)
    m = 256*t**3*(1+isqrt((Q**3-1)//n))
    require(m >= 16*t**3*(4+8*B*t/m), "concentracion", n=n)
    mu = {p: 1/(s*p) for p in primes}
    # Identical samples rounded to length m. Counts suffice as statistics.
    counts = {p: int(m*mu[p]) for p in primes}
    for p in primes[:m-sum(counts.values())]:
        counts[p] += 1
    actual = dict(zip(primes,residues))
    hits = {p: set(rows[p,actual[p]]) for p in primes}
    pairs = [(p,r) for p in primes for r in primes if p!=r]
    fmass = {(p,r): s*s*p*r*counts[p]*counts[r]/(m*m) for p,r in pairs}
    meet = {(p,r): sorted(hits[p] & hits[r]) for p,r in pairs}
    F = sum(fmass[p,r]*len(meet[p,r]) for p,r in pairs)/n
    over = sum(fmass[p,r]/d[x] for p,r in pairs for x in meet[p,r])/n
    require(F>=s*s-R(Q*Q,n)-delta and over<=w+2*delta, "masa", F=F, over=over)
    H0={(p,r): s*s*p*r/n*sum(R(1,d[x]) for x in meet[p,r]) for p,r in pairs}
    require(max(H0.values())<=1 and sum(mu[p]*mu[r]*h for (p,r),h in H0.items())==w,"H0",n=n)
    worst = None
    for (q,b), row in rows.items():
        rhs = R(q * sum(max(d[x]-1,0) for x in row), n)
        H = {(p,r): s*s*p*r*q/n*sum(R(1,d[x]) for x in meet[p,r] if x%q==b)
             for p,r in pairs if q not in (p,r)}
        for p in primes:
            require(sum(mu[r]*H.get((p,r),0) for r in primes)<=2, "media_parcial", n=n,p=p)
        require(max(H.values(),default=0)<=B, "entrada", n=n,q=q)
        true = sum(mu[p]*mu[r]*h for (p,r),h in H.items())
        require(true<=rhs,"media_global",n=n,q=q)
        est = sum(counts[p]*counts[r]*h for (p,r),h in H.items())/(m*m)
        worst = est-rhs if worst is None else max(worst,est-rhs)
    require(worst <= 2*delta, "fila", n=n, worst=worst)
    # Exact gradient, combining reciprocal-symmetric pairs.
    z = {qb: R(int(qb[1]==0)) for qb in rows}
    step = delta/(2*M*M)
    vertices = [tuple(0 for _ in primes)]
    while True:
        grad = {qb:R(0) for qb in rows}
        tangent = R(0)
        lower = R(0)
        weighted = R(0)
        for p,r in pairs:
            if p>r:
                continue
            mass = (fmass[p,r]+fmass[r,p])/n
            other = [q for q in primes if q not in (p,r)]
            for x in meet[p,r]:
                y = 2+sum(z[q,x%q] for q in other)
                for q in other:
                    grad[q,x%q] += mass/y
                tangent += mass*(d[x]/y-1)
                lower += mass*(1-y/d[x])
                weighted += mass*(y-2)/d[x]
        choice = {q:max(range(q),key=lambda b:grad[q,b]) for q in primes}
        gap = sum(grad[q,b]*(int(choice[q]==b)-z[q,b]) for q,b in rows)
        if gap<=delta:
            break
        z = {(q,b):(1-step)*val+step*int(choice[q]==b) for (q,b),val in z.items()}
        vertices.append(tuple(choice[p] for p in primes))
        require(len(vertices) <= 16*M**3*t*t+1, "iteraciones", n=n)
    require(lower<=tangent<=delta, "variacion",n=n)
    floor = R(1) if planted else F-delta-2*over
    require(weighted>=floor, "factor_cota_inferior", weighted=weighted, floor=floor)
    dot = sum(sum(z[q,x%q] for q in primes)*max(d[x]-1,0) for x in range(1,n+1))/n
    require(weighted<=dot+2*s*delta, "contraccion", n=n)
    require(dot>=s*s-R(Q*Q,n)-8*delta-2*w, "solapamiento", n=n)
    byprofile = {v:arithmetic(n,primes,v) for v in set(vertices)}
    best = min(vertices,key=lambda v:byprofile[v][2])
    wout = byprofile[best][2]
    require(max(R(sum(deg[x]*max(d[x]-1,0) for x in range(1,n+1)),n)
                for _,deg,_ in byprofile.values())>=dot, "extraccion",n=n)
    require(wout<=5*w+R(4*Q**2,n)+16*delta,"transferencia",n=n)
    return dict(n=n,m=m,t=t,steps=len(vertices)-1,w=str(w),wout=str(wout),E=best,
                F=str(F),margin_row=float(2*delta-worst),margin_tangent=float(tangent-lower))



def self_test():
    for mode,code,marker in (("--planted",10,"VIOLATION:"),("--control",0,"CONTROL_OK")):
        out = subprocess.run([sys.executable,__file__,mode],capture_output=True,text=True)
        print("child",mode,out.returncode,out.stdout.strip(),out.stderr.strip())
        require(out.returncode==code and out.stdout.startswith(marker) and
                (code==0 or "factor_cota_inferior" in out.stdout),"control_direccion")


def main():
    if sys.argv[1:]==["--self-test"]:
        self_test()
    elif sys.argv[1:] in (["--planted"],["--control"]):
        logarithmic(150,(5,7,11),(1,1,1),planted=sys.argv[1]=="--planted")
        print("CONTROL_OK")
    else:
        samples=[(50,(3,5,7),(1,1,1)),(60,(3,5,7),(0,0,0)),(70,(3,5,7),(0,4,4)),
                 (150,(5,7,11),(1,1,1)),(180,(5,7,11,13),(1,1,1,1)),(384,(5,7,11),(4,6,10))]
        for n,ps,aa in samples:
            print(json.dumps(logarithmic(n,ps,aa),sort_keys=True))


if __name__=="__main__":
    main()
