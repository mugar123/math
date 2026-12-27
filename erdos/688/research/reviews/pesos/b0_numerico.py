# Integra x B0'(x) = B0(x-1), B0=1 en [0,1]; comprueba (4) con 2l = e^{-gamma}.
import math
g=0.5772156649015329; L2=math.exp(-g); lam=301/200
N=20000; h=1.0/N; X=40
B=[1.0]*(N+1)
for i in range(N+1, X*N+1):
    x=i*h
    # trapecio implícito sencillo (RK2 sobre la ecuación con retardo)
    f0=B[i-1-N]/(x-h); f1=B[i-N]/x
    B.append(B[i-1]+h*(f0+f1)/2)
mins=min((B[i]-L2*(i*h+lam/2), i*h) for i in range(len(B)))
print('min B0-2l(x+lam/2) =',mins)
print('b(40)=',B[-1]/41,' e^-g=',L2)
for j in range(1,6):
    seg=[B[i]/(i*h+1) for i in range(j*N,(j+1)*N+1)]
    print(j,'osc',max(seg)-min(seg),'range',min(seg),max(seg))
# lambda máximo admisible
print('lam max ~', min(2*(B[i]/L2 - i*h) for i in range(len(B))))
for u in (16,50,200,1000):
    r=1/u; H=.5-r/400; z=.25+.75*r; s=(H+lam*r)/z
    D=(r/z)*math.log(s-1)/(L2/2*s)
    print(u, 'D_H(z)/r^2 =', D/r**2)
