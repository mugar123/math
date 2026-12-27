"""B-224. Completar un plan propuesto por el optimizador con pares de coste uno."""
import json
import sys
import lzma
from pathlib import Path
from fractions import Fraction as Q

W=10**14
S=10**24

def check(test,*words):
    if not test:
        print("VIOLATION:",*words)
        raise SystemExit(10)

def log_upper(x):
    def series(v):
        z=(v-1)/(v+1)
        return 2*(sum(z**i/i for i in range(1,49,2))+z**49/(49*(1-z*z)))
    h=0
    while x>2:
        x/=2
        h+=1
    return h*series(Q(2))+series(x)

def check_plan(data,mutate=False):
    N,L,paths=data
    check(type(N) is int and type(L) is int and 0<L<N//2 and N%2==0 and N<=50000,"tamaño")
    H=N//2
    mass=[0]*N
    diff=[0]*(N+1)
    terms=0
    for idx,row in enumerate(paths):
        check(len(row)==5 and all(type(i) is int for i in row),"recorrido")
        k,d,a,b,z=row
        check(L<=k<k+d<=N and 0<z<=W,"paso",idx)
        if mutate and idx==0:
            z=W+1
        check(0<=a<=k and 0<=a+b<=k+d,"fase",idx)
        for i in range(k,k+d):
            mass[i]+=z
        for j in range((N-1-a)//k+1):
            x=a+j*k
            v=b+j*d
            y=min(x+v,N)
            check(v!=0 and 0<=y<=N,"velocidad",idx,j)
            c=(S*z*d)//(2*W*abs(v))
            l,r=sorted((x,y))
            diff[l]+=c;diff[r]-=c
            diff[N-r]+=c;diff[N-l]-=c
            terms+=1
    check(max(mass)<=W,"presupuesto por paso",max(mass))
    s=0
    for i in range(N+1):
        s+=diff[i]
        diff[i]=s
    check(diff[-1]==0 and min(diff)>=0,"depósito")
    check(diff[:-1]==diff[-2::-1],"reflexión")
    c=log_upper(Q(N,L))
    # Round upwards to an integer, then divide back by S.
    q=(S*c.numerator+c.denominator-1)//c.denominator
    return [max(q-x,0) for x in diff[:-1]]
def add_pairs(data,margin=10**6):
    N,L,paths=data
    H=N//2
    residual=check_plan(data)
    for i in range(H):
        check(residual[i]==residual[N-1-i],"reflection")
    cost=(sum(residual)+N-1)//N
    out=sum(d*z for k,d,a,b,z in paths if k>=H)
    want=max(0,out+((cost-S//2)*N*W+S-1)//S+N*W//margin)
    log=[]
    for k in range(H,3*N//4):
        left=W
        # reflection deposits by exact pairs of slopes 1 and 2, reversed right coordinates
        limit=N-k-1
        opts=[]
        for a in range((N+6)//7,limit//2+1):
            t=limit-a
            if t-1<=a or a+1>=H:continue
            val=min(2*residual[a],4*min(residual[t],residual[t-1]))
            opts.append((val,a,t))
        opts.sort(reverse=True)
        for val,a,t in opts:
            z=min(left,want,2*residual[a]*W//S,4*min(residual[t],residual[t-1])*W//S)
            if z<=0:continue
            left-=z
            want-=z
            residual[a]-=z*S//(2*W)
            residual[t]-=z*S//(4*W)
            residual[t-1]-=z*S//(4*W)
            log.append([k,1,a,1,z])
            if not left or not want:break
        if not want:break
    check(not want,"greedy capacity",want)
    return log
if __name__=="__main__":
    data=json.loads(Path(sys.argv[1]).read_text())
    N,L,paths=data
    data[2]=[r for r in paths if r[0]<N//2 or (r[0]+r[2]<N and sum(r[:4])<=N)]
    extra=[] if '--sin-parejas' in sys.argv else add_pairs(data)
    raw=json.dumps(data+[extra],separators=(',',':')).encode('ascii')
    Path(sys.argv[2]).write_bytes(lzma.compress(raw,preset=6))
