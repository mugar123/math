"""Control independiente de las masas M_j(z) y de r (R63)."""
from mpmath import mp, quad, log, mpf
mp.dps = 30
a = mpf(9)/25
def M(j, z):
    z = mpf(z); top = z/(2+mpf(1)/j)
    return quad(lambda u: log((z-(1+mpf(1)/j)*u)/u)/u, [a, top])
r = log(mpf(25)/9) - 1 + mpf(1)/50000
print("r", r)
for j, z in [(3, '0.967'), (3, '0.968'), (3, '0.980'), (2, '1')]:
    m = M(j, z)
    print(j, z, "M", m, "(M-r)/2", (m-r)/2)
m = M(3, '0.968')
print("coste reglas 1-2:", 2*mpf('1e-4')*m, "< 5e-6:", 2*mpf('1e-4')*m < mpf('5e-6'))
print("balance final:", (m-r)/2 - mpf('1e-4') - 2*mpf('1e-4')*m)
