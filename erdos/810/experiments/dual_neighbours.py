"""Finite checks for notes/dual-neighbours.md using only the standard library."""
from collections import Counter
from itertools import combinations, permutations

def undirected(n):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        a = [set() for _ in range(n)]
        for t,(x,y) in enumerate(edges):
            if (mask >> t) & 1:
                a[x].add(y)
                a[y].add(x)
        yield a

def automorphic(n):
    count, hit, total, full = 0,0,0,0
    for a in undirected(n):
        for p in permutations(range(n)):
            if not all({p[y] for y in a[x]} == a[p[x]] for x in range(n)):
                continue
            count += 1
            crossed = any(p[u] in a[x] and p[x] in a[u] for x,u in combinations(range(n),2))
            if crossed:
                continue
            matched = [x for x in range(n) if p[x] in a[x]]
            if not matched:
                continue
            hit += 1
            full += len(matched) == n
            total += len(matched)
            for x in matched:
                y,w = p[x],p.index(x)
                assert a[y] & a[w] == {x}
    print("order automorphisms compatible_nonempty occurrences perfect",
          n,count,hit,total,full)

def cube(k):
    n = 1 << k
    counts = [Counter() for _ in range(3)]
    groups = [set(range(i,n,k)) for i in range(k)]
    for x in range(n):
        i = x % k
        for y in range(n):
            if y & (1 << i):
                continue
            w = y + (1 << i)
            counts[0][x,y] += 1
            counts[1][x,w] += 1
            counts[2][y,w] += 1
    assert sum(counts[0].values()) == n*n//2
    assert max(counts[0].values()) == max(counts[1].values()) == 1
    for (y,w),m in counts[2].items():
        common = set().union(*(groups[i] for i in range(k)
                           if not y & (1 << i) and w & (1 << i)))
        assert len(common) == m
    assert max(counts[2].values()) == (n+k-1)//k
    print("cube order triples max_YW",n,n*n//2,max(counts[2].values()))

if __name__ == "__main__":
    for size in range(2,6):
        automorphic(size)
    for k in range(2,10):
        cube(k)
