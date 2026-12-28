"""Integer checks for the three notes on letterwise ternary permutations."""
from itertools import product
from random import Random

F = range(3)
signs = (1, -1)
letters = tuple(product(signs, F))


def check_representation():
    tested = 0
    nonzero = 0
    for l, ll, m, mm in product(F, repeat=4):
        u, v = (l + ll) % 3, (m + mm) % 3
        nonzero += bool(u or v)
        for a, b in letters:
            t = (v - a*u)*b % 3
            for i in signs:
                for x, xx, y, yy in product(F, repeat=4):
                    old = i*(l*a*(x-b)+ll*a*(xx-b)+m*(a*y+b)+mm*(a*yy+b))
                    new = i*t + a*i*(l*x+ll*xx+m*y+mm*yy)
                    assert (old-new) % 3 == 0
                    tested += 1
            for aa, bb in letters:
                tt = (v-aa*u)*bb % 3
                assert (a*aa*(tt+aa*t)-(a*t+a*aa*tt)) % 3 == 0
    print("characters", 81, "active", nonzero, "phase identities", tested)


def check_branches():
    count = 0
    outcomes = [0, 0]
    types = [t for t in product(F, F, signs, F) if t[:2] != (0, 0)]
    for data in product(types, repeat=2):
        if not any(t[-1] for t in data):
            continue
        def coeff(a):
            return [(a*c*v-u)*j % 3 for u,v,c,j in data]
        assert any(coeff(1)) or any(coeff(-1))
        for a in signs:
            w = coeff(a)
            if not any(w):
                continue
            for b in product(F, repeat=2):
                target = sum(j*k for j,k in zip(w, b)) % 3
                for flip in (0,1):
                    hit = 0
                    for x in product(F, repeat=2):
                        y = [(a*t[2]*(-1)**flip*i+bb) % 3 for t,i,bb in zip(data,x,b)]
                        test = sum(j*(yy-a*t[2]*i) for j,t,i,yy in zip(w,data,x,y))
                        hit += (test-target) % 3 == 0
                    assert hit == (3 if flip else 9)
                    outcomes[flip] += hit
                    count += 1
    print("two-letter graph tests", count, "hits by branch", outcomes)


def check_projection():
    # A row index is (a,i), a fixed outside letter and i the retained one.
    # A_{aabb}(d,h) sums the four-corner product over inner base points.
    # Keeping d,h fixed and averaging over outside base points yields the
    # full projection. Averaging over d,h is done last.
    rng = Random(81028)
    cases = 0
    strict = [0,0]
    for trial in range(90):
        if trial < 2:
            B = [[trial]*9 for _ in range(9)]
        else:
            alphabet = (-1,1) if trial % 2 else (0,1)
            B = [[rng.choice(alphabet) for _ in range(9)] for _ in range(9)]
        full = partial = local = 0
        contracted = {}
        for a,aa,b,bb in product(F, repeat=4):
            for d,h in product(F, repeat=2):
                s = 0
                for i,j in product(F, repeat=2):
                    x,xx = 3*a+i, 3*aa+(i+d)%3
                    y,yy = 3*b+j, 3*bb+(j+h)%3
                    s += B[x][y]*B[xx][y]*B[x][yy]*B[xx][yy]
                partial += s*s
                key = ((aa-a)%3,(bb-b)%3,d,h)
                contracted[key] = contracted.get(key, 0) + s
                if a == aa and b == bb:
                    local += s*s
        # The common denominator is 9 choices of each of the outer and
        # inner differences, times the square of 81 initial points.
        full = sum(v*v for v in contracted.values())
        partial *= 9
        local *= 81
        assert full <= partial <= local
        if trial <= 1:
            assert full == partial == local == trial*81**3
        strict[0] += full < partial
        strict[1] += partial < local
        cases += 1
    print("nested projection energies", cases, "strict inequalities", strict)


def check_labels():
    # Exhaust diagonal coefficients, intercepts and signs in two dimensions.
    words = list(product(F, repeat=2))
    hits = total = 0
    for D,a,b in product(words, product(signs,repeat=2), words):
        def phi(x,y):
            return sum(d*i*j for d,i,j in zip(D,x,y)) % 3
        def p(x):
            return tuple((s*i+j)%3 for s,i,j in zip(a,x,b))
        for x,u in product(words, repeat=2):
            total += 1
            assert (phi(x,p(u))-phi(u,p(x))-phi(x,b)+phi(u,b)) % 3 == 0
            if (phi(x,p(x)),phi(x,b)) != (phi(u,p(u)),phi(u,b)):
                continue
            assert (phi(u,p(x)) == phi(x,p(x))) == (phi(x,p(u)) == phi(u,p(u)))
            hits += 1
    print("phase corrections", total, "equal endpoint types", hits)


if __name__ == "__main__":
    check_representation()
    check_branches()
    check_projection()
    check_labels()

