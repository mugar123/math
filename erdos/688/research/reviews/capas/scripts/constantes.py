# Recalculo independiente (mpmath, cuadratura) de las constantes de B-69.
from mpmath import mp, mpf, log, quad
mp.dps = 30
a = log(mpf(450)/360); b = log(mpf(500)/450)
r = log(mpf(25)/9) - 1 + mpf(1)/50000
E = (a*(a+b) - 2*r - b**2/2)/3
c = mpf(3*968)/7
P = lambda v: 3*(968-v)/4
F = quad(lambda v: log(v/P(v))/v, [c, 450])
D = E - F
def U(l):
    vmax = 968 - 4*mpf(l)/3   # P(v) > l  <=>  v < vmax
    part = quad(lambda v: log(P(v)/l)/v, [c, min(vmax, 450)]) if vmax > c else 0
    return log(c/l)**2/2 + part
Z = log(c/360)**3/6 + quad(lambda v: log(P(v)/360)**2/2/v, [c, 450])
print("E =", E); print("F =", F); print("D =", D, "> 0.00222133 ?", D > mpf('0.00222133'))
print("Z =", Z, "< 0.000981 ?", Z < mpf('0.000981'))
print("huecos =", mpf(1)/50000 + 3*(D-Z)/2)
for l, bd in [(400, '0.0002412'), (414, '0.0010031')]:
    u = U(l); rest = (D-u)/2 - mpf('1e-4')*(1+a**2)
    print("l", l, "U =", u, "resto =", rest, ">", bd, rest > mpf(bd))
a0 = log(mpf(414)/360)
print("triples:", (1-a0)*a0**3/6 - mpf('1e-4')*(1+a0**2), "redund:", a0**2/2)
# comprobacion de la cota 0.414*7/3 < 0.968
print("0.414*7/3 =", mpf('0.414')*7/3)
# masa sin la banda B (para ver el papel de B)
print("sin B: (a^2-2r)/3 - F =", (a**2-2*r)/3 - F)
# exponentes: M >= n^{0.1}; K^2 j <= n^{0.099}
