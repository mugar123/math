from mpmath import mp, log, sqrt, mpf
mp.dps=40
a=log(mpf(25)/18); S=log(mpf(25)/9); w0=S-1
R=lambda d,w:(1-d)-sqrt((1-d)**2-2*w)
print("a",a,"S-1",w0)
print("lim fila1",1-sqrt(1-2*w0))
d=mpf(1)/10**8; tau=mpf(1)/10**19; b=log(1/(1-5*tau))
print("fila1 concreta",R(d,w0)+b*d/(d*d-b))
d=mpf(3)/100; z=mpf(1)/50000; b=z
print("fila2 tau->0",R(d,w0+z)+b*d/(d*d-b))
b=z+log(1/(1-5*mpf(1)/10**10)); print("fila2 tau=1e-10",R(d,w0+z)+b*d/(d*d-b))
print("frac1",1-mpf('0.02189086')/a,"frac2",1-mpf('0.023287')/a)
print("umbral log(e/2)",log(mp.e/2))
