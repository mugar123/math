"""Independent finite tests for both triangular reading notes. Python 3."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import lcm, prod


def partials(n):
    """All partial Latin squares on three labelled parts of size n."""
    cells = tuple(product(range(n), repeat=2))

    def extend(i, table):
        if i == len(cells):
            yield table
            return
        x, y = cells[i]
        yield from extend(i + 1, table)
        used = {c for a, b, c in table if x == a or y == b}
        for z in range(n):
            if z not in used:
                yield from extend(i + 1, table + ((x, y, z),))

    yield from extend(0, ())


def rooted(table):
    """Count K_{2,2} homomorphisms in the graph on X^2 and Y^2.

    An edge between ordered pairs records one common symbol. Sum over
    the first common neighbour, then weight by all choices for the second.
    """
    colours = defaultdict(list)
    for x, y, z in table:
        colours[z].append((x, y))
    graph = defaultdict(dict)
    for z, edges in colours.items():
        for (x, y), (t, u) in product(edges, repeat=2):
            graph[x, t][y, u] = x, y, z
    result = Counter()
    for a, b in product(graph.values(), repeat=2):
        common = a.keys() & b.keys()
        for column in common:
            result[a[column]] += len(common)
    return result


def partner(table, omitted):
    index = {t[:omitted] + t[omitted+1:]: t[omitted] for t in table}
    assert len(index) == len(table)
    return index.get


def anchors():
    tested = rainbow = cells = full = padded = 0
    for table in partials(3):
        tested += 1
        cells += len(table)
        full += len(table) == 9
        fx, gy, hz = (partner(table, i) for i in range(3))
        rainbow += not any(x != t and y != u and z == s and
                           hz((x, u)) is not None and hz((t, y)) is not None
                           for (x, y, z), (t, u, s) in product(table, repeat=2))
        counts = rooted(table)
        assert sum(counts.values()) <= 27 * len(table)
        for root in table:
            lists = [[p for p in table if p[i] == root[i]] for i in range(3)]
            padded += any(len(options) < 3 for options in lists)
            a, b, c = lists
            matrices = [
                [[fx((r[1], q[2])) for r in c] for q in b],
                [[gy((r[0], p[2])) for r in c] for p in a],
                [[hz((q[0], p[1])) for q in b] for p in a],
            ]
            for mat in matrices:
                for row in [*mat, *zip(*mat)]:
                    hits = [v for v in row if v is not None]
                    assert len(hits) == len(set(hits))
            f, g, h = matrices
            successes = sum((f[j][k], g[i][k], h[i][j]) in table
                            for i, j, k in product(*map(range, map(len, lists))))
            assert successes == counts[root]
    assert (tested, full) == (11776, 12)
    print("Order 3 tables, complete, rainbow, roots, roots with padding",
          tested, full, rainbow, cells, padded)


bits = range(2)
triples = tuple(product(bits, repeat=3))
samples = tuple(product(bits, repeat=6))


def cube_counts():
    """Each mask specifies the 3-bit inputs giving a successful reading."""
    multiplicity = Counter()
    for sample in samples:
        subset = {4*sample[i] + 2*sample[2+j] + sample[4+k]
                  for i, j, k in triples}
        multiplicity[sum(1 << t for t in subset)] += 1
    counts = []
    for mask in range(256):
        count = sum(w for req, w in multiplicity.items() if req & mask == req)
        assert mask.bit_count()**8 * 64 <= count * 8**8
        counts.append(count)
    return counts


def readers():
    # Undefined is -1. Only the x|b, x|c and y|c hypotheses are imposed.
    choices = tuple(product((-1, 0, 1), repeat=4))
    columns = [f for f in choices if all(f[c] < 0 or f[c] != f[c+2] for c in bits)]
    both = [f for f in columns if all(f[b] < 0 or f[b] != f[b+1] for b in (0, 2))]
    assert (len(choices), len(columns), len(both)) == (81, 49, 35)
    cubes = cube_counts()

    @cache
    def worst_case(target):
        masks = [sum(1 << i for i, z in enumerate(target)
                     if z >= 0 and z == h[i//2]) for h in choices]
        return max(cubes[m] for m in masks)

    tables = [(partner(t, 2), sum(rooted(t).values())) for t in partials(2)]
    equal = checks = 0
    for f, g in product(both, columns):
        prefix = Counter()
        for a, d, b, e, c, t in samples:
            labels = f[2*b+c], f[2*e+c], g[2*a+c], g[2*d+c], f[2*b+t]
            if -1 not in labels:
                prefix[labels] += 1
        assert max(prefix.values(), default=0) <= 2  # 2/64 = 1/2^5
        pairs = tuple((f[2*b+c], g[2*a+c]) for a, b, c in triples)
        for lookup, octa in tables:
            peak = worst_case(tuple(lookup(pair, -1) for pair in pairs))
            assert peak <= 2 * octa
            equal += 0 < peak == 2 * octa
            checks += len(choices)
    print("Binary table and reader combinations, positive sharp maxima over h",
          checks, equal)


def project(law, fn):
    projected = Counter()
    for point, mass in law.items():
        projected[fn(point)] += mass
    return projected


def weigh(counts):
    total = sum(counts.values())
    return {t: Fraction(w, total) for t, w in counts.items()}


def entropy(law):
    """For integer masses summing to M, return exp(M H), an exact rational."""
    m = sum(law.values())
    return Fraction(m**m, prod(w**(w*k) for w, k in Counter(law.values()).items()))


def conditional(law, out, given):
    pairs = project(law, lambda t: (out(t), given(t)))
    return entropy(pairs) / entropy(project(law, given))


def cost(law, ref):
    """exp(M D(P || Q)) for integer counts and a product reference."""
    assert all(len(t) == len(ref) for t in law)
    inverse = Fraction(1)
    for j, q in enumerate(ref):
        assert sum(q.values()) == 1
        marg = project(law, lambda t: t[j])
        inverse *= prod(q[x]**(-w) for x, w in marg.items())
    return inverse / entropy(law)


def pick(indices):
    return lambda t: tuple(t[i] for i in indices)


def counterexamples():
    # A full square without the group completion property.
    rows = ("01234", "10342", "23401", "34120", "42013")
    alphabet = range(5)
    table = {(x, y, int(rows[x][y])) for x, y in product(alphabet, repeat=2)}
    fx, gy, hz = (partner(table, i) for i in range(3))
    count = sum(rooted(table).values())
    assert count < 5**5
    for bad, outputs in enumerate((
            lambda a,b,c: (b, a, hz((b,a))),
            lambda a,b,c: (c, gy((c,a)), a),
            lambda a,b,c: (fx((c,b)), c, b))):
        hits = {t: outputs(*t) for t in product(alphabet, repeat=3)}
        assert all(z in table for z in hits.values())
        for i in range(3):
            # Each label ignores the variable in the opposite direction.
            assert len({(t[:i]+t[i+1:], z[i]) for t,z in hits.items()}) == 25
        peaks = [max(Counter((z[i], t[j]) for t,z in hits.items()).values())
                 for i,j in ((0,1), (0,2), (1,2))]
        assert peaks == [25 if i == bad else 5 for i in range(3)]
    print("Three failures on dropping a conditional cap, octahedra vs 5^5", count, 5**5)

    # Without the product reference, P=Q can feed the same random label to
    # all three coins while a,b,c are constant. All input informations vanish.
    for n in range(1, 13):
        diagonal = {(i,i,i) for i in range(n)}
        assert sum(rooted(diagonal).values()) == n
    print("Diagonal counts with a shared coin at n = 1 through 12 equal n")


def local_filters():
    # The input under P is uniform. Under Q the atom 0 has weight 4/8.
    # Apply the four local filters of Theorem 2 with L=2 to the group example.
    q = weigh({i: 4 if i == 0 else 1 for i in range(5)})
    law = {t: prod(q[i] for i in t) for t in product(q, repeat=3)}
    output = lambda a,b,c: ((b+c)%5, (a-c)%5, (a+b)%5)
    masks = []
    for read, parent in ((0,1), (0,2), (1,0), (1,2)):
        pair = lambda t: (output(*t)[read], t[parent])
        joint = project(law, pair)
        mask = {t for t in law if joint[pair(t)] <= 2*q[t[parent]]/5}
        masks.append(mask)
    keep = set.intersection(*masks)
    assert keep == {t for t in law if all(t)}
    p = sum(law[t] for t in keep)
    assert p == Fraction(1, 8)
    # All six sampled inputs must be nonzero for every corner to survive.
    cube = Counter()
    for sample in product(range(1,5), repeat=6):
        labels = tuple(output(sample[i], sample[2+j], sample[4+k]) for i,j,k in triples)
        cube[labels] += 1
    assert max(cube.values()) <= 8
    assert p**8 <= Fraction(sum(cube.values()), 8**6) <= Fraction(5**5, 8**5)
    print("Skew local filters, survivors under P and Q, cube under Q",
          Fraction(len(keep), len(law)), p, Fraction(sum(cube.values()), 8**6))


def triangle(law, ref, table, outputs):
    assert all(outputs(t) in table for t in law)
    d = cost(law, ref)
    mass = sum(law.values())
    bound = sum(rooted(table).values())**mass * d**8
    values = {}
    for i, j in permutations(range(3), 2):
        values[i, j] = conditional(law, lambda t: outputs(t)[i], lambda t: t[j])
    equal = 0
    for i, j, k in permutations(range(3)):
        lhs = (values[i, k] * values[j, k])**2 * values[i, j]
        assert lhs <= bound
        equal += lhs == bound
        # Bound (6), without assuming pairwise independence under P.
        joint = conditional(law, lambda t: outputs(t)[i], lambda t: outputs(t)[j])
        assert values[i, k] <= d * joint
    assert prod(values.values())**5 <= bound**6
    return equal


binary = weigh({0: 1, 1: 1})
biased = weigh({0: 3, 1: 1})
singleton = weigh({0: 1})
xor_table = tuple((x, y, x ^ y) for x, y in product(bits, repeat=2))


def xor_outputs(t):
    a, b, c, u, v, w = t
    return b ^ c ^ u, a ^ c ^ v, a ^ b ^ w


def entropy_tests():
    uniform = (binary,)*3 + (singleton,)*3
    skew = (biased,) + uniform[1:]
    base = {abc + (0, 0, 0): 1 for abc in triples}
    assert triangle(base, uniform, xor_table, xor_outputs) == 6
    assert triangle(base, skew, xor_table, xor_outputs) == 0
    assert cost(base, skew) == Fraction(4, 3)**4
    print("Uniform inputs, skew reference  exp(2D) = 4/3")
    tested = sharp = 0
    for mask in range(1, 256):
        selected = [t for i, t in enumerate(base) if mask >> i & 1]
        table = set(map(xor_outputs, selected))
        for ref in (uniform, skew):
            for mode in (0, 1):
                counts = {t: 1 + mode*(t[0] + 2*t[2]) for t in selected}
                sharp += triangle(counts, ref, table, xor_outputs)
                tested += 6
    print("Oriented binary entropy inequalities, sharp", tested, sharp)

    # Noncommutative group with X=b*c, Y=c^{-1}*a and Z=b*a.
    group = tuple(permutations(range(3)))
    mul = lambda x, y: tuple(x[i] for i in y)
    inv = lambda x: tuple(x.index(i) for i in range(3))
    table = {(x, y, mul(x, y)) for x, y in product(group, repeat=2)}
    law = {abc + (0, 0, 0): 1 for abc in product(group, repeat=3)}
    ref = (weigh(dict.fromkeys(group, 1)),)*3 + (singleton,)*3
    def outputs(t):
        a, b, c = t[:3]
        return mul(b, c), mul(inv(c), a), mul(b, a)
    assert triangle(law, ref, table, outputs) == 6
    assert sum(rooted(table).values()) == 6**5
    print("S3 multiplication  6 equalities, octahedra", 6**5)


def gluing():
    # P is proportional to 1+[b=c] on successful XOR inputs. All three
    # private bits vary. Index the final input as aa bb cc uuuu vvvv wwww.
    # Compute its law directly. The first pair has mass (1+[b=c])/192.
    # The next square has mass m(c)/1152 with m(c)=prod_j(1+[b_j=c]).
    # Given the 4 w's of even parity there are two compatible (u,v) choices.
    base = {t: 1 + (t[1] == t[2]) for t in product(bits, repeat=6)
            if xor_outputs(t) in xor_table}
    ref = (binary,)*6
    assert triangle(base, ref, xor_table, xor_outputs) == 0
    law = {}
    for t in product(bits, repeat=18):
        if any(t[6+2*j+k] ^ t[10+2*i+k] != t[14+2*i+j] for i, j, k in triples):
            continue
        m = [(1 + (t[2] == c)) * (1 + (t[3] == c)) for c in bits]
        law[t] = Fraction(m[t[4]] * m[t[5]], 2304*sum(m))
    assert sum(law.values()) == 1
    for i, j, k in triples:
        corner = pick((i, 2+j, 4+k, 6+2*j+k, 10+2*i+k, 14+2*i+j))
        assert project(law, corner) == weigh(base)
    scale = lcm(*(p.denominator for p in law.values()))
    counts = {t: int(scale*p) for t, p in law.items()}

    # All marginal masses are on one common integer scale. Check relative
    # independence at each preceding step by the exact entropy identity.
    prev = (0, 2, 4, 6, 10, 14)
    for indices, fixed in [
            ((0, 1, 2, 4, 6, 10, 12, 14, 16), (2, 4, 6)),
            ((0, 1, 2, 3, 4, 6, 8, 10, 12, 14, 15, 16, 17), (0, 1, 4, 10, 12)),
            (tuple(range(18)), (0, 1, 2, 3, 14, 15, 16, 17))]:
        h = lambda ix: entropy(project(counts, pick(ix)))
        assert h(indices) * h(fixed) == h(prev)**2
        prev = indices
    total = cost(counts, (binary,)*18)
    assert scale % sum(base.values()) == 0
    assert total <= cost(base, ref)**(8*scale//sum(base.values()))
    for last in ((5, 7, 2), (5, 11, 0)):
        seen = (4,)
        labels = []
        charge = Fraction(1)
        for r, s, q in [(2, 6, 4), (3, 8, 4), (0, 10, 4), (1, 12, 4), last]:
            assert q in seen and r not in seen and s not in seen
            label = lambda t: t[r] ^ t[s] ^ t[q]
            old = lambda t: tuple(t[i] ^ t[j] ^ t[k] for i, j, k in labels)
            fresh = pick((r, s))
            information = entropy(project(counts, fresh)) / conditional(counts, fresh, pick(seen))
            assert conditional(counts, label, old) * information >= conditional(counts, label, pick((q,)))
            charge *= information
            labels.append((r, s, q))
            seen += (r, s)
        assert charge <= total
        assert len(project(counts, old)) <= sum(rooted(xor_table).values())
    print("Glued atoms, common denominator, corner marginals, block tests",
          len(law), scale, 8, 10)


def four_faces():
    # Coordinates a b c d u v w p q W. Here u,v,w,p,q live on face
    # pairs 13,14,12,24,23 and W is on all four faces.
    faces = [(0,1,2,4,5,6,9), (0,1,3,6,7,8,9),
             (1,2,3,4,8,9), (0,2,3,5,7,9)]
    common = lambda t: t[9]
    tested = sharp = 0

    def output(t):
        a,b,c,d,u,v,w,p,q,W = t
        x = (b[0]^c[0]^u^W, (-b[1]-c[1]) % 3)
        y = (a[0]^c[0]^v^W, (a[1]-c[1]) % 3)
        z = (a[0]^b[0]^w, (a[1]+b[1]) % 3)
        assert x == (a[0]^d[0]^p^W, (-a[1]-d[1]) % 3)
        assert y == (b[0]^d[0]^q^W, (b[1]-d[1]) % 3)
        return x, y, z

    group = tuple(product(bits, range(3)))
    uniform_group = weigh(dict.fromkeys(group, 1))
    # Exchange the last two parts in the second factor.
    ternary = tuple((x, (x+y) % 3, y) for x, y in product(range(3), repeat=2))
    for cut, private, weighted, mixed in product(bits, repeat=4):
        factors = (xor_table[cut:], ternary[cut:])
        table = {tuple(zip(*cells)) for cells in product(*factors)}
        octa = prod(sum(rooted(h).values()) for h in factors)
        for perm in permutations(range(3)):
            assert sum(rooted([pick(perm)(cell) for cell in table]).values()) == octa
        coins = binary if private else singleton
        law = {}
        for a,b,c in product(group, repeat=3):
            d = (a[0]^b[0]^c[0], (b[1]+c[1]-a[1]) % 3)
            for u,v in product(coins, repeat=2):
                W = b[0] ^ (c[1] == 1) if mixed else 0
                t = (a,b,c,d,u,v,u^v,u,v,W)
                if output(t) in table:
                    law[t] = 1 + weighted*(a[0] + b[1] + v)
        ref = (uniform_group,)*4 + (coins,)*5 + ((binary if mixed else singleton),)
        mass = sum(law.values())
        scale = octa**(2*mass)
        qW = cost(project(law, pick((9,))), (ref[9],))
        conditioned = []
        for face in faces:
            projected = project(law, pick(face))
            d = cost(projected, pick(face)(ref))
            d_cond = 1
            for w in set(map(common, law)):
                local = {pt[:-1]: m for pt,m in projected.items() if pt[-1] == w}
                d_cond *= cost(local, pick(face[:-1])(ref))
            assert d == qW * d_cond
            conditioned.append(d_cond)

        x, y = (lambda t: output(t)[0]), (lambda t: output(t)[1])
        hx, hy = conditional(law, x, common), conditional(law, y, common)
        d1,d2,d3,d4 = conditioned
        for read,h,arg,bound in ((x,hx,2,d4), (y,hy,2,d3), (x,hx,1,d2), (y,hy,0,d2)):
            assert h <= bound * conditional(law, read, pick((9, arg)))
        for first,second in ((d1,d2), (d2,d1)):
            assert (hx*hy)**5 <= scale * first**16 * second**2 * (d3*d4)**4
        rhs = scale * (d1*d2)**9 * (d3*d4)**4
        assert (hx*hy)**5 <= rhs
        sharp += (hx*hy)**5 == rhs
        tested += 1
    print("Four faces over permuted binary and ternary factors, sharp", tested, sharp)

    # All four faces consist solely of W. Dropping W from the conditioning
    # would require n^5 <= O(H)^2 in this one-row rainbow table.
    for n in range(2, 13):
        row = tuple((0, w, w) for w in range(n))
        octa = sum(rooted(row).values())
        assert octa == n*n and n**5 > octa**2
    print("Failures without conditioning on W for one row at n = 2 through 12", 11)


if __name__ == "__main__":
    anchors()
    readers()
    counterexamples()
    local_filters()
    entropy_tests()
    gluing()
    four_faces()
