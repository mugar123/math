"""Direct checks of the stored tournament example using only the standard library."""
from itertools import combinations
from pathlib import Path
import json

state=json.loads((Path(__file__).resolve().parents[1]/"outputs/tournament6.json").read_text())
w=state["rounds"]
r,n=state["r"],state["n"]
assert (r,n)==(6,4)
words=sorted(g[0] for g in w)
assert len(w)==n and len(set(words))==n and min(words)>=0 and max(words)<2**r
for i in range(r):
    assert sorted(g[i] for g in w)==words
    assert sum((s>>i)&1 for s in words)==n//2
for g in w:
    assert len(g)==r
    for i,j in combinations(range(r),2):
        assert ((g[i]>>j)&1)+((g[j]>>i)&1)==1
for a,b in combinations(words,2):
    assert (a^b).bit_count()>=r-n
for g in w:
    for i,j in combinations(range(r),2):
        if g[i]!=g[j]:continue
        d={s for s in words if ((s>>i)^(s>>j))&1}
        assert d.intersection(g)=={g[i]}
        assert len(d)<=n-((r+1)//2)+1
        for other in w:
            if other[i]!=other[j]:
                assert (other[i]^other[j]).bit_count()<=2*len(d)+2
print("Verified",r,"vertices,",n,"rounds, common masks",words)
