"""C-23. Verificación algebraica de las colas sin recortar la serie."""
from fractions import Fraction as F
import subprocess,sys
from pathlib import Path
def need(test,*info):
    if not test:
        raise SystemExit(str(info))
def series(m,extra,err=0):
    # t_j = 2^{-j} [ 2(m+2j+extra) + 4 ].
    # Comprobar ambos coeficientes del polinomio afín que resulta
    # de anular 2^j(t_j-t_{j+1}) - (m+2j+extra).
    b=2*(m+extra)+4+err
    a=4
    return (a-F(a,2)-2,b-F(b+a,2)-(m+extra)),b
for extra in [0,1]:
    for m in (2,4,50,100000):
        z,b=series(m,extra)
        need(z==(0,0) and b==2*m+4+2*extra,"coeficientes",extra,m)
        for err in [-1,1]:
            need(series(m,extra,err)[0]!=(0,0),"mutación ignorada",extra,m)
    print("extra",extra,"coeficientes de la diferencia",z,"ambas mutaciones detectadas")
proof=Path(__file__).resolve().parents[2]/"packets"/"cribasigno"/"verificar.py"
for a in ["--self-test","--nivel","--sin-movidos","--paridad"]:
    p=subprocess.run([sys.executable,"-I","-O","-B",proof,a],capture_output=True,text=True)
    need(p.returncode==10 and 'VIOLATION:' in p.stdout,a,p.returncode)
    print(a,p.returncode,p.stdout.splitlines()[-1])
print("CONTROL_OK")

