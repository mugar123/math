"""Pruebas negativas sobre las fórmulas del control independiente, con avisos explícitos."""
from pathlib import Path
import sys, random
source=Path(__file__).with_name('control_revisor.py').read_text().split('if __name__')[0]
def require(ok,msg):
    if not ok:
        raise SystemExit(msg)
def prepare(old,new):
    require(source.count(old)==1,old)
    env={}
    exec(compile(source.replace(old,new),"control_revisor.py","exec"),env)
    return env
def probe(env):
    gen=random.Random(107)
    val=sum(env["energy"](m,k,gen) for m in (11*13,13*17,17*19,19*23) for k in (3,6,9))
    cases=[env["run"](850,10,5),env["run"](3000,22,6)]
    return val,sum(c[1] for c in cases),sum(int(c[2]) for c in cases)
orig=probe(prepare('return lhs <= rhs','return lhs <= rhs'))
print('referencia',*orig)
require(orig==(12,0,2),'cálculo original')
for a,b,i in [
    ('return lhs <= rhs','return 10**8*lhs <= rhs',0),
    ('if lhs > rhs:', 'if 10**8*lhs > rhs:',1),
    ('sieve_ok = budget <=','sieve_ok = 10**12*budget <=',2)
]:
    z=probe(prepare(a,b))
    print(['energía','discrepancia','criba'][i],*z)
    require(z[i]!=orig[i] and all(x==y for j,(x,y) in enumerate(zip(z,orig)) if j!=i),'control negativo')
print("CONTROL_OK")

