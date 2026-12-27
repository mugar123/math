"""Cambia solo el intervalo admitido por el buscador de B-307."""
from pathlib import Path
src=(Path(__file__).resolve().parents[2]/"tabla_fija"/"busqueda"/"dual.cpp").read_text()
for old,new in [
    ('const I& fixedP, int a','int q, int end, int a'),
    ('freeP(primes(fixedP.back()+1,n)),vals(n+1){','freeP(primes(end+1,n)),vals(n+1){\n  I fixedP=primes(q,end);'),
    ('int n,m,end,a,steps;','int q,n,m,end,a,steps;'),
    ('cin>>n>>m','cin>>q>>n>>m'),
    ('m<end||m>n||end<7||a<0||m<10||n>2500','(q!=11 && q!=13)||m<end||m>n||end<q-1||a<0||m<10||n>5000'),
    ('Smooth s(n,m,primes(7,end),a);','Smooth s(n,m,q,end,a);')
]:
    if src.count(old)!=1:
        raise ValueError('cambió el buscador')
    src=src.replace(old,new)
print(src,end="")
