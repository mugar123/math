"""Cota superior por pesos lineales a trozos. Solo aritmética exacta."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

def verificar(path, J=6, D=6, refine=1):
    w = {int(k):v for k,v in json.loads(Path(path).read_text()).items()}
    assert w.keys()=={gcd(d,D) for d in range(D)}
    n=len(w[1])-1
    N=2*n
    assert N%J==0 and J%2==0
    assert all(len(s)==n+1 and all(type(v)==int and v>=0 for v in s) for s in w.values())
    W=[w[gcd(i,D)] for i in range(D)]
    # La coordenada espacial de la malla se mide en unidades 1/N.
    def integral(r,start):
        s=W[r%D]
        return F(s[start]+2*sum(s[start+1:n])+s[n],2*N)
    lisos=2*sum(integral(r,0) for r in range(D))/D
    primos=2*sum(integral(k,k*N//J)/k for k in range(1,J//2))
    assert lisos>0

    def altura(t,K):
        # t=A/B es el paso en unidades 1/N. Anclar una posición en un
        # nudo entero j. Al ser los pesos no negativos, se pueden extender
        # ambos lados. En la frontera solo se admiten K términos.
        A,B=t.as_integer_ratio()
        best=0
        for j in range(-n,n+1):
            lo=-((n+j)*B//A)
            hi=(n-j)*B//A
            assert hi-lo+1<=K+1
            terms=[divmod(abs(j*B+i*A),B) for i in range(lo,hi+1)]
            for r in range(D):
                S=0
                for pos,(z,l) in enumerate(terms):
                    s=W[(r+pos)%D]
                    S+=(B-l)*s[z]
                    if l:S+=l*s[z+1]
                if hi-lo+1>K:
                    assert terms[0]==terms[-1]==(n,0)
                    S-=B*min(W[r][n],W[(r+K)%D][n])
                best=max(best,S)
        return F(best,B)

    pasos=sorted({F(i,k) for k in range(1,J) for i in range(k*N//J,k*N+1)})
    pasos=sorted({x+(y-x)*j/refine for x,y in zip(pasos,pasos[1:]) for j in range(refine)}|{F(N)})
    total=F()
    prev=None
    for x,y in zip(pasos,pasos[1:]):
        K=1+int(2*N/(x+y))
        assert K<=J and (K-1)*y<=N<=K*x
        a=b if prev==K else altura(x,K)
        b=altura(y,K)
        total+=(a+b)*(y-x)/(2*N)
        prev=K
    cota=(total-primos)/lisos
    print('Malla', N, 'tramos',len(pasos)-1, 'cota',cota, float(cota))
    return cota

if __name__=='__main__':
    cota=verificar(Path(__file__).with_name('coste.json'))
    assert cota==F(1230338104,1079999993) < F(1139202,1000000)
