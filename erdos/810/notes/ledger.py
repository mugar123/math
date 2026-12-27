"""Contrasta tres catálogos públicos y genera un índice corto de preguntas."""
from pathlib import Path
import json,re,sys,collections
from urllib.request import urlopen
p=Path('sources')
if not (p/'ledger.json').exists():
    (p/'ledger.json').write_bytes(urlopen('https://erdosledger.com/api/problems').read())
data=json.loads((p/'ledger.json').read_text())
print(data['citation'],file=sys.stderr)
ids=set(map(int,re.findall(r'href="/problem/(\d+)"',(p/'board.html').read_text())))
ids2=set(map(int,re.findall(r'- number: "(\d+)"',(p/'problems.yaml').read_text())))
ids3={i['id'] for i in data['items']}
print([len(s) for s in (ids,ids2,ids3)],"diferencias",ids^ids2,ids2^ids3,file=sys.stderr)
print(collections.Counter((i['status'],i['group']) for i in data['items']),file=sys.stderr)
for i in data['items']:
    if i['group']=='open':
        print(i['id'],i['status'],','.join(i['topics']),' '.join(i['statement'].split()),sep='\t')
