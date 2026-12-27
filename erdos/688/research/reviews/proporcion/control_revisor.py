"""Controles independientes del revisor para B-126. Decisiones en aritmetica exacta."""
from fractions import Fraction as F
from math import isqrt, log, sqrt
import mpmath as mp

# --- 1. Cota parabolica E N_p <= M(p/D)/D * m, rango mayor que el del autor ---
def envelope(p, D):
    l = 1
    while l*(l+1)*p*p < D*D:
        l += 1
    return F(3*l*D*D-l*(l*l-1)*p*p, 2*D**3)

def primitive(a, D):
    return 3*a*a*D-2*a**3

bad = 0
cases = 0
for n in range(2, 41):
    for m in range(1, n):
        D = n-m
        w = [primitive(a+1,D)-primitive(a,D) for a in range(D)]
        assert sum(w) == D**3
        for p in range(2, n+1):
            b = envelope(p,D)*m
            for res in range(p):
                z = sum(wa*(((a+m-res)//p)-((a-res)//p)) for a,wa in enumerate(w))
                if not z <= b*D**3:
                    bad += 1; print('FALLO parabola', n,m,p,res)
                # cota inferior r*M(r) >= 1  (no comprobada por el autor)
            if not envelope(p,D)*p >= 1:
                bad += 1; print('FALLO rM(r)>=1', p, D)
            cases += 1
print('parabola y cola: casos', cases, 'fallos', bad)

# --- 2. Formula cerrada de C* frente a integracion directa de M ---
mp.mp.dps = 30
def M(r):
    return mp.mpf(3)/2*sum(max(0, 1-j*(j+1)*r*r) for j in range(0, 4000))
def Cstar_num(t):
    T = mp.mpf(t)-1
    return mp.quad(lambda x: M(x/T)/T, [1, mp.mpf(t)])
def Cstar_closed(t):
    T = mp.mpf(t)-1
    J = 0
    while (J+1)*(J+2) < T*T:
        J += 1
    s = mp.mpf(3)/2 + sum(1/mp.sqrt(j*(j+1)) for j in range(1, J+1))
    return s - 3*J/(2*T) + mp.mpf(J*(J+1)*(J+2))/(6*T**3)
for t in [1.5, 2, 3, 5, 10, 50, 200]:
    a, b = Cstar_num(t), Cstar_closed(t)
    print('C* t=%-5s numerica %.12f cerrada %.12f  log t+g-Delta %.6f' %
          (t, float(a), float(b), float(mp.log(t)+mp.euler-mp.mpf('0.39312'))))

# --- 3. Delta ---
D_ = mp.nsum(lambda j: 1/j - 1/mp.sqrt(j*(j+1)), [1, mp.inf]) - mp.mpf(1)/6
print('Delta =', mp.nstr(D_, 12), ' >0.39:', D_ > mp.mpf('0.39'))

# --- 4. Desarrollo cerca de uno: raiz de Phi(s)+ (1/2)sum|I_h|u^h = d ---
def Phi(s): return 1/s - 1 + mp.log(s)
def gain(u, d):
    t = 1+d; s = 1-u; tot = mp.mpf(0)
    for h in range(1, 4000):
        lo = max((1-d)/mp.mpf(h), t/mp.mpf(h+1)); hi = mp.mpf(1)/h
        if hi > lo: tot += (hi-lo)*u**h
    return tot/2
for d in [mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4'), mp.mpf('1e-6')]:
    f = lambda u: Phi(1-u) + gain(u, d) - d
    u = mp.findroot(f, mp.sqrt(2*d))
    s = 1-u
    approx = 1 - mp.sqrt(2*d) + mp.mpf(11)/6*d
    approx43 = 1 - mp.sqrt(2*d) + mp.mpf(4)/3*d
    print('d=%-8s s=%.12f  1-sqrt(2d)+11d/6=%.12f dif/d^{3/2}=%.4f | con 4/3 dif/d^{3/2}=%.4f'
          % (mp.nstr(d,3), float(s), float(approx), float((s-approx)/d**mp.mpf(1.5)),
             float((s-approx43)/d**mp.mpf(1.5))))

# --- 5. Test parabolico (5) y su asintotica en t ---
def gainpar(s, T):
    u = 1-s
    def f(x):
        h = int(mp.floor(1/x)); B = M(x/T)/T
        return u**h * max(0, 1+h-B)
    return mp.quad(f, [mp.mpf(1)/60] + [mp.mpf(1)/j for j in range(59, 0, -1)])
def cost_trunc(t):
    T = mp.mpf(t)-1
    return mp.quad(lambda x: min(1, M(x/T)/T), [1, mp.mpf(t)])
for t in [10, 100, 1000, 10000]:
    g = lambda s: Phi(s) + gainpar(s, mp.mpf(t)-1) - cost_trunc(t)
    s = mp.findroot(g, 1/(mp.log(t)+mp.log(mp.log(t))+1-mp.mpf('0.393')))
    pred = 1/(mp.log(t)+mp.log(mp.log(t))+1-D_)
    print('t=%-6s s_test=%.8f  prediccion=%.8f  1/s=%.6f  log t+loglog t+1-Delta=%.6f'
          % (t, float(s), float(pred), float(1/s),
             float(mp.log(t)+mp.log(mp.log(t))+1-D_)))

# --- 6. Test de bloques (3) con k=floor(t) ---
def gaink(s, k):
    u = 1-s
    def f(x):
        h = int(mp.floor(1/x)); fr = 1/x - h
        return u**h*(1 - mp.ceil(k*fr)/k)
    return mp.quad(f, [mp.mpf(1)/60] + [mp.mpf(1)/j for j in range(59, 0, -1)])
for t in [10, 100, 1000]:
    k = int(t); Ck = sum(mp.mpf(1)/j for j in range(1,k)) + (t-k)/mp.mpf(k)
    g = lambda s: Phi(s) + gaink(s, k) - Ck
    s = mp.findroot(g, 1/(mp.log(t)+mp.log(mp.log(t))+1))
    print('t=%-6s bloques 1/s=%.6f  log t+loglog t+1=%.6f  (+gamma=%.6f)'
          % (t, float(1/s), float(mp.log(t)+mp.log(mp.log(t))+1),
             float(mp.log(t)+mp.log(mp.log(t))+1+mp.euler)))
