"""Finite checks for the product sampling and Gaussian crossing notes.

No floating-point calculation here is used to prove an asymptotic result.
Run with OPENBLAS_NUM_THREADS=1 python3 -B experiments/product_sampling.py.
"""
from itertools import permutations, product
from math import sqrt
from random import Random

import numpy as np


def composition(a,b):
    return tuple(a[x] for x in b)


def inverse(a):
    idx = [0]*len(a)
    for x,y in enumerate(a):
        idx[y] = x
    return tuple(idx)


def relation(a,b):
    return composition(inverse(a),b)


def normalized(a,b,o):
    return composition(inverse(relation(o,b)),composition(relation(a,b),relation(o,a)))


def basis(q):
    u = np.zeros((q,q))
    u[:,0] = 1/sqrt(q)
    for l in range(1,q):
        u[:l,l] = 1/sqrt(l*(l+1))
        u[l,l] = -l/sqrt(l*(l+1))
    assert np.allclose(u.T@u,np.eye(q))
    return u


def block(u,p):
    return u.T@u[list(p)]


def kron_many(mats):
    h = np.ones((1,1))
    for m in mats:
        h = np.kron(h,m)
    return h


def op(m):
    lo,hi = np.linalg.eigvalsh(m)[[0,-1]]
    return max(hi,-lo)


def one_letter(q):
    group = list(permutations(range(q)))
    o = group[-1]
    u = basis(q)[:,1:]
    k = np.block([[block(u,normalized(a,b,o)) for b in group] for a in group])/len(group)
    assert np.allclose(k,k.T)
    lam = op(k)
    assert abs(lam-1/(q-1)) < 1e-10
    print(f"q={q}  types={len(group)}  centered norm={lam:.6f}")


def sample(q,k,r,seed):
    rng = Random(seed)
    group = list(permutations(range(q)))
    labels = [tuple(rng.choice(group) for _ in range(k)) for _ in range(r)]
    o = group[-1]
    vals = list(product(range(q),repeat=k))
    pos = dict(zip(vals,range(len(vals))))
    n = len(vals)
    f = np.array([[rng.randrange(2) for _ in vals] for _ in labels])
    h = np.zeros_like(f)
    h0 = np.zeros_like(f)
    f0 = np.zeros_like(f)
    def apply(s,x):
        return pos[tuple(p[y] for p,y in zip(s,x))]
    ls = [tuple(relation(o,a) for a in label) for label in labels]
    for i,sp in enumerate(ls):
        f0[i] = f[i,[apply(sp,x) for x in vals]]
    for i,a in enumerate(labels):
        for j,b in enumerate(labels):
            rel = tuple(relation(x,y) for x,y in zip(a,b))
            normal = tuple(normalized(x,y,o) for x,y in zip(a,b))
            for z in vals:
                h[i,pos[z]] += f[j,apply(rel,z)]
                h0[i,pos[z]] += f0[j,apply(normal,z)]
        assert np.array_equal(h0[i],h[i,[apply(ls[i],x) for x in vals]])
    assert (h0*f0).sum() == (h*f).sum()
    assert h.sum()==r*f.sum()
    print(f"k={k} q={q} r={r} seed={seed}  active={f.sum()}/{r*n}  "
          f"crossings={(h*f).sum()}/{r*r*n} (including diagonal)")

    u = basis(q)
    full_basis = kron_many([u]*k)
    fhat = f@full_basis
    hhat = h@full_basis/r
    norms = [[] for _ in range(k+1)]
    for mask in product((False,True),repeat=k):
        ix = [i for i,x in enumerate(vals) if tuple(map(bool,x)) == mask]
        mats = [u[:,1:] if flag else u[:,:1] for flag in mask]
        def mat(a,b):
            return kron_many(block(v,relation(x,y)) for v,x,y in zip(mats,a,b))
        kernel = np.block([[mat(a,b) for b in labels] for a in labels])/r
        assert np.allclose(kernel,kernel.T)
        assert np.allclose(kernel@fhat[:,ix].ravel(),hhat[:,ix].ravel())
        lam = op(kernel)
        norms[sum(mask)].append(lam)
        assert np.linalg.norm(hhat[:,ix]) <= lam*np.linalg.norm(fhat[:,ix])+1e-9
    for d,values in enumerate(norms):
        print(f"  degree={d}  components={len(values)}  max norm={max(values):.6f}")


if __name__=="__main__":
    for q in (2,3,4,5):
        one_letter(q)
    sample(3,3,24,810031)
    sample(6,2,20,810032)
    sample(7,2,24,810033)

