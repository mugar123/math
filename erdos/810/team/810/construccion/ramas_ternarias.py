from ternarias import *
from collections import Counter

def base(C):
    M=C.copy()
    k=0
    orden=np.arange(C.shape[1])
    rangos=[]
    while k<min(M.shape):
        N=M[:,k:]
        vivos=N.any(axis=1)
        if not vivos.any():break
        assert vivos.all() or k>0
        signos=N[np.arange(len(N)),(N!=0).argmax(axis=1)]
        V=N*signos[:,None]%3
        cont=Counter(bytes(v) for v in V[vivos].astype(np.int8))
        elegido,cantidad=cont.most_common(1)[0]
        patron=np.frombuffer(elegido,dtype=np.int8)
        f=np.nonzero(np.all(V==patron,axis=1))[0][0]
        col=k+np.nonzero(patron)[0][0]
        M[:,[k,col]]=M[:,[col,k]];orden[[k,col]]=orden[[col,k]]
        M[:,k]=M[:,k]*M[f,k]%3
        dif=M[f].copy();dif[k]=0
        M=(M-M[:,k,None]*dif)%3
        rangos.append(f)
        k+=1
    assert np.all(M[:,k:]==0)
    assert np.array_equal(M[rangos,:k],np.eye(k))
    assert np.all((M[:,:k]@C[rangos]-C)%3==0)
    return rangos,M[:,:k]
def nivel(M):
    return M.shape[1]-1-np.argmax(M[:,::-1]!=0,axis=1)
def buscar(M,limite=1000000,maxsol=1):
    a=nivel(M)
    C=[M[a==i,:i+1] for i in range(M.shape[1])]
    vec=np.zeros(M.shape[1],dtype=np.int32)
    llamadas=0;sol=[]
    def explorar(k):
        nonlocal llamadas
        if len(sol)>=maxsol or llamadas>limite:return
        llamadas+=1
        if llamadas%10000==0:control.regular()
        if k==len(C):
            sol.append(vec.copy())
            return
        for t in ((1,2) if k else (1,)):
            vec[k]=t
            if (C[k]@vec[:k+1]%3!=0).all():
                explorar(k+1)
    explorar(0)
    return sol,llamadas

if __name__=="__main__":
    for i,H in enumerate(itertools.islice(ganancias(plano()),3)):
        if i==1:continue
        L=elevar(plano(),H)
        A,B=ecuaciones(L)
        idx,M=base(B)
        print(i,M.shape,np.bincount(nivel(M)),flush=True)
        s,llamadas=buscar(M,maxsol=2)
        print("sol",len(s),llamadas,flush=True)
        control.regular()
