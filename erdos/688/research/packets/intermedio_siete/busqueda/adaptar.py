"""Adapta la búsqueda de B-312 al horizonte 734 y devuelve los dos prefijos."""
from pathlib import Path
from hashlib import sha256
import sys
HERE=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parents[1]/"arbol_grande"/"busqueda"/"generar.py"
raw=src.read_bytes()
if sha256(raw).hexdigest()!="e112fbb738f1e6e5b16b23c0acbadee564b047c28752deacb9b9b86e6dceba96":
    raise ValueError("otra versión del generador original")
s=raw.decode()
branch='''        if p==563:
            if len(active[734])!=1 or T!=[734]:raise ValueError("frontera")
            t,=active[734]
            c=center(734,M)
            U=[(c+t)%M,(c-t)%M]
            A,=[a for a in U if a%7==6]
            Q=primes(564,734)
            R=[A%p for p in P]
            F=[x for x in range(1,735)if all((x-A)%p for p in P)]
            rows={}
            for q in Q:
                Tq=[(i,j)for i in F for j in F if j>i and (j-i)%q==0]
                if not Tq:continue
                (i,j),=Tq
                rows[q]=i%q
            H=sorted(x for x in F if all(x%q!=a for q,a in rows.items()))
            for q,x in zip([q for q in Q if q not in rows],H):
                rows[q]=x%q
            import json
            data=dict(n=734,q=7,residuos=R+[rows[q]for q in Q])
            Path("734.json").write_text(json.dumps(data,separators=(",",":"))+"\\n")
        if p==563 or not any(active.values()):'''
for a,b in [('primes(19, 173)','primes(19, 563)'),
            ('        if not any(active.values()):',branch),
            ('((631, 726), (727, 732))','((734, 738),)')]:
    if s.count(a)!=1:raise ValueError('búsqueda de entrada')
    s=s.replace(a,b)
print(s,end="")
