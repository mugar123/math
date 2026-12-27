"""Recomprobación independiente del certificado B-107 (revisor). Decimal de 80 cifras,
semántica comprobada por muestreo directo de progresiones."""
import json, lzma, sys, random
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
getcontext().prec = 80
raw = lzma.open(sys.argv[1]).read()
N, L, rows, res = json.loads(raw)
W = 10**14
print('N', N, 'L', L, 'filas', len(rows), 'reserva', len(res))
# 1) Estructura y masa temporal
mass = [0]*N
for k,d,a,b,w in rows:
    assert L <= k and d >= 1 and k+d <= N and 0 < w <= W
    assert 0 <= a <= k and 0 <= a+b <= k+d
    for i in range(k,k+d): mass[i] += w
assert max(mass) <= W and min(mass[L:]) >= 0
R = W*(N-L) - sum(mass)
print('R', R, 'suma reserva', sum(res), 'celdas con masa < W', sum(1 for i in range(L,N) if mass[i] < W))
assert sum(res) <= R and all(r >= 0 for r in res) and len(res) == N//2
# 2) Densidad con Decimal (sin redondeo a 1e-26), por velocidad agrupada
from collections import defaultdict
byv = defaultdict(lambda: [0]*(N+1))
for k,d,a,b,w in rows:
    j = 0
    while a + j*k < N:
        x = a + j*k; v = b + j*d
        assert v != 0
        y = min(N, x+v); assert y >= 0
        lo, hi = min(x,y), max(x,y)
        arr = byv[abs(v)]
        arr[lo] += w*d; arr[hi] -= w*d
        j += 1
dens = [D(0)]*N
for v, arr in byv.items():
    c = 0
    f = D(1)/(2*W*v)
    for i in range(N):
        c += arr[i]
        if c: dens[i] += c*f
fold = [dens[i] + dens[N-1-i] + D(res[min(i,N-1-i)])/(2*W) for i in range(N)]
Bmin = min(fold); imin = fold.index(Bmin)
print('densidad mínima', Bmin, 'en celda', imin)
ln = (D(N)/D(L)).ln()
print('log(N/L)', ln)
print('margen', Bmin - ln)
cert = D(770890216873219161000823227)/D(10**26)
print('B_cert <= Bmin:', cert <= Bmin, 'diferencia', Bmin - cert)
# 3) Semántica: muestreo directo de progresiones y compatibilidad con la definición
random.seed(1)
bad = 0
for k,d,a,b,w in random.sample(rows, 3000):
    for _ in range(5):
        s = Q(random.randint(1,999),1000)
        t = (k + d*s)/N
        x0 = (a + b*s)/N
        assert 0 <= x0 <= t <= 1
        terms = []
        j = 0
        while True:
            xj = (a + j*k + (b+j*d)*s)/N
            assert xj == x0 + j*t
            if a + j*k >= N or xj > 1: break
            terms.append(xj); j += 1
        # los términos omitidos tras el prefijo no pueden reaparecer (prefijo)
        for jj in range(j, j+3):
            xj = x0 + jj*t
            if a + jj*k < N and xj <= 1: bad += 1
        assert terms and all(0 <= z <= 1 for z in terms)
print('fallos de prefijo', bad)
# 4) Densidad por integración numérica de una fila concreta frente a la fórmula
k,d,a,b,w = rows[len(rows)//2]
M = 20000
hist = [0]*N
for i in range(M):
    s = Q(2*i+1, 2*M)
    j = 0
    while a + j*k < N:
        xj = a + j*k + (b+j*d)*s
        if xj > N: break
        hist[min(int(xj), N-1)] += 1
        j += 1
# densidad empírica en celdas (sin reflejo, sin factor 1/2): w/W * d/N * (1/M) * N por celda
emp = [h*w*d/(W*M) for h in hist]
form = [0.0]*N
j = 0
while a + j*k < N:
    x = a+j*k; v = b+j*d; y = min(N,x+v)
    for c in range(min(x,y), max(x,y)): form[c] += w*d/(W*abs(v))
    j += 1
err = max(abs(e-f) for e,f in zip(emp,form))
print('fila', [k,d,a,b,w], 'error máx histograma vs fórmula', err, 'escala', max(form))
