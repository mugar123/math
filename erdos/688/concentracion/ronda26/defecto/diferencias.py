"""B-224. Optimización numérica del defecto, basada en el generador de B-107."""
from pathlib import Path
import sys,json,math,ctypes,time
import numpy as np
from scipy.optimize._highspy._core import _Highs
from array import array
N,L,steps=map(int,sys.argv[1:4])
H=N//2
left, right = (map(int,sys.argv[5:7]) if len(sys.argv)>5 else (N,N))
U=(right if left<N else H)
bias=(int(sys.argv[7])/10000 if len(sys.argv)>7 else 0.)
R=H+U-L
W=10**14
tau=(1/int(sys.argv[8]) if len(sys.argv)>8 else 0.)
capacity=[W]*N
target=math.log(N/L)-bias
base=0.5
if tau:
    # D_f >= 0 fuera de la banda tarifada. Se subestima la densidad ahí.
    # En la banda tarifada es preciso usar las integrales completas.
    target=-bias
    for i in list(range(L,H))+list(range(left,N)):
        capacity[i]=int(W*(1+tau*math.log(N/(i+(tau>0)))))-40
        target+=math.log((i+1)/i)*(capacity[i]/W)
    a=left/N
    target+=math.log(2*a)+tau/2*(math.log(2)**2-math.log(1/a)**2)
    base=a-.5+tau*(a*(1+math.log(1/a))-.5*(1+math.log(2)))+sum(capacity[left:])/(N*W)
    print("Escalas",target,base,flush=True)
lp=_Highs()
for key,value in [('threads',1),('output_flag',True),('solver','ipm'),('simplex_strategy',1),('primal_feasibility_tolerance',1e-9),('dual_feasibility_tolerance',1e-7),('presolve','off'),('run_crossover','off'),('ipm_optimality_tolerance',1e-8)]:
    lp.setOptionValue(key,value)
lp.addRows(R,np.r_[np.zeros(H),np.full(U-L,-np.inf)],np.r_[np.zeros(H),np.array(capacity[L:U])/W],0,[],[],[])
rows=[]
seen=set()
def submit(cols,first=False):
    ix=array('i');val=array('d');ptr=array('i',[0])
    old=len(rows)
    if first:
        for j in range(2):
            for i in range(H):
                ix.append(i);val.append(1.)
                if i+1<H:ix.append(i+1);val.append(-1.)
                ptr.append(len(ix))
    for k,d,a,b in cols:
        if k<L or k+d>U or not 0<=a<=k or not 0<=a+b<=k+d:continue
        if k+d>H and k<left:continue
        if b<=0 and b%d==0:continue
        if (k,d,a,b) in seen: continue
        seen.add((k,d,a,b));rows.append((k,d,a,b))
        for i in range(k,k+d):
            ix.append(H+i-L);val.append(1.)
        delta={}
        for j,x in enumerate(range(a,N,k)):
            v=b+j*d
            y=min(N,x+v)
            q=-d/(2*v)
            for i,z in [(x,q),(y,-q),(N-y,q),(N-x,-q)]:
                if i<H:delta[i]=delta.get(i,0.)+z
        for i,z in delta.items():
            if abs(z)>1e-14:
                ix.append(i);val.append(z)
        ptr.append(len(ix))
    n=len(ptr)-1
    if n:
        c=np.zeros(n)
        up=np.full(n,np.inf)
        if first:
            c[:H]=-1/H
            up[:H]=target
        for i,(k,d,a,b) in enumerate(rows[old:], n-len(rows)+old):
            if k>=H: c[i]=d/N
        lp.addCols(n,c,np.zeros(n),up,len(ix),np.array(ptr),np.array(ix),np.array(val))
def initial():
    if len(sys.argv)>4 and sys.argv[4]!='-':
        n,l,paths=json.load(open(sys.argv[4]))
        if N%n:raise ValueError("resolución de entrada")
        r=N//n
        for k,d,a,b,z in paths:
            if k*r<L: continue
            for shift in range(1-r,r):
                x=r*a+shift
                if 0<=x<=k*r and 0<=x+b*r<=(k+d)*r:
                    yield (k*r,d*r,x,b*r)
            for i in range(r):
                x=a*r+i*b
                yield (k*r+d*i,d,x,b)
    for k in range(L,U):
        if k>=H:
            if k<left:continue
            for i in [3,5,7]:
                a=(N-k)*i//10
                if a+k+2<=N:yield k,1,a,1
                if a>=1 and a+k+1<=N:yield k,2,a,-1
            continue
        if N>960 and k<110:
            for a in {max(0,k//7-1),k//7, k//7+1}:
                yield k,1,a,1
                if a:yield k,2,a,-1
            if k<30:yield k,5,max(0,k//8-1),1
            continue
        for i in range(10 if N<=960 else 2):
            yield (k,1,k*i//10,1)
        if N>960 and k< N//18:
            for d in [2,3]:
                for b in (-1,1):
                    for a in range(max(0,-b,k//7-1),min(k,k//7+1)+1):
                        yield(k,d,a,b)
        if N>960 and k>N//4:continue
        for m in {N//k,N//k-1}:
            mid=(N-k*m)//2
            if m<=0:continue
            for b,d in [(1,1),(-1,2),(-(m//2*2+1),2)]:
                if k+d<=U and 0<=mid<=k and 0<=mid+b<=k+d:yield (k,d,mid,b)
def save(x):
    out=[]
    mass=capacity.copy()
    for (k,d,a,b),z in zip(rows,x[2*H:]):
        w=min(int(z*W),min(mass[k:k+d]))
        if w>0:
            out.append((k,d,a,b,w))
            for i in range(k,k+d):mass[i]-=w
    json.dump([N,L,out],open(f'd{N}_{it}.json','w'),separators=(',',':'))
lib=ctypes.CDLL('./precio.so')
arr=np.empty((2*N,4),dtype=np.int32)
start=time.monotonic()
submit(initial(),True)
for it in range(steps):
    lp.run()
    lp.setOptionValue('simplex_strategy',4)
    lp.setOptionValue('solver','ipm')
    lp.setOptionValue('output_flag',False)
    sol=lp.getSolution()
    print(it,len(rows),lp.modelStatusToString(lp.getModelStatus()),target-sum(sol.col_value[:H])/H+sum(d*x/N for (k,d,a,b),x in zip(rows,sol.col_value[-len(rows):]) if k>=H)+.5-base,time.monotonic()-start,flush=True)
    save(sol.col_value)
    dual=-np.array(sol.row_dual)*N
    dual[:H]-=np.r_[dual[1:H],0.]
    f=np.cumsum(np.r_[0.,dual[:H],dual[:H][::-1]])
    g=np.cumsum(np.r_[np.zeros(L+1),dual[H:]])
    g+=np.maximum(np.arange(U+1)-H,0.)
    g+=100.*np.maximum(np.minimum(np.arange(U+1),left)-H,0.)
    count=lib.price(N,L,U,*[ctypes.c_void_p(a.ctypes.data) for a in (f,g,arr)],(2 if it>=steps-2 else 1))
    if count==0 and it>=steps-2:break
    submit(arr[:count].tolist())
