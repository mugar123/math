"""Recomputo independiente de B-141 con cuadratura trapezoidal + Richardson.
Metodo distinto al del paquete (que usa masas agrupadas con redondeo exterior)."""
import numpy as np
from math import log, exp

def niveles(u, K, vmax=360.0, Tmax=1800.0, jmax=5):
    """Densidades de nu^{*j} en malla h=180/K; devuelve (h, lista de arrays)."""
    h = 180.0/K
    M = int(round(Tmax/h))
    g = np.zeros(M+1)
    i0, i1 = int(round(u/h)), int(round(vmax/h))
    idx = np.arange(i0, i1+1)
    g[i0:i1+1] = 1.0/(idx*h)
    g[i0] *= 0.5; g[i1] *= 0.5          # trapecio en los extremos de la banda
    n = 1
    while n < 2*(M+1): n *= 2
    G = np.fft.rfft(g, n)
    out = []
    cur = G.copy()
    for j in range(1, jmax+1):
        dens = np.fft.irfft(cur, n)[:M+1]*(h**(j-1))
        out.append(dens)
        cur = cur*G
    return h, out

def cum(dens, h, x):
    """Integral trapezoidal de 0 a x (x multiplo de h)."""
    k = int(round(x/h))
    w = np.ones(k+1); w[0] = w[k] = 0.5
    return float(np.dot(dens[:k+1], w)*h)

def D_de(u, x, Ks=(2304, 4608, 9216)):
    """D(x) = sum_j (-1)^j M_j([0,x]) por Richardson en h^2."""
    lam = log(360.0/u)
    vals = []
    for K in Ks:
        h, dens = niveles(u, K)
        tot = 1.0 - lam
        fact = 1.0
        for j in range(2, 6):
            fact *= j
            tot += (-1)**j*cum(dens[j-1], h, x)/fact
        vals.append(tot)
    # Richardson: dos niveles sucesivos con razon 4 en h^2
    r1 = (4*vals[1]-vals[0])/3
    r2 = (4*vals[2]-vals[1])/3
    return vals, r1, r2, (4*r2-r1)/3

if __name__ == "__main__":
    # validacion de la cuadratura: masas totales exactas
    lam = log(2.0)
    h, dens = niveles(180.0, 4608)
    for j in (2,3,4,5):
        f = 1
        for q in range(2,j+1): f *= q
        print("masa total nivel", j, cum(dens[j-1],h,1800.0)/f, lam**j/f)
    vals, r1, r2, r3 = D_de(180.0, 1000.0)
    print("D(1000) brutos", vals)
    print("D(1000) Richardson", r1, r2, r3)
    print("intervalo del paquete 0.4954583299509009 .. 0.49545882352845877")
    s = r3
    phi = lambda s: 1/s-1+log(s)
    print("Phi(s*) =", phi(s), " paquete 0.3160601667647543 .. 0.3160611812308364")
    # referencia de nivel entero k=4
    l = log(4/3.)
    P3 = 1-l+l*l/2-l**3/6
    print("referencia s =", 2/3.*P3, "Phi =", phi(2/3.*P3), " paquete 0.30721264886436267")
    print("UR 1-log2 =", 1-log(2.0), "Phi(1/2) =", phi(0.5))
