"""Contraste numérico del §8.5 de la revisión de B-126, sin dependencias.

No certifica los límites. Cada suma que se usa para la raíz se trunca después
de 450 franjas. La integral omitida es menor que (1-s)^451/451.
"""
from math import log, sqrt, fsum

H = 450
DELTA = 0.391520457817


def biseccion(funcion, a, b):
    if not funcion(a) >= 0 >= funcion(b):
        raise ValueError((a,b,funcion(a),funcion(b)))
    for _ in range(60):
        x = (a+b)/2
        if funcion(x)>0:
            a = x
        else:
            b = x
    return (a+b)/2


def parabolica(t):
    T=t-1
    def J(x):
        return int(sqrt((T/x)**2+0.25)-0.5)
    def B(x):
        l=J(x)+1
        return (3*l-l*(l*l-1)*(x/T)**2)/(2*T)
    def raiz(h):
        lo,hi=1/(h+1),1/h if h else t
        if B(lo)<=1+h:
            return lo
        if B(hi)>=1+h:
            return hi
        return biseccion(lambda x:B(x)-(1+h),lo,hi)
    raices=[raiz(h) for h in range(H+1)]
    # Guardar solo las sumas parciales necesarias. Compensar la suma en bloques.
    indices={J(x) for x in raices} | {J(1/h) for h in range(1,H+1)}
    totales={}
    a=1
    total=resto=0.
    for j in sorted(indices):
        z=fsum(1/sqrt(i*(i+1)) for i in range(a,j+1))-resto
        nuevo=total+z
        resto=(nuevo-total)-z
        total=nuevo
        totales[j]=total
        a=j+1
    def integral(x):
        j=J(x)
        return (1.5*(t-x)/T+totales[j]-1.5*j*(x/T)
                +j*(j+1)*(j+2)*(x/T)**3/6)
    coste=raices[0]-1+integral(raices[0])
    ganancia=[(h+1)*(1/h-x)+integral(1/h)-integral(x) for h,x in enumerate(raices) if h]
    return coste,ganancia


def bloques(k):
    coste=fsum(1/j for j in range(1,k))
    ganancia=[fsum((1/h-1/(h+j/k)) for j in range(1,k))/k for h in range(1,H+1)]
    return coste,ganancia


def contraste(t,metodo,delta):
    coste,G=metodo(t)
    for h,v in enumerate(G,1):
        if not -1e-12<=v<=1/h-1/(h+1)+1e-12:
            raise ValueError((h,v))
    def margen(s):
        return 1/s-1+log(s)+fsum(((1-s)**h)*v for h,v in enumerate(G,1))-coste
    s=biseccion(margen,0.05,0.95)
    estimacion=log(t)+log(log(t))+1-delta
    print(f'{metodo.__name__:10} {t:5} {s:.9f} {1/s:.7f} {estimacion:.7f} '
          f'{1/s-estimacion:+.7f} {(1-s)**(H+1)/(H+1):.2e}')


if __name__=="__main__":
    print('método         t s           1/s       expansión diferencia cola')
    for valor in (10,100,1000,10000):
        contraste(valor,parabolica,DELTA)
        contraste(valor,bloques,0)

