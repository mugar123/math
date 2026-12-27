from math import isqrt,prod
import subprocess,json,time,pathlib,sys
from functools import lru_cache
from array import array

@lru_cache(None)
def primes(q,n):
    return [p for p in range(q,n+1) if all(p%d != 0 for d in range(2,isqrt(p)+1))]

def powers(p):
    return (1<<(p*32))-1
powers=lru_cache(None)(powers)

def maxload(W,p):
    c=powers(p)
    while W>c:
        W=(W&c)+(W>>(32*p))
    return max(memoryview(W.to_bytes(p*4,'little')).cast('I'))

def gap(w,P):
    if sum(w)>=4294967295:raise ValueError("acarreo")
    W=int.from_bytes(array('I',w),'little')
    return sum(w)-sum(maxload(W,p) for p in P)

def leaf(q,m,hi,k,a,target,steps):
    print(q,hi,m,k,a,steps,target,file=proc.stdin,flush=True)
    raw=proc.stdout.readline().split()
    if not raw: raise RuntimeError("fin de búsqueda")
    g=float(raw[0])
    if g<=0:return None,g,0,0
    w=list(map(int,raw[1:]))
    if len(w)!=m:raise ValueError((m,k,a,g))
    P=primes(k+1,hi)
    # Toda la decisión se vuelve a comprobar con enteros.
    for scale in [128,512,2048,8192,32768,131072,524288]:
        if scale*g<28:continue
        z=[(v*scale+50000000)//100000000 for v in w]
        exact=gap(z,P)
        if exact<=0:continue
        # Buscar la ventana simétrica y luego un extremo adicional.
        lo,up=0,min((m-k)//2,220)+1
        while lo+1<up:
            mid=(lo+up)//2
            if gap(z[mid:m-mid],P)>0:lo=mid
            else:up=mid
        L=R=lo
        for direction in [1,-1]:
            x,y=0,min(110,m-k-L-R)+1
            while x+1<y:
                mid=(x+y)//2
                if gap(z[L+(direction==-1)*mid:m-R-(direction==1)*mid],P)>0:x=mid
                else:y=mid
            if direction>0:R+=x
            else:L+=x
        if gap(z[L:m-R],P)<=0:raise ValueError("coste")
        return z[L:m-R],g,L,R
    return None,g,0,0

def calc(q,b,r,k,target=1.5,steps=23):
    start=time.monotonic()
    P=primes(q,k);M=prod(P)
    u=(((b+1)*((M+1)//2))%M)
    live=set(range(M))
    rows=[];gaps=[];f=0
    todo=list(range((M+1)//2))
    skip=0
    while live:
        j=next((v for v in todo if (u+v)%M in live),None)
        if j==None:raise ValueError("simetría")
        a=(u+j+skip)%M
        if (a%M) not in live:
            a=(u+j)%M
            skip=0
        row,g,L,R=leaf(q,b,r,k,a,target,steps)
        if row is None:
            if skip:
                skip=0
                continue
            print("FALTA",q,b,r,k,a,g,len(live),len(rows),flush=True)
            return
        if L<skip:
            skip=0
            f+=1
        else:
            skip=min(L,95)
        t=(a-L)%M
        rows.append([t,row]);gaps.append(g)
        for h in range(L+R+1):
            live.discard((t+h)%M)
            live.discard((b+1-t-h)%M)
        if len(rows)%50==0:
            print("quedan",q,b,r,k,len(live),len(rows),round(time.monotonic()-start,1),flush=True)
    v=[q,b,r,k,rows]
    path=pathlib.Path("cost_%d_%d_%d_%d.json"%(q,b,r,k))
    path.write_text(json.dumps(v,separators=(',',':'))+"\n")
    print("CERRADO",q,b,r,k,"hojas",len(rows),"prom",sum(b+1-len(w)for a,w in rows)//len(rows),"mín",round(min(gaps),5),"ajustes",f,"s",round(time.monotonic()-start,2),flush=True)

if __name__=="__main__":
    if sys.byteorder!='little' or array('I').itemsize!=4:
        raise SystemExit("El buscador utiliza unsigned de 32 bits little endian")
    proc=subprocess.Popen(["./dual"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
    for spec in sys.argv[1:]:
        t=list(map(int,spec.split(',')))
        calc(*t)
    proc.stdin.close()
    if proc.wait():raise RuntimeError("Error del buscador")
