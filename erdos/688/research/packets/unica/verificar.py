"""Controles finitos independientes de los límites asintóticos del informe."""
from fractions import Fraction as R
from itertools import product, combinations
import sys


def need(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def logbounds(x):
    v = (R(x)-1)/(x+1)
    need(0 <= v < 1, "dominio de atanh")
    lo = 2*sum(v**j/j for j in range(1, 120, 2))
    return lo, lo + 2*v**121/(121*(1-v*v))


def constants():
    a, _ = logbounds(R(25,18))
    _, s = logbounds(R(25,9))
    rows = [(0,R(1,10**8),R(1,10**19),R(2189086,10**8),R(9333,10000)),
            (R(1,50000),R(3,100),R(1,10**10),R(23287,10**6),R(9291,10000))]
    for z, d, tau, cap, target in rows:
        b = z + logbounds(1/(1-5*tau))[1]
        need(0 < tau < R(1,100) and b < d*d, "umbral separado")
        t = b*d/(d*d-b)
        r = cap-t
        need(0 < r < R(34,100) < 1-d, "rama creciente")
        need((1-d)*r-r*r/2 > s-1+z, "cota racional de la raíz")
        need(cap < (1-target)*a, "acierto sobre masa baja")
    need(R(929,1000)<rows[-1][-1], "salto de la cota condicional")
    return len(rows)


def scores(n, p, prior, total, z, wp):
    # La muestra se toma completa en esta comprobación, M=n.
    mod = [set(range(i if i else p,n+1,p)) for i in range(p)]
    return [R(p*len((wp-z)&m),n)-total+prior for m in mod]


def positives(plant):
    # Tres etapas, 375 perfiles finitos de nueve módulos pequeños,
    # n no tiene que estar en el régimen de la tabla.
    n=91
    lo=[3,5,7]
    hi=[11,13,17,19,23,29]
    top=set(range(1,n+1))
    L=7
    d=R(1,10)
    count=bad=tests=inactive=corrections=0
    def mass(a):
        return sum((R(1,p) for p in a),R(0))
    def ceil_mass(a):
        return R(-(-mass(a)*L//1), L)
    for choices in product(*(range(min(5,p)) for p in lo+hi[:1])):
        choices=choices+tuple((choices[0]*i+choices[2]*4+choices[3]*i*i)%p for i,p in enumerate(hi[1:]))
        value=dict(zip(lo+hi,choices))
        row={p:set(range(value[p] or p,n+1,p)) for p in lo+hi}
        h=top-set.union(*row.values())
        w=R(sum(map(len,row.values()))-n+len(h),n)
        # El control negativo omitirá las correcciones al leer la descripción.
        a=set(lo)
        words=[]
        truth=[]
        for j in range(3):
            total=ceil_mass(a)
            other=[p for p in lo+hi if p not in a]
            z=set.union(*(row[p] for p in other))
            words.append((total,z))
            cand={}
            for p in lo:
                prev=[q for q in a if q<p]
                wp=top.difference(*(row[q] for q in prev))
                cand[p]=scores(n,p,mass(prev),total,z,wp)
                inactive+=int(p not in a)
                for x,score in enumerate(cand[p]):
                    if x==value[p]:
                        continue
                    tests+=1
                    hcount=sum(1 for k in h if k%p==x)
                    roundoff=R(p*sum(q>p for q in a),n)
                    need(score<=R(hcount*p,n)+roundoff, "competidor fuera del presupuesto")
            truth.append((set(a),cand))
            for k in range(len(a)+1):
                for f in combinations(sorted(a),k):
                    r=mass(f)
                    bound=r-w-r*r/2-r*(mass(a)-r)-sum((R(1,2*p*p) for p in f),R(0))-R(len(f),n)-r/L
                    need(sum((cand[p][value[p]]/p for p in f),R(0))>=bound,"coste conjunto")
            a={p for p in a if cand[p][value[p]]<=d}
        # La lectura no conoce ni las etapas de los índices futuros ni su valor.
        state=[set() for _ in words]
        known={}
        errors=[]
        for p in lo:
            ss=[]
            for j,(total,z) in enumerate(words):
                wp=top.difference(*(known[q] for q in state[j]))
                ss.append(scores(n,p,mass(state[j]),total,z,wp))
                need(ss[-1]==truth[j][1][p],"lectura de las etapas")
            guess=max(range(p),key=lambda x:max(z[x] for z in ss))
            true=value[p]  # la única consulta a la respuesta, tras fijar guess
            if true!=guess:
                corrections+=1
                if p not in a:
                    errors.append(set(range(guess or p,n+1,p)))
                    bad+=1
                    need(R(p*len(errors[-1]&h),n)+R(p*sum(q>p for q in lo),n)>d,"falso detectado")
            active=True
            for j,stage in enumerate(state):
                if active:
                    stage.add(p)
                active=active and ss[j][true]<=d
                need((p in stage)==(p in truth[j][0]),"pertenencia en orden")
            known[p]=set(range((guess if plant else true) or p,n+1,p))
            need(known[p]==row[p],"una predicción errada exige corregir la clase antes de seguir")
        hits=[sum(x in y for y in errors) for x in h]
        need(sum(hits)**2<=len(h)*sum(b*b for b in hits),"Cauchy en los huecos")
        count+=1
    need(0<inactive<6*count and 0<bad<corrections<3*count,"la prueba debe cubrir las ramas no vacías")
    return count,tests,inactive,corrections,bad


def failures():
    # Versiones finitas de (8) y (9), sin los residuos de redondeo.
    checks=0
    for d in (R(1,20),R(3,100),R(1,3)):
        for b in (d**2/10,d**2/2,d**2*R(9,10)):
            for t in (b*d/(d*d-b)*j/20 for j in range(1,41)):
                for u in (d*j/10 for j in range(10,21)):
                    y=u*t
                    if y*y<=b*(y+t*t):
                        need(t<=b*d/(d*d-b),"inversión de Cauchy")
                        checks+=1
    return checks


if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    print("escenarios",constants())
    print("perfiles, rivales, visitas fuera de etapa, correcciones y falsos",positives(len(sys.argv)==2))
    print("CONTROL_OK inversión",failures())
