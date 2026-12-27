"""B-323. Precios por fila y separación al elegir la clase del 17.

El modo ordinario comprueba el certificado de imposibilidad del método,
los datos y un recorte de los precios. --completo recalcula cada máximo.
"""
from functools import lru_cache
from array import array
from hashlib import sha256
from pathlib import Path
from math import isqrt
import json
import sys
HERE=Path(__file__).resolve().parent

def check(ok,why):
    if not ok: raise ValueError(why)

@lru_cache(None)
def primes(q,b):
    return [p for p in range(q,b+1) if all(p%d for d in range(2,isqrt(p)+1))]

def barrier(data):
    b,q,g,rows=data
    check((b,q)==(3931,17) and type(g)is int and g>0,"parámetros")
    P=primes(q,b)
    unused={p:g for p in P}
    due=[g]*b
    for v,p,L in rows:
        check(p in unused and type(p)is int,"primo")
        check(type(v)is int and 0<v<=unused[p],"presupuesto")
        unused[p]-=v
        check(len(L)>=2 and len(set(L))==len(L) and
              all(type(x)is int and 1<=x<=b for x in L),"sitios")
        check(all((x-L[0])%p==0 for x in L),"progresión")
        for r in P:
            if r==p or r>len(L):break
            check(len(set(x%r for x in L))<r,"incompatible")
        for x in L:
            due[x-1]-=v
            due[b-x]-=v
    # Medio presupuesto por reflejo. Los dos reflejos son el mismo sitio en el centro.
    need=sum(max(z+g,0) for z in due)
    left=2*sum(unused.values())-need
    check(left>=0,"faltan simples")
    return len(rows),sum(unused.values()),need,left

def optimum(row,Q,idx,total,best):
    """Descarta una clase de índices para cada primo anterior, en orden creciente."""
    if total<=best: return best
    if idx==len(Q) or Q[idx]>len(row): return total
    t=Q[idx]
    costs=[sum(row[j::t]) for j in range(t)]
    m=min(costs)
    if total-m<=best: return best
    if idx+1==len(Q) or Q[idx+1]>len(row):return total-m
    if m==0:return optimum(row,Q,idx+1,total,best)
    for value,j in sorted((v,i)for i,v in enumerate(costs)if total-v>best):
        if total-value<=best:break
        other=row.copy()
        other[j::t]=[0]*len(row[j::t])
        best=optimum(other,Q,idx+1,total-value,best)
    return best

def maximum(W,p,Q):
    rows=[W[j::p] for j in range(p)]
    top=0
    for total,row in sorted(((sum(row),row)for row in rows),reverse=True):
        if total<=top:break
        top=optimum(row,Q,0,total,top)
    return top

def pack(W):
    words=array('I',W)
    if words.itemsize!=4:
        return int.from_bytes(b''.join(x.to_bytes(4,"little")for x in W),"little")
    if sys.byteorder!='little':words.byteswap()
    return int.from_bytes(words,"little")

def quick(z,p):
    mask=(1<<(32*p))-1
    while z>mask:
        z=(z&mask)+(z>>(32*p))
    words=array("I")
    if words.itemsize==4:
        words.frombytes(z.to_bytes(p*4,'little'))
        if sys.byteorder!='little':words.byteswap()
        return max(words)
    return max((z>>(32*h))%2**32 for h in range(p))

def evaluate(b,W,a,direct=False):
    check(len(W)==b and all(type(w)is int and 0<=w<=2**31 for w in W),"pesos")
    if a>=0:check(a<17 and not any(W[(a-1)%17::17]),"clase fija")
    P=primes(17 if a<0 else 19,b)
    check(max(W)*P[0]<2**32,"acarreo")
    sumcaps=0
    z=pack(W)
    for j,p in enumerate(P):
        if direct or b>p*(P[0]-1):
            c=maximum(W,p,P[:j])
        else:
            c=quick(z,p)
        sumcaps+=c
    return sum(W)-sumcaps

