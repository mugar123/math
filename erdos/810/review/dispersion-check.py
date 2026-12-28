"""Finite tests for the four dispersion, entropy and short-list notes.

Standard library only. Integer arithmetic and rational inequalities throughout.
The random variables in the notes are handled by counting their atoms.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial, lcm, prod


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mass(a):
    return sum(map(sum, a))


def norm2(a):
    return sum(dot(row, row) for row in a)


def fourth(a):
    return sum(dot(x, y)**2 for x, y in product(a, repeat=2))


def parts(n):
    if n == 1:
        yield ((0,),)
        return
    for blocks in parts(n - 1):
        yield blocks + ((n-1,),)
        for i, block in enumerate(blocks):
            yield blocks[:i] + (block + (n-1,),) + blocks[i+1:]


def projection(a, blocks):
    # Return a common denominator and integer matrices for P and A-P.
    n = len(a)
    d = lcm(*map(len, blocks))
    p = [None] * n
    for block in blocks:
        row = tuple((d//len(block))*sum(a[i][j] for i in block) for j in range(n))
        for i in block:
            p[i] = row
    e = [[d*x-y for x, y in zip(ax, px)] for ax, px in zip(a, p)]
    assert norm2(p) + norm2(e) == d*d*norm2(a)
    return d, p, e


def energy(a, blocks, d, p, e):
    """For every row sign use its optimal column sign and the actual refinement."""
    n = len(a)
    gains = 0
    for sign in product((-1, 1), repeat=n):
        corr = sum(abs(dot(sign, col)) for col in zip(*e))
        sub = [tuple(i for i in block if sign[i] == s)
               for block in blocks for s in (-1, 1)]
        fine = tuple(filter(bool, sub))
        d1, p1, _ = projection(a, fine)
        jump = norm2(p1)*d**2 - norm2(p)*d1**2
        assert jump == sum((x*d1 - y*d)**2 for r, t in zip(p, p1)
                           for x, y in zip(r, t))
        assert jump*n*n >= corr**2*d1**2
        gains += jump > 0
    return gains


def coupled(a):
    """Three equiprobable correlated pairs in units of 1/n^2."""
    for phase in range(3):
        q, r = [], []
        for i, row in enumerate(a):
            support = [y for y, t in enumerate(row) if t]
            qx = [t * ((phase + 2*i + j) % 4) for j, t in enumerate(row)]
            rx = [0]*len(row)
            if support:
                for pos, j in enumerate(support):
                    rx[support[(pos+phase+1) % len(support)]] = qx[j]
            q.append(tuple(qx))
            r.append(tuple(rx))
        yield q, r


def analyse(a, blocks, laws, gains=True):
    n, m = len(a), len(laws)
    d, p, e = projection(a, blocks)
    data = Counter()
    if gains:
        data['gains'] = energy(a, blocks, d, p, e)
    delta = F(sum(mass(q) for q, r in laws), m*n*n)
    peak = lambda t: F(max(sum(pair[t][i][j] for pair in laws)
                           for i, j in product(range(n), repeat=2)), m)
    c0 = peak(0)
    b = F(max(sum(row) for q, r in laws for row in q), n)
    c = max(F(1), b, c0, peak(1), F(max(sum(col) for q, r in laws
                                        for col in zip(*r)), n))
    assert delta > 0
    d4 = fourth(e)
    moments = []
    for q, r in laws:
        assert list(map(sum, q)) == list(map(sum, r))
        q4 = fourth(q)
        qa = [[dot(row, au) for au in a] for row in q]
        ra = [[dot(row, au) for au in a] for row in r]
        qp = [dot(row, pi) for row, pi in zip(q, p)]
        rp = [dot(row, pi) for row, pi in zip(r, p)]
        moments.append((qa, ra, qp, rp))
        # Two errors have different positions of the residual. Keep the signs.
        ep = [[dot(row, eu) for eu in e] for row in q]
        rp_all = [[dot(row, pu) for pu in p] for row in r]
        q_p = [[dot(row, pu) for pu in p] for row in q]
        tr = lambda u, v: sum(dot(row, col) for row, col in zip(u, zip(*v)))
        t1 = tr(ep, ra)
        t2 = tr(q_p, [[dot(row, eu) for eu in e] for row in r])
        assert t1*d + t2 == tr(qa, ra)*d*d - tr(q_p, rp_all)
        assert t1**4 <= q4*d4*n**8*c**4
        assert t2**4 <= q4*d4*n**8*d**4*c**4
        assert (tr(qa, qa)*d*d - tr(q_p, q_p))**4 <= 16*n**4*q4**2*d4*d**4
        data['opposite'] += t1*t2 < 0
    for mixed in (False, True):
        eta = delta/(4*c if mixed else 2*c0)
        tau = delta/(8*c)
        cap = c*c if mixed else b*c0
        test, mask, covered, retained = (F(0),)*4
        for block in blocks:
            if len(block)*len(blocks) < n*eta:
                data['small'] += 1
                continue
            weight = F(n, len(block))
            for (q, r), (qa, ra, qp, rp) in zip(laws, moments):
                if not mixed:
                    r, ra, rp = q, qa, qp
                test += weight * sum(qp[i] for i in block)*sum(rp[i] for i in block)
                mask += weight * sum(qa[i][u]*ra[u][i] for i,u in product(block, repeat=2))
                covered += sum(qp[i] for i in block)
                if mixed:
                    keep = [y for y in range(n) if p[block[0]][y] >= d*tau]
                    good = min(sum(z[i][y] for i in block for y in keep) for z in (q, r))
                    retained += good
                    data['low'] += sum(sum(q[i]) for i in block) > good
            # At the all-ones matrix, the two nonnegative first derivatives
            # bound the absolute cost of either change at ANY mask.
            for u, v in ((0, int(mixed)), (int(mixed), 0)):
                sums = [tuple(sum(pair[v][i][j] for i in block) for j in range(n))
                        for pair in laws]
                for x in block:
                    marginal = [sum(pair[u][x]) for pair in laws]
                    assert weight*max(dot(marginal, col) for col in zip(*sums)) <= cap*m*n*n
        test /= m*n**4*d*d
        mask /= m*n**4
        assert abs(test-mask) <= 2*cap*sum(sum(map(abs, row)) for row in e)/(d*n*n)
        if mixed:
            assert retained >= delta*m*n*n/2
            assert test >= tau**2*delta**2/4
        else:
            assert covered >= delta**2*m*n*n*d/(4*c0)
            assert test >= delta**4/(16*c0**2)
    return data


def partitions():
    stats = Counter()
    for n in range(1, 4):
        for mask in range(1, 1 << (n*n)):
            a = [[(mask >> (i*n+j)) & 1 for j in range(n)] for i in range(n)]
            laws = list(coupled(a))
            stats['supports'] += 1
            for blocks in parts(n):
                stats['partitions'] += 1
                stats.update(analyse(a, blocks, laws))
    print("Nonempty supports, partitions, positive energy jumps, opposite trace errors",
          *(stats[k] for k in ('supports', 'partitions', 'gains', 'opposite')))
    # Trigger both exceptional events of the mixed lower bound.
    n = 24
    a = [[int(j != 0 or i == 0) for j in range(n)] for i in range(n)]
    special = analyse(a, (tuple(range(n-1)), (n-1,)), [(a, a)], False)
    assert (special['small'], special['low']) == (2, 1)
    print("Order 24, one singleton discarded in both tests, one low-density cell")


def low_weight():
    tests = sharp = 0
    # -1 is absent. Zero denotes a cell in A outside the support of Q.
    for n in (1, 2):
        for word in product((-1, 0, 1, 2, 3), repeat=n*n):
            if max(word) <= 0:
                continue
            cells = list(product(range(n), repeat=2))
            support = {t for t, w in zip(cells, word) if w >= 0}
            for cut in (1, 2, 3):
                u = [[w if 0 < w <= cut else 0 for w in word[i:i+n]]
                     for i in range(0, n*n, n)]
                w = [[x*x for x in row] for row in u]
                count = sum(w[x][y]*w[s][t] for (x,t), (s,y) in product(support, repeat=2))
                assert fourth(w) <= cut**4*count
                assert mass(u)**4 <= n**4*fourth(u) <= n**4*count
                tests += 1
                sharp += mass(u)**4 == n**4*count > 0
    print("Low-weight tests, nonzero equalities in the square-root bound", tests, sharp)


def entropy(counts):
    """Integer weights of sum M. The return value is exp(M H)."""
    total = sum(counts.values())
    return F(total**total, prod(w**(w*k) for w,k in Counter(counts.values()).items()))


def check_class(spec, cross, n, s):
    """Work with sets of prefix cells. Every ordering gives the same posterior."""
    m = sum(spec.values())
    pairs = sum(w*sum(cross[x, y] for x,y in combinations(t, 2)) for t,w in spec.items())
    lam = F(pairs, m*comb(s, 2)) if s > 1 else F(0)
    history, marginals = [], []
    for j in range(s):
        next_counts = defaultdict(Counter)
        for t, w in spec.items():
            for old in combinations(t, j):
                next_counts[old].update({x: w for x in t if x not in old})
        d = m * comb(s, j) * (s-j)
        hit, base, exp_dh = F(0), Counter(), F(1)
        for law in next_counts.values():
            exp_dh *= entropy(law)
            base.update(law)
            # M for two independent draws with this posterior, including ties.
            hit += F(sum(law[x]*law[y] for x,y in product(law, repeat=2)
                         if cross[x,y]), sum(law.values()))
        assert sum(base.values()) == d
        marginal = {x: F(w,d) for x,w in base.items()}
        assert not marginals or marginal == marginals[0]
        marginals.append(marginal)
        b = hit/d
        assert exp_dh**2 <= (n**4*b)**d
        assert exp_dh**2 <= (n**4*(F(1,j+1) + 2*lam))**d
        if history:
            prev, old_d, old_b = history[-1]
            den = lcm(d, old_d)
            ratio = prev**(den//old_d) / exp_dh**(den//d)
            assert ratio >= 1
            # log(ratio) >= k log(2) + 2z/(2+z) for ratio=2^k(1+z).
            # log 2 > 693/1000 by four terms of twice atanh(1/3).
            u, v = ratio.numerator, ratio.denominator
            k = u.bit_length() - v.bit_length()
            if u < v << k:
                k -= 1
            assert k >= 0
            margin = F(k*693,1000) + F(2*(u-(v << k)), u+(v << k))
            assert margin >= den*(F(2,3)*old_b-lam)
        history.append((exp_dh, d, b))
    # Exactly remove the random ordering.
    scale = lcm(*(d for _,d,_ in history))
    ordered = prod(e**(scale//d) for e,d,b in history)
    assert ordered == entropy(spec)**(scale//m)*factorial(s)**scale
    window = range(s//4, max(s//4+1, s//2))
    chosen = min(window, key=lambda j: history[j][2])
    return lam, marginals[chosen], pairs, len(history)


def posteriors():
    cells = ((0,0), (0,1), (0,2), (1,0), (1,1), (2,1))
    n, m, a = 3, 3, len(cells)
    cross = {(x,y): ((x[0],y[1]) in cells and (y[0],x[1]) in cells)
             for x,y in product(cells, repeat=2)}
    # All choices have positive probability, with correlated colour labels.
    raw = {w: 1 + (w[2] == w[3]) + w[4] + (w[0] == w[5])
           for w in product(range(m), repeat=a)}
    sizes, classes = Counter(), defaultdict(Counter)
    for word, weight in raw.items():
        size = tuple(word.count(i) for i in range(m))
        sizes[size] += weight
        for i,s in enumerate(size):
            if s:
                classes[size,i][tuple(x for x,c in zip(cells,word) if c == i)] += weight
    total = sum(raw.values())
    first, second = Counter(), Counter()
    budget, cnt, steps = 0, 0, 0
    rhs = entropy(sizes)
    for (size,i), spec in classes.items():
        s = size[i]
        lam, marginal, pairs, h = check_class(spec, cross, n, s)
        rhs *= entropy(spec)
        assert sum(spec.values()) == sizes[size]
        weight = F(s*sizes[size], a*total)
        budget += weight*(1+2*lam*s)
        cnt += pairs
        steps += h
        for x,t in marginal.items():
            first[x] += weight*t
            if s >= 2:
                second[x] += weight*t
    assert rhs >= entropy(raw)
    assert first == Counter(dict.fromkeys(cells, F(1,a)))
    count_direct = sum(w*sum(word[i] == word[j] and cross[cells[i],cells[j]]
                             for i,j in combinations(range(a),2)) for word,w in raw.items())
    assert cnt == count_direct and budget <= 1 + F(8*cnt, total*a)
    keep = sum(second.values())
    assert keep >= F(1,2)
    assert max(second.values())/keep <= F(2,a)
    print("Assignments, size vectors, nonempty classes, prefix levels, retained mass",
          len(raw), len(sizes), len(classes), steps, keep)


def boundary():
    for k in (2, 3, 5, 7, 11):
        n = k*k
        ids = range(n)
        rows = [set() for _ in ids]
        colours = [[None]*n for _ in range(k)]
        for i in ids:
            u, b = divmod(i, k)
            for x in range(k):
                y = (u*x+b) % k
                j = k*x+y
                rows[i].add(j)
                colours[(x-u) % k][i] = j
        assert all(set(p) == set(ids) for p in colours)
        assert all(len(s) == k for s in rows)
        # Repeated rows and repeated columns, with the overlap counted once.
        rect = sum(len(x & y)**2 for x, y in product(rows, repeat=2))
        assert rect == n*(2*k*k-k)
        # d_z counts matchings in N(row) x N(column).
        cols = [{i for i in ids if j in rows[i]} for j in ids]
        alternative = 0
        for p in colours:
            for i, row in enumerate(rows):
                for j in row:
                    dz = sum(p[h] in row for h in cols[j])
                    assert 1 <= dz <= k
                    alternative += 1
        assert alternative == k*n*k
        # Q uniform on A, b = M_A(Q), e^(2H)=(nk)^2.
        assert F(n**4*rect,(n*k)**4) == 2-F(1,k)
        print("Affine incidence, order, k, alternatives, rectangles, scaled fourth power",
              n, k, alternative, rect, 2-F(1,k))

    # Mixed weights. Without E R <= C/n^2 a fixed matching suffices.
    for n in range(2, 33, 2):
        half = range(n//2)
        block = set(product(half, range(n//2, n)))
        diag = {(i,i) for i in range(n)}
        support = block | diag
        hits = sum((x,v) in support and (u,y) in support
                   for (x,y),(u,v) in product(block,diag))
        assert F(hits, len(block)*n) == F(2,n)
        common = sum(min(F(i in half, n//2), F(1,n)) for i in range(n))
        assert common == F(1,2)
    print("Fixed diagonal R, all even n up to 32, mixed trace 2/n and common mass 1/2")


def inverse(p):
    back = [None]*len(p)
    for i, (j,s) in enumerate(p):
        assert back[j] is None
        back[j] = i,s
    return tuple(back)


def chain(p, q):
    """Signed destinations, first applying p to an input, then q."""
    return tuple((q[j][0], s*q[j][1]) for j,s in p)


def letter(p):
    return p, inverse(p)


def join(g, h):
    return tuple(chain(x, y) for x,y in zip(g,h))


def opposite(g):
    return tuple(map(inverse,g))


def act(g, b):
    return tuple(tuple(s*t*b[i][j] for j,t in g[1]) for i,s in g[0])


def support_check(b, maps, domains):
    graphs = set()
    for p, dom in zip(maps, domains):
        assert len(set(i for i,s in p)) == len(b)
        for i in dom:
            assert (i,p[i][0]) not in graphs
            graphs.add((i,p[i][0]))
        for i,j in combinations(dom,2):
            assert p[i][1]*b[p[i][0]][j] == -p[j][1]*b[p[j][0]][i]


def preimages(g, indices):
    return tuple(tuple(p[i] for i in indices) for p in opposite(g))


def short_system():
    # Normalized B=A^T. Alter two of the signed completions off their domains.
    b = ((1,-1,-1,-1), (1,1,-1,1), (1,1,1,-1), (1,-1,1,1))
    signs = ((1,1,1,1), (1,-1,1,-1), (1,-1,-1,1), (1,1,-1,-1))
    maps = [tuple((i^z,s) for i,s in enumerate(row)) for z,row in enumerate(signs)]
    domains = [set(range(4)) for p in maps]
    support_check(b, maps, domains)
    for z in (2,3):
        domains[z] -= {0,z}
        p = list(maps[z])
        p[0], p[z] = p[z],(p[0][0],-p[0][1])
        maps[z] = tuple(p)
    support_check(b, maps, domains)
    return b, maps, domains


def signed_words(b, maps, length, probes):
    action = [letter(p) for p in maps]
    n = len(b)
    identity = letter(tuple((i,1) for i in range(n)))
    cases = {}
    groups = defaultdict(list)
    for word in product(range(len(maps)), repeat=length):
        prev = [identity]
        for z in word:
            prev.append(join(prev[-1], action[z]))
        g = prev[-1]
        zcode = preimages(g, probes)
        groups[zcode].append(word)
        cases[word] = prev, zcode
        for j,z in enumerate(word):
            v = join(opposite(prev[j]), g)
            w = join(opposite(prev[j+1]), g)
            vb, wb = act(v,b), act(w,b)
            for i,(y,s) in enumerate(maps[z]):
                assert vb[i][y] == wb[y][i]
    return cases, groups


def bad(b, g):
    return frozenset((i,j) for i,(before,after) in enumerate(zip(b,act(g,b)))
                     for j,(x,y) in enumerate(zip(before,after)) if x != y)


@cache
def cover(cells, n, limit):
    """Minimum removal by trying row sets and choosing columns greedily."""
    cols = [0]*n
    for i, j in cells:
        cols[j] |= 1 << i
    best, residue = 2*n+1, None
    for count in range(n+1):
        if count >= best:
            break
        for rm in combinations(range(n), count):
            alive = ((1 << n)-1) ^ sum(1 << i for i in rm)
            sizes = sorted((((alive & col).bit_count(),j) for j,col in enumerate(cols)),
                           reverse=True)
            left = sum(k for k,j in sizes)
            m = 0
            while left > limit:
                left -= sizes[m][0]
                m += 1
            if count+m < best:
                best = count+m
                drop = {j for k,j in sizes[:m]}
                residue = frozenset((i,j) for i,j in cells if i not in rm and j not in drop)
                assert len(residue) == left
    return best, residue


def shortlist(b, g, maps, domains, length):
    n = len(b)
    drops, residue = cover(bad(b, g), n, 4*length*n)
    labels = frozenset(z for z,(p,t) in enumerate(zip(maps, domains))
                       if 2*sum((i,p[i][0]) in residue for i in t) >= n)
    assert len(labels) <= 8*length
    return drops, labels


def posterior_copy():
    b, maps, domains = short_system()
    length, m = 3, len(maps)
    cases, groups = signed_words(b, maps, length, (1,2))
    M = len(cases)
    h = [entropy(Counter((w[:j], z) for w,(_,z) in cases.items()))
         for j in range(length+1)]
    costs = [m**M*h[j]/h[j+1] for j in range(length)]
    assert prod(costs) == h[0] and min(costs)**length <= h[0]
    width = lcm(*map(len, groups.values()))
    total = width*M
    for j in range(length):
        joint, recovered, copies = Counter(), Counter(), Counter()
        for word,(initial,z) in cases.items():
            first = opposite(initial[j])
            v = join(first, initial[-1])
            for w in groups[z]:
                k = width//len(groups[z])
                copies[w] += k
                new = cases[w][0][-1]
                approx = join(first, new)
                # Reindexing both signed destinations preserves their distances.
                for part in (0,1):
                    before = sum(x != y for x,y in zip(initial[-1][part], new[part]))
                    after = sum(x != y for x,y in zip(v[part], approx[part]))
                    assert before == after
                joint[word[j],approx] += k
                recovered[approx] += k
        assert copies == Counter(dict.fromkeys(cases,width))
        conditional = entropy(joint)/entropy(recovered)
        assert 1 <= m**total/conditional <= costs[j]**width
        choices = {g: shortlist(b,g,maps,domains,length)[1] for g in recovered}
        success = sum(w for (label,g), w in joint.items() if label in choices[g])
        top = max(map(len,choices.values()))
        assert conditional <= 2**total*top**success*m**(total-success)
        print("Signed posterior, position, code classes, scale, list hit probability",
              j+1, len(groups), total, F(success,total))


def exceptional():
    n = 16
    b = tuple(tuple((1-2*(i%2)) if i == j else (1 if j < i else -1)
                    for j in range(n)) for i in range(n))
    identity = tuple((i,1) for i in range(n))
    p = tuple((i^1,1) if i < 8 else (8+(i+3)%8,-1) for i in range(n))
    maps = [identity,p]
    domains = [set(range(1,15)), set(range(8))]
    support_check(b,maps,domains)
    stats = Counter()
    for length in range(1,5):
        for word in product((0,1,-1), repeat=length):
            g = letter(identity)
            # Track the exceptions of g(z) against -B^T and of B against -B^T.
            rows, cols = set(), set()
            budget = 0
            for z in reversed(word):
                i = abs(z)
                budget += 2+n-len(domains[i])
                extra = set(range(n)) - domains[i]
                er = extra | {0,15}
                ec = {maps[i][x][0] for x in extra} | {0,15}
                t = letter(maps[i])
                if z == -1:
                    t = opposite(t)
                    er = {x for x,(y,s) in enumerate(t[0]) if y in er}
                    ec = {x for x,(y,s) in enumerate(t[1]) if y in ec}
                rows = er | {x for x,(y,s) in enumerate(t[0]) if y in rows}
                cols = ec | {x for x,(y,s) in enumerate(t[1]) if y in cols}
                g = join(t,g)
            assert max(len(rows),len(cols)) <= budget
            assert sum(i not in rows and j not in cols for i,j in bad(b,g)) <= 2*length*n
            drops, labels = shortlist(b,g,maps,domains,length)
            assert drops <= 2*budget
            stats['words'] += 1
            stats['active'] += drops > 0
            stats['max'] = max(stats['max'], drops)
    print("Signed words, nontrivial minimum covers, maximum number removed",
          stats['words'],stats['active'],stats['max'])
    assert stats['active'] > 0

    # Dropping graph disjointness: arbitrarily many identical labels survive.
    p = tuple((i^1,1) for i in range(n))
    support_check(b,[p],[range(n)])
    drops, residue = cover(bad(b,letter(p)),n,4*n)
    assert drops == 0 and all((i,i^1) in residue for i in range(n))
    print("Without disjointness, nine copies of one label exceed 8L at L = 1")


if __name__ == "__main__":
    partitions()
    low_weight()
    posteriors()
    boundary()
    posterior_copy()
    exceptional()
