"""Integer checks for the sign estimate in notes/swap-lists.md. Python 3."""
from collections import defaultdict
from itertools import product
from random import Random


def sign_instance(n, rng):
    """Two partial swaps form a union of paths and even cycles off fixed cells."""
    edges = defaultdict(list)
    maps = []
    for i in range(2):
        p = list(range(n))
        rng.shuffle(p)
        inv = [p.index(y) for y in range(n)]
        rows = set(range(n))
        if i:
            rows.remove(rng.randrange(n))
        for x, u in product(rows, repeat=2):
            if x != u:
                edges[x, p[u]].append((u, p[x]))
        maps.append((p, inv, rows))
    H = {}
    for e in product(range(n), repeat=2):
        if e not in H:
            H[e] = rng.choice((-1, 1))
            stack = [e]
            while stack:
                a = stack.pop()
                for b in edges[a]:
                    if b in H:
                        assert H[a] == -H[b]
                    else:
                        H[b] = -H[a]
                        stack.append(b)
    return H, maps


def board_instance(support=(0, 1, 2, 4)):
    n = 7
    H = {(x, y): (1 if (y-x) % n in support else -1)
         for x, y in product(range(n), repeat=2)}
    maps = []
    for j in range(n):
        p = [(2*x+j) % n for x in range(n)]
        rows = {x for x in range(n) if H[x, p[x]] == 1}
        maps.append((p, [p.index(y) for y in range(n)], rows))
    return H, maps


def move(e, p):
    x, y = e
    return p[1][y], p[0][x]


def act(e, word):
    for p in word:
        e = move(e, p)
    return e


def defect(H, pm):
    p, inv, rows = pm
    for x, u in product(rows, repeat=2):
        if x != u:
            assert (H[x, p[u]], H[u, p[x]]) != (H[x, p[x]],)*2
    s = len(rows)
    b = sum(H[x, p[u]] == H[u, p[x]] for x, u in product(rows, repeat=2))
    if all(H[x, p[x]] == 1 for x in rows):
        e = sum(H[x, p[u]] == 1 for x, u in product(rows, repeat=2))
        assert b == s*s - 2*e + 2*s
    return b, len(p)-s


def pull(H, word):
    """Classify each entry by the first time a coordinate leaves its domain."""
    n = len(word[0][0])
    lost = set()
    failures = set()
    for e in product(range(n), repeat=2):
        a = e
        for pm in word:
            p, inv, rows = pm
            if a[0] not in rows or inv[a[1]] not in rows:
                lost.add(e)
                break
            a = move(a, pm)
        else:
            if H[a] != (-1)**len(word)*H[e]:
                failures.add(e)
    errors, holes = zip(*(defect(H, pm) for pm in word))
    assert len(failures) <= sum(errors)
    assert len(lost) <= 2*n*sum(holes)
    bad_rows = {x for x in range(n) if all((x, y) in lost for y in range(n))}
    bad_cols = {y for y in range(n) if all((x, y) in lost for x in range(n))}
    assert all(x in bad_rows or y in bad_cols for x, y in lost)
    if len(lost) < n*n:
        assert len(bad_rows) + len(bad_cols) <= 2*sum(holes)
    return sum(holes), failures


def one_word(H, maps, word, rng):
    n = len(word[0][0])
    assert len(word) % 2 == 0
    # Retain exact images except for two deliberately corrupted coordinates.
    u = [act((x, 0), word)[0] for x in range(n)]
    v = [act((0, y), word)[1] for y in range(n)]
    assert sorted(u) == sorted(v) == list(range(n))
    if n > 20:
        a, b = rng.randrange(n), rng.randrange(n)
        u[a] = (u[a]+1) % n
        v[b] = (v[b]-1) % n
        E = 2
    else:
        E = 0
    matching = [{(x, p[x]) for x in rows} for p, inv, rows in maps]
    tests = active = long_hits = true_hits = 0
    for j in range(len(word)):
        prefix, suffix = word[:j], word[j:]
        holes, failures = pull(H, suffix)
        later = pull(H, suffix[1:])[1] if len(suffix) > 1 else set()
        for candidate, M in zip(maps, matching):
            tests += 1
            hits = 0
            for e in M:
                x, y = act(e, reversed(prefix))
                assert act((x, y), word) == act(e, suffix)
                hits += (H[u[x], v[y]] != (-1)**len(suffix)*H[e])
            assert abs(hits-len(M & failures)) <= 2*holes+E
            if candidate == word[j]:
                assert hits >= len(M) - 2*holes - E - len(later & M)
            if (2*holes+E)*8 <= n:
                active += 1
                if 2*hits >= n:
                    assert 8*len(M & failures) >= 3*n
                    long_hits += 1
                    true_hits += candidate == word[j]
    return tests, active, long_hits, true_hits


def main():
    rng = Random(810128)
    H, maps = board_instance()
    assert sum(defect(H, p)[0] for p in maps) == 28
    total = [0]*4
    words = 0
    for H, maps in [board_instance(), board_instance((0, 1, 2))] + [sign_instance(n, rng) for n in (31, 37, 43)]:
        n = len(maps[0][0])
        for length in ((2, 4) if n < 20 else (2, 4, 6)):
            for word in product(maps, repeat=length):
                words += 1
                result = one_word(H, maps, word, rng)
                total = [a+b for a, b in zip(total, result)]
    print("word products", words)
    print("candidate checks", total[0], "within coordinate budget", total[1])
    print("large scores within budget", total[2], "including actual step", total[3])


if __name__ == '__main__':
    main()

