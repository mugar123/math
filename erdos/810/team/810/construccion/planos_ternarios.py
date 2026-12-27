"""Verifica el paso crítico para elevaciones de orden tres. Todo exacto."""
from ramas_ternarias import *
from collections import Counter

def subespacio(A):
    _,m=A.shape
    N=nucleo(A)
    return m-N.shape[1]

def es_bilineal(L,H):
    def lineal(B):return (B[L]==(B[:,None,:]+B[None,:,:])%3).all()
    return lineal(H) and lineal(H.T)

def convertir(L,base,B,v):
    # Puede haber libertad en el núcleo de TODAS las formas. Tomamos
    # la primera preimagen, fijando a cero los parámetros restantes.
    M=np.column_stack([B[base],v])
    N=nucleo(M)
    p=np.nonzero(N[-1])[0][0]
    return (-N[:-1,p]*N[-1,p])%3

def comprobar():
    L=plano()
    NS=Counter()
    for i,H in enumerate(ganancias(L)):
        assert verificar(L,H)
        T=elevar(L,H)
        G,C=ecuaciones(T)
        idx,M=base(C)
        assert np.all((M@C[idx]-C)%3==0)
        sols,visitas=buscar(M,maxsol=1)
        if sols:
            v=convertir(T,idx,C,sols[0])
            assert verificar(T,leer(len(T),G,v))
        else:
            assert visitas<=1000000
        clase=(es_bilineal(L,H),bool((H==H.T).all()),bool(sols),len(C),len(idx))
        NS[clase]+=1
        print(i,','.join(str(int(x)) for x in clase),visitas,flush=True)
        assert es_bilineal(L,H)==bool(sols)
        control.regular()
    print("Resumen (bilineal, simétrica, extensible, inecuaciones, rango)",flush=True)
    for k,v in sorted(NS.items()):print(k,v,flush=True)
    assert sum(NS.values())==126

if __name__=="__main__":
    comprobar()
