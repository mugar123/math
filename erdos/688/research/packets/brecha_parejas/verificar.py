"""B-229. Tres planes de reserva, márgenes y traslaciones en un intervalo pequeño."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import lzma
import math
import sys

W = 10**14
S = 10**24
C = Q(30980826, 10**8)
A = {19: Q('0.37075'), 48: Q('0.124461'), 50: Q('0.10847')}
LOG2 = Q('0.69314718056')


def check(test, *args):
    if not test:
        print("VIOLATION:", *args)
        raise SystemExit(10)


def log_bound(n):
    def series(v):
        z = (v-1)/(v+1)
        return 2*(sum(z**i/i for i in range(1, 49, 2)) + z**49/(49*(1-z*z)))
    h = n.bit_length()-1
    return h*series(Q(2)) + series(Q(n, 2**h))


def reserve(b, mutate=False):
    data = Path(__file__).with_name(f'reserva{b}.json.xz').read_bytes()
    check(len(data) <= 1200000, 'longitud')
    stream = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=16*1024**2)
    raw = stream.decompress(data, max_length=4000000)
    check(stream.eof and len(raw) < 4000000 and not stream.unused_data, 'envoltura')
    n, low, paths = json.loads(raw)
    check(type(n) is int and type(low) is int and n == (1920 if b == 50 else 960)
          and low == 1, 'dominio')
    diff = [0]*(n+1)
    mass = [0]*(n//2)
    terms = 0
    for idx, row in enumerate(paths):
        check(len(row) == 5 and all(type(i) is int for i in row), 'fila', idx)
        k, d, a, v, w = row
        check(low <= k < k+d <= n//2 and 0 < w <= W, 'rango', idx)
        check(0 <= a <= k and 0 <= a+v <= k+d, 'fase', idx)
        if mutate and not idx:
            w = W+1
        for i in range(k, k+d):
            mass[i] += w
        for j in range((n-1-a)//k+1):
            x = a+j*k
            r = v+j*d
            y = min(n, x+r)
            check(r != 0 and 0 <= y <= n, 'velocidad', idx, j)
            u = (S*w*d)//(2*W*abs(r))
            l, h = sorted((x, y))
            diff[l] += u
            diff[h] -= u
            diff[n-h] += u
            diff[n-l] -= u
            terms += 1
    check(max(mass) <= W, 'presupuesto de paso', b)
    target = math.ceil(S*(log_bound(n)-Q(b, 100)))
    slack = 0
    z = 0
    for jump in diff[:-1]:
        z += jump
        check(z >= 0, 'peso negativo')
        slack += max(0, target-z)
    check(z+diff[-1] == 0, 'suma de diferencias')
    check(Q(slack, n*S) < A[b], 'coste del plan', b)
    print('reserva', b, 'filas', len(paths), 'términos', terms,
          'coste máximo por 10^9', math.ceil(Q(slack, n*S)*10**9))


def bounds():
    lower_e = sum(Q(1, math.factorial(i)) for i in range(19))
    check(log_bound(2) < LOG2, 'logaritmo')
    check(C**2 < (1-LOG2)**2*3*lower_e/8, 'constante')
    # id de plan, t, masa de referencia, mínimo, potencia del déficit
    cases = [(0,'0.645','0.5','0.161206',2),
             (0,'0.346','0.268641','0.0465',2),
             (48,'1','0.5','0.1896',2),
             (50,'0.97','0.5','0.18996',2),
             (19,'2.86','0.5','0.13137',2),
             (19,'2.86','0.537282','0.238',2),
             (48,'0.857','0.5','0.21439',3),
             (50,'0.822','0.5','0.21467',3),
             (19,'2.29','0.5','0.16884',3),
             (19,'2.29','0.537282','0.25421',3),
             (0,'0.417','0.268641','0.07475',3)]
    for tag, rate, mass, floor, power in cases:
        b = Q(tag, 100) if tag else LOG2
        t = Q(rate)
        a = A.get(tag, Q(0))
        cost = (t*b)**2/(4*C) if power == 2 else 4*(t*b)**3/(27*C**2)
        check(t*(Q(mass)-a)-cost > Q(floor), 'margen', tag, rate, mass)
    check(Q('.13137')+Q('2.86')*Q('.037282') > Q('.23799'), 'precio total')
    check(Q('.18996')+Q('.97')*Q('.0035738') > Q('.19342'), 'precio corto')
    check(Q('.16884')+Q('2.29')*Q('.037282') > Q('.25421'), 'refuerzo total')
    check(Q('.21467')+Q('.822')*Q('.0035738') > Q('.21760'), 'refuerzo corto')
    print('márgenes contrastados', len(cases))


def translations():
    # n=12, clases bajas 3 y 5, superiores 7 y 11. Para (9) tomamos
    # todas las clases bajas en el exceso. Los pesos están en tercios.
    n, h = 12, 4
    low, high = (3, 5), (7, 11)
    I = range(n)
    total = pairs = cuts = 0
    for residues in product(*map(range, low+high)):
        a = dict(zip(low+high, residues))
        deg = [sum(i % p == a[p] for p in low) for i in I]
        rows = [tuple(p for p in high if i % p == a[p]) if not deg[i] else () for i in I]
        for owners in product(*(v or (0,) for v in rows)):
            total += 1
            g = [max(0, d-1) for d in deg]
            holes = [int(not d and not o) for d, o in zip(deg, owners)]
            e = [3*v for v in holes]
            upper = {}
            for p in high:
                u = [i for i in I if owners[i] == p]
                check(len(u) <= 2, 'fibra')
                if len(u) == 2:
                    pairs += 1
                    check(u[1]-u[0] == p, 'diferencia')
                    e[u[1]] += 2
                upper[p] = u
            initial = sum(e)
            payload = [0]*n
            need = [0]*n
            lost = [0]*n
            for j in range(h):
                for i in I:
                    payload[i] += 3*sum((i-j) % p == a[p] for p in low)
                    need[i] += 3*(1+(g[i-j] if i >= j else 0))
                    lost[i] += e[i-j] if i >= j else 3
                for p, u in upper.items():
                    for keep, weight in ((1, 2), (2, 1)):
                        v = [i+j for i in u[:keep] if i+j < n]
                        if len(v) == 1 and len(u) == 2 and keep == 2:
                            cuts += 1
                        if len(v) == 2:
                            check(v[1]-v[0] == p and len(u) == 2, 'nueva diferencia')
                        for i in (v or [0]):
                            payload[i] += weight
            check(all(x+z >= y for x, y, z in zip(payload, need, lost)), 'traslación')
            check(sum(lost) <= h*initial+3*h*(h-1)//2, 'borde')
    check(total > 1155 and pairs > 0 and cuts > 0, 'cobertura del ensayo')
    print('repartos', total, 'parejas', pairs, 'recortes', cuts)


if __name__ == '__main__':
    args = sys.argv[1:]
    check(args in ([], ['--self-test']), 'opciones')
    for b in A:
        reserve(b, bool(args))
    bounds()
    translations()
    print('CONTROL_OK')
