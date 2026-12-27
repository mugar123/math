"""Exact finite checks for the grade and matrix calculations.

Run python3 -B experiments/tensor_rank.py. Requires NumPy.
"""
from itertools import permutations, product
from math import prod
from random import Random
import numpy as np

def eliminate(a,p):
    a=a.copy()%p
    k=0
    piv=[]
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[k:,j])
        if not len(nz): continue
        i=int(nz[0])+k
        a[[k,i]]=a[[i,k]]
        a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
        c=a[:,j].copy()
        c[k]=0
        mask=np.flatnonzero(c)
        a[mask]=(a[mask]-c[mask,None]*a[k])%p
        piv.append(j)
        k+=1
        if k==len(a): break
    return a,piv

def inv(a,p):
    n=len(a)
    out,cols=eliminate(np.column_stack((a,np.eye(n,dtype=int))),p)
    assert cols==list(range(n))
    return out[:,n:]

def flag(q):
    e=np.eye(q,dtype=int)
    return np.column_stack([np.ones(q,dtype=int)]+[e[j]-e[0] for j in range(1,q-1)]+[e[0]])

def check_letters(q,p):
    f=flag(q)
    g=inv(f,p)
    count=0
    for pi in permutations(range(q)):
        u=np.eye(q,dtype=int)[:,pi]
        v=g@u@f%p
        assert not np.any(v[1:,0]) and not np.any(v[-1,:-1])
        count+=1
    print("q characteristic permutations flag cutoff",q,p,count,(q-2)**(2*(q-2))<q**q)

def tensor(xs):
    a=np.ones((1,1),dtype=int)
    for x in xs:a=np.kron(a,x)
    return a

def sample(q,p,k,r,rng):
    N=q**k
    us=[tensor([np.eye(q,dtype=int)[:,rng.sample(range(q),q)] for _ in range(k)])
        for _ in range(r)]
    K=np.block([[v.T@u for v in us] for u in us])
    # Select one independent family greedily. Check the original set condition.
    order=rng.sample(range(r*N),r*N)
    chosen=[]
    for i in order:
        if not K[i,chosen].any():chosen.append(i)
    assert np.array_equal(K[np.ix_(chosen,chosen)],np.eye(len(chosen),dtype=int))
    masks=[np.array([i*N+j in chosen for j in range(N)],dtype=int) for i in range(r)]
    for i,j in product(range(r),repeat=2):
        if i!=j:assert (us[i]@masks[j])@(us[j]@masks[i])==0
    rank=len(eliminate(K,p)[1])
    assert rank>=len(chosen)
    F=tensor([flag(q)]*k)
    iF=inv(F,p)
    G=np.block([[iF@v.T@u@F%p for v in us] for u in us])
    assert len(eliminate(G,p)[1])==rank
    grades={}
    for j,digits in enumerate(product(range(q),repeat=k)):
        grade=tuple(0 if d==0 else 2 if d==q-1 else 1 for d in digits)
        grades.setdefault(grade,[]).extend(range(j,r*N,N))
    for a,b in product(grades,repeat=2):
        block=G[np.ix_(grades[b],grades[a])]
        if not all(x>=y for x,y in zip(a,b)):assert not block.any()
        else:
            d=[1,q-2,1]
            bound=prod(d[x]*d[y]*sum(d[y:x+1]) for x,y in zip(a,b))
            assert len(eliminate(block,p)[1])<=bound
    print("q k r N rank chosen grade_pairs",q,k,r,N,rank,len(chosen),len(grades)**2)

if __name__=="__main__":
    rng=Random(8101539)
    for q,p in [(3,3),(4,2),(5,5),(6,2)]:
        check_letters(q,p)
        sample(q,p,2,8,rng)
    sample(3,3,3,7,rng)
