"""Supporting exact checks for the fusion bounds. Run with python3 verify.py.

We compare polynomial coefficients, enumerate the two-rail splitter records
and check the scalar estimates with rational arithmetic. The optical model,
analytic inequalities and averaging arguments rely on the written proof.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod


def check(label, actual, expected):
    if actual != expected:
        raise ArithmeticError(f"{label} gave {actual!r}, expected {expected!r}")


def splitters():
    # Rows of sqrt(2) U in input order A0, A1, B0, B1.
    rows = [(1, 0, sign, 0) for sign in (1, -1)]
    rows += [(0, 1, 0, sign) for sign in (1, -1)]
    for i, j in product(range(4), repeat=2):
        dot = sum(a * b for a, b in zip(rows[i], rows[j]))
        check("splitter row Gram", dot, 2 * (i == j))

    total = success = Q(0)
    for i, j in combinations_with_replacement(range(4), 2):
        x, y = rows[i], rows[j]
        # C = A / (2 sqrt(1 + [i=j])) in the normalized number basis.
        A = [[x[a] * y[b+2] + y[a] * x[b+2] for b in range(2)] for a in range(2)]
        scale = 4 * (1 + (i == j))
        gram = [[Q(sum(u * v for u, v in zip(r, s)), scale) for s in A] for r in A]
        probability = (gram[0][0] + gram[1][1]) / 4
        total += probability
        if i // 2 != j // 2:
            check("cross-rail Gram", gram, [[Q(1, 4), 0], [0, Q(1, 4)]])
            success += probability
        else:
            check("same-rail Gram determinant", gram[0][0] * gram[1][1] - gram[0][1]**2, 0)
    check("splitter probabilities", (total, success), (1, Q(1, 2)))


def hollow_det(d):
    """Leibniz expansion. A variable is indexed by the omitted pair's complement."""
    out = Counter()
    for perm in permutations(range(d)):
        if any(i == j for i, j in enumerate(perm)):
            continue
        factors = [tuple(k for k in range(d) if k != i and k != j)
                   for i, j in enumerate(perm)]
        inversions = sum(i > j for i, j in combinations(perm, 2))
        out[tuple(sorted(factors))] += (-1)**inversions
    return out


def pair(r):
    # Expand the density (r-1)(1-x)^(r-2). The x^k term contributes a
    # denominator n+k+1 to its nth moment. Clear (n+1)...(n+r-1) and
    # compare coefficients in n to verify the moment 1/binom(n+r-1,n).
    numerator = [0] * (r - 1)
    for k in range(r - 1):
        term = [(r - 1) * (-1)**k * comb(r - 2, k)]
        for j in range(1, r):
            if j != k + 1:
                # Multiply by n+j, coefficients in ascending order.
                term = [a + j * b for a, b in zip([0] + term, term + [0])]
        numerator = [a + b for a, b in zip(numerator, term)]
    check(f"rank {r} moments", numerator, [factorial(r - 1)] + [0] * (r - 2))

    # Integrate (1-x)^(2/3) against that density by x = 1-u^3.
    power = 2 + 3 * (r - 2) + 2
    return Q(3 * (r - 1), power + 1)


def qutrit():
    check("three-mode determinant", hollow_det(3), {((0,), (1,), (2,)): 2})
    pair2, pair3 = pair(2), pair(3)
    check("overlap integrals", (pair2, pair3), (Q(3, 5), Q(3, 4)))
    volume = pair2 * pair3**2
    frame = volume * 3**2 / factorial(3)
    check("triple and frame bounds", (volume, frame), (Q(27, 80), Q(81, 160)))
    # Cube to include the 2^(2/3) determinant factor exactly.
    check("qutrit bound cubed", 2**2 * (frame / 3)**3, 4 * Q(27, 160)**3)


