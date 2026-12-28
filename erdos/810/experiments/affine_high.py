"""Elementary checks for the local translation argument and torus returns."""
from collections import Counter
from itertools import product
from random import Random


def tetrahedra(n, subset, rng):
    S = [set(subset)]
    for j in range(3):
        S.append({(a+b) % n for a, b in product(S[-1], S[0])})
    V = [S[3], {-x % n for x in S[2]}, {-x % n for x in S[1]}, S[0]]
    marks = {(x, (x+b) % n) for x, b in product(S[0], repeat=2) if rng.randrange(3)}
    # Build edges separately by omitting one variable at a time.
    triples = [set() for _ in V]
    for j in range(4):
        for args in product(*(V[i] for i in range(4) if i != j)):
            a, b, c = args
            x, y = [(-b-c, -a-c), (-b-c, a+b), (a+b, -b-c), (a+b, a+c)][j]
            if (x % n, y % n) in marks:
                triples[j].add(args)
    zero = nonzero = 0
    used = set()
    for quad in product(*V):
        t = sum(quad) % n
        a, b, c, d = quad
        x, y = (-c-d) % n, (-b-d) % n
        faces = [(j, quad[:j]+quad[j+1:]) for j in range(4)]
        found = all(e in triples[j] for j, e in faces)
        cells = set(product((x, (x+t) % n), (y, (y+t) % n)))
        assert found == (cells <= marks)
        if not found:
            continue
        if not t:
            zero += 1
            assert used.isdisjoint(faces)
            used.update(faces)
        else:
            assert len(cells) == 4
            assert (y-x) % n == ((y+t) % n-(x+t) % n) % n
            nonzero += 1
    assert zero == len(marks)*len(subset)
    print(f"Z/{n}: m={len(subset)} |2B|={len(S[1])} marks={len(marks)}"
          f" tetrahedra at zero={zero} others={nonzero}")


def spectral_moment(n):
    # Evaluate each fourth moment at the nth root by a polynomial identity.
    # Averages of powers over all characters give n for multiples of n, else 0.
    tests = 0
    for mask in range(1, 1 << n):
        B = [i for i in range(n) if mask >> i & 1]
        hist = Counter((x-y) % n for x, y in product(B, repeat=2))
        energy = sum(a*a for a in hist.values())
        fourth = Counter()
        for d, e in product(hist, repeat=2):
            for t in range(n):
                fourth[(d-e)*t % n] += hist[d]*hist[e]
        # n is prime, so all nonzero powers have the same coefficient.
        assert len({fourth[i] for i in range(1, n)}) == 1
        assert fourth[0]-fourth[1] == n*energy
        tests += 1
    print(f"prime={n} Fourier fourth moments={tests}")


def torus(n):
    # A non-orthogonal integral involution. Sum the original and the
    # transformed Euclidean squares to get an invariant quadratic form.
    R = range(n)
    pts = list(product(R, repeat=2))

    def norm(a, b):
        return a*a + (a+b)**2 + 2*b*b

    def T(x):
        return (x[0]+x[1]) % n, -x[1] % n

    def add(x, y):
        return (x[0]+y[0]) % n, (x[1]+y[1]) % n

    def sub(x, y):
        return (x[0]-y[0]) % n, (x[1]-y[1]) % n

    sq = {(a, b): min(norm(a+i*n, b+j*n) for i in range(-2, 3) for j in range(-2, 3))
          for a, b in pts}
    assert all(T(T(x)) == x and sq[T(x)] == sq[x] for x in pts)
    offsets = [(u, v) for u, v in product(pts, repeat=2) if sub(u, v) == T(sub(u, v))
               and sq[u] <= 12 and sq[v] <= 12]
    tested = strict = 0
    for theta, correction in offsets:
        # First endpoint labels are zero, second labels theta and correction.
        for first in pts:
            second = add(T(first), correction)
            assert sub(first, T(second)) == sub((0, 0), T(correction))
            x, y = sq[second], sq[sub(first, theta)]
            # sqrt(x) <= sqrt(y) + 2*sqrt(12), checked with integers.
            assert x <= y+48 or (x-y-48)**2 <= 192*y
            strict += x > y
            tested += 1
    print(f"torus grid={n} matched tests={tested} second distance larger={strict}")


if __name__ == "__main__":
    rng = Random(81028)
    print("seed=81028")
    for n, B in [(12, range(0, 12, 2)), (21, [0, 1, 2, 3, 5, 6, 8, 10]),
                 (64, [0, 1, 2, 16, 17, 18])]:
        tetrahedra(n, B, rng)
    for n in (2, 3, 5, 7):
        spectral_moment(n)
    for n in (11, 23, 41):
        torus(n)
