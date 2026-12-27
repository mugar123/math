"""Control del caso anidado de B-89. Universos binarios pequeños, pesos exactos."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from sys import argv

def subsets(xs):
    return [frozenset(x for i, x in enumerate(xs) if mask >> i & 1)
            for mask in range(1,1<<len(xs))]

def test(ps, plant):
    words=list(product((0,1), repeat=len(ps)))
    I=range(len(ps))
    sets=subsets(words)
    @lru_cache(None)
    def split(S,i):
        return tuple(frozenset(v for v in S if v[i]==a) for a in range(2))
    @lru_cache(None)
    def depth(S):
        return max([Q(0)]+[Q(1,ps[i])+min(map(depth,split(S,i)))
                           for i in I if all(split(S,i))])
    count=0
    for et in (Q(1,8),Q(1,4),Q(1,2),Q(3,4)):
        for i,p in enumerate(ps):
            terminal={}
            for S in sets:
                a,b=split(S,i)
                for k,sub in enumerate((a,b)):
                    if sub and depth(S)-depth(sub)<(1-et)/p:
                        if S in terminal:
                            raise SystemExit("Dos ramas para el mismo conjunto")
                        terminal[S]=k
            for S,k in terminal.items():
                for T,l in terminal.items():
                    if (plant or T<S) and depth(T)<=depth(S)<=depth(T)+et/max(ps):
                        if k!=l:
                            print("VIOLATION: ramas diferentes",ps,et,i,S,T)
                            raise SystemExit(10)
                        count+=1
    return count

if __name__=="__main__":
    print("ANIDADOS_OK",sum(test(ps,"--self-test" in argv)
           for ps in ((2,3,5),(5,7,11),(3,13,31))))
