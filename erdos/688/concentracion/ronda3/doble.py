"""Verificador entero y racional para el límite uniforme de centros."""
from fractions import Fraction as F

def verificar(pesos,H=120,refina=1):
    w=[pesos['2'],pesos['1']]
    N=2*(len(w[0])-1)
    assert len(w[0])==len(w[1]) and N>=2 and H%4==0
    assert all(type(x)==int and x>=0 for l in w for x in l)
    media=[a+b for a,b in zip(*w)]
    assert all(a>=b for a,b in zip(media,media[1:]))
    mu=F(sum(l[0]+2*sum(l[1:-1])+l[-1] for l in w),2*N)
    assert mu>0
    # Variación de las derivadas después de restar los valores de borde.
    V=0
    for l in w:
        dl=[z-y for y,z in zip(l,l[1:])]+[0]
        V+=2*N*(abs(dl[0])+sum(abs(z-y) for y,z in zip(dl,dl[1:])))
    c0,c1=w[0][-1],w[1][-1]
    assert c1>=c0
    cola=F(w[0][0],H)+F(c1,2*H)+F(2*c1,H*H)+F(V,8*H*H)
    # Puntos de quiebre para las cadenas de origen anclado, en unidades 1/N.
    ts=sorted({F(N,H),F(N)}|{F(j,i) for i in range(1,H) for j in range((N*i+H-1)//H,N+1)})
    if refina>1:
        ts=sorted({a+(b-a)*r/refina for a,b in zip(ts,ts[1:]) for r in range(refina) if r==0 or a>N//16}|{ts[-1]})
    def extremo(t,m):
        # t extremo, m punto interior, ambos escalados por N.
        A,B=t.as_integer_ratio()
        P,Q=m.as_integer_ratio()
        mejor=0
        for j in range(N//2+1):
            lo=-((j*Q)//P)
            hi=((N-j)*Q)//P
            s=v=0
            for i in range(lo,hi+1):
                u,d=divmod(abs((j-N//2)*B+i*A),B)
                z=w[i%2];y=w[1-i%2]
                s+=z[u]*(B-d);v+=y[u]*(B-d)
                if d:s+=z[u+1]*d;v+=y[u+1]*d
            mejor=max(mejor,s,v)
            if j==N//2:centro=s
        return F(mejor-centro,B)+w[0][0]
    # Se redondea únicamente por exceso, al múltiplo siguiente de 10^(-10).
    res=0
    unit=10**10
    for x,y in zip(ts,ts[1:]):
        m=(x+y)/2
        area=(extremo(x,m)+extremo(y,m))*(y-x)/(2*N)
        res-=(-area.numerator*unit)//area.denominator
    resultado=(F(res,unit)+cola)/mu
    print('Malla',N,'H',H,'refina',refina,'tramos',len(ts)-1,'cota',resultado,float(resultado),'cola',float(cola/mu), flush=True)
    return resultado

if __name__=='__main__':
    pesos={'1': [2129391, 2129391, 2129391, 2129391, 2129391, 2129391, 2129391, 2129391, 2129391, 2129391, 2127796, 2117536, 2107275, 2097015, 2085160, 2073306, 2061451, 2049597, 2023924, 1974172, 1776875, 1570911, 1358046, 1144718, 931390], '2': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1594, 11854, 22115, 32375, 44230, 56084, 67939, 79793, 79794, 79794, 78200, 67939, 57679, 46639, 22560]}
    cota=verificar(pesos,H=220,refina=16)
    assert cota==F(4499094293730186489,3630000037812500000) < F('1.23942')
