import sys, math
from fractions import Fraction as F
from math import lcm
sys.path.insert(0,'/workspace/Erdos688/.jobs/revision_perfilnuevo/paquete')
import verificar as V
R=100000; t=V.DATA
xx=[x for x,y in t]+[R-x for x,y in t[-2::-1]]; fs=[y for x,y in t]+[y for x,y in t[-2::-1]]
gaps=[b-a for a,b in zip(xx,xx[1:])]; D=lcm(*gaps); yy=[y*D for y in fs]
a2=sum(g*(p+q) for g,p,q in zip(gaps,yy,yy[1:]))
sl=[0]+[(q-p)//g for p,q,g in zip(yy,yy[1:],gaps)]+[0]; tv=sum(abs(v-u) for u,v in zip(sl,sl[1:]))
for M in (50,200,1550):
    tail=F(2*R,a2)*(F(yy[0],2*(M-1))+F(R*tv,32*M*M))
    tot=V.cert(t,M)
    print(M,"J_M upper (incl tail)",float(tot),"tail",float(tail),"amount-log",float(tot-tail+V.log_bajo(M)-F(math.log(M))))
print("log_bajo(1550) vs log:",float(V.log_bajo(1550)), math.log(1550))
