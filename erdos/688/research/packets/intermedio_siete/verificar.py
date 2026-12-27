"""B-315. Sin opciones, testigos y forma de completar los dos prefijos.
--completo: reconstruir también el árbol, necesario para la unicidad.
--tuplas ARCHIVO: contrastar el resultado del cálculo separado de tuplas.sh.
"""
from array import array
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate
from math import factorial, isqrt, prod
from pathlib import Path
import json,lzma,sys

HERE=Path(__file__).resolve().parent
DATA=HERE/"precios.xz"
SHA="835a6008f2507648c1186a1599c73c291407cc1a4a4215e00d562277585a483d"
N=734


def require(ok,tag,*info):
    if not ok:raise ValueError((tag,*info))


def primes(a,b):
    return [p for p in range(a,b+1) if p>=2 and all(p%d for d in range(2,isqrt(p)+1))]


def coverage(row):
    q,n,R=row["q"],row["n"],row["residuos"]
    require(type(q)==int and type(n)==int and ((q==5 and 683<=n<=738)or(q,n)==(7,734)),"dominio")
    P=primes(q,n)
    require(len(P)==len(R),"longitud")
    D=[0]*n
    for p,r in zip(P,R):
        require(type(r)==int and 0<=r<p,"residuo")
        for i in range((r-1)%p,n,p):D[i]+=1
    require(all(D),"hueco",n)
    return set(range(P[-1],n+1)),Counter(D)


