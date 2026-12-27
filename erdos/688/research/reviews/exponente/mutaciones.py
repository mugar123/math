"""Repetición independiente del orquestador. No modifica la versión leída."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from decimal import Decimal as D, localcontext

packet=Path(__file__).resolve().parents[2]/'packets'/'polimath'
program=(packet/'verificar.py').read_text()
cases=[
    ('referencia','','',0,'CONTROL_OK'),
    ('margen','s=F(251,1000)','s=F(252,1000)',10,'VIOLATION: margen'),
    ('nivel','delta=F(21,500)','delta=F(22,500)',10,'VIOLATION: parametros'),
    ('prefijo','','',10,'VIOLATION: primer acierto omitido'),
    ('producto','max(missing[k],v-wt[k])<=42','max(missing[k],v-wt[k])<=30',10,'VIOLATION: densidad modulo final')]
with tempfile.TemporaryDirectory() as work:
    path=Path(work)/'comprobar.py'
    for title,old,new,code,msg in cases:
        if old and program.count(old)!=1:
            raise SystemExit('Patrón alterado '+title)
        path.write_text(program.replace(old,new) if old else program)
        out=subprocess.run([sys.executable,'-I','-B','-O',path]+['--self-test']*(title=='prefijo'),
            capture_output=True,text=True,cwd=work,timeout=10)
        if out.returncode!=code or msg not in out.stdout:
            raise SystemExit((title,out.returncode,out.stdout[-250:],out.stderr[:120]))
        if code==0 and hashlib.sha256(out.stdout.encode()).hexdigest()!=json.loads(
            (packet/'gate0_receipt.json').read_text())['stdout_sha256']:
            raise SystemExit('Salida de referencia diferente')
        print(title,code,out.stdout.splitlines()[-1][:80])
with localcontext() as c:
    c.prec=65
    A=D(63)/125
    for s in (D(251)/1000,D(252)/1000):
        gap=2*D(2).ln()-(s*(6*A-1)/(A-s)).ln()/A
        print("Margen",s,gap)
        if (s==D('0.251') and gap<D('0.003')) or (s>D('0.251') and gap>0):
            raise SystemExit("signo")
print("CONTROL_OK")
