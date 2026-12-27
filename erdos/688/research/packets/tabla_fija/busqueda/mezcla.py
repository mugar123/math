from lp import *
def mixture(n,center,k):
 P=primes(k+1,n)
 U=[j for j in range(1,n+1) if all((j-center)%p for p in primes(7,k))]
 m=len(U);rows=[];cols=[];coeff=[];indices=[]
 for i,p in enumerate(P):
  B=[[]for _ in range(p)]
  for j,x in enumerate(U):B[x%p].append(j)
  for a,b in enumerate(B):
   if len(b)<2:continue
   rows.extend([m+i]+b);cols.extend([len(indices)]*(len(b)+1));coeff.extend([1]+[-1]*len(b));indices.append((p,a))
 h=len(indices)
 rows.extend(range(m));cols.extend(range(h,h+m));coeff.extend([-1]*m)
 A=coo_matrix((np.array(coeff,dtype=float),(rows,cols)),(m+len(P),h+m)).tocsc()
 z=linprog(np.ones(h+m),A,[-1.]*m+[1.]*len(P),bounds=(0,None),method='highs-ds')
 print(n,center,k,len(U),len(P),z.fun,len(P)-z.fun,flush=True)
 if z.fun>=len(P):return
 for d in (1000,10000,100000,1000000,10000000):
  T=[[p,a,int(z.x[j]*d)]for j,(p,a)in enumerate(indices) if z.x[j]*d>=1]
  L={p:d for p in P}
  W={x:d for x in U}
  for p,a,f in T:
   L[p]-=f
   for x in range(a or p,n+1,p):
    if x in W:W[x]-=f
  v=sum(max(0,z)for z in W.values())
  if v>sum(L.values()) or min(L.values())<0:continue
  print("ok",len(T),d,sum(L.values()),v,min(L.values()),sum(L.values())-v,flush=True)
  return [n,k,center,d,T]
if __name__=='__main__':
 t=mixture(599,300,13)
 if t:pathlib.Path("barrera.json").write_text(json.dumps(t,separators=(',',':'))+'\n')
