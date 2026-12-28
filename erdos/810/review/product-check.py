"""Independent finite tests for three notes on crossings.

Run OPENBLAS_NUM_THREADS=1 python3 -B review/product-check.py.
The only dependency outside the standard library is NumPy. No experiment
modules, data files, numerical optimization, or network access are used.
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from random import Random

import numpy as np


def marked(q):
    """Build the whole matrix from S, then prove positivity over the integers."""
    m = factorial(q - 1)
    verts = list(product(permutations(range(q)), range(q)))
    index = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    # Keep a zero block for x = u. Use the same q-dimensional ambient
    # coordinates in each summand H_z. Y has scale (q-1)*sqrt(m/(q-2)).
    Y = np.zeros((n, q, q, q, q), dtype=np.int64)
    fiber = np.zeros((n, q*q), dtype=np.int64)
    for i, (p, x) in enumerate(verts):
        z = p[x]
        fiber[i, x*q+z] = 1
        for u in range(q):
            if u != x:
                Y[i, x, u, z] = -1
                Y[i, x, u, z, z] = 0
                Y[i, x, u, z, p[u]] += q-1

    def gram(A):
        B = A.reshape(n, -1)
        return B @ B.T, B @ A.swapaxes(1, 2).reshape(n, -1).T

    plain, flip = gram(Y)
    summed, flip_sum = gram(Y.sum(axis=3))
    assert not np.any(fiber.T @ plain)
    assert np.array_equal(plain @ plain, (m*(q-1)**2//(q-2))*plain)
    t = q*q-3*q+1
    den = (q-2)**2*t
    a, b, d = (q-1)*t, (q-1)**2*(q-2), (q-1)*(2*q-3)
    scale = m*(q-1)**2*(q-2)*t
    A = (scale*np.eye(n, dtype=np.int64) + (scale//m)*(1-fiber@fiber.T)
         + d*(summed-plain) - a*flip - b*(flip_sum-flip))
    assert np.array_equal(A, A.T) and A.min() >= 0
    assert np.all(A.diagonal() == scale) and np.all(A.sum(axis=0) == scale*q*q)
    edges = 0
    for i, (p, x) in enumerate(verts):
        for j, (s, u) in enumerate(verts):
            if j != i and p[u] == s[x]:
                assert A[i, j] == 0
                edges += 1
    assert edges == n*(factorial(q)-1)

    # Adjacent transpositions of sources and targets generate a transitive
    # group. Check its generators to reduce a matrix identity to one column.
    for j in range(q-1):
        swap = list(range(q))
        swap[j:j+2] = [j+1, j]
        left = [index[tuple(swap[y] for y in p), x] for p, x in verts]
        right = [index[tuple(p[y] for y in swap), swap[x]] for p, x in verts]
        for action in (left, right):
            assert np.array_equal(A[np.ix_(action, action)], A)

    # Candidate eigenvalues suggested by compressing the flip to arrays
    # with zero row sums. The exact test does not assume that spectrum.
    roots = {0, scale, q*q*scale}
    for E in (0, Fraction(q*(q-2), q-1)):
        for T in (1, -1, Fraction(1, q-1)):
            root = Fraction(scale, den)*(den+d*(E-1)-T*(a+b*(E-1)))
            assert root >= 0 and root.denominator == 1
            roots.add(int(root))
    # Use arbitrary precision from here on.
    A = A.astype(object)
    v = np.zeros(n, dtype=object)
    v[0] = 1
    for root in sorted(roots):
        v = A @ v - root*v
    assert not np.any(v)
    print(f"theta q={q}: {n*n} entries, {edges} ordered edges, "
          f"scale={scale}, annihilating roots={sorted(roots)}")


def gaussian():
    """Finite prefix, influence, and degree checks in a nonreciprocal example."""
    k, q = 4, 4
    states = list(product(range(q), repeat=k))
    n = len(states)
    labels = [(0, 0, 1, 0), (0, 1, 2, 1), (0, 1, 2, 1),
              (1, 1, 0, 2), (2, 2, 1, 2)]
    weights = np.array([3, 1, 2, 1, 4], dtype=np.int64)
    r, total = len(labels), int(weights.sum())
    rng = Random(810428)
    rel = {(i, j): rng.sample(range(q), q) if i != j else list(range(q))
           for i, j in product(range(3), repeat=2)}
    assert any(rel[j, i][rel[i, j][x]] != x
               for i, j, x in product(range(3), range(3), range(q)))
    f = np.array([[rng.randrange(2) for _ in states] for _ in labels])
    assert np.any(f[1] != f[2])

    def move(s, t, x):
        y = 0
        for a, b, z in zip(s, t, x):
            y = q*y + rel[a, b][z]
        return y

    # h is scaled by total. Test conditional means for every prefix length.
    h = np.array([[sum(w*f[j, move(s, t, x)]
                       for j, (w, t) in enumerate(zip(weights, labels)))
                   for x in states] for s in labels])
    for l in range(k+1):
        bins = {}
        for w, t, row in zip(weights, labels, f):
            partial = row.reshape(q**l, -1).sum(axis=1)
            bins[t[:l]] = bins.get(t[:l], 0) + w*partial
        pred = [[sum(y[move(s, t, x)] for t, y in bins.items())
                 for x in product(range(q), repeat=l)] for s in labels]
        assert np.array_equal(h.reshape(r, q**l, -1).sum(axis=-1), pred)

    # The three nonconstant Walsh characters of a uniform four-letter
    # alphabet form an orthonormal block with correlated entries.
    W = np.array([[1, a, b, a*b] for a, b in product((-1, 1), repeat=2)])
    W2 = np.kron(W, W)
    W4 = np.kron(W2, W2)
    F, H = f @ W4, h @ W4
    assert np.array_equal(H @ W4.T, n*h)
    active = np.array(states) != 0
    deg = active.sum(axis=1)
    for S in product((False, True), repeat=k):
        mask = (active == S).all(axis=1)
        assert np.all((H[:, mask]**2).sum(axis=1) <=
                      total*(weights @ (F[:, mask]**2).sum(axis=1)))
    mass = ((weights @ (F**2)) * (2**(k-deg))) @ active
    assert mass.sum() <= n*n*total*2**k
    order = np.argsort(-mass)
    for d in range(k+1):
        infl = ((H**2)*(deg <= d)) @ active[:, order]
        assert np.all(infl * np.arange(1, k+1) <= n*n*total**2*2**d)
        assert np.all(infl.sum(axis=1) <= n*n*total**2*d)

    # Exact cubature for expressions of degree <= 2 in each scalar normal.
    # The independent signs represent moments only, not a Gaussian law.
    cube = np.array(list(product((-1, 1), repeat=6)))
    G = np.repeat(cube, len(cube), axis=0)
    Gp = np.tile(cube, (len(cube), 1))

    def suffix(M, multiplier):
        one = np.full((len(M), 1), multiplier, dtype=np.int64)
        left, right = np.hstack((one, M[:, :3])), np.hstack((one, M[:, 3:]))
        return (left[:, :, None]*right[:, None, :]).reshape(len(M), 16)

    U, V, R = suffix(G, 1), suffix(Gp, 1), suffix(3*G+4*Gp, 5)
    sdeg = deg[:16]
    assert np.array_equal(R.T @ R, (25**2*len(R))*np.eye(16, dtype=np.int64))
    for base, corr in ((U, 3), (V, 4)):
        assert np.array_equal(R.T @ base,
                              np.diag(len(R)*corr**sdeg*5**(2-sdeg)))
    prefix_mean = 16*h.reshape(-1, 16).sum(axis=1)
    discrepancies = []
    for d in range(k+1):
        retained = H*(deg <= d)
        coeff = (W2 @ retained.reshape(r, 16, 16)).reshape(-1, 16)
        X, Y = coeff @ U.T, coeff @ V.T
        assert np.array_equal(X.sum(axis=1), len(U)*coeff[:, 0])
        assert np.array_equal((X**2).sum(axis=1), len(U)*(coeff**2).sum(axis=1))
        assert np.sum((prefix_mean-coeff[:, 0])**2) <= 16*np.sum((retained-H)**2)
        # Test the mixed-moment version of (8) for phi(t)=t^2. The
        # discrepancy at finite d comes from missing prefix coefficients.
        bound = int(max(abs(X).max(), abs(Y).max(), abs(prefix_mean).max()))
        assert bound**3 * len(U) < 2**63
        left = (X*X*Y).sum(axis=1)
        right = (X*X).sum(axis=1)
        assert np.array_equal(left, coeff[:, 0]*right)
        discrepancies.append(int(np.count_nonzero(left != prefix_mean*right)))
    assert discrepancies[1] and not any(discrepancies[2:])
    print(f"prefix q=4 k=4: {r} indices, {len(set(labels))} type words, "
          f"seed=810428, cubature nodes={len(U)}, "
          f"prefix omissions affecting mixed moment (cutoffs 0..4)={discrepancies}")


def sampling():
    """Nonuniform product law. Use full coordinate projections, no basis."""
    tol = 1e-10
    orbits = [(0, 1), (2, 3, 4), (5,)]
    q, pi = 6, np.array([1., 2., 3.])/6
    L = np.array([range(q), [2, 0, 5, 1, 4, 3], [5, 2, 3, 4, 0, 1]])
    normalized = np.tile(np.arange(q), (3, 3, 1))
    normalized[1, 2] = [1, 0, 3, 4, 2, 5]
    normalized[2, 1] = np.argsort(normalized[1, 2])
    raw = np.empty_like(normalized)
    for i, j in product(range(3), repeat=2):
        raw[i, j, L[i]] = L[j, normalized[i, j]]
    for i, j in product(range(3), repeat=2):
        assert np.array_equal(raw[i, j, raw[j, i]], np.arange(q))
        assert np.array_equal(raw[0, i], L[i])
    states = np.arange(q*q)
    words = list(product(range(3), repeat=2))
    mass = np.kron(pi, pi)
    sample = [0, 1, 1, 3, 4, 5, 7, 8]
    r = len(sample)
    f = np.array([((i+5)*states+states**2+3*i) % 13 < 5
                  for i in range(r)], dtype=np.int64)
    relabel = np.array([q*L[a, states//q]+L[b, states%q] for a, b in words])

    def maps(rel):
        return np.array([[q*rel[a, c, states//q]+rel[b, d, states%q]
                          for c, d in words] for a, b in words])

    def counts(F, moves):
        return np.array([sum(F[j, moves[s, t]] for j, t in enumerate(sample))
                         for s in sample])

    def transport(F):
        return np.take_along_axis(F, relabel[sample], axis=1)

    coord = maps(normalized)
    h = counts(f, maps(raw))
    F, H = transport(f), transport(h)
    assert np.array_equal(counts(F, coord), H)
    assert np.sum((h-1)*f) == np.sum((H-1)*F)

    def op(X):
        return np.linalg.norm(X, 2)

    def proj(O, active):
        J = np.ones((len(O), len(O)))/len(O)
        return np.eye(len(O))-J if active else J

    def blocks(U):
        a, b, d, e = U.shape
        return U.transpose(0, 2, 1, 3).reshape(a*d, b*e)

    def weighted(U, mu):
        return blocks(np.sqrt(np.outer(mu, mu))[:, :, None, None]*U)

    def close(A, B):
        assert np.max(abs(A-B)) < tol

    norms = {}
    for O in orbits:
        # Lifting to q! letters, with the copy index fixed by every action.
        copies = factorial(q)//len(O)
        rep = np.repeat(np.eye(len(O), dtype=np.int64), copies, axis=0)
        maps_on_O = np.searchsorted(O, normalized[:, :, O])
        assert np.array_equal(np.array(O)[maps_on_O], normalized[:, :, O])
        for i, j in product(range(3), repeat=2):
            lifted = (copies*maps_on_O[i, j, :, None]+np.arange(copies)).ravel()
            assert np.array_equal(rep[lifted], rep[:, maps_on_O[j, i]])
            assert np.array_equal(rep[lifted].sum(axis=0),
                                  np.full(len(O), copies))
        for flag in range(1+(len(O) > 1)):
            P = proj(O, flag)
            U = np.eye(len(O))[maps_on_O] @ P
            norms[O, flag] = op(weighted(U, pi))
            if flag:
                assert norms[O, flag] < 1-tol
            else:
                close(norms[O, flag], 1)

    spaces = 0
    for O, T in product(orbits, repeat=2):
        pos = np.array([q*x+y for x, y in product(O, T)])
        dim = len(pos)
        pull = np.searchsorted(pos, coord[:, :, pos])
        assert np.array_equal(pos[pull], coord[:, :, pos])
        for a, b in product(range(1+(len(O)>1)), range(1+(len(T)>1))):
            P = np.kron(proj(O, a), proj(T, b))
            U = np.eye(dim)[pull] @ P
            K = weighted(U, mass)
            close(K, K.T)
            close(op(K), norms[O, a]*norms[T, b])
            # Rows of the integral operator in orthonormal coordinates.
            rows = blocks(U*np.sqrt(mass)[None, :, None, None]).reshape(9, dim, -1)
            gram = rows.transpose(0, 2, 1) @ rows
            close((mass[:, None, None]*gram).sum(axis=0), K.T @ K)
            A = rows[sample].reshape(r*dim, -1)/np.sqrt(r)
            AA = A @ A.T
            close(A.T @ A, gram[sample].mean(axis=0))
            Kr = blocks(U[np.ix_(sample, sample)])/r
            close(Kr, Kr.T)
            close(Kr @ F[:, pos].ravel(), (H[:, pos] @ P).ravel()/r)
            error = Kr @ Kr-AA
            block_bound = 0.
            for i, j in product(range(r), repeat=2):
                s, t = sample[i], sample[j]
                all_products = U[s] @ U[:, t]
                mean = (mass[:, None, None]*all_products).sum(axis=0)
                I, J = slice(dim*i, dim*(i+1)), slice(dim*j, dim*(j+1))
                close(mean, r*AA[I, J])
                centered = all_products[sample]-mean
                close(r*error[I, J], centered.mean(axis=0))
                other = [l for l in range(r) if l != i and l != j]
                remainder = r*error[I, J]-centered[other].sum(axis=0)/r
                assert op(remainder) <= 2*len({i, j})/r+tol
                block_bound = max(block_bound, op(r*error[I, J]))
            assert op(error) <= block_bound+tol
            assert op(Kr)**2 <= op(K)**2+op(A.T @ A-K.T @ K)+block_bound+tol
            spaces += 1
    assert spaces == 25
    print(f"sampling q=6 k=2: 9 orbit products, {spaces} spaces, "
          f"{spaces*r*r} blocks, tolerance={tol}, "
          f"off-diagonal crossings={np.sum((h-1)*f)}/{r*r*q*q}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    gaussian()
    sampling()
    for size in (4, 5):
        marked(size)
