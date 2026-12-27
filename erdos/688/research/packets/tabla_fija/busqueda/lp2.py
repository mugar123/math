from lp import lp,primes,clock,sys,pathlib,json
def centers(m,R,d):
    # Choose representatives t mod R so intervals t+[0,d] and b+1-t-[0,d] cover all of Z/RZ.
    b=m+d
    u=((b+1)*((R+1)//2))%R
    return [(u+s)%R for s in range(0,(R+1)//2,d+1)]
def gen2():
 b=int(sys.argv[1]); stop=int(sys.argv[2]);dr=pathlib.Path('nogo2');dr.mkdir(exist_ok=True)
 while b<=stop:
  P=primes(7,b)
  options=(12,5,2,0) if b<470 else ((5,2,0)if b<495 else(2,0))
  run=clock()
  for d in options:
   m=b-d
   L=centers(m,77,d)
   if {(v+h)%77 for a in L for v in (a,m+1-a) for h in range(d+1)}!=set(range(77)):raise ValueError(L)
   leaves=[];c=1000
   for a in L:
    r=lp(m,P,[a%7,a%11])
    if not r:
     print('retry',b,d,a,len(leaves),round(clock()-run,2),flush=True);break
    w,extra=r;leaves.append([a,w]);c=min(c,extra)
   else:
    bound=primes(b+1,5000)[c]-1
    print(b,m,bound,c,len(leaves),[max(w) for a,w in leaves],round(clock()-run,2),flush=True)
    (dr/('n%d.json'%b)).write_text(json.dumps([b,bound,m,leaves],separators=(',',':'))+'\n')
    b=bound+1
    break
  else:
   print('FAIL',b,flush=True)
   return
if __name__=='__main__':gen2()
