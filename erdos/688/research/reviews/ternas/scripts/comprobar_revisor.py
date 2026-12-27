"""Comprobaciones propias del revisor R61 (independientes de verificar.py). Aritmética exacta."""
import random, sys
from fractions import Fraction
from math import gcd, prod

def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg); raise SystemExit(10)

def primes_upto(N):
    s = bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]

rng = random.Random(61)
PR = [p for p in primes_upto(5000) if p > 50]

# (a) §2: identidad del punto fijo. Para y_i=y_0+qPH h_i/g el cociente (HPx_i-gpy_i)/(HP-gp)
# no depende de i y c-x_i=-gp(y_i-x_i)/b, c-y_i=HP(x_i-y_i)/b.
for _ in range(20000):
    p,q,P = rng.sample(PR,3)
    g = rng.randint(1,5); h1,h2 = g*rng.randint(-40,40), g*rng.randint(-40,40)
    if h1==0 or h2==0 or h1==h2: continue
    H = rng.choice([k for k in range(-6,7) if k]); b = H*P-g*p
    if b == 0: continue
    x0, y0 = rng.randint(-10**6,10**6), rng.randint(-10**6,10**6)
    xs = [x0+p*q*h for h in (0,h1,h2)]
    ys = [y0+q*P*H*h//g for h in (0,h1,h2)]
    cs = {Fraction(H*P*x-g*p*y,b) for x,y in zip(xs,ys)}
    check(len(cs)==1, "centro depende de i")
    c = cs.pop()
    for x,y in zip(xs,ys):
        check(c-x == Fraction(-g*p*(y-x),b) and c-y == Fraction(H*P*(x-y),b), "identidad")

# (b) §6: con B potencia de 2, C impar, P≡p (mod B) y pqr | Bx-C, y es entero y By-C=(P/p)(Bx-C).
for _ in range(3000):
    B = 2**rng.randint(1,8); C = 2*rng.randint(0,10**7)+1
    p,q,r = rng.sample(PR,3)
    a = rng.choice([k for k in range(-50,51) if k])
    if (C + p*q*r*a) % B: 
        # elegir a en la clase adecuada
        inv = pow(p*q*r,-1,B); a = ((-C)*inv) % B + B*rng.randint(-3,3)
        if a == 0: continue
    check((C+p*q*r*a) % B == 0, "clase")
    x = (C+p*q*r*a)//B
    cands = [P for P in PR if P != p and P % B == p % B]
    if not cands: continue
    P = rng.choice(cands)
    num = (P-p)*(B*x-C)
    check(num % (p*B) == 0, "y no entero")
    y = x + num//(p*B)
    check((B*y-C)*p == P*(B*x-C), "By-C")
    check(all((B*y-C) % t == 0 for t in (P,q,r)), "etiquetas de y")

# (c) §5: R(A,B)=(B/phi(B))·#{j<=A:(j,B)=1}/A. Acotado para A>=(log n)^2 aunque B sea primorial grande;
# para A pequeño llega a B/phi(B) (por eso el rango pequeño se trata aparte).
def phi_ratio_and_count(Bprimes, A):
    ratio = Fraction(1)
    for t in Bprimes: ratio *= Fraction(t,t-1)
    cnt = sum(1 for j in range(1,A+1) if all(j % t for t in Bprimes))
    return ratio*cnt/A, ratio
worst = 0
for k in (5,10,20,40,80,160):
    Bp = primes_upto(10**4)[:k]
    for A in (2000, 20000, 100000):
        R, ratio = phi_ratio_and_count(Bp, A)
        worst = max(worst, float(R))
check(worst < 3, f"R acotado {worst}")
R1, ratio = phi_ratio_and_count(primes_upto(10**4)[:160], 1)
check(R1 == ratio, "A=1")

# (d) márgenes recalculados desde cero (milésimas).
u,v = 369,370
F_glob = 1000
Pcount = F_glob - 2*u          # y en progresión mod q r_i dentro de [1,n]: n^{.262}
Uinf = 997 - 2*v - 1           # T n^{-.001}/K
Usup = F_glob - 2*u            # U <= T <= n^{.262}
H_g = 4                        # n^{.003}·n^{.0005} redondeado
L = 20
summ = Usup + Pcount + H_g - L # exponente de U·(cargo) relativo: Σm_c << U n^{.246}
check(Pcount + H_g - L == 246, "Σm_c")
check(2*132 + 246 < 2*Uinf, "pequeños")           # U n^{.510} = o(U^3)
check(Usup < 2*132, "intermedios")                 # U n^{-.264} -> 0
bmax = v + 2                                       # |b| << n^{.372}
check(5*u > 1000 + 2*bmax, "coincidencia de centros")
Bmax, Cmax = bmax - L, 1000 + bmax - L             # (1)
check(5*u > Cmax + Bmax, "a lo sumo cuatro etiquetas comunes")
check(4*u > Cmax, "a lo sumo tres aciertos de un centro en x no excepcional")
check(2*(Uinf) > v, "muchos r por centro grande")
amax = Cmax - 3*u
check(amax == 245 and 1000 - 2*v - amax == 15 and u - Bmax == 17, "criba")
check(4*2 < 15, "error z^4 con z=n^{.002}")
if "--self-test" in sys.argv:
    # Negativo plantado: cuatro primos no bastan para separar dos centros de altura (1).
    check(4*u > Cmax + Bmax, "negativo: cuatro etiquetas no separan centros")
print("REVISOR_OK")
