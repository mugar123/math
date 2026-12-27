"""Finite witness to the lost collinearity in base p and small exhaustive tests."""
from itertools import product
from collections import Counter

def digits(x,p,k):
    return tuple((x//p**i)%p for i in range(k))

def summary(p,k):
    q=p**k
    good=bad=0; counter=None
    for b,d in product(range(q),range(1,q)):
        for t in range(2,p):
            expected=tuple((a+t*h)%p for a,h in zip(digits(b,p,k),digits(d,p,k)))
            actual=digits(b+t*d,p,k)
            if actual!=expected:
                bad+=1
                if counter is None:counter=(b,d,t,expected,actual)
            else:good+=1
    print('p,k',p,k,'agree,disagree',good,bad,'first difference',counter)

def smallest(p,k):
    q=p**k
    assert q<=9
    # Invariance by translation on the intercepts permits b_0=0.
    # Enumerate exactly by depth first search, pruning by the occupied counts.
    pts=[set() for _ in range(p)]
    values=[[[ (b+t*d)%q for t in range(p)] for b in range(q)] for d in range(q)]
    best=(p*q,None)
    def dfs(B,total):
        nonlocal best
        if total>=best[0]:return
        d=len(B)
        if d==q:best=total, list(B);return
        for b in (range(q) if d else (0,)):
            new=[(p_set,x) for p_set,x in zip(pts,values[d][b]) if x not in p_set]
            if total+len(new)>=best[0]:continue
            for st,x in new:st.add(x)
            dfs(B+[b],total+len(new))
            for st,x in new:st.remove(x)
    dfs([],0)
    print('p,k',p,k,'minimum total projected sizes for Z/(p^k), t=0,...,p-1, all slopes',best)

if __name__=='__main__':
    for p in (3,5,7,11):
        summary(p,2)
    for p,k in [(3,1),(3,2),(5,1),(7,1)]:smallest(p,k)
