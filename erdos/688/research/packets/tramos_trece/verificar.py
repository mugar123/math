"""Control exacto de prefijos concretos de una lista. No busca otras clases."""
from argparse import ArgumentParser
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).parent
Q = 13
C = [[3728,-1,797,809],[3728,0,907,911],[3719,0,569,571],[3719,1,569,571],[3719,2,569,571],[3719,3,569,571],[3719,4,569,571],[3719,5,569,571],[3719,6,569,571],[3719,7,569,571],[3719,8,569,571]]
L = [[3727,3727],[3739,3752],[3889,3906],[3907,3910],[3911,3916],[3917,3918],[3919,3922],[3923,3928],[3929,3930],[3931,3942]]


def primes(q, n):
    return [p for p in range(q, n+1) if all(p % j for j in range(2, isqrt(p)+1))]


def check(b, msg):
    if not b:
        raise ValueError(msg)


def cover(z, q, lo, hi):
    check((z["q"], z["n"]) == (q, hi), "extremo")
    pp = primes(q, hi)
    rr = z["residuos"]
    check(pp[-1] == lo and len(pp) == len(rr), "primos")
    need = set(range(1, hi+1))
    for p, r in zip(pp, rr):
        check(type(r) is int and 0 <= r < p, "resto")
        need.difference_update(range(r or p, hi+1, p))
    check(not need, "cobertura")
    return len(pp)


def prefix(seed, data, fault):
    check(len(C) == len(data), "casos")
    margins = []
    for (n, t, a, b), (mix, price) in zip(C, data):
        check(primes(a, b) == [a, b], "consecutivos")
        check(mix[:4] == [Q,n,"0x"+str(t),a] and price[:4] == [Q,n,"0x"+str(t),b], "identificación")
        need = set(range(1, n+1))
        pp = primes(Q, b)
        check(len(pp) <= len(seed["residuos"]), "prefijo")
        for p, r in zip(pp[:-1], seed["residuos"]):
            s = (r-t) % p
            need.difference_update(range(s or p,n+1,p))
        d, rows = mix[4:]
        check(type(d) is int and d > 0, "denominador")
        budget = {p:d for p in primes(b, n)}
        left = {x:d for x in need}
        if fault == "mezcla":
            rows = []
        for p, r, k in rows:
            check(p in budget and all(type(z) is int for z in (p, r, k)) and 0 <= r < p and 1 <= k <= budget[p], "fichas")
            budget[p] -= k
            for x in range(r or p,n+1,p):
                if x in left:
                    left[x] -= k
        spare = sum(budget.values()) - sum(max(0,v) for v in left.values())
        check(spare >= 0, "mezcla")
        s = (seed["residuos"][len(pp)-1]-t) % b
        need.difference_update(range(s or b,n+1,b))
        scale, w, caps = price[4:]
        check(type(scale) is int and scale > 0 and len(w)==n, "forma")
        check(all(type(v) is int and 0 <= v <= scale and (not v or x in need)
                  for x,v in enumerate(w, 1)), "soporte")
        rows = [(x,v) for x,v in enumerate(w, 1) if v]
        free = primes(b+1,n)
        check(len(caps) == len(free), "topes")
        for j, (p, cap) in enumerate(zip(free, caps)):
            cols = [0]*p
            for x,v in rows:
                cols[x % p] += v
            if fault == "máximo" and j == 0:
                cap += 1
            check(type(cap) is int and max(cols) == cap, "máximo")
        gap = sum(w) - sum(caps)
        check(gap > 0, "margen")
        margins.append((n,t,a,b,spare,gap))
    return margins


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--detalle", action="store_true")
    args = parser.parse_args()
    z, data = json.loads((HERE/"datos.json").read_text())
    check(len(z)==len(L), "testigos")
    if args.self_test:
        for cause in ("mezcla", "máximo", "primos"):
            try:
                if cause == "primos":
                    cover(dict(z[0], residuos=[]), Q, *L[0])
                else:
                    prefix(z[0], data, cause)
            except ValueError as exc:
                if str(exc) != cause:
                    raise
            else:
                raise RuntimeError(cause)
        print("VIOLATION: se rechazaron alteraciones de mezclas, máximos y listas")
        return 10
    total = sum(cover(row, Q, *spec) for row,spec in zip(z, L))
    m = prefix(z[0], data, None)
    if args.detalle:
        print(*m, sep="\n")
    print("CONTROL_OK",len(C),"prefijos",len(z),"listas",total,"restos",min(r[-1] for r in m),"margen")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
