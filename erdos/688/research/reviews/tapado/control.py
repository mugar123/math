"""Revisión B-170. Pruebas aritméticas y de transmisión independientes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt, prod


def require(ok, *info):
    if not ok:
        print("VIOLATION:", *info)
        raise SystemExit(10)


def conditional(count):
    # Se interrumpe el bloque (10,20] con 23 y se altera el menú según el pasado.
    n, P = 72, 10
    order = (17, 23, 11, 19, 13)
    block = [p for p in order if p <= 2*P]
    for beta, base in ((Q(1, 4), 2), (Q(1, 576), 12)):
        # base = exp(ell); la segunda beta activa el tope de lambda.
        require(base**2 == min(1/beta, 2*n), "parámetro")
        tree = {(): Q(1)}
        for p in order:
            c = beta*n/p**2
            children = {}
            for past, prob in tree.items():
                choice = sum(map(len, past)) % 2
                for menu, w in (((), 1-c), ((choice,), c/2), ((0, 2), c/2)):
                    children[past+(menu,)] = prob*w
            tree = children
        require(sum(tree.values()) == 1, "probabilidad")
        count["historias"] += len(tree)
        for bits in product((False, True), repeat=len(block)):
            lists = {p: ({0} if b else {1, 2}) for p, b in zip(block, bits)}
            factors = {p: 1+Q((base-1)*P, p) for p in block}
            # Producto de las secantes que mayoran exp(ell P H_p/p).
            average = sum(w*prod(factors[p] for p, menu in zip(order, history)
                                 if p in lists and lists[p].intersection(menu))
                          for history, w in tree.items())
            bound = prod(1+(factors[p]-1)*beta*n*len(lists[p])/p**2 for p in block)
            require(1 < average <= bound, "listas prefijadas", bits)
            count["listas"] += 1


def primes(n):
    flags = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2, n+1) if flags[p]]


def transfer(count, mutate):
    n, D = 161, 322             # umbral t=3/D, grados en medios enteros
    I = set(range(1, n+1))
    blocks = [[p for p in primes(83) if P < p <= 2*P] for P in (13, 26, 52)]
    offered = ((17, 19), (29, 31), (53, 59))
    free = {23, 37, 41, 43, 47, 61, 67, 71, 73, 79, 83}
    all_primes = sum(blocks, [])
    require(min(all_primes)**2 > n and not free.intersection(sum(offered, ())), "banda")
    for mode in range(3):
        residue = {p: (1, p % 5 + 2, (p*p//13+5) % p)[mode] for p in all_primes}
        rows = {p: {x for x in I if x % p == residue[p]} for p in all_primes}
        R = {3, 7}
        for Y in (I, {x for x in I if x % 2}):
            F = {x: sum(x in rows[q] for q in free) for x in Y-R}
            f2 = {x: min(2*d, 3) for x, d in F.items()}
            for marks in product(*offered):
                end = set.union(*(rows[q] for q in marks))
                g2 = {x: d for x, d in f2.items() if mutate or x not in end}
                mean = sum(g2.values())                       # unidades 1/D
                m = mean-mean % 3
                W = variance = extra = Q()
                prefix = set()
                for block, q in zip(blocks, marks):
                    prefix |= rows[q]
                    for p in block:
                        # Se calcula y por incidencias de filas y Tg por posiciones.
                        y = [0]*p
                        for r in free-{p}:
                            for x in (rows[r] & Y)-R-prefix:
                                y[x % p] += 2*p
                        Tg = [0]*p
                        for x, d in g2.items():
                            Tg[x % p] += p*d
                        weight = Q(n, p**3)
                        if p in free:
                            extra += weight
                        for z, (a, c) in enumerate(zip(y, Tg)):
                            own = p in free and z == residue[p]
                            variance += weight*(c-mean)**2
                            # Se prueban los dos extremos del error de (8).
                            low = (a-m+6)*20*D < 3*(D+a)
                            high = (a-m+6)*20*D < -3*(D+a)
                            require(a >= m-9 or high, "valor bajo omitido", p, z)
                            if low:
                                W += weight
                                require(a < m-3, "consulta alta incluida")
                                if not own:
                                    require(c < mean-3, "g común sin tapar", p, z,
                                            "Tg", c, "media", mean, "t", 3)
                                count["propias"] += int(own and c >= mean-3)
                            if not own and c < mean-12 and not low:
                                count["sin_recíproco"] += 1
                            count["consultas"] += 1
                require(W <= variance/9 + extra, "suma de (9)")
                count["sumas"] += 1
            recursion(count, I, Y, F, rows, offered)
    require(min(count["propias"], count["sin_recíproco"]) > 0, "ensayo vacío")


def recursion(count, I, Y, F, rows, offered):
    # Dos grupos y tres bloques, una marca de dos, theta=1/4, lambda=rho=1/2.
    for M in (1, 2, 4):
        remaining = set(Y)
        loss = 0
        C = sum(offered, ())
        cap = sum(max(0, d-M)*min(2, sum(x in rows[q] for q in C))
                  for x, d in F.items())
        for group in (offered[:2], offered[2:]):
            new = sum(group, ())
            degree = {x: sum(x in rows[q] for q in new) for x in I}
            lost = {x for x in remaining if degree[x]}
            step = sum(max(0, F.get(x, 0)-M)*min(2, degree[x]) for x in lost)
            loss += step
            charges, surviving = [], Counter()
            for marks in product(*group):
                mask = set(remaining)
                total = 0
                for block, mark in zip(group, marks):
                    mask -= rows[mark]
                    for q in block:
                        hits = mask & rows[q]
                        surviving.update(hits)
                        total += sum(F.get(x, 0) for x in hits)
                charges.append(total)
            for x in remaining:
                average = Q(surviving[x], len(charges))
                require(average <= sum(Q(3, 4)**k for k in range(1, degree[x]+1)),
                        "cobro geométrico", x)
            decrease = sum(min(M, F.get(x, 0)) for x in lost)
            repeated = sum(degree[x]-1 for x in lost)
            require(Q(sum(charges), len(charges)) <= decrease+M*repeated+2*step,
                    "recurrencia de supervivientes")
            remaining -= lost
            count["pasos"] += 1
        require(loss <= cap, "primera franja")
        count["recortes_activos"] += int(loss > 0)
    require(count["recortes_activos"] > 0, "sin recortes")


def separation(count):
    n = 2**20
    P = primes(n)
    C = [p for p in P if 2**12 < p <= 2**14]
    B = [p for p in P if p > 2**18]
    occupied = bytearray(n+1)
    for i, p in enumerate(C):
        z = (i*i+17) % p
        for x in range(z or p, n+1, p):
            occupied[x] = 1
    r = 2**12
    centers = [x for x in range(1, n+1) if not occupied[x]][:r]
    require(C and sum(occupied) <= n//2 and len(centers) == r, "centros")
    degree = Counter()
    for i, p in enumerate(B):
        z = centers[i % r] % p
        degree.update(range(z or p, n+1, p))
    require(min(degree[x] for x in centers) >= len(B)//r, "reparto")
    second = sum(d*d for x, d in degree.items() if occupied[x])
    require(0 < second <= n, "segundo momento restringido")
    count["centros"] = r
    count["numerador"] = second
    # n=2^200. Usamos log(2n) en (100,201) y Chebyshev inferior.
    n, r = 2**200, 2**120
    floor = ((n-201)//200-2**180)//r
    require(floor > 201**4 and (r-isqrt(n))*floor*100**4 > 100000*n,
            "tope antiguo tras retirar centros")


def crossing():
    # log(25/9) = -2 log(1-2/5). Se compara con 1+s-exp(s)/50000.
    x = Q(2, 5)
    lower = sum(2*x**k/k for k in range(1, 37))
    upper = lower+2*x**37/(37*(1-x))
    margins = []
    for sign, i in ((-1, 21671685), (1, 21671686)):
        s = Q(i, 10**9)
        exp = sum(s**k/factorial(k) for k in range(8))
        if sign == 1:
            exp += s**8/(factorial(8)*(1-s/9))
        margin = sign*(1+s-exp/50000-(upper if sign == 1 else lower))
        require(margin > 0, "umbral", i)
        margins.append(int(margin*10**12))
    return margins


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    counts = Counter()
    conditional(counts)
    transfer(counts, args.self_test)
    separation(counts)
    print("CONTROL_OK", *(f"{k}={v}" for k, v in counts.items()), "márgenes", crossing())
