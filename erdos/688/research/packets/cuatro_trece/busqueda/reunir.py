"""Calcular techos de carga y empaquetar el certificado."""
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

row=json.loads(pathlib.Path("cost_13_2411_2477_23.json").read_text())
z=json.dumps(annotate(row),separators=(',',':'))+"\n"
pathlib.Path("datos.json.xz").write_bytes(lzma.compress(z.encode(),preset=5))
