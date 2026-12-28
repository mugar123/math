#!/usr/bin/env python3
"""Lectura B-361. Aritmética exacta, un choque real y dos ensayos locales."""

import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt, lcm


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def tiras(k, d):
    """Suma los grados sin usar el polinomio de Hilbert."""
    m = a = 0
    for i in range(min(k + 1, d)):
        m += k - i + 1
        a += sum(range(i, k + 1))
    return m, F(2*a, m*(m - 1))


def potencias():
    u, v, a, b = map(F, ('.3679', '.3682', '.583', '.590'))
    t, g = map(F, ('.369', '.1063'))
    l, h = a*(1-v), b*(1-u)
    x, y = (1-b)*(1-v), 1-u-l
    k = max(x, 1-v-t)
    c = (1-u)*(1-a+b)/2
    exigir((2-3*b)*(1-v) == F('.145314') and 3*c == F('.95478705'), 'colas')
    exigir(a*(1-u) < t < F('.371') < F('.372') < b*(1-v), 'reservas')
    exigir(2*t+y < 3*l and v-(1-2*t)+k == t, 'subfranja')
    m, cuartica = tiras(256, 4)
    exigir((m, cuartica) == (1022, F(131580, 521731)), 'cuártica')
    exigir(tiras(64, 3)[1] == F(6239, 18336) < u, 'cúbica')
    exigir((1-u)*tiras(64, 3)[1] < F('.2426'), 'cúbica reescalada')
    val = sum(j//3 for j in range(m))
    bm = m*(m-1)//2
    exigir(val >= F(bm, 3)-m and
           g+cuartica-u*(F(1,3)-F(m,bm)) < F('.237'), 'valoración')
    casos = [
        (h, F('.1141'), F('.254'), F('.190'), F('.238'), F('.005'), x),
        (t, g, F('.2426'), F('.188'), F('.253'), F('.020'), k),
        (t, g, F('.244'), F('.188'), F('.2502'), F('.017'), k)
    ]
    cuentas = []
    for z, filas, lam, beta, theta, lista, minimo in casos:
        exigir(2*beta > z and 2*(lam-beta) > filas and 1+2*theta < 5*u, 'centros')
        exigir(max(2*(z-lam), z+filas-lam) < theta, 'rectas o parábolas')
        exigir(v-filas < 1-2*z, 'partición')
        grado = 3 if z==h else 4
        pesos = [i*z+j*(1-u) for j in (0, 1) for i in range(grado+1-j)]
        exigir(sum(pesos)*2 < lam*len(pesos)*(len(pesos)-1), 'cónica apartada')
        exigir(filas+tiras(64 if z==h else 256, 2)[1]-u < lam, 'cónica regular')
        prueba = 256 if z==h else 512
        d = 4 if z==h else 5
        exigir(tiras(prueba, d)[1] < lam and
               tiras(prueba, prueba+1)[1]+filas+z < 2*lam, 'grados altos')
        centros = h+(theta+y+v+z)/2
        exigir(max(t+filas+beta+c, z+beta+c) < centros, 'centros pequeños')
        cuentas.append((str(centros), str(1-minimo+lam+lista)))
    exigir(cuentas == [('621493/625000', '499981/500000'),
                       ('9999193/10000000', '4999/5000'),
                       ('9985193/10000000', '4991/5000')], 'sumas', cuentas)
    exigir(F('.9986')+g == F('1.1049') < 1+t-y == F('1.1052394'), 'pares')
    exigir(F(3,2)*k-t == F('.0252') and F(3,2)*x-h == F('.015618'), 'vetos')
    margen = 3*k-2*t-F('.05')
    otro = F(5,2)*k-t-y-F('.020')-F('.003')
    exigir(otro == F('.0012394') > margen == F('.0004'), 'anexo')
    return val, str(margen), str(otro)


def extremos(mutacion):
    """Repite índices, admite empates y borra intervalos centrados o no."""
    total = 0
    for m in range(1, 9):
        for palabra in combinations_with_replacement(range(5), m):
            for radio in range(3):
                b = min(sum(abs(d-y)>radio for d in palabra) for y in range(5))
                for k in (1, 2, 3):
                    posiciones = set(range(min(k,m)))
                    if not mutacion:
                        posiciones.update(range(max(0,m-k),m))
                    for y in set(palabra):
                        lejos = sum(abs(palabra[i]-y)>radio for i in posiciones)
                        exigir(lejos >= min(k,b), 'extremos', palabra, radio, k, y, lejos, b)
                        total += 1
                    # RK=num/2, k=ceil(RK). Se despejan los denominadores.
                    for num in (2*k-1, 2*k):
                        exigir(min(b,k)*(num+2*b) >= b*num, 'coste')
    return total


def entradas():
    """Comprueba el recorte por grados de entrada con exclusiones arbitrarias."""
    aristas = [(i,j) for i in range(4) for j in range(4) if i!=j]
    cuentas = 0
    for mascara in range(1<<len(aristas)):
        grados = [0]*4
        for bit,(_,j) in enumerate(aristas):
            grados[j] += (mascara>>bit)&1
        for k in range(1,5):
            mejores = sorted(grados,reverse=True)[:k]
            exigir(4*sum(mejores) >= k*sum(grados), 'recorte de llegadas')
            cuentas += 1
    return cuentas


def direcciones():
    """Una consulta local con cinco impactos y un candidato sin impacto."""
    p, q, s = 101, 5009, 5011
    n = 104*p*q
    M = 1+(n-1)//p
    c = -352 % s
    rt = [(4967,0), (4969,8), (4973,5), (4993,68), (5003,32), (4943,44)]
    for w in [p,q,s]+[r for r,_ in rt]:
        exigir(all(w%j for j in range(2,isqrt(w)+1)), 'primo local', w)
    exigir(len(rt)*16*q <= M and len({t for _,t in rt})==len(rt), 'cupo')
    coef = []
    caminos = []
    for r, t in rt:
        x = 1+p*q*t
        u = (c-q*t)*pow(r,-1,s)%s
        H = s*r//(8*M)
        coef.append((u,H))
        d = (u+s//2)%s-s//2
        y = x+p*r*d
        exigir(0 < x <= n and r < min(q,s) and (y-1-p*c)%s==0, 'congruencia')
        if 1 <= y <= n:
            caminos.append((r,t,x,y,d))
            exigir(4*H*abs(d) <= s, 'arco')
    exigir([d for _,_,_,_,d in caminos]==[8,8,9,12,36], 'desplazamientos', caminos)
    exigir(len({y for _,_,_,y,_ in caminos})==len(caminos), 'llegadas')
    vetos = 0
    for r,t,x,y,d in caminos:
        for R,T,X,Y,D in caminos:
            exigir((X-x) == p*q*(T-t) and (Y-y)%(p*s)==0, 'sitios')
            for delta in range(-40,41):
                for b in (0,d*r% s,(D-delta)*R % s):
                    recta = (q*T+delta*R-c+b)%s==0
                    exigir(recta == (((D-delta)*R-b)%s==0), 'recta')
                    exigir(recta == (((T-t)*q+delta*R-d*r+b)%s==0), 'salto')
                    vetos += recta
    # Coeficientes exactos en Z[X]/(X^s-1). Se separa la frecuencia cero.
    factor = lcm(*(H for _,H in coef))
    energia = Counter()
    partes = Counter()
    lejanos = Counter()
    for u,H in coef:
        obtener = Counter((a-b)*u%s for a in range(H) for b in range(H))
        triangular = Counter()
        for j in range(-H+1,H):
            triangular[j*u%s] += H-abs(j)
        exigir(obtener==triangular, 'triángulo')
    for j in range(1, max(H for _,H in coef)):
        col = Counter()
        for u,H in coef:
            col[j*u%s] += factor*max(H-j,0)//H
        for a,w in col.items():
            for b,v in col.items():
                energia[(a-b)%s] += w*v
    for u,H in coef:
        for v,L in coef:
            cerca = min((u-v)%s,(v-u)%s)<=1
            C = partes if cerca else lejanos
            for j in range(1,min(H,L)):
                C[j*(u-v)%s] += (H-j)*(L-j)*factor**2//(H*L)
    exigir(energia==partes+lejanos and partes and lejanos, 'energía')
    return vetos, sum(partes.values()), sum(lejanos.values()), len(energia)


def nucleo_real():
    """Reconstruye todos los coeficientes sin evaluar ningún coseno."""
    total = 0
    for H in range(2,35):
        for L in range(2,35):
            M = min(H,L)
            # Se multiplica la sucesión por H*L.
            a = [(H-j)*(L-j) for j in range(M+1)] + [0]
            c = [0]+[a[j-1]-2*a[j]+a[j+1] for j in range(1,M+1)]
            exigir(min(c)>=0 and M*sum(c)<=2*H*L, 'convexidad', H,L)
            for k in range(M+1):
                exigir(sum((j-k)*c[j] for j in range(k+1,M+1))==a[k],
                       'descomposición', H,L,k)
                total += 1
    return total


def criba(a,b):
    """Primos del intervalo [a,b] cuando a>sqrt(b)."""
    exigir(a > isqrt(b), 'criba')
    v = bytearray(b-a+1)
    for i in range(2,isqrt(b)+1):
        m = (-a)%i
        v[m::i] = b'\x01'*((b-a-m)//i+1)
    return [a+i for i,t in enumerate(v) if not t]


def raiz(x,d):
    a = 1
    while (2*a)**d <= x:
        a *= 2
    b = 2*a
    while b-a>1:
        c = (a+b)//2
        if c**d <= x:
            a = c
        else:
            b = c
    return a


def aproximar(w, a, k, b):
    """Busca e positivo con 1<=e<=k y 1<=a*e mod w<=b por Euclides."""
    v, c, e = w, 0, 1
    while a and abs(e)<=k:
        if e>0 and a<=b:
            return e,a
        h = v//a
        v,a = a,v-a*h
        c,e = e,c-e*h
    return None


def choque():
    """Una clase por primo. Por defecto todos los libres pasan por cero."""
    n = 10**19
    p,p2,r,r2,s = 9880177,9880183,9988339,10071233,10245007
    exigir(p in criba(p,p2) and p2 in criba(p,p2), 'filas primas')
    exigir(p**10000 > n**3679 and p2**10000 <= n**3682 and
           s**1000 <= n**369, 'bandas')
    M, M2 = 1+(n-1)//p, 1+(n-1)//p2
    L, U = raiz(M**583,1000), raiz(M**59,100)
    v = criba(raiz(M2**583,1000)+1,U)
    exigir(v[0]>L and v[-1]<=raiz(M2**59,100), 'dos franjas distintas')
    exigir(r in v and r2 in v and s in v and p2<v[0], 'auxiliares')
    bloque = 2**23
    exigir(bloque<p<p2<r<r2<s<2*bloque, 'bloque')
    N,N2 = p*r,p2*r2
    Y,Y2 = 1+N,1+N2
    exigir(N2-N==79948*s and N2<p*s and N2<p2*s, 'casilla')
    K,K2 = (n-1)//N,(n-1)//N2
    T,T2 = (n-Y)//(p*s),(n-Y2)//(p2*s)
    f = M//(16*s)
    exigir(0<f==M2//(16*s), 'cupos')
    C = {r:1,r2:1,s:Y}
    i1,i2 = {0},{0}
    ult = -1
    for pos,w in enumerate(v):
        if w in (r,r2):
            exigir(16*w*pos <= M2, 'compra inicial')
            continue
        if len(i1) > f:
            break
        exigir(w<s and 16*w*pos <= M2 and p*v[0]**2>n, 'compra', w, pos)
        # 79948+i'*p2 = i*p (mod w). Se desplaza el inicio según w.
        inv = pow(p2,-1,w)
        a,b = p*inv%w,-79948*inv%w
        i = w*127%T
        j = (b+a*i)%w
        for _ in range(1600):
            i += 1
            if i>T:
                break
            j = (j+a)%w
            if j<=T2 and j not in i2 and i not in i1:
                i1.add(i)
                i2.add(j)
                C[w] = Y+i*p*s
                exigir((C[w]-Y2-j*p2*s)%w==0, 'testigo común')
                ult = pos
                break
    exigir(len(i1)==len(i2)==f+1 and v[ult]>r2, 'rechazos')
    posteriores = 0
    for w in v:
        if w<=s:
            continue
        par = aproximar(w,(N*pow(N2,-1,w))%w,K,K2)
        if par:
            i,j = par
            exigir((i*N-j*N2)%w==0, 'posteriores')
            C[w] = 1+i*N
            posteriores += 1
    # Fuera de la franja, sumamos hasta tres divisores de x y las dos filas.
    # n^.3683394/2>10^5, con (10^5)^4>n. La sexta unidad es el visitante fijo.
    exigir(n**36 > (2*10**5)**100 and (10**5)**4 > n, 'divisores fuera')
    exigir((2*v[0])**100>n**37 and v[-1]**100<2**100*n**37, 'R0')
    resultado = []
    for x,A in ((1,N),(1,N2),(Y,p*s),(Y2,p2*s)):
        H = [0]*(1+(n-x)//A)
        mn = 0
        primero = []
        exigir(v[0] > len(H), 'unicidad')
        for w in v:
            z = C.get(w,0)
            if A%w==0:
                exigir(x%w==z%w, 'sitio inicial')
                continue
            i = (z-x)*pow(A,-1,w)%w
            if i<len(H):
                H[i] += 1
                mn += 1
                if i==0 and w<s:
                    primero.append(w)
        exigir((max(H)+6)**100<n**19, 'centro pesado')
        if x==1:
            aux,masa = (r,M) if A==N else (r2,M2)
            # log(n)<57 y (n/bloque)^.59>v[-1].
            exigir(masa < mn*aux and 57*mn**2*bloque**2 < n*v[-1], 'cortes')
        else:
            exigir(primero==[r if x==Y else r2], 'testigo del primer sitio')
        resultado.append((mn,max(H)))
    a,b = 1+7*N, 1+2*N2
    d,d2 = (Y-a)//N,(Y2-b)//N2
    exigir((d,d2)==(-6,-1) and (a-b-(d2-d)*N2)%s==0, 'orígenes')
    exigir((a*a-(b+5*N2)**2)%s==0, 'cuadrática')
    return len(v), f, ult, posteriores, tuple(resultado)


def principal():
    exigir(sys.argv[1:] in ([],['--self-test']), 'argumento')
    casos = extremos(len(sys.argv)>1)
    print('CONTROL_OK', casos, entradas(), potencias(), direcciones(), nucleo_real(), choque())


if __name__ == '__main__':
    principal()
