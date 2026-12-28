"""Verificación entera del argumento de compresión, sin redondeos."""
from itertools import combinations, product
from random import Random

def histograma(n, E, r, U):
    a = [0] * n
    for w in U:
        for x in range(n):
            if (w >> x) & 1 and w ^ (1 << x) in U:
                a[((w ^ r[x]) & ~E[x]).bit_count()] += 1
    return a

def ensayo(n, E, r, U):
    h = histograma(n, E, r, U)
    acum = 0
    for s, m in enumerate(h):
        acum += m
        assert acum <= (2*s+1)*len(U)
        if s == 0:
            assert acum <= max(0,len(U)-1)
    for p,q in ((1,4),(1,2),(4,5)):
        assert (q-p) * sum(m*p**i*q**(n-1-i) for i,m in enumerate(h)) <= q**n*len(U)
    for j in range(n):
        U1 = {w if w & ~(1<<j) in U else w & ~(1<<j) for w in U}
        assert len(U1) == len(U)
        r = [a & ~(1<<j) for a in r]
        h1 = histograma(n,E,r,U1)
        for k in range(n):
            assert sum(h1[:k+1]) >= sum(h[:k+1])
        U,h=U1,h1

def perfiles(n, estados):
    E = [1<<x for x in range(n)]
    for (x,y),b in zip(combinations(range(n),2), estados):
        if b == 1: E[x] |= 1<<y
        if b == 2: E[y] |= 1<<x
    return E

n = 3
total = 0
for estados in product(range(3),repeat=3):
    E=perfiles(n,estados)
    opciones=[[a for a in range(1<<n) if not a & z] for z in E]
    for r in product(*opciones):
        for mascara in range(1<<(1<<n)):
            ensayo(n,E,r,{i for i in range(1<<n) if (mascara>>i)&1})
            total+=1
print("Dimensión 3, todas las configuraciones y subconjuntos:",total)
rng=Random(810)
for n in range(4,9):
    for _ in range(150):
        E=perfiles(n,(rng.randrange(3) for _ in range(n*n)))
        r=[rng.randrange(1<<n) for x in range(n)]
        ensayo(n,E,r,{i for i in range(1<<n) if rng.getrandbits(1)})
print("Dimensiones 4 a 8, 750 casos con semilla 810. Todas las pruebas pasaron.")
