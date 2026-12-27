"""Control exacto del juego determinista, su identidad de retirada y los márgenes."""
from fractions import Fraction as Q
from itertools import permutations, product

import sys


def need(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def game(n, rows, order, real, plant):
    X=set(range(1,n+1))
    R={(p,k):t for p in rows for k,t in enumerate(rows[p])}
    for p in rows:
        need(sum(map(len,rows[p]))==n and set.union(*rows[p])==X,"partición")
    rp={p:max(map(len,rows[p])) for p in rows}
    mp={p:max([1]+[len(r&t) for r in rows[p] for q in rows if q!=p for t in rows[q]]) for p in rows}
    r=max(rp.values())
    delta=Q(1,3)
    F={i:Q(1,n*n) for i in R}
    M={x:0 for x in X}
    G=Q(1)
    V=set(X)
    D={x:0 for x in X}
    c=((n+2)*n*n).bit_length()  # c >= log((n+2)n²)
    def bound(m,t):
        return (c*m/delta+2*delta*t)/(1-delta)
    def potential():
        return sum(2**(-M[x]) for x in V)+G+sum(F.values())
    first=miss=old=steps=active=0
    opts=[]
    for p in order:
        need(potential()<=n+2,"potencial inicial")
        for d in range(len(rows[p])):
            T=R[p,d]
            need(-sum(M[x] for x in T)<=bound(mp[p],rp[p]),"fila pendiente")
            del F[p,d]
        def score(z):
            return sum(2**(-M[x]) for x in z)+sum(delta*f*len(z&R[j])/mp[j[0]] for j,f in F.items())-delta*G*len(z)/r
        prices=[score(t&V) for t in rows[p]]
        guess=prices.index(min(prices))
        chosen=real[p]
        T=R[p,chosen]
        opts.append((p,guess))
        fresh=V&T
        before=potential()
        old+=sum(M[x] for x in T)
        if guess==chosen:
            A=B=set()
            target=before-sum(2**(-M[x]) for x in fresh)
        else:
            A=V&R[p,guess]
            B=fresh
            first+=len(B)
            miss+=len(T)
            active+=bool(A and B)
            target=before+prices[guess]-prices[chosen]
        need(A.isdisjoint(B),"disjunción")
        for x in A:
            M[x]-=1
        for x in B:
            M[x]+=1
        for j in F:
            u=len(A&R[j])-len(B&R[j])
            need(abs(u)<=mp[j[0]],"módulo del incremento")
            F[j]*=1+delta*u/mp[j[0]]
        G*=1+(-1 if plant else 1)*delta*(len(B)-len(A))/r
        V.difference_update(T)
        for x in T:
            D[x]+=1
        need(potential()==target,"diferencia de precios en (5)",n,p,guess,chosen)
        need(target<=before,"elección mínima")
        need(G>0 and all(f>0 for f in F.values()),"positividad")
        need(all(m<=1 and (m<=0 or x not in V) for x,m in M.items()),"invariante")
        steps+=1
    w=sum(max(d-1,0) for d in D.values())
    h=len(V)
    hole=-sum(M[x] for x in V)
    need(hole>=0 and 2**hole*h**h<=(n+2)**h,"media geométrica")
    need(miss<=first+w,"repeticiones")
    need(sum(M.values())<=bound(r,n),"peso global")
    need(sum(M[x]*D[x] for x in X)==old+first,"identidad (10)")
    need(first+old<=sum(M.values())+w+hole,"carga sobre huecos")
    need(miss<=2*w+hole+bound(r,n)+sum(bound(mp[p],rp[p]) for p in rows),"presupuesto")
    return steps,miss,first,w,h,active,tuple(opts)


def checkgames(plant):
    sizes=games=steps=charged=repeat=holes=both=0
    for n in (7,13,31,37):
        sets={p:[{x for x in range(1,n+1) if x%p==d} for d in range(p)] for p in (2,3,5)}
        if n==37:
            # Dos particiones distintas tienen aquí una celda idéntica.
            sets={1:[{1,2},set(range(3,n+1))],2:[{1,2},{3},set(range(4,n+1))],
                  3:[{1,3,5},set(range(1,n+1))-{1,3,5}]}
        sizes+=1
        for order in permutations(sets):
            forecasts={}
            for sel in product(*(range(len(sets[p])) for p in order)):
                record=game(n,sets,order,dict(zip(order,sel)),plant)
                k,miss,first,w,h,active,opts=record
                for i,(p,f) in enumerate(opts):
                    key=(p,sel[:i])
                    need(forecasts.setdefault(key,f)==f,"la propuesta ve una respuesta futura")
                games+=1; steps+=k; charged+=miss; repeat+=miss-first; holes+=h; both+=active
    need(charged>repeat>0 and holes>0 and both>0,"ramas no vacías")
    return sizes,games,steps,charged,repeat,holes,both


def logbounds(x):
    v=(x-1)/(x+1)
    lo=2*sum(v**j/j for j in range(1,131,2))
    return lo,lo+2*v**131/(131*(1-v*v))


def margins():
    s0,s1=logbounds(Q(25,9))
    ln2=logbounds(Q(2))[0]
    h=Q(1,50000)
    # 50000 = 2^15 · (50000/32768)
    f=h*(15+logbounds(Q(50000,32768))[1]/ln2)
    a=2*(s1-1)
    b=a+2*h+f
    need(a<Q(43303,10**6) and 1-a/s0>Q(9576,10**4),"margen sin huecos")
    need(b<Q(43655,10**6) and 1-b/s0>Q(9572,10**4),"margen con huecos")
    # Contribuciones algebraicas de (7), factor por factor.
    k=0
    for d in [Q(1,2),Q(1,3),Q(1,11)]:
        for i,j in product(range(13),repeat=2):
            for sign in (-1,1):
                z=Q(sign*(i-j),12)
                need(1+d*z>=Q(1,2) and 12*z*z<=i+j,"paso del logaritmo")
                k+=1
    return k


if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    print("juegos · n, recorridos, turnos, carga, repeticiones, huecos, dobles",checkgames(len(sys.argv)==2))
    print("CONTROL_OK constantes y pasos",margins())