def regular(n,K):
    check(K and all(1<=h<=(n+1)//2 and v>0 for h,v in K),"capas")
    return [sum(v*min(x,n+1-x,h)for h,v in K) for x in range(1,n+1)]

FILES={
    "huecos.json":"188870633d25cfcd7d4e4b2e98b82caae576014ff0d6da7bd6871d9f0195be6c",
    "barrera.json":"43b1896d8e47913c6ca5b32afc104097040871f283e7f82661b2f62404f687c8",
    "ramas_3931.json":"afc5305436c7eb3822679144b1bf425b0e7d6b2c27120bde7900c569519f5761",
    "hasta.json":"1ef93960c53131b5b179861e02bcd252465f258da307e30f3f29ec73f1739b96"}

def read(name):
    data=(HERE/name).read_bytes()
    check(sha256(data).hexdigest()==FILES[name],"huella")
    return json.loads(data)

def cases(table,branches):
    P=primes(17,3943);start=17
    for b,r,K,g,M in table:
        check(b==start and b in P and r+1 in P and r>=b,"ventana")
        W=regular(b,K)
        check(max(W)==M,"coste simple")
        check(g>M*len(primes(b+1,r)),"margen final")
        yield b,r,-1,W,g
        start=r+1
    check(start==3931 and primes(3931,3943)==[3931,3943],"final")
    residues=set()
    for a,W,g in branches:
        check(0<=a<17 and len(W)==3931 and all(type(w)is int and 0<=w<=65536 for w in W),"rama")
        check(not any(W[(a-1)%17::17]),"clase fija")
        check(g>=1,"margen rama")
        c=(3932-a)%17
        check(a not in residues and c not in residues,"repetido")
        residues.update((a,c))
        yield 3931,3942,a,W,g
    check(residues==set(range(17)),"cierre")

def bounds(table,branches,full=False,emit=False):
    count=0;recalculated=0
    for b,r,a,W,g in cases(table,branches):
        count+=1
        if emit:
            print(b,r,a,g,*W)
        elif full or b<=1201:
            check(evaluate(b,W,a)==g,"máximo")
            recalculated+=1
    check(count==26,"número")
    return count,recalculated

def extra(items,full,emit):
    need=[(3727,-1)]+[(3769,a)for a in range(17)if a<=(3770-a)%17]
    check(need==[(n,a)for n,a,W,g in items],"casos finitos")
    for n,a,W,g in items:
        check(len(W)==n and all(type(w)is int and 0<=w<=65536 for w in W),"pesos")
        check(a<0 or not any(W[(a-1)%17::17]),"clase fija")
        check(g>(12 if n==3727 else 10)*max(W),"huecos")
        if emit: print(n,n,a,g,*W)
        elif full: check(evaluate(n,W,a)==g,"máximo adicional")

def negative():
    def reject(f,why):
        try:
            f()
        except ValueError as err:
            check(str(err)==why,"otro motivo")
            return
        raise RuntimeError("no rechazado")
    def test(p,v,L,g=100):
        return barrier([3931,17,g,[[v,p,L]]])
    reject(lambda:test(15,100,[1,16]),"primo")
    reject(lambda:test(17,101,[1,18]),"presupuesto")
    reject(lambda:test(17,100,[1,1]),"sitios")
    reject(lambda:test(17,100,[1,19]),"progresión")
    reject(lambda:test(19,100,list(range(1,1+17*19,19))),"incompatible")
    reject(lambda:test(17,100,[1,18]),"faltan simples")
    b,q,g,rows=read("barrera.json")
    reject(lambda:barrier([b,q,g,rows[1:]]),"faltan simples")
    t=read("hasta.json");r=read("ramas_3931.json")
    reject(lambda:bounds(t[1:],r),"ventana")
    reject(lambda:bounds(t,r[1:]),"cierre")
    reject(lambda:bounds(t,r+r[:1]),"repetido")
    t[0][3]=0
    reject(lambda:bounds(t,r),"margen final")
    t[0][3]=77
    reject(lambda:bounds(t,r),"máximo")
    r[0][1][16]=1
    reject(lambda:bounds(read("hasta.json"),r),"clase fija")
    w=list(range(1,240))
    check(maximum(w,19,[17])==maximum(w,19,[]),"clase vacía")
    check(optimum([1]*17,[17],0,17,0)==16,"clase forzada")
    print("VIOLATION: trece alteraciones rechazadas por su causa")
    return 10

def main():
    if "--self-test" in sys.argv:
        return negative()
    dual=barrier(read('barrera.json'))
    check(dual==(26377,136196812,272393410,214),"saldo")
    emit="--emitir" in sys.argv
    status=bounds(read('hasta.json'),read('ramas_3931.json'),"--completo" in sys.argv,emit)
    extra(read("huecos.json"),"--completo" in sys.argv,emit)
    if not emit:
        print("CONTROL_OK","barrera",dual,"listas y listas recalculadas",(status[0]+10,status[1]+(10 if "--completo" in sys.argv else 0)))
    return 0
if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
