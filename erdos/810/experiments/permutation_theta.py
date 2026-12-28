"""Explore the Lovasz theta LP/SDP of the marked permutation graph.

Numerical experiments only. Requires numpy, scipy, clarabel.
The matrices are indexed by two Young diagrams of size q sharing an immediate
predecessor.  The variables a_mu and b_{mu,nu} are Fourier block entries.
"""
import math
import sys
import itertools
from functools import lru_cache

import numpy as np
import scipy.sparse as sp
import clarabel


@lru_cache(None)
def parts(n, bound):
    if n == 0:
        return [()]
    return [(v,)+p for v in range(min(n,bound),0,-1)
            for p in parts(n-v,v)]


@lru_cache(None)
def rem(mu):
    result = {}
    for i, t in enumerate(mu):
        if i+1 == len(mu) or t > mu[i+1]:
            nu = mu[:i]+((t-1,) if t>1 else ())+mu[i+1:]
            result[nu] = t-i
    return result


@lru_cache(None)
def dim(mu):
    return sum(dim(nu) for nu in rem(mu)) if mu else 1


def swap(rho, mu, nu, m):
    if mu not in rem(rho) or nu not in rem(mu) or m not in rem(rho) or nu not in rem(m):
        return 0
    d = 1/(rem(rho)[mu]-rem(mu)[nu])
    return d if mu == m else math.sqrt(1-d*d)


def program(q):
    mu_list = parts(q-1, q-1)
    names = [(mu,) for mu in mu_list]+[(mu,nu) for mu in mu_list for nu in rem(mu)]
    # scale all variables by d_mu^2 and the rows by d_mu
    pos = dict(zip(names, range(len(names))))
    constraints = [clarabel.ZeroConeT(1)]
    trip = [(0,i,1) for i in range(len(mu_list))]
    row = 1
    ext = {mu:[] for mu in mu_list}
    for r in parts(q,q):
        for mu in rem(r):
            ext[mu].append(r)
    for r in parts(q,q):
        for s in sorted(set(itertools.chain.from_iterable(ext[mu] for mu in rem(r)))):
            common = sorted(rem(r).keys() & rem(s).keys())
            n = len(common)
            constraints.append(clarabel.PSDTriangleConeT(n) if n>1 else clarabel.NonnegativeConeT(1))
            for j,m in enumerate(common):
                for i,mu in enumerate(common[:j+1]):
                    if i==j:
                        trip.append((row,pos[mu,],-1))
                    coeff = -math.sqrt((2 if i!=j else 1)*dim(m)*dim(mu))*(q-1)
                    for nu in rem(mu).keys() & rem(m).keys():
                        c = coeff*dim(nu)*swap(s,mu,nu,m)
                        for f in rem(r):
                            d = c*swap(r,mu,nu,f)*swap(r,m,nu,f)/dim(f)**2
                            if d:
                                trip.append((row,pos[f,nu],d))
                    row += 1
    rows, cols, values = zip(*trip)
    A = sp.csc_matrix((values, (rows, cols)), shape=(row,len(names)))
    A.sum_duplicates()
    obj = np.zeros(len(names))
    obj[0] = -1
    obj[len(mu_list)] = -(q-1)
    b = np.zeros(row)
    b[0] = 1
    return obj, A, b, constraints, names


def solve(q, verbose=False):
    obj, A, b, constraints, names = program(q)
    settings = clarabel.DefaultSettings()
    settings.verbose=False
    settings.tol_gap_abs=1e-10
    settings.tol_feas=1e-10
    settings.tol_gap_rel=1e-10
    problem = clarabel.DefaultSolver(sp.csc_matrix((len(obj),len(obj))),obj,A,b,constraints,settings)
    result = problem.solve()
    print("q=%2d  multiplier=%13.9f   bound=%14.8f   %s   variables=%d"%(q,
          -result.obj_val, -q*q/result.obj_val, result.status,len(obj)),flush=True)
    if verbose:
        for i,k in enumerate(names):
            if abs(result.x[i])>1e-7:
                print(k, '%.9f'%result.x[i], '%.9f'%(result.x[i]/dim(k[0])**2))


if __name__ == '__main__':
    args = list(map(int,sys.argv[1:]))
    for q in args:
        solve(q,len(args)==1)

