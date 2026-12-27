"""Barrido numerico independiente de la ganancia G(u,x) de una franja normalizada
[u,360] con altura x>=1000, y de configuraciones de dos franjas."""
import numpy as np
from math import log
from comprobacion_independiente import niveles, cum

K = 2304
def G_tabla(u, xs, jmax=10):
    lam = log(360.0/u)
    h, dens = niveles(u, K, jmax=jmax)
    out = []
    for x in xs:
        tot, fact = 1.0-lam, 1.0
        for j in range(2, jmax+1):
            fact *= j
            tot += (-1)**j*cum(dens[j-1], h, x)/fact
        out.append(1.0-np.exp(lam)*tot)
    return np.array(out)

xs = [1000.0+5*i for i in range(101)]          # 1000..1500
us = list(range(180, 360, 1))
tab = {u: G_tabla(float(u), xs) for u in us}
Gfull = tab[180][0]
print("G franja completa (u=180,x=1000) =", Gfull)
best = max(((tab[u][i], u, xs[i]) for u in us for i in range(len(xs))))
print("maximo del barrido:", best)
# monotonias del parrafo 2
print("\nsigno de dG/dx para u<=195, x en [1000,1060]:")
for u in (180, 185, 190, 195):
    v = tab[u][:13]
    print("  u=%d  G(1000)=%.8f  G(1060)=%.8f  decreciente=%s" %
          (u, v[0], v[12], bool(np.all(np.diff(v) < 0))))
print("\nderivada en masa dG/dlambda en x=1000 (u=360 e^-lambda):")
for u in (180, 185, 190, 195):
    g = tab[u][0]
    du = 0.5
    g2 = G_tabla(u+du, [1000.0])[0]
    dlam = log(360.0/u)-log(360.0/(u+du))
    print("  u=%d  dG/dlambda ~ %.6f" % (u, (g-g2)/dlam))
# dos franjas disjuntas [u1,v1] y [u2,v2] dentro de [180,360], normalizadas
print("\ndos franjas: max de G1+G2 (altura optima para cada una)")
peor = 0.0
for c in range(185, 356, 5):            # corte interior
    for v1, u1, v2, u2 in [(c, 180, 360, c)]:
        n1, n2 = 360.0*u1/v1, 360.0*u2/v2
        g1 = max(G_tabla(n1, xs))
        g2 = max(G_tabla(n2, xs))
        if g1+g2 > peor:
            peor, arg = g1+g2, (u1, v1, u2, v2, g1, g2)
print("  maximo suma de ganancias:", peor, arg)
print("  G franja completa:", Gfull, " -> completa gana:", Gfull > peor)
