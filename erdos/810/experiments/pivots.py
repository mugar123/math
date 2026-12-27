"""Verify the column construction by finite enumeration. t = -1 is a blank."""
from collections import defaultdict
from fractions import Fraction
from itertools import product, combinations

def check(tab):
    rows = len(tab)
    cols = len(tab[0])
    occ = defaultdict(list)
    for i, row in enumerate(tab):
        assert len(row) == cols
        for j, v in enumerate(row):
            if v != -1:
                occ[v].append((i, j))
    for cells in occ.values():
        for (i,j),(u,v) in combinations(cells,2):
            assert i!=u and j!=v
            assert tab[i][v] == -1 or tab[u][j] == -1
    return sum(map(len,occ.values())), len(occ)

def on_row(row, cols, q, dead):
    out=[]
    for y in cols:
        word=sum(1<<j for j in range(q) if row[y[j]] != -1)
        if not (dead>>word)&1:
            for j in range(q):
                b=1<<j
                if word&b and (dead>>(word^b))&1:
                    out.append((j, y[:j]+y[j+1:], row[y[j]]))
                    break
            else:
                out.append(-1)
        else:
            out.append(-1)
    return out

def certify(a,q):
    r,n=len(a),len(a[0])
    cols=list(product(range(n),repeat=q))
    count,m = check(a)
    ev=best=tested=0
    for dead in range(1<<(1<<q)):
        b=[on_row(row,cols,q,dead) for row in a]
        bcount,bc=check(b)
        assert bc<=q*m*n**(q-1)
        ev+=bcount*3**((1<<q)-dead.bit_count())
        best=max(best,bcount)
        tested+=1
    expect=Fraction(ev,4**(1<<q)*r*n**q)
    theory=sum(Fraction(3,4)*(1-(1-Fraction(sum(x!=-1 for x in row),4*n))**q)
               for row in a)/r
    assert expect==theory
    print('r n q tested, initial, expected, max density', r,n,q,tested,
          Fraction(count,r*n),expect,Fraction(best,r*n**q))

def incidence(r,t):
    ys=list(combinations(range(r),t))
    a=[[tuple(u for u in y if u!=x) if x in y else -1 for y in ys] for x in range(r)]
    count, m=check(a)
    assert Fraction(count,r*len(ys))==Fraction(t,r)
    assert Fraction(m,len(ys))==Fraction(t,r-t+1)
    print('incidence rows width colours density',r,len(ys),m,Fraction(t,r))

if __name__=='__main__':
    for q in (1,2,3):
        certify([[0,1,-1],[-1,0,1],[1,-1,0]],q)
        certify([[0,-1,1],[-1,2,-1],[1,0,-1]],q)
    for r in (4,8,12,16):
        incidence(r,3*r//4)
