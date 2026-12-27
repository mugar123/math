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


def cubic(n, primes, residues, planted=False):
    nr = len(primes)
    rows, d, w = arithmetic(n, primes, residues)
    M = nr
    m = ceil_ratio(4 * M**6, n**2)
    k = 2 * (2 * sum(primes) - 1).bit_length() + 1
    a = R(sum(n // (p * r) for p in primes for r in primes if p != r), n)
    B = R(sum(ceil_ratio(n, p * r) for p in primes for r in primes if p != r), n)
    S = R(sum(ceil_ratio(n, p) for p in primes), n)
    C = 3 + 3 * (S + B)
    actual = dict(zip(primes, residues))
    pairs = list(product(primes, repeat=2))
    hits = {p: set(rows[p, actual[p]]) for p in primes}
    score = {}
    worst = R(0)
    for (q, b), row in rows.items():
        ref = sum((d[x] - int(x % q == actual[q])) * (d[x] - int(x % q == actual[q]) - 1) for x in row)
        vals = [len(hits[p].intersection(hits[r], row)) if len({q, p, r}) == 3 else 0 for p, r in pairs]
        require(max(vals) <= 1, "triple", n=n, q=q, b=b)
        require(sum(vals) == ref, "pares", n=n, q=q, b=b)
        # Exact expectation and variance under independent uniform pairs.
        variance = R(ref * (M**2 - ref), m)
        require(variance * 16 * M**2 <= n**2, "varianza", n=n, q=q, b=b)
        # A particular coherent word, cycling through the ordered pairs.
        groups = [R(M**2 * sum(vals[(j * m + i) % len(vals)] for i in range(m)), m) for j in range(k)]
        score[q, b] = sorted(groups)[k // 2]
        worst = max(worst, abs(score[q, b] - ref))
    require(worst <= R(n, M), "mediana", error=worst)
    z = {qb: R(int(qb[1] == 0)) for qb in rows}
    step = R(1, 2 * M**3)
    steps = 0
    prev = None
    while True:
        f = [sum(z[p, x % p] for p in primes) for x in range(n + 1)]
        phi = sum(x**3 for x in f[1:]) / (3*n) - sum(z[key] * score[key] for key in z) / n
        if prev is not None:
            require(prev - phi > step/2, "descenso", n=n)
        grad = {qb: (sum(f[x]**2 for x in row) - score[qb]) / n for qb, row in rows.items()}
        y = {q: min(range(q), key=lambda b: grad[q,b]) for q in primes}
        gap = sum(grad[q,b] * (z[q,b] - int(y[q] == b)) for q,b in rows)
        if gap <= 1:
            break
        prev = phi
        z = {(q,b): (1-step) * val + step * int(y[q] == b) for (q,b),val in z.items()}
        steps += 1
        require(steps <= 6 * M**6, "terminacion", n=n)
    lhs = sum((f[x]-d[x])**2 * (f[x]+d[x]) for x in range(1,n+1)) / n
    cap = R(1) if planted else C
    require(lhs <= cap, "cubica_cota_superior", lhs=lhs, cap=cap)
    gf = [max(h-1,R(0)) for h in f]
    E = tuple(max(range(q), key=lambda b: sum(gf[x] for x in rows[q,b])) for q in primes)
    wout = arithmetic(n, primes, E)[2]
    dx = max(0, wout-4*(B-a)-3*w)
    require(dx**2 <= 16*C*w, "redondeo", n=n, w=w, wout=wout)
    return dict(n=n, w=str(w), E=E, wout=str(wout), steps=steps, m=m, k=k,
                error=str(worst), margin_cubic=float(C-lhs))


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
    require(F>=s*s-R(Q*Q,n)-delta and over<=4*w, "masa", F=F, over=over)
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
                y = 1+sum(z[q,x%q] for q in other)
                for q in other:
                    grad[q,x%q] += mass/y
                tangent += mass*(d[x]-2)/y
                lower += mass*(2-(y+4)/d[x])
                weighted += mass*(y-1)/d[x]
        choice = {q:max(range(q),key=lambda b:grad[q,b]) for q in primes}
        gap = sum(grad[q,b]*(int(choice[q]==b)-z[q,b]) for q,b in rows)
        if gap<=delta:
            break
        z = {(q,b):(1-step)*val+step*int(choice[q]==b) for (q,b),val in z.items()}
        vertices.append(tuple(choice[p] for p in primes))
        require(len(vertices) <= 8*M**3*t*t+1, "iteraciones", n=n)
    floor = R(1,10) if planted else lower
    require(tangent>=floor, "logaritmica_cota_inferior", tangent=tangent, floor=floor)
    require(tangent<=delta+F and weighted>=F-delta-5*over, "variacion",n=n)
    dot = sum(sum(z[q,x%q] for q in primes)*max(d[x]-1,0) for x in range(1,n+1))/n
    require(weighted<=dot+2*s*delta, "contraccion", n=n)
    require(dot>=s*s-R(Q*Q,n)-4*delta-20*w, "solapamiento", n=n)
    byprofile = {v:arithmetic(n,primes,v) for v in set(vertices)}
    best = min(vertices,key=lambda v:byprofile[v][2])
    wout = byprofile[best][2]
    require(max(R(sum(deg[x]*max(d[x]-1,0) for x in range(1,n+1)),n)
                for _,deg,_ in byprofile.values())>=dot, "extraccion",n=n)
    require(wout<=41*w+R(4*Q**2,n)+8*delta,"transferencia",n=n)
    return dict(n=n,m=m,t=t,steps=len(vertices)-1,w=str(w),wout=str(wout),E=best,
                F=str(F),margin_row=float(2*delta-worst),margin_tangent=float(tangent-lower))


def windows(n, A, B, T, residues, planted=False):
    from collections import Counter
    actual = dict(zip(A+B+T,residues))
    columns = []
    for p,r in product(A,B):
        hit = actual[p] + p * (((actual[r]-actual[p])*pow(p,-1,r)) % r)
        progression = set(range(hit or p*r,n+1,p*r))
        direct = {x for x in range(1,n+1) if x%p==actual[p] and x%r==actual[r]}
        require(progression==direct,"indices_CRT",p=p,r=r)
        require(n//(p*r)<=len(progression)<=ceil_ratio(n,p*r),"longitud",p=p,r=r)
        columns.append(progression)
    X = set.union(*columns)
    Y = sum(map(len,columns))
    c = len(columns)
    require(Y-c*(c-1)//2 <= len(X) <= Y,"duplicados",n=n)
    require(all(len(cols & other)<=1 for j,cols in enumerate(columns) for other in columns[:j]),"ternas",n=n)
    maximum = sum(max(Counter(x%q for x in X).values(),default=0) for q in T)
    degT = {x:sum(x%q==actual[q] for q in T) for x in X}
    lower = sum(degT.values())
    cap = 3*lower if planted else lower
    require(maximum >= cap,"ventanas_cota_inferior",maximum=maximum,lower=cap)
    # Direct finite test of the reciprocal-transfer inequality.
    lam = sum(R(1,p) for p in A+B) / sum(R(1,q) for q in T)
    wt = arithmetic(n,A+B+T,residues)[2]
    inv = sum(R(1,1+degT[x]) for col in columns for x in col)/n
    bound = 2*(1+lam)**2*R(len(A+B+T)**2,n)+(1+4*lam+2*lam**2)*wt
    require(inv<=bound,"reciproca_global",n=n,inv=inv,bound=bound)
    for Z in (X, set(sorted(X)[::2]), set(sorted(X)[1::2])):
        if not Z:
            continue
        mz = sum(max(Counter(x%q for x in Z).values()) for q in T)
        require(n*inv>=R(len(Z)**2,len(Z)+mz),"reciproca_local",n=n,mz=mz)
    for K in range(1,len(T)+2):
        bad = {x for x in X if degT[x]<K}
        weighted_bad = sum(len(col&bad) for col in columns)
        direct_bad = sum(sum(x%p==actual[p] for p in A)*sum(x%r==actual[r] for r in B) for x in bad)
        require(direct_bad==weighted_bad and weighted_bad>=len(bad),"malos",n=n,K=K)
        require(lower>=K*(len(X)-weighted_bad),"transferencia_ventanas",n=n,K=K)
    return dict(n=n,primes=[A,B,T],residues=residues,Y=Y,X=len(X),maximum=maximum,
                lower=lower,ratio=str(R(maximum,len(X))),margin=float(maximum-lower))


def run_control(which, planted):
    if which=="ventanas":
        windows(700,(13,17),(19,23),(7,11),(1,)*6,planted=planted)
        print("CONTROL_OK",which)
        return
    fun = cubic if which=="cubica" else logarithmic
    fun(150,(5,7,11),(1,1,1),planted=planted)
    print("CONTROL_OK",which)


def self_test():
    for which,case in (("ventanas","ventanas_cota_inferior"),("cubica","cubica_cota_superior"),("log","logaritmica_cota_inferior")):
        for mode,code,marker in (("--planted",10,"VIOLATION:"),("--control",0,"CONTROL_OK")):
            out = subprocess.run([sys.executable,__file__,mode,which],capture_output=True,text=True)
            print("child", which, mode, out.returncode, out.stdout.strip(),out.stderr.strip())
            require(out.returncode==code and out.stdout.startswith(marker) and
                    (code==0 or case in out.stdout),"control_direccion",which=which)


def main():
    if sys.argv[1:]==["--self-test"]:
        self_test()
    elif len(sys.argv)==3 and sys.argv[1] in ("--planted","--control"):
        run_control(sys.argv[2],sys.argv[1]=="--planted")
    else:
        samples = [(70,(3,5,7),(0,4,4)),(60,(3,5,7),(0,0,0)),(80,(3,5,7),(1,3,6)),(100,(3,5,7),(1,1,1)),(180,(5,7,11,13),(1,1,1,1)),(50,(3,5,7),(1,1,1)),(150,(5,7,11),(1,1,1)),(370,(5,7,11),(0,0,0)),
                   (384,(5,7,11),(4,6,10)),(384,(5,7,11),(2,2,6)),(370,(7,11,13),(2,5,9))]
        count_windows = 0
        data = {}
        for n,ps,aa in samples:
            logged = logarithmic(n,ps,aa)
            if n==70:
                data["pasos70"] = str(logged["steps"])
                data["entrada70"] = str(n*R(logged["w"]))
                data["salida70"] = str(n*R(logged["wout"]))
            print(json.dumps({"input":[n,ps,aa],"cubica":cubic(n,ps,aa),
                              "logaritmica":logged},sort_keys=True),flush=True)
        for n in (384,385,386):
            hits = [x for x in range(1,n+1) if all((x-1)%p==0 for p in (5,7,11))]
            require(len(hits)==1+int(n>=386),"umbral_terna",n=n,hits=hits)
            print(json.dumps(dict(n=n,hits=hits)))
        for n in (610,700,800,1000,120000):
            A,B,T = ((13,17),(19,23),(7,11)) if n<=1000 else ((107,109),(113,127),(101,103))
            for aa in ((0,)*6,(1,)*6,tuple((n-1)%q for q in A+B+T),(1,4,0,13,6,9)):
                print(json.dumps(windows(n,A,B,T,aa),sort_keys=True))
                count_windows += 1
        data["muestras"] = str(len(samples))
        data["ventanas"] = str(count_windows)
        src = Path(__file__)
        report = {"constants":data,"script":src.name,"script_sha256":sha256(src.read_bytes()).hexdigest()}
        manifest = src.with_name("constants.json")
        if sys.argv[1:]==["--emit"]:
            manifest.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        else:
            require(report == json.loads(manifest.read_text()),"constantes")
        print(json.dumps(dict(status="CONTROL_OK",scope="local")))



if __name__=="__main__":
    main()
