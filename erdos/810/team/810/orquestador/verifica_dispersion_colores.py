"""Finite rational checks for dispersion_colores and entropia_soporte."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from random import Random


def norm_four(m, n):
    return sum(sum(m.get((i, j), 0) * m.get((k, j), 0) for j in range(n))**2
               for i, k in product(range(n), repeat=2))


def moment(q, a, weight=None):
    total = 0
    for (x,y), w in q.items():
        for (u,v), s in q.items():
            total += w*s*a.get((x,v),0)*a.get((u,y),0)*(weight[x,u] if weight else 1)
    return total


def restrictions(n, rnd):
    cells = list(product(range(n), repeat=2))
    support = {c: 1 for c in cells if rnd.randrange(3)}
    assert support
    laws = []
    for _ in range(6):
        w = {c: rnd.randrange(1, 7) for c in support}
        s = sum(w.values())
        laws.append({c: F(t, s) for c,t in w.items()})
    def mean(vals):
        return F(sum(vals), len(laws))
    def avg_test(p, weight=None):
        return mean(moment(q, p, weight) for q in laws)
    c_limit = n*n * max(mean(q[c] for q in laws) for c in support)
    b_limit = n * max(sum(q.get((x,y), 0) for y in range(n))
                      for q in laws for x in range(n))
    count = 0
    for cut in product(range(2), repeat=n):
        parts = [tuple(x for x in range(n) if cut[x] == k) for k in set(cut)]
        p = {}
        for block in parts:
            for x in block:
                for y in range(n):
                    p[x,y] = F(sum(support.get((u,y),0) for u in block), len(block))
        # delta=1/2, eta chosen so that C*eta<=delta/2.
        eta = 1/(4*c_limit)
        big = [i for i in parts if F(len(i), n)*len(parts) >= eta]
        weight = Counter({(x,u): F(n,len(i)) for i in big for x,u in product(i,repeat=2)})
        active = {x for i in big for x in i}
        assert mean(sum(q[x,y]*p[x,y] for x,y in support if x in active) for q in laws) >= 1/(16*c_limit)
        assert avg_test(p, weight) >= 1/(256*c_limit*c_limit)
        d = {c: p[c]-support.get(c,0) for c in cells}
        assert abs(avg_test(p, weight)-avg_test(support, weight)) <= 2*b_limit*c_limit*sum(map(abs,d.values()))/(n*n)
        for q in laws:
            lhs = abs(moment(q,p)-moment(q,support))
            assert lhs**4 <= 16*n**4 * norm_four(q,n)**2 * norm_four(d,n)
            for threshold in (F(1,n*n), F(2,n*n), F(3,n*n)):
                q0 = {c:t for c,t in q.items() if t<=threshold}
                assert norm_four(q0,n) <= threshold**2 * moment(q0,support)
        count += 1
    print("order", n, "support", len(support), "cuts", count)


def posterior():
    # A finite assignment law, without imposing properness.
    cells = ((0,0),(0,1),(1,0),(1,2),(2,1))
    a = len(cells)
    support = {c: 1 for c in cells}
    words = list(product(range(3), repeat=a))
    weights = {w:F(1+w[0]+w[-1]) for w in words}
    total = sum(weights.values())
    posterior_mass = Counter()
    size_law = Counter()
    for w in words:
        s = tuple(w.count(i) for i in range(3))
        size_law[s] += weights[w]/total
    for s, prob in size_law.items():
        source = [(w, weights[w]/(prob*total)) for w in words
                  if tuple(w.count(i) for i in range(3)) == s]
        for i,k in enumerate(s):
            if k == 0:
                continue
            j = k//3
            conditional = {}
            baseline = Counter()
            for word, pw in source:
                available = tuple(c for c,l in zip(cells,word) if l==i)
                orderings = list(permutations(available, j+1))
                for seq in orderings:
                    conditional.setdefault(seq[:-1],Counter())[seq[-1]] += pw/len(orderings)
                for c in available:
                    baseline[c] += pw/k
            marginal = Counter()
            for opts in conditional.values():
                mass = sum(opts.values())
                q = {c:w/mass for c,w in opts.items()}
                assert moment(q,support) >= sum(t*t for t in q.values())
                for c,p in q.items():
                    marginal[c] += p*mass
            assert baseline == marginal
            for c,t in marginal.items():
                posterior_mass[c] += prob*k/a*t
    assert posterior_mass == Counter({c:F(1,a) for c in cells})
    print("assignments", len(words), "sizes", len(size_law),
          "cell weights", tuple(map(str,posterior_mass.values())))


if __name__ == "__main__":
    seed = 810280925
    print("seed", seed)
    rng = Random(seed)
    for n in range(2, 5):
        restrictions(n, rng)
    posterior()
