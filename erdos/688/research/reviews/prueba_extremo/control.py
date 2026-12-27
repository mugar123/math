"""B-212. Contraste finito independiente por traslaciones y sumas enteras."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from sys import argv


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def test_rows(q, low, high, n, mutate):
    # Se omite la clase propia. Su valor independiente no altera el óptimo.
    # Un entero t módulo el producto da exactamente una configuración CRT.
    primes = low + (high,)
    size = prod(primes)
    width = prod(low).bit_length()
    # Un dígito en base 2**width por punto. Ninguna suma sobre una fibra
    # produce acarreo, pues la otra clase alta está siempre revelada.
    def code(items):
        return sum(1 << (width * (x-1)) for x in items)

    def partition(p):
        return [tuple(range(a, n+1, p)) for a in range(1, p+1)]

    universe = code(range(1, n+1))
    bans = {p: [code(row) for row in partition(p)] for p in primes}

    def safe(t, known):
        out = universe
        for p in known:
            out &= ~bans[p][(t-1) % p]
        return out

    ids = partition(q)
    masks = [code(row) for row in ids]
    shortest, r = divmod(n, q)
    longest = shortest + bool(r)
    check(list(map(len, ids)) == [shortest+1]*r+[shortest]*(q-r), "longitudes", q)
    major = ids[:r] if 2*r >= q else ids[r:]
    check(2*len(major) >= q and len(major[0]) < min(primes), "mayoría", q)
    major_masks = list(map(code, major))
    unseen = [safe(t, primes) for t in range(size)]
    best = first = second = free_pair = hit = 0
    for free in unseen:
        x = sum(free & row == row for row in major_masks)
        first += x
        second += x*x
        val = max((free & row).bit_count() for row in masks)
        hit += val > 0
        free_pair += val == 2
        best += val

    def ways(points):
        return prod(p - len({x % p for x in points}) for p in primes)

    check(first == sum(ways(row) for row in major), "media", q)
    check(second == first + 2*sum(ways(a+b) for a, b in combinations(major, 2)),
          "segundo momento", q)
    if shortest == 1:
        check(best == hit + free_pair, "colas de la puntuación", q)
        if r:
            check(free_pair >= ways(ids[0]) == prod(p-2 for p in primes), "doble", q)
        else:
            check(best == size and free_pair == 0, "q=n", q)

    # La suma por clase de observación se comprueba punto a punto y antes
    # de maximizar. Para t mod d cada etiqueta no vista conserva p opciones.
    empty = prod(1-F(1, p) for p in low)
    cap, optimal = {}, {}
    for mask in range(1 << len(low)):
        known = (high,) + tuple(p for i, p in enumerate(low) if mask >> i & 1)
        d = prod(known)
        copies = prod(p-1 for p in primes if p not in known)
        total = 0
        for t in range(d):
            visible = safe(t, known)
            check(sum(unseen[t::d]) == visible*copies, "media condicional", q, mask, t)
            total += copies*max((visible & row).bit_count() for row in masks)
        cap[mask] = F(copies*d, size)
        optimal[mask] = F(total, size)
        check(total <= min(best, longest*copies*d), "selector", q, mask)
    full = len(cap)-1
    check(optimal[full] == F(best, size) > optimal[0], "información", q)
    rate = F(1, 100)
    rates = [rate, rate/2, rate/3]
    independent = {
        m: prod(r if m >> i & 1 else 1-r for i, r in enumerate(rates)) for m in cap
    }
    laws = {"producto": independent,
            "común": {0: 1-rate, full: rate},
            "parcial": {0: 1-rate, 3: rate/3, 5: rate/2, 4: rate/6}}
    for name, law in laws.items():
        marg = [sum(w for m, w in law.items() if m >> i & 1) for i in range(len(low))]
        check(sum(law.values()) == 1 and max(marg) <= rate, "ley")
        actual = sum(w*optimal[m] for m, w in law.items())
        limit = sum(w*cap[m] for m, w in law.items())
        factored = prod(1-(1-u)/p for u, p in zip(marg, low))
        chord = rate + (1-rate)*empty
        check(actual <= longest*limit <= longest*chord, "cuerda", q, name)
        if name == "producto":
            check(limit == factored, "marginales", q)
        if name == "común":
            check(limit == chord > factored, "extremo", q)
            upper = factored if mutate else chord
            check(actual <= longest*upper, "selector con marcas comunes", q, actual, upper)
            if n == q:
                check(actual == limit, "saturación", q)
    return (q, shortest, r, len(major))


def divisor_bound():
    # 1002 - 1 = 7*11*13 realiza la constante tres con más de tres primos.
    n, q = 1002, 337
    other = (7, 11, 13, 17, 19, 23, 29, 31, 149)
    rows = [tuple(range(a, n+1, q)) for a in range(1, q+1)]
    count = [sum(d % p == 0 for p in other) for d in range(1, n)]
    check(max(count) == count[-1] == 3, "tres divisores")
    a, b = rows[0], rows[(n-1) % q]
    check(a != b and 1 in a and n in b, "testigo")
    overlap = sum(len({x % p for x in a} & {x % p for x in b}) for p in other)
    check(overlap == sum(count[abs(x-y)-1] for x in a for y in b) >= 3, "contactos")
    return overlap


if __name__ == "__main__":
    cases = [test_rows(q, (5, 7, 11), 29, 131, "--self-test" in argv)
             for q in (131, 127, 67, 61, 31)]
    print("CONTROL_OK", cases, "contactos", divisor_bound())