def no_eleven():
    W=[min(i,N+1-i,N//3)for i in range(1,N+1)]
    cost=0
    for p in primes(11,N):
        cost+=max(sum(W[r::p])for r in range(p))
        if p>11 and p*11<=N:
            cost-=min(sum(W[r::p*11])for r in range(p*11))
    require(sum(W)-cost==3716,"descuento")


def classify(X,A):
    P=primes(7,563)
    Q=primes(564,N)
    require(len(P)==100 and len(Q)==27 and not primes(735,738),"módulos")
    require(len(X)==2 and len(A)==len(P)+len(Q),"número de prefijos")
    require(sorted(X)==sorted([A[:100],[(N+1-r)%p for p,r in zip(P,A)]]),"reflexión")
    seeds={x[0]for x in X}
    require(seeds=={1,6} and not seeds.intersection({(r-1)%7 for r in seeds}),"desplazamiento")
    total=0
    for v in X:
        F=[j for j in range(1,N+1) if all((j-a)%p for p,a in zip(P,v))]
        require(len(F)==30,"pendientes")
        pairs={}
        for p in Q:
            L=[(a,b)for a in F for b in F if a<b and (b-a)%p==0]
            if L:
                require(len(L)==1,"pareja no única")
                pairs[p]=L[0]
        require(set(pairs)=={571,577,613},"primos dobles")
        H={x for y in pairs.values()for x in y}
        require(len(H)==6 and len(Q)-len(pairs)==len(F)-len(H)==24,"disjunción")
        if v[0]==6:
            require(pairs=={571:(116,687),577:(154,731),613:(17,630)},"parejas")
            require(all(v[i]==356%p for i,p in enumerate(P) if p<=71),"centro")
        for p in Q:
            if p not in pairs:
                require(len({x%p for x in F if x not in H})==24,"permutaciones")
                require(all(x-p<1 and x+p>N for x in F if x not in H),"sitio único")
        total+=factorial(len(F)-len(H))
    require(total==1240896803466478878720000,"cuenta")
    return total


def unsigned(f,n,k):
    require(k in (1,2,4),"ancho")
    raw=f.read(k*n)
    require(len(raw)==k*n,"fin temprano")
    t=array({1:"B",2:"H",4:"I"}[k])
    if t.itemsize!=k:
        return [int.from_bytes(raw[i:i+k],"little") for i in range(0,n*k,k)]
    t.frombytes(raw)
    if sys.byteorder!="little":t.byteswap()
    return t


@lru_cache(None)
def plan(p,e):
    stride=e*p
    mask=(1<<stride)-1
    unit=mask//((1<<e)-1)
    steps=[]
    step=stride
    while step<N*e:
        steps.append((step,(1<<step)-1))
        step*=2
    return unit,unit<<(e-1),steps[::-1]


def verify_prices(w,Q,C):
    require(len(C)==len(Q) and Q,"precios")
    bound=max(w)*((N-1)//Q[0]+1)
    e=16 if bound<32768 else 32
    require(max(bound,max(C))<1<<(e-1),"acarreo")
    a=array("H" if e==16 else "I",w)
    if sys.byteorder!="little":a.byteswap()
    z=int.from_bytes(a,"little") if a.itemsize*8==e else sum(v<<(e*i) for i,v in enumerate(w))
    for p,c in zip(Q,C):
        unit,mask,steps=plan(p,e)
        s=z
        for step,cut in steps:
            s=(s&cut)+(s>>step)
        if (mask+unit*c-s)&mask!=mask:raise ValueError(("máximo",p))
    require(sum(C)<sum(w),"margen")


def remove(active,S,p,a,w,paid):
    M=S*p
    sums=list(accumulate(w,initial=0))
    budget=sums[-1]-paid
    require(budget>0,"margen")
    # Al trasladar hacia la izquierda se pierden los primeros j sitios.
    # A la derecha se pierden los últimos. Se exige desigualdad estricta.
    L=[(0,0)]
    for j in range(1,N):
        v=sums[j]
        if v>=budget:break
        L.append((-j,v))
    for j in range(1,N):
        v=sums[-1]-sums[-1-j]
        if v>=budget:break
        L.append((j,v))
    if p<47:
        classes=[(0,a)]
    else:
        classes=sorted((sum(w[(c-1)%p::p]),c)for c in range(a,a+M,S))
    for h,v in L:
        for cost,c in classes:
            if cost+v>=budget:break
            active.discard((c+h)%M)
            active.discard((N+1-c-h)%M)


def tree(detail):
    P=primes(7,17)
    S=prod(P)
    active=set(range(S))
    stages=primes(19,563)
    qty=checks=parents=edges=0
    with lzma.open(DATA,"rb")as f:
        require(list(map(int,f.readline().split()))==[734,738,len(stages),47,1],"cabecera")
        for p in stages:
            k,num=map(int,f.readline().split())
            require(k==p and num>0,"nivel")
            parents+=len(active)
            edges+=len(active)*p
            M=S*p
            active={v+i*S for v in active for i in range(p)}
            P.append(p)
            fixed=P if p<47 else P[:-1]
            Q=primes(p+1,738)
            qty+=num
            checks+=num*len(Q)
            for _ in range(num):
                a,m,d,e=map(int,f.readline().split())
                require(0<=a<M and m==N,"fila")
                mask=bytearray([1])*N
                for q in fixed:
                    i=(a-1)%q
                    mask[i::q]=bytes(len(mask[i::q]))
                vals=iter(unsigned(f,sum(mask),d))
                w=[next(vals) if on else 0 for on in mask]
                C=unsigned(f,len(Q),e)
                verify_prices(w,Q,C)
                remove(active,S,p,a,w,sum(C))
            if detail:print("NIVEL",p,num,len(active),flush=True)
            require(active and len(active)<=4096,"fases",p,len(active))
            S=M
        require(f.read(1)==b"","datos sobrantes")
    require((qty,checks,parents,edges)==(81793,8376892,48055,3535165),"totales")
    return [[a%p for p in P] for a in active]


def falsify(row,X):
    A=row["residuos"]
    def reject(f,cause):
        try:
            f()
        except ValueError as err:
            require(err.args[0][0]==cause,"otra causa",err)
            return
        raise RuntimeError("no rechazado")
    reject(lambda:coverage(dict(row,residuos=A[1:])),"longitud")
    reject(lambda:coverage(dict(row,residuos=[7]+A[1:])),"residuo")
    reject(lambda:coverage(dict(row,residuos=[0]*len(A))),"hueco")
    reject(lambda:classify(X[:1],A),"número de prefijos")
    reject(lambda:classify([X[0],X[0]],A),"reflexión")
    reject(lambda:verify_prices([0]*N,[733],[0]),"margen")
    reject(lambda:verify_prices([1]*N,[733],[1]),"máximo")
    t=set(range(77))
    # Caso de frontera. Al trasladar una posición en cualquier sentido
    # se pierde una unidad y la desigualdad deja de ser estricta.
    remove(t,7,11,8,[1]+[0]*(N-2)+[1],1)
    require(set(range(77))-t=={8,(735-8)%77},"extremos")
    print("VIOLATION: siete alteraciones rechazadas y dos recortes de igualdad")
    return 10


def main():
    row=json.loads((HERE/"734.json").read_bytes())
    require(row["q"]==7 and row["n"]==N,"inicio")
    A=row["residuos"]
    P=primes(7,563)
    X=[A[:100],[(N+1-r)%p for p,r in zip(P,A)]]
    if "--self-test" in sys.argv:
        return falsify(row,X)
    require(sha256(DATA.read_bytes()).hexdigest()==SHA,"huella")
    seen=set()
    for item in json.loads((HERE/"cinco.json").read_bytes()):
        require(item["q"]==5,"corte")
        seen.update(coverage(item)[0])
    require(seen==set(range(683,739)),"tamaños")
    require(coverage(row)[1]=={1:649,2:78,3:5,4:1,21:1},"perfil")
    require(sum((356-r)%p==0 for p,r in zip(primes(7,N),A))==21,"centro 356")
    no_eleven()
    claim="dos prefijos dados. Para exhaustividad usar --completo o bash tuplas.sh"
    if "--completo" in sys.argv:
        X=tree("--detalle" in sys.argv)
        claim="árbol de 81793 filas y clasificación completa"
    elif "--tuplas" in sys.argv:
        path=Path(sys.argv[sys.argv.index("--tuplas")+1])
        lines=path.read_text().splitlines()
        require(lines[-1]=="PREFIJO 734..738 81793 filas 8376892 máximos 48055 padres 3535165 extensiones","estadística")
        X=[list(map(int,l.split()[1:]))for l in lines if l.startswith("P ")]
        claim="clasificación a partir de las tuplas aportadas"
    count=classify(X,A)
    print("CONTROL_OK",claim,"7 en 734, 5 en 683..738, cuenta",count)
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,TypeError,KeyError,IndexError) as err:
        print("VIOLATION:",str(err)[:160])
        sys.exit(10)
