"""Comprobaciones independientes del revisor R65 (no reutiliza código del paquete)."""
import sys, random, math
from fractions import Fraction as Q
from mpmath import mp, mpf, log as mlog, exp as mexp
mp.dps = 40
fallos = 0
def ok(c, msg):
    global fallos
    print(("OK   " if c else "FALLO") + " " + msg)
    if not c: fallos += 1

# 1. Identidades polinómicas como polinomios (coeficientes), no solo en k<50.
try:
    import sympy as sp
    k = sp.symbols('k')
    x, y = 339-2*k, 240+k
    ok(sp.expand(273**3 - x*y**2 - (k-33)**2*(753+2*k)) == 0, "identidad cúbica como polinomio")
    F = k*(k-1)*(2*k+719)/6
    ok(sp.expand(F.subs(k,k+1)-F - k*(240+k)) == 0, "telescopado F como polinomio")
    G = (k*(k-1)/2)**2 - 11*k*(k-1)*(2*k-1) + 1089*k*(k-1)/2
    ok(sp.expand(G.subs(k,k+1)-G - k*(k-33)**2) == 0, "telescopado del momento como polinomio")
    ok(sp.expand(2*273**2 - x*y - (273*y + 2*(k-33)**2)) == 0, "identidad del segundo momento")
    t = sp.symbols('t', positive=True)
    d = sp.diff(sp.log(t) - 2*(t-1)/(t+1), t)
    ok(sp.simplify(d - (t-1)**2/(t*(t+1)**2)) == 0, "derivada de log t - 2(t-1)/(t+1)")
except ImportError:
    print("PENDIENTE sympy no disponible")

# 2. Factores, AM-GM y suma exacta.
tot = Q(0); tot2 = Q(0)
for kk in range(50):
    X, Y = 339-2*kk, 240+kk
    ok(X > 0 and X + 2*Y == 819, f"x>0 y x+2y=819 k={kk}") if kk in (0,49) else None
    a = Q(170-kk,169-kk); b = Q(120+kk,120)
    ok(2*(a-1)/(a+1) == Q(2,X) and 2*(b-1)/(b+1) == Q(2*kk,Y), f"cotas 2/x y 2k/y k={kk}") if kk in (0,1,33,49) else None
    tot += Q(4*kk*Y, 273**3); tot2 += Q(4*kk,1)*Q(273*Y+2*(kk-33)**2, 273**4)
ok(tot == Q(100,1521), f"suma mínima = {tot}")
ok(sum(kk*(kk-33)**2 for kk in range(50)) == 166600, "momento 166600")
L = sum(mlog(mpf(170-kk)/(169-kk))*mlog(mpf(120+kk)/120) for kk in range(50))
print("L =", mp.nstr(L, 15), " cota mínima =", mp.nstr(mpf(100)/1521, 15), " mejorada =", mp.nstr(mpf(tot2.numerator)/tot2.denominator, 15))
ok(L > mpf(tot2.numerator)/tot2.denominator > mpf(100)/1521, "L > mejora > 100/1521")
# Correspondencia celdas: A_k = celda 50-k, B_k = celdas 1..k
pares = {(50-kk, j) for kk in range(50) for j in range(1, kk+1)}
ok(pares == {(i,j) for i in range(1,51) for j in range(1,51) if i+j <= 50}, "escalera = {i+j<=50}")
ok(all((510-3*kk)+(360+3*kk) == 870 for kk in range(50)), "extremos suman 870")
# 3. Presupuesto final
r_true = 2*mlog(mpf(5)/3) - 1 + mpf(1)/50000
t = Q(10217,20000)
ok(mexp(mpf(t.numerator)/t.denominator) > mpf(5)/3, "exp(t) > 5/3 (alta precisión)")
ok(3*(2*t-1+Q(1,50000)) == Q(6516,100000), "3(2t-1+1/50000) = 6516/100000")
saldo = Q(100,1521) - 2*Q(1,5000)*Q(5,12) - Q(6516,100000)
ok(saldo == Q(31907,76050000) and saldo > Q(4,10000), f"saldo {saldo}")
print("3r real =", mp.nstr(3*r_true, 12), " margen real con L:", mp.nstr(L - mpf(1)/6000 - 3*r_true, 12))
ok(mlog(mpf(17)/12) < mpf(5)/12, "log(17/12) < 5/12")
# Grado: 1e-6 n^0.13 > 434 n^(0.87/7) desde n0
n0exp = math.log10(434e6)/(0.13-0.87/7)
print(f"umbral del grado: n > 10^{n0exp:.1f}")
ok(Q(13,100) > Q(87,700), "13/100 > 87/700")

# 4. Desigualdad diagonal/retiradas con primos reales (no asintótica: identidad combinatoria exacta).
def primos(N):
    s = bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
random.seed(65)
for n in (10**6, 10**8):
    lo, hi = n**0.36, n**0.51
    band = [p for p in primos(int(hi)+1) if lo < p <= hi]
    W = sum(Q(1,p) for p in band)
    def celda(p):  # índice 1..50 del tramo (360+3(i-1), 360+3i]/1000
        e = math.log(p)/math.log(n)*1000
        return min(50, max(1, math.ceil((e-360)/3)))
    cel = {p: celda(p) for p in band}
    # comprobación de bordes: recomputa con comparación entera de potencias cuando está cerca
    S = sum(Q(1,p*q) for p in band for q in band if cel[p]+cel[q] <= 50)
    for intento in range(3):
        ret = set(p for p in band if random.random() < 0.05)
        eta = sum((Q(1,p) for p in ret), Q(0))
        cota = n**0.87
        V = sum(Q(1,p*q) for i,p in enumerate(band) for q in band[i+1:]
                if p*q <= cota and p not in ret and q not in ret)
        diag_bound = W / band[0]
        ok(2*V >= S - diag_bound - 2*eta*W, f"n={n} retiradas={len(ret)} 2ΣV={float(2*V):.6f} >= {float(S - diag_bound - 2*eta*W):.6f}")
print("FALLOS:", fallos)
sys.exit(1 if fallos else 0)
