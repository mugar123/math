"""Control racional adicional del orquestador. No modifica la propuesta revisada."""
from pathlib import Path
from fractions import Fraction as Q
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"packets"/"holgura"))
from verificar import U,B,center,J,require
t=Q(3,25)
k=9
z=2*t
coef=B+int("--self-test" in sys.argv)
require((k-1)*t<1<k*t and 2*U<t,"rango")
require((z,1200) in J and coef<=1200,"nudo")
s=[center(i,t)-6*i for i in [k,k-1]]
loss=max(s)-s[0]
tent=sum(B*max(0,U-abs((i-4)*t)) for i in range(9))
claim=max(0,min(s[0]-s[1],coef*(U-abs(z-2*t)/2)))
require(loss+tent>=claim,"la cuerda supera el coste real en la fila centrada")
require(loss==0 and tent==claim==B*U,"identidad crítica")
print("CONTROL_OK",t,coef,tent,claim)

