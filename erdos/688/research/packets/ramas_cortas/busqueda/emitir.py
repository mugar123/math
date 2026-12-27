from pathlib import Path
import lzma,json
names=sorted(Path('.').glob('tree_*.json'))
data=[json.loads(p.read_bytes()) for p in names]
Path('datos.json.xz').write_bytes(lzma.compress(json.dumps(data,separators=(',',':')).encode()))
print(len(data),sum(len(W)for b,r,p,L in data for f,W in L),max(sum(w) for b,r,p,L in data for f,W in L for a,w in W))
