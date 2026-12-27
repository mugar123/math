"""Ejecuta cada guion del paquete. Archiva la ejecución principal y las auxiliares."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
gate=root/'tools'/'verification'/'packet_gate.py'
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('packet')
cli.add_argument('extras',nargs='+')
args=cli.parse_args()
folder=(root/'research'/'packets'/args.packet).resolve()
if not folder.is_relative_to(root/'research'/'packets'):
    raise ValueError('carpeta ajena')
runs=[]
with tempfile.TemporaryDirectory() as work:
    for name in ['verificar.py',*args.extras]:
        if not name.endswith('.py') or Path(name).name!=name:
            raise ValueError('guion ajeno')
        out=Path(work)/(name+'.json')
        subprocess.run([sys.executable,gate,'run','--script',folder/name,'--out',out,
                        '--timeout','10','--mem','2G'],check=True)
        record=json.loads(out.read_bytes())
        if record['script']!=name or record['status']!='pass' or record['exit_code']!=0:
            raise ValueError('ejecución fallida')
        runs.append(record)
main=runs[0].copy()
main['scripts']=runs[1:]
if sum(entry['wall_seconds'] for entry in runs)>10:
    raise ValueError('excede diez segundos en total')
(folder/'gate0_receipt.json').write_text(json.dumps(main,sort_keys=True,indent=2)+'\n')
subprocess.run([sys.executable,gate,'check','--packet-dir',folder,'--strict-warnings'],check=True)
