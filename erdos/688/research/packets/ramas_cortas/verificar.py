"""Verificación entera de B-309. Solo hace falta Python 3."""
from math import isqrt,prod
from pathlib import Path
import json,lzma,sys

from functools import lru_cache
from array import array
@lru_cache(None)
def cyc(p):
    return (1<<(p*32))-1
def power(w):
    if sys.byteorder!='little' or array("I").itemsize!=4:
        return int.from_bytes(b"".join(x.to_bytes(4,"little") for x in w),"little")
    return int.from_bytes(array("I",w),"little")

def maximum(W,t):
    c=cyc(t)
    z=W
    while z>c:z=(z&c)+(z>>(t*32))
    if sys.byteorder!='little' or array("I").itemsize!=4:
        return max((z>>(32*i))&4294967295 for i in range(t))
    return max(memoryview(z.to_bytes(t*4,"little")).cast("I"))

def require(test,*what):
    if not test:raise ValueError(what)

def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d != 0 for d in range(2,isqrt(p)+1))]

def block(item,verbose=False):
    b,r,start,levels=item
    require(599<=b<=r<=682 and start==13 and bool(levels),'dominio')
    # La fase u representa las distintas clases u mod p del prefijo.
    S=7*11
    active=set(range(S))
    tot=0
    require(len(levels)<=len(primes(13,r)),'demasiados niveles')
    for (p,W),expected in zip(levels,primes(13,r)):
        require(p==expected and p<=b and S*p<=2000000000,'prefijo',p)
        allowed={u+j*S for u in active for j in range(p)}
        S*=p
        prefix=primes(7,p)
        require(prod(prefix)==S,'producto')
        Q=primes(p+1,r)
        before=len(allowed)
        margins=[]
        for a,w in W:
            m=len(w)
            require(type(a)==int and 0<=a<S and p<=m<=b,'ancla')
            require(all(type(v)==int and 0<=v<=100000000 for v in w),'entero')
            for f in prefix:require(not any(w[(a-1)%f::f]),'cero',a,f)
            budget=sum(w)
            require(budget<4294967295,"acarreo")
            raw=power(w)
            for t in Q:
                budget-=maximum(raw,t)
            require(budget>0,'margen',p,a,budget)
            margins.append(budget)
            for h in range(b+1-m):
                allowed.discard((h+a)%S)
                allowed.discard((h+m+1-a)%S)
        active=allowed
        tot+=len(W)
        if verbose:print(b,r,p,before,len(W),min(margins or [0]),len(active))
    require(not active,'sin resolver',len(active))
    return set(range(b,r+1)),tot

def reject(item,reason):
    try:
        block(item)
    except ValueError as exc:
        require(exc.args[0][0]==reason,"otro motivo",reason,exc.args[0][0])
        return
    raise RuntimeError("no rechazado")

def validate():
    path=Path(__file__).with_name("datos.json.xz")
    items=json.loads(lzma.decompress(path.read_bytes()))
    if "--self-test" in sys.argv:
        b,r,start,L=items[0]
        p,W=L[0]
        a,w=W[0]
        reject([b,r,start,[[17,W]]],"prefijo")
        reject([b,r,start,[[p,[[a,[0]*b]]]]],"margen")
        reject([b,r,start,[[p,[[a,[1]*b]]]]],"cero")
        reject([b,r,start,L[:1]],"sin resolver")
        print("VIOLATION: se rechazaron el salto de nivel, la igualdad de precios, el cobro repetido y el árbol incompleto")
        return 10
    seen=set()
    cnt=0
    for item in items:
        ix,amount=block(item,"--detalle" in sys.argv)
        seen.update(ix)
        cnt+=amount
    require(seen==set(range(599,631)),"huecos entre bloques")
    print("CONTROL_OK",min(seen),max(seen),len(items),cnt)
    return 0

if __name__=="__main__":
    try:
        sys.exit(validate())
    except (IndexError,ValueError,TypeError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
