import importlib.util, sys
spec = importlib.util.spec_from_file_location("v", sys.argv[1]); v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
ps=[l for l in range(5,260) if all(l%d for d in range(2,int(l**.5)+1))]
n=sum(v.fibras(t,l,False) for t in (-1,1,"q","z") for l in ps)
# C_l * E_t(1-r_l) = 1 y g_l <= 3/l, mixto v=p, para todo l en la lista
from fractions import Fraction as F
for l in ps:
    C=F(l,l-1)*F((l-1)*(l-2),l*(l-3)); pen=1-F(1,l-2)
    E=sum((0 if (1+h)%l==0 else 1)*pen**((h%l==0)+((1-h)%l==0)) for h in range(l))/F(l)
    assert C*E==1 and 1-E<=F(3,l), l
print("OK fibras", n, "primos hasta", ps[-1])
