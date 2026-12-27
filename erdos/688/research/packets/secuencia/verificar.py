"""B-89. Controles exactos con familias finitas y mezclas de clases reales."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from math import prod
import sys


def need(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def families(alph, weights, planted):
    coords = tuple(range(len(alph)))
    words = tuple(product(*(range(k) for k in alph)))

    def branch(f, p, a):
        return tuple(x for x in f if x[p] == a)

    @lru_cache(None)
    def rank(f):
        r = 0
        for p in coords:
            parts = [branch(f, p, a) for a in range(alph[p])]
            if f in parts:
                continue
            r = max(r, weights[p]+sorted((rank(g) for g in parts if g), reverse=True)[1])
        return r

    def compress(f, x, sample, tau):
        chosen = []
        while True:
            for p in sample:
                g = branch(f, p, x[p])
                if rank(f)-rank(g) >= tau*weights[p]:
                    chosen.append(p)
                    f = g
                    break
            else:
                return chosen, f

    count = 0
    for f in subsets(words):
        if not f:
            continue
        d = rank(f)
        sphere = sum(prod(alph[p]-1 for p in s) for s in subsets(coords)
                     if sum(weights[p] for p in s) <= d)
        need(len(f) <= sphere-int(planted and len(f) == len(words)), "bola", alph, d, len(f), sphere)
        for x in f:
            for tau in (Q(1), Q(2, 3)):
                chosen, residual = compress(f, x, coords, tau)
                need(tau*sum(weights[p] for p in chosen) <= d, "masa", x, chosen)
                replay = tuple(y for y in f if all(y[p] == x[p] for p in sorted(chosen)))
                need(replay == residual, "conjunto", x)
                for p in coords:
                    options = [a for a in range(alph[p]) if (g := branch(replay, p, a))
                               and rank(g) > rank(replay)-weights[p]]
                    need(options == [x[p]], "unica", x, p, options)
                    if p not in chosen:
                        need(compress(f, x, tuple(j for j in coords if j != p), tau)
                             == (chosen, residual), "estabilidad", p, x)
                count += 1
    return count


def mixtures(n, j, outside, menus, k):
    # Todas las palabras binarias, todas las extensiones indicadas.
    xs = range(1, n+1)
    profiles = list(product(*menus))
    tests = [set(xs)] + [{x for x in xs if x % q == a} for q in outside for a in range(q)]
    mult = {x: sum(x % p in menu for p, menu in zip(j, menus)) for x in xs}
    low = {x for x in xs if mult[x] <= k}
    z = {}
    dist = {}
    for word in profiles:
        z[word] = {x: 2**mult[x] if x in low and all(x % p != a for p, a in zip(j, word))
                   else 0 for x in xs}
        for target in profiles:
            dist[word, target] = sum((n+p-1)//p for p, a, b in zip(j, word, target) if a != b)
    for x in xs:
        need(sum(v[x] for v in z.values()) == len(profiles)*int(x in low), "media", n, x)
    caps = sum((n+q-1)//q for q in outside)
    high = sum(len(m)*((n+p-1)//p) for p, m in zip(j, menus))//(k+1)
    best = {}
    for target in profiles:
        best[target] = min(sum(all(x % p != a for p, a in zip(j+outside, target+rest))
                               for x in xs) for rest in product(*(range(q) for q in outside)))
    for word in profiles:
        deviations = [sum(z[word][x]-int(x in low) for x in t) for t in tests]
        err = abs(deviations[0])
        offset = 1
        for q in outside:
            err += max(map(abs, deviations[offset:offset+q]))
            offset += q
        for target in profiles:
            need(n-caps-high-err <= 2**k*(best[target]+dist[word, target]),
                 "distancia", n, word, target)
        for t in tests:
            osc = []
            for i, p in enumerate(j):
                bound = 2**k*sum(x % p in menus[i] for x in low & t)
                other = word[:i]+(menus[i][1-menus[i].index(word[i])],)+word[i+1:]
                change = abs(sum(z[word][x]-z[other][x] for x in t))
                need(change <= bound, "oscilacion", t, p)
                osc.append(bound)
            m = max(((n+p-1)//p if t == tests[0] else
                     (n+p*outside[0]-1)//(p*outside[0])) for p in j)
            need(sum(v*v for v in osc) <= 4**k*2*m*k*len(t), "cuadrados", n, t)
    return len(profiles)**2


def volumes():
    primes = (3, 5, 7, 11)
    scale = prod(primes)
    checks = 0
    for alphabet in ((2,)*4, (3,)*4, primes):
        hist = {}
        for word in product(*(range(k) for k in alphabet)):
            w = sum(scale//p for p, a in zip(primes, word) if a)
            hist[w] = hist.get(w, 0)+1
        for b in sorted(hist):
            volume = sum(prod(alphabet[i]-1 for i in subset) for subset in subsets(range(4))
                         if sum(scale//primes[i] for i in subset) <= b)
            need(volume == sum(v for w, v in hist.items() if w <= b), "volumen", alphabet, b)
            for cut in range(5):
                tail = [(sum(scale//primes[i] for i in s), prod(alphabet[i]-1 for i in s))
                        for s in subsets(range(cut, 4))]
                small = sum(v for w, v in tail if w <= b)
                need(small <= volume <= small*prod(alphabet[:cut]), "cola", b, cut)
                checks += 1
    return checks


def main():
    need(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    counts = [families(a, w, "--self-test" in sys.argv)
              for a, w in [((2, 2, 2), (2, 3, 5)), ((3, 2), (3, 1))]]
    pairs = sum(mixtures(n, (5, 7, 11), (3,), ((0, 1), (2, 5), (1, 10)), k)
                for n in (11, 34, 35, 36, 101, 1001) for k in range(1, 4))
    print("CONTROL_OK", "reconstrucciones", counts, "pares", pairs, "colas", volumes())


if __name__ == "__main__":
    main()
