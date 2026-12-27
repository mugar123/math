"""Comprobacion del nucleo analitico del parrafo 4: P(sigma), theta_sigma, sigma(m)."""
import numpy as np
from math import log, pi, exp
from scipy.optimize import brentq

def F(sigma, theta, r=0.5, N=400001):
    t = np.linspace(r, 1.0, N)
    y = np.exp(sigma*t)*np.maximum(-np.cos(theta*t), 0.0)/t
    return np.trapezoid(y, t)

def P(sigma, r=0.5):
    th = np.linspace(0.5, 8.0, 3001)
    v = [F(sigma, x, r) for x in th]
    i = int(np.argmax(v))
    lo, hi = th[max(i-1,0)], th[min(i+1,len(th)-1)]
    for _ in range(60):
        a = lo+(hi-lo)/3; b = hi-(hi-lo)/3
        if F(sigma,a,r) < F(sigma,b,r): lo = a
        else: hi = b
    th_s = (lo+hi)/2
    return F(sigma, th_s, r), th_s

print(" sigma   theta_s   pi+pi/sigma    P(sigma)       A(sigma)   deficit*sigma^2  (pi^2/2=%.4f)" % (pi*pi/2))
for sigma in (10., 20., 40., 80., 160.):
    p, th = P(sigma)
    t = np.linspace(0.5,1.0,400001)
    A = np.trapezoid(np.exp(sigma*t)/t, t)
    print("%6.0f  %.6f   %.6f   %12.4e  %12.4e   %8.5f" %
          (sigma, th, pi+pi/sigma, p, A, (1-p/A)*sigma**2))
print()
print("  m        sigma(P'=m)   log m+log log m")
for m in (1e3, 1e6, 1e12, 1e30):
    f = lambda s: (P(s)[0+0] if False else 0)
    def Pp(s, h=1e-3):
        return (P(s+h)[0]-P(s-h)[0])/(2*h)
    s = brentq(lambda s: log(Pp(s))-log(m), 2.0, 200.0, xtol=1e-9)
    print("%8.0e   %10.5f   %10.5f" % (m, s, log(m)+log(log(m))))
