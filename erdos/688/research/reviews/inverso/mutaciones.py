"""Orquestador. Alteraciones sobre copias temporales del control B-99."""
from pathlib import Path
import tempfile, hashlib, subprocess, sys, json
from fractions import Fraction as F

a,b=F(369,1000),F(370,1000)
if not (3*a>1 and 2*b>1-a and 8*b<3 and 5*b<2):
    raise SystemExit('extremos')
print("holguras",3*a-1,2*b-(1-a),3-8*b,2-5*b)
src=Path(__file__).resolve().parents[2]/'packets'/'paseos'
s=(src/'verificar.py').read_text()
with tempfile.TemporaryDirectory() as work:
    path=Path(work)/'ensayo.py'
    for title,old,new in [('referencia','',''),('criba','sieve <=','100000*sieve <='),
                            ('normalización','err <=','100000*err <='),
                            ('desigualdad','lhs<=rhs','100000*lhs<=rhs'),
                            ('cuarto choque obligatorio','','')]:
        if old and s.count(old)!=1:
            raise SystemExit('Fuente distinta '+title)
        path.write_text(s.replace(old,new) if old else s)
        out=subprocess.run([sys.executable,'-I','-B','-O',path]+['--self-test']*title.startswith('cuarto'),
                           text=True,capture_output=True,timeout=10)
        if title=='referencia':
            if out.returncode!=0 or hashlib.sha256(out.stdout.encode()).hexdigest()!=json.loads(
                    (src/'gate0_receipt.json').read_text())['stdout_sha256']:
                raise SystemExit('Referencia diferente')
        elif out.returncode!=10 or 'VIOLATION: '+title not in out.stdout+out.stderr:
            raise SystemExit('No detectada '+title+' '+str(out)[:200])
        print(title,out.returncode,(out.stdout+out.stderr).strip().splitlines()[-1][:150])
print('CONTROL_OK')
