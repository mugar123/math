"""Search for equally weighted common-marginal orientations of density 1/2.

Install python-sat and run this file with the number of vertices, number
of times (even), and a conflict budget. A timeout is reported as UNKNOWN.
All successful models are verified directly without using the clauses.
"""
from itertools import combinations
from collections import Counter
import sys
import json
from pysat.solvers import Solver
from pysat.formula import IDPool

def build(r,n,solver):
    assert n%2==0 and 3<=r
    I,T=range(r),range(n)
    pool=IDPool()
    edge=lambda i,j,t:pool.id(('w',i,j,t))
    assigns=lambda i,t,y:pool.id(('perm',i,t,y))
    def clause(*x):
        solver.add_clause(list(x))
    def one(values):
        clause(*values)
        for x,y in combinations(values,2):clause(-x,-y)
    def lex(left,right):
        # Words are in order of decreasing lexicographic value
        flag=None
        for x,y in zip(left,right):
            if flag is None:
                clause(x,-y)
            else:
                clause(-flag,x,-y)
            f=pool.id()
            if flag is None:
                clause(f,x,y)
                clause(f,-x,-y)
            else:
                clause(-flag,f,x,y)
                clause(-flag,f,-x,-y)
            flag=f
    # Row zero supplies the reference multiset. The other rows permute it.
    for i,j in combinations(I,2):
        for t in T:
            x,y=edge(i,j,t),edge(j,i,t)
            clause(-x,-y)
            clause(x,y)
    for i in range(1,r):
        for t in T:
            one([assigns(i,t,y) for y in T])
            one([assigns(i,y,t) for y in T])
            for y in T:
                a=assigns(i,t,y)
                for j in I:
                    x,b=edge(i,j,t),edge(0,j,y)
                    clause(-a,x,-b)
                    clause(-a,-x,b)
    # The simultaneous permutation of times sorts the reference row.
    for t in T:
        clause(edge(0,0,t) if t<n//2 else -edge(0,0,t))
    for t in range(n-1):
        lex([edge(0,j,t) for j in I],[edge(0,j,t+1) for j in I])
    # Other vertices can be ordered so those in the first reference set
    # come first. Re-sorting times after that may only fix more leading ones.
    for j in range(1,r-1):
        clause(edge(0,j,0),-edge(0,j+1,0))
    return edge

def check(w):
    r=len(w[0])
    rows=[Counter(g[i] for g in w) for i in range(r)]
    assert all(c==rows[0] for c in rows)
    assert all(sum((g[0]>>j)&1 for g in w)==len(w)//2 for j in range(r))
    for g in w:
        for i,j in combinations(range(r),2):
            assert ((g[i]>>j)&1)+((g[j]>>i)&1)==1
    return len(rows[0])

def main(r,n,budget=100000):
    with Solver(name='cadical195') as solver:
        edge=build(r,n,solver)
        solver.conf_budget(budget)
        result=solver.solve_limited()
        data={'r':r,'n':n,'status':{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[result]}
        if result:
            s=set(solver.get_model())
            w=[[sum(1<<j for j in range(r) if edge(i,j,t) in s)
                for i in range(r)] for t in range(n)]
            data['support']=check(w)
            data['rounds']=w
        print(json.dumps(data),flush=True)

if __name__=='__main__': main(*map(int,sys.argv[1:]))
