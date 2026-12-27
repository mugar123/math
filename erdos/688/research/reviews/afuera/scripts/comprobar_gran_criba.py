"""Revisor RC18: comprobación independiente de (2) y de la cota de gran criba usada, en casos pequeños.
Aritmética exacta para las discrepancias; coma flotante solo en la suma de Fourier (comparación con margen amplio)."""
import random, cmath, math, sys
def primos(a,b): return [p for p in range(max(a,2),b+1) if all(p%i for i in range(2,int(p**.5)+1))]
def lisos(N,y,par=True):
    ps=primos(2,y); out=[]
    for m in range(1,N+1):
        if par and m%2==0: continue
        k=m
        for p in ps:
            while k%p==0: k//=p
        if k==1: out.append(m)
    return out
random.seed(1); peor=0.0; peor2=0.0
for P,N1,N2,y in [(16,400,300,7),(32,900,700,11),(20,2000,150,13),(40,500,500,5)]:
    F=lisos(N1,y); G=lisos(N2,y)
    ps=primos(P+1,2*P)
    # gran criba: sum_p sum_{j!=0} |f(j/p)|^2 <= (4P^2+4 pi N1)|F|
    s=0.0
    for p in ps:
        for j in range(1,p):
            z=sum(cmath.exp(2j*math.pi*m*j/p) for m in F); s+=abs(z)**2
    peor=max(peor, s/((4*P*P+4*math.pi*N1)*len(F)))
    # (2): sum_p max_r |#{(v,w): vw=r mod p} - |F||G|/(p-1)|
    tot=0.0
    for p in ps:
        cf=[0]*p; cg=[0]*p
        for v in F: cf[v%p]+=1
        for w in G: cg[w%p]+=1
        assert cf[0]==0 and cg[0]==0
        cnt=[0]*p
        for a in range(1,p):
            for b in range(1,p): cnt[a*b%p]+=cf[a]*cg[b]
        tot+=max(abs(cnt[r]-len(F)*len(G)/(p-1)) for r in range(1,p))
    cota=(1/P)*math.sqrt((4*P*P+4*math.pi*N1)*(4*P*P+4*math.pi*N2)*len(F)*len(G))
    peor2=max(peor2, tot/cota)
    print(P,N1,N2,y,len(F),len(G),"criba",round(s/((4*P*P+4*math.pi*N1)*len(F)),4),"(2)",round(tot/cota,4))
assert peor<=1 and peor2<=1, "VIOLATION"
if "--self-test" in sys.argv:
    # cota alterada sin el termino 4P^2: debe fallar en algun caso pequeño con N1 << P^2
    P=40; F=[1]; ps=primos(41,80)
    s=sum(abs(sum(cmath.exp(2j*math.pi*m*j/p) for m in F))**2 for p in ps for j in range(1,p))
    print("autotest", s/(4*math.pi*1*len(F)))
    assert s> 4*math.pi*1*len(F), "autotest no detecta"
    print("SELFTEST_DETECTA"); sys.exit(10)
print("OK")