def four_rails():
    modes = range(4)
    edges = list(combinations(modes, 2))
    pairings = [(e, f) for e, f in combinations(edges, 2) if set(e).isdisjoint(f)]
    check("pairing count", len(pairings), 3)
    det = Counter()
    for z, w in product(pairings, repeat=2):
        det[tuple(sorted(z + w))] += 2 * (z == w) - 1
    check("four-mode determinant", hollow_det(4), det)

    # Compare ||(K^dagger)^2 |0>||^2 in three expansions. Polynomial keys
    # (z,w) denote z times conjugate(w), each a product of two edge variables.
    # Every term in each expansion uses at most four mode labels, each with
    # equal multiplicity on both sides. Relabelling thus covers any port count.
    amplitudes = defaultdict(list)
    normal, collision = Counter(), Counter()
    for e, f in product(edges, repeat=2):
        z = tuple(sorted((e, f)))
        amplitudes[tuple(sorted(e + f))].append(z)
        normal[z, z] += 2     # 2 (sum |a_e|^2)^2
        collision[z, z] += 4  # 4 (sum |a_e|^2)^2

    fock = Counter()
    for occupation, terms in amplitudes.items():
        weight = prod(factorial(n) for n in Counter(occupation).values())
        for z, w in product(terms, repeat=2):
            fock[z, w] += weight

    # Add ||T T^dagger||_F^2, where T is symmetric and hollow.
    for i, j, k, ell in product(modes, repeat=4):
        if {i, j}.isdisjoint({k, ell}):
            indices = ((i, k), (j, ell), (j, k), (i, ell))
            ik, jl, jk, il = (tuple(sorted(edge)) for edge in indices)
            normal[tuple(sorted((ik, jl))), tuple(sorted((jk, il)))] += 1
    check("normal ordering", normal, fock)

    for z in pairings:
        collision[z, z] -= 8  # -8 U
        for w in pairings:
            collision[z, w] += 4  # 4 |sum z|^2
    check("occupation decomposition", collision, fock)

    # On the line of ones, 2I-J has eigenvalue -1. On its complement it is 2I.
    penalty = Q(2 - abs(2 - len(pairings)), len(pairings))
    slope, offset = 2 - 2 * penalty, penalty / 2
    check("increasing bound in U", slope > 0, True)
    check("determinant bound at U = 1/2", slope / 2 + offset, Q(5, 6))


def plane_tests():
    # In plane coordinates the conjugated input test is J u. Compare all
    # coefficients of conjugate(u_i v_j) u_k v_l in
    # conjugate(det[u,v]) det[v,u] = |u^dagger v|^2 - ||u||^2 ||v||^2.
    J = ((0, -1), (1, 0))
    for i, j in product(range(2), repeat=2):
        check("input Gram", sum(row[i] * row[j] for row in J), int(i == j))
        for k, ell in product(range(2), repeat=2):
            check("output cross term", J[j][i] * J[k][ell],
                  (i == ell) * (j == k) - (i == k) * (j == ell))


def two_plane_bound():
    # Discrepancy gives sum |s_i q_j - s_j q_i| <= 4e. Half the
    # positive part costs e. The one-sided marginal discrepancy costs e.
    cutoff = Q(1, 3)
    near, far = Q(4, 2 * 2), Q(3 + 1, 2)
    bad = (near / (1 - 2 * cutoff), far / (1 - 2 * cutoff))  # e, e/a
    switched = (2 * (bad[0] + 1), 2 * bad[1])
    check("bad mass after switching", switched, (8, 12))

    marginal = (cutoff / 2)**2
    angular = (2 * 2)**2  # two Cramer numerators, each <= 2 sqrt(a)
    mass = 3**2           # sum p_k p_l
    ha, hb = Q(mass * angular, 2), mass / marginal
    ea, ea_inv = mass + 2 * switched[0], 2 * switched[1]
    eb = Q(mass, 2)
    check("coefficients of H, E_A and E_B", (ha, hb, ea, ea_inv, eb),
          (72, 324, 25, 24, Q(9, 2)))

    # D = d(d-1), a = 1/(144D), beta = 1/(648(d-1)).
    # After multiplication by D, 2 <= fixed + (rate + ea/D) D(d-1) delta.
    fixed = ha / 144 + hb / 648
    rate = ea_inv * 144 + eb * 648
    check("summed two-plane constants", (fixed, rate), (1, 6372))
    check("two-plane contradiction for D >= 6", fixed + (rate + ea / 6) / 6400 < 2, True)


def single_cap_bound():
    # A band has ratio 4 and cap probability t^2/16. After Jensen and
    # Cauchy-Schwarz the squared coefficient of sqrt(delta/t) is as follows.
    band_sq = 4 * (3 + 1) / Q(1, 4)**2
    series = 1 / (1 - Q(1, 2))
    check("squared band and series constants", (band_sq, band_sq * series**2), (256, 1024))
    # Multiply by D, set t_0 = 1/(12D) and delta <= 1/(32768 D^3).
    radicand = band_sq * series**2 * 12 / 32768
    room = 1 - Q(3, 12) - Q(1, 2 * 32768 * 6**2)  # D >= 6
    check("single cap radicand", radicand, Q(3, 8))
    check("single cap contradiction", room > 0 and room**2 > radicand, True)


if __name__ == "__main__":
    splitters()
    qutrit()
    four_rails()
    plane_tests()
    two_plane_bound()
    single_cap_bound()
    print("PASS  Splitters, hollow determinants, overlap constants and pair-creation norm")
    print("PASS  Plane test coefficients and gap arithmetic (6400 and 32768)")
