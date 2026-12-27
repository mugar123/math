"""Verifica directamente el paso de transversal a dos acciones y la identidad de Walsh."""
from pathlib import Path
from collections import Counter
import itertools

def ext(A,n):
 d={}
 for x in range(n):
    d[x]=A[x] if x in A else x+n
 for x,y in enumerate(sorted(set(range(2*n))-set(d.values()))): d[2*n+x]=y
 for x in range(n):
    d[n+x]=2*n+x; d[3*n+x]=3*n+x
 assert sorted(d.values())==list(range(4*n))
 return [d[x] for x in range(4*n)]

def op(x,y,n,b):
 return (x^y) if b else ((x//n)^(y//n))*n+((x%n+y%n)%n)
def inv(x,n,b):
 return x if b else (x//n)*n+(-x%n)

def check(A,n,b):
 P=ext(A,n); N=len(P)
 Q=[None]*N
 for x,y in enumerate(P): Q[y]=x
 T=lambda h,x: op(h,x,n,b)
 R=lambda h,x: T(inv(h,n,b),Q[T(h,P[T(inv(h,n,b),x)])])
 for s,t in itertools.permutations(A,2):
    assert not all(T(A[u],T(v,inv(A[v],n,b))) in A for u,v in [(s,t),(t,s)])
 K=[[0]*N for _ in range(N)]
 for x in range(N):
    for h in range(N): K[x][R(h,x)]+=1
 assert all(K[x][y]==K[y][x] for x in range(N) for y in range(N))
 assert sum(K[x][y] for x in A for y in A)==len(A)
 if not b: return
 H=[[1-2*((i&j).bit_count()%2) for j in range(N)] for i in range(N)]
 W=[[sum(H[u][x]*H[j][P[x]] for x in range(N)) for j in range(N)] for u in range(N)]
 KH=[[sum(K[x][y]*H[v][y] for y in range(N)) for v in range(N)] for x in range(N)]
 assert all(sum(H[u][x]*KH[x][v] for x in range(N))==W[u][u^v]*W[v][u^v] for u in range(N) for v in range(N))
 assert all(K[x][x]==1 for x in range(N))
 print('Binario',n,'ampliación',N,'|S|',len(A),'identidad de Walsh verificada')
if __name__=='__main__':
 source=Path('../construccion/transversales.txt').read_text().splitlines()
 t=Counter()
 for l in source:
    r=l.split()
    if not (r and r[0] in ('z','xor') and 'testigo' in r):continue
    A=dict(tuple(map(int,p.split(':'))) for p in r[r.index('testigo')+1:])
    check(A,int(r[1]),r[0]=='xor'); t[r[0]]+=1
 print('Transversales y dos acciones verificadas',dict(t))
