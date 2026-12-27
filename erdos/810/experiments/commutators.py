"""Check both orders of composition and the reduction in notes/commutators.md.

Run python3 -B experiments/commutators.py in the project root.
"""
from itertools import permutations, combinations
from crosses import partial_latin

def valid(grid):
    for row in grid:
        assert len(set(row)-{0})==sum(bool(x) for x in row)
    for i,j in combinations(range(len(grid)),2):
        a,b=grid[i],grid[j]
        common=[y for y in range(len(a)) if a[y] and b[y]]
        if set(a[y] for y in common)&set(b[y] for y in common):
            return False
    return True

def convert(rows, n):
    s=sum(bool(x) for x in rows[0])
    offset=2*n
    gens=[]
    for row in rows:
        real=[j for j,x in enumerate(row) if x]
        assert len(real)==s
        first=[offset+x-1 if x else offset+n+j for j,x in enumerate(row)]
        first+=sorted(set(range(offset,2*offset))-set(first))
        second=real+sorted(set(range(offset))-set(real))
        gens.append(first+second)
    return gens,range(offset,offset+s)

def disjoint(gens, S):
    return all(not {a[b[x]] for x in S}&{b[a[x]] for x in S}
               for a,b in combinations(gens,2))

def table(gens, S):
    n=len(gens[0])
    grid=[]
    for g in gens:
        assert sorted(g)==list(range(n))
        row=[0]*n
        for x in S:
            row[g[x]]=g[g[x]]+1
        grid.append(row)
    return grid

def benchmark(k):
    return [[x^(2<<j)^((x>>1&(2**j-1)).bit_count()%2)
             for x in range(2**(k+1))] for j in range(k)]

if __name__=="__main__":
    for n in (1,2,3):
        tested=passed=0
        for rows in partial_latin(n):
            if len({sum(bool(x) for x in row) for row in rows})!=1:continue
            g,S=convert(rows,n)
            check=disjoint(g,S)
            assert check==valid(rows)==valid(table(g,S))
            tested+=1
            passed+=check
        print("size equal_row_size admissible",n,tested,passed)
    for n in (2,3,4,5):
        cases=good=table_ok=0
        S=range(n//2)
        for g in combinations(permutations(range(n)),2):
            ok=disjoint(g,S)
            v=valid(table(g,S))
            assert not ok or v
            table_ok+=v
            cases+=1
            good+=ok
        print("order permutation_pairs disjoint valid_tables",n,cases,good,table_ok)
    for k in (3,5,7,9,12):
        g=benchmark(k)
        S=range(0,2**(k+1),2)
        assert disjoint(g,S) and valid(table(g,S))
        assert all(p[p[i]]==i for p in g for i in range(len(p)))
        print("benchmark order permutations set_size",len(g[0]),k,len(S))
