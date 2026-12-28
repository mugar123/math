"""Exact coefficient and orbit checks of the marked permutation certificate."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial


def coefficients(q):
    t = q*q-3*q+1
    a = F(q-1, (q-2)**2)
    b = F((q-1)**2,(q-2)*t)
    d = F((q-1)*(2*q-3),(q-2)**2*t)
    L = F(q*(q-2),q-1)
    assert 0 < d <= a < b
    assert 1-d > b-a
    assert 1+d*(L-1) == a+b*(L-1)
    return a,b,d


def test(q):
    # The action of S_q x S_q is transitive, so use (id, 0) as first vertex.
    a,b,d = coefficients(q)
    m = factorial(q-1)
    def vector(z,h):
        return [(q-1)*(r==h)-(r!=z) for r in range(q)]
    vec = [[vector(z,h) for h in range(q)] for z in range(q)]
    dot = [[[sum(a0*b0 for a0,b0 in zip(vec[0][h],vec[w][l]))
             for l in range(q)] for h in range(q)] for w in range(q)]
    i = tuple(range(q))
    count = edges = 0
    row = F(0)
    for p in permutations(i):
        for y in range(q):
            count += 1
            w = p[y]
            # entries multiplied by m
            if y:
                entry = 1-F(q-2,(q-1)**2)*(b if w else a)*dot[w][y][p[0]]
            elif w:
                entry = 1+F(q-2,(q-1)**2)*d*sum(dot[w][j][p[j]] for j in i[1:])
            else:
                entry = m*(i==p)
            row += entry
            assert entry >= 0
            if not y and p==i:
                assert entry == m
            elif y==p[0]:
                assert entry==0
                edges += 1
    assert row == m*q*q
    assert edges == factorial(q)-1
    print(f"q={q}  entries={count}  edges={edges}  row_sum={row/m}")


if __name__ == "__main__":
    for q in range(4,10001):
        coefficients(q)
    print("Scalar identities and inequalities verified for 4 <= q <= 10000.")
    for q in range(4,9):
        test(q)

