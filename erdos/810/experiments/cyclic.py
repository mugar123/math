"""Finite witness generator for non-positivity of the crossed colour operator."""
from itertools import combinations
from crosses import direct,algebra,operator
import math

def test(n,a):
    # An element r of S records the allowed residue y-x.
    # A rectangle from one matched pair has residues r, r+(a-1)t, r+a*t, r-t.
    forbids={sum(1<<j for j in {r,(r+(a-1)*t)%n,(r+a*t)%n,(r-t)%n}) for r in range(n) for t in range(1,n)}
    best=None
    for size in range(n,1,-1):
        for extras in combinations(range(2,n),size-2):
            s=(0,1)+extras
            mask=sum(1<<j for j in s)
            if any(mask&f==f for f in forbids):continue
            g=[[(y-a*x)%n+1 if (y-x)%n in s else 0 for y in range(n)] for x in range(n)]
            mat,v=operator(g)
            h=n*v-size
            score=int(h@mat@h)
            # A normalized negative vector with a different constant is also useful.
            c=int((mat@v).sum())
            val=int(v.sum())*int(mat.sum())-c*c
            if best is None or val<best[0]:
                best=(val,score,s,c)
            if val<0:
                assert direct(g)==algebra(g)==0
                print('n,a,S, |E|, <1,L1>, <1,LA>, det, <nA-|S|,L(nA-|S|)>')
                print(n,a,s,int(v.sum()),int(mat.sum()),c,val,score)
                return True
        if best is not None:break
    return False

if __name__=='__main__':
    for n in (5,7,11,13,17,19,23,29,31):
        if any(test(n,a) for a in range(2,n-1)):break
