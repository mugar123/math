"""Pruebas finitas de giros_escasos.md. Sin dependencias externas."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations
from random import Random

from verifica_giros_completos import EXAMPLES, conflicts, verify_proper
from verifica_potencias_giros import DATA

SEED = 81028634
rng = Random(SEED)


def turns(t):
    for e, f in permutations(t, 2):
        if t[e] != t[f]:
            continue
        x, v = e
        u, y = f
        h, hole = (x, y), (u, v)
        if h in t:
            assert hole not in t
            yield ((e, f, h, hole), ((x, u), (y, v), (t[e], t[h])))


def key_pairs(p):
    return tuple(frozenset(v) for v in p)


def check_multiplicity(n, omega):
    buckets = defaultdict(list)
    global_count = Counter()
    seen = set()
    for roles, pairs in omega:
        for i, coord in enumerate(key_pairs(pairs)):
            global_count[i, coord] += 1
        for a, v in enumerate(roles):
            buckets[a, v].append(pairs)
            for b in range(a):
                entry = a, v, b, roles[b]
                assert entry not in seen
                seen.add(entry)
    assert max(global_count.values(), default=0) <= 2*n
    for items in buckets.values():
        ps = [key_pairs(u) for u in items]
        for slot in (0, 1, 2):
            assert max(Counter(u[slot] for u in ps).values()) <= (2 if slot == 2 else 1)
    return buckets


def test_distribution(q):
    # Dos diferencias en una coordenada, con o sin letra común.
    for pair in [(0, 2), (2, 0), (1, 2), (2, 1), (2, 3)]:
        cnt = Counter(((x[0]-x[1]) % q, (x[pair[0]]-x[pair[1]]) % q)
                      for x in product(range(q), repeat=4))
        assert len(cnt) == q*q and set(cnt.values()) == {q*q}


def local_variance(buckets, q):
    # Calcular las covarianzas exactas del modelo diagonal no nulo.
    theta = Fraction(q-1, q**3)
    for vertex, items in buckets.items():
        degree = len(items)
        even = []
        for p in items:
            other = [r for r in items if p != r and
                     any(a == b for a, b in zip(key_pairs(p), key_pairs(r)))]
            assert len(other) <= 1
            if other:
                assert p[2] == other[0][2][::-1]
                even.append((p, other[0]))
        # Si las parejas de color están invertidas comparten d salvo signo,
        # y hay que acertar las cuatro diferencias restantes independientes.
        overlap = Fraction(q-1, q**5)
        var = (degree*(theta-theta*theta) +
               len(even)*(overlap-theta*theta))/(degree*theta)**2
        assert var <= 2/(degree*theta)


def check_real(t, family, a, b, c):
    def score(p):
        return a[p[0]]+b[p[1]]+c[t[p]]
    good = []
    for e, f, h, _ in family:
        if score(e) == score(f) == score(h):
            good.append((e, f, h))
    new_cost = sum((a[h[0]]+b[h[1]]+c[t[e]]-score(h))**2
                   for e, _, h in good)
    L = max(map(abs, a+b+c))
    assert new_cost <= 36*L*L*(len(t)-len(good))
    left = 0
    for p in t:
        x, y = p
        i = t[p]
        s = score(p)
        if all(h != p for _, _, h in good):
            left -= (a[x]+b[y]-s)**2
        if all(e != p for e, _, _ in good):
            left -= 2*a[x]*c[i]+c[i]**2-2*s*c[i]
        if all(f != p for _, f, _ in good):
            left -= 2*b[y]*c[i]
    assert new_cost == left
    return len(good)


def check_table(n, X, Y, coeff=None):
    k = len(X)
    cells = [[((X[t]+i) % n, (Y[t]+i) % n)
              for t in range(k)] for i in range(n)]
    t = {p: i for i in range(n) for p in cells[i]}
    assert len(t) == n*k and not conflicts(t)
    verify_proper(t)
    all_turns = list(turns(t))
    buckets = check_multiplicity(n, all_turns)
    for q in (2, 3, 5):
        local_variance(buckets, q)
    out = {e: f for row in cells for e, f in zip(row, row[1:]+row[:1])}
    family = [r for r, p in all_turns if out[r[0]] == r[1]]
    assert len(family) == n*k
    for role in range(4):
        assert len({r[role] for r in family}) == len(family)
    for _ in range(100):
        p = [z for z in family if rng.randrange(4)]
        check_real(t, p, *[[rng.randrange(-3, 4) for x in range(n)]
                           for _ in range(3)])
    print("Orden", n, "marcas", len(t), "giros", len(all_turns),
          "familia", len(family))
    if coeff is not None:
        a, b, c = [[(i*v) % n for i in range(n)] for v in coeff]
        assert all((a[x]+b[y]+c[t[x, y]]) % n == 0 for x, y in t)
        cnt = Counter()
        for e, f, h, hole in family:
            x, v = e
            u, y = f
            d = (a[x]-a[u]) % n
            assert d == (b[y]-b[v]) % n == (c[t[e]]-c[t[h]]) % n != 0
            cnt[d] += 1
        print("  Sumas cero módulo", n, "desplazamientos", sorted(cnt.items()),
              "giros con igualdad real", check_real(t, family, a, b, c))


if __name__ == "__main__":
    print("Semilla", SEED)
    for q in range(2, 10):
        test_distribution(q)
    for vals, coeff in zip(DATA, [(1, 4, 2), (1, 9, 1)]):
        check_table(*vals, coeff)
    for n, X, Y, _ in EXAMPLES:
        check_table(n, X, Y)
    print("Diferencias independientes para módulos de 2 a 9.")
    print("Varianzas locales exactas para módulos 2, 3 y 5.")
    print("Identidad real en 400 elecciones de etiquetas y recortes.")
