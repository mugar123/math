"""Componer los bloques validados en el directorio de cálculo."""
import pathlib,json,lzma

from math import isqrt
from array import array
from functools import lru_cache
import sys
if sys.byteorder!='little' or array('I').itemsize!=4:raise SystemExit('buscador de 32 bits')
@lru_cache(None)
def mask(p):return (1<<(p*32))-1
def top(z,p):
    c=mask(p)
    while z>c:z=(z&c)+(z>>(p*32))
    return max(memoryview(z.to_bytes(p*4,'little')).cast('I'))
def annotate(t):
    q,b,r,k,L=t
    P=[p for p in range(k+1,r+1) if all(p%d for d in range(2,isqrt(p)+1))]
    for row in L:
        a,w=row
        if sum(w)>=4294967295:raise ValueError("acarreo")
        z=int.from_bytes(array('I',w),'little')
        row.append([top(z,p)for p in P])
    return t

rows=[]
for q,a,b in [(11,953,1290),(13,1789,2410)]:
    first=a
    while first<=b:
        source=pathlib.Path('redo' if q==11 or first>=2361 else '.')
        files=list(source.glob("cost_%d_%d_*.json"%(q,first)))
        if len(files)!=1: raise ValueError(files)
        t=json.loads(files[0].read_text())
        if t[:2]!=[q,first] or t[2]<first or t[2]>b:raise ValueError('orden')
        rows.append(annotate(t))
        first=t[2]+1
fractions=[json.loads(pathlib.Path("mezcla_%d_%d.json"%(q,n)).read_text()) for q,n in [(11,1321),(13,2477)]]
z=json.dumps([rows,fractions],separators=(',',':'))+"\n"
pathlib.Path("datos.json.xz").write_bytes(lzma.compress(z.encode(),preset=5))
