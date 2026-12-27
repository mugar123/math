"""Exploración reproducible de extensiones de cuadrados latinos con ganancias ternarias."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from pathlib import Path
import subprocess,itertools,time,resource

RUTA = Path(__file__).resolve().parent

def total_cpu():
    h=resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+h.ru_utime+h.ru_stime

class Control:
    def __init__(self):
        self.t,self.cpu=time.monotonic(),total_cpu()
    def regular(self):
        espera=(total_cpu()-self.cpu)/.50-time.monotonic()+self.t
        if espera>0:time.sleep(espera)
control=Control()

def ecuaciones(L):
    n=len(L)
    datos=str(n)+'\n'+'\n'.join(' '.join(str(t) for t in fila) for fila in L)
    lineas=subprocess.check_output([RUTA/'ternarias'],input=datos,text=True).splitlines()
    nn,m,k,c=map(int,lineas[0].split())
    assert nn==n and m==(n-1)**2
    sistema=np.frombuffer(''.join(lineas[1:]).encode(),dtype=np.uint8).reshape((m+c,k)).astype(np.int32)-48
    return sistema[:m],sistema[m:]

def nucleo(A):
    A=A.copy()%3
    k=0;piv=[]
    for j in range(A.shape[1]):
        if j%16==0:control.regular()
        R=np.nonzero(A[k:,j])[0]
        if not len(R):continue
        t=R[0]+k; A[[k,t]]=A[[t,k]]
        A[k]=A[k]*A[k,j]%3
        col=A[:,j].copy();col[k]=0
        A=(A-col[:,None]*A[k])%3
        piv.append(j);k+=1
    libres=[i for i in range(A.shape[1]) if i not in piv]
    N=np.zeros((A.shape[1],len(libres)),dtype=np.int32)
    N[libres,:]=np.eye(len(libres),dtype=np.int32)
    N[piv,:]=-A[:k,libres]
    return N%3

def simplificar(G,C):
    while True:
        if not C.shape[1] or (~C.any(axis=1)).any():return None
        signos=C[np.arange(len(C)),(C!=0).argmax(axis=1)]
        C=np.unique(C*signos[:,None]%3,axis=0)
        if len(C)>10000:break
        vectores=set(tuple(c) for c in np.concatenate([C,-C%3]))
        igualdades=[]
        for i,c in enumerate(C):
            for d in C[:i]:
                if tuple((c+d)%3) in vectores:
                    igualdades.append((c-d)%3)
                elif tuple((c-d)%3) in vectores:
                    igualdades.append((c+d)%3)
            if i%50==0:control.regular()
            if len(igualdades)>500:break
        if not igualdades:break
        N=nucleo(np.array(igualdades))
        G,C=G@N%3,C@N%3
    return G,C

def leer(n,G,v):
    H=np.zeros((n,n),dtype=np.int32)
    H[1:,1:]=(G@v%3).reshape((n-1,n-1))
    return H

def verificar(L,H):
    n=len(L)
    idx=L.argsort(axis=1)
    assert np.all(np.sort(L,axis=1)==np.arange(n))
    assert np.all(np.sort(L.T,axis=1)==np.arange(n))
    for i in range(n):
        for j in range(i):
            D=H[i]-H[j]
            y=idx[j,L[i]]
            if not ((D-D[y])%3).all():return False
    return True

def elevar(L,H):
    assert verificar(L,H)
    n=len(L)
    t=np.arange(3,dtype=np.int32)
    return (3*L[:,None,:,None]+(H[:,None,:,None]+t[None,:,None,None]+t[None,None,None,:])%3).reshape((3*n,3*n))

def plano(d=2):
    V=np.array(list(itertools.product(range(3),repeat=d)),dtype=np.int32)
    return (V[:,None,:]+V[None,:,:])%3 @ (3**np.arange(d-1,-1,-1,dtype=np.int32))

def ganancias(L):
    G,C=ecuaciones(L)
    E=simplificar(G,C)
    if E is None:return
    G,C=E
    assert G.shape[1]<15
    for v in itertools.product(range(3),repeat=G.shape[1]):
        if not np.any(C@v%3==0):
            H=leer(len(L),G,v)
            assert verificar(L,H)
            yield H
            control.regular()

if __name__=="__main__":
    L=plano()
    G,C=ecuaciones(L)
    print("plano",G.shape,C.shape,flush=True)
    N=list(ganancias(L))
    print("ganancias normalizadas",len(N),flush=True)
    for i,H in enumerate(N[:5]):
        T=elevar(L,H)
        A,B=ecuaciones(T)
        print(i,A.shape,B.shape,"nulas",np.count_nonzero(~B.any(axis=1)),flush=True)
        par=simplificar(A,B)
        print("reducido",None if par is None else [x.shape for x in par],flush=True)
