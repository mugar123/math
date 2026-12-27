"""Controles independientes del revisor R82 (exactos, deterministas)."""
import random, math, sys
from fractions import Fraction as F
rng = random.Random(82)
def primes(a, b):
    return [x for x in range(max(2,a), b) if all(x % y for y in range(2, int(x**.5)+1))]
def fail(c):
    print("VIOLATION", c); sys.exit(10)
plant = "--self-test" in sys.argv
# 1. Lema de aristas E <= N log2 N con primos en [S,2S) y pasos arbitrarios grandes
for _ in range(300):
    S = rng.randint(2, 12); P = primes(S, 2*S)
    D = {rng.choice([rng.randint(1, 50), rng.randint(1, 10**9), 2**rng.randint(0,20)*3**rng.randint(0,5)]) for _ in range(rng.randint(1, 25))}
    V = D | {d*s for d in D for s in P}
    E = sum((v*s in V) for v in V for s in P)
    N = len(V)
    bound = N*math.log2(N) if not plant else N
    if E > bound + 1e-9 or E < len(D)*len(P): fail(("aristas", D, S))
# 2. Acarreo f(x+th)-f(x)-t f(h) en [0,t] mod p con phi racional arbitrario
for _ in range(20000):
    p = rng.choice(primes(3, 60)); phi = F(rng.randint(0, 997), 997)
    f = lambda z: math.floor(p*(phi*z % 1)) % p
    x = rng.randint(-10**6, 10**6); h = rng.randint(1, 10**6); t = rng.randint(0, p-1)
    e = (f(x+t*h) - f(x) - t*f(h)) % p
    if e > t: fail(("acarreo", p, phi, x, h, t))
# 3. Etiquetado: clase r a distancia <=2 celdas de la inicial; <=6 etiquetas por celda
for _ in range(400):
    S = rng.randint(2, 15); s = rng.choice(primes(S, 2*S) or [0])
    if not s: continue
    K = rng.randint(s, 6*s); a = rng.randint(1, s-1)
    th_d = F(a, s) + F(rng.randint(-1000, 1000), 1000*s*K)
    x0 = F(rng.randint(0, 10**6), 10**6)
    cell = lambda t: math.floor(((x0 + t*th_d) % 1)*S)
    init = {}
    for r in range(s):
        init.setdefault(cell(r), []).append(r)
        for t in range(r, K, s):
            dcyc = min((cell(t)-cell(r)) % S, (cell(r)-cell(t)) % S)
            if dcyc > 2: fail(("ventana", S, s, K))
    if max(len(v) for v in init.values()) > (6 if not plant else 1): fail(("etiquetas", S, s))
# 4. Dilatación voraz: Sigma con |Sigma|>=(p-1)/8 cubre (Z/p)* con O(log p) unidades
for p in primes(50, 400):
    Sig = set(rng.sample(range(1, p), (p-1)//8 + 1)); M = set(range(1, p)) - Sig; it = 0
    while M:
        mu = max(range(1, p), key=lambda m: len({m*x % p for x in Sig} & M))
        new = {mu*x % p for x in Sig} & M
        if 8*len(new) < len(M) - 0: fail(("voraz", p))
        M -= new; it += 1
    if it > 8*math.log(p) + 2: fail(("iteraciones", p, it))
print("CONTROL_REVISOR_OK")
