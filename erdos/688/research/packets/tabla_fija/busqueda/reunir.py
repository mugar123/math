import json,glob,pathlib
D={'coberturas':[],'exclusiones':[]}
for k in sorted(glob.glob('origin/p*')+glob.glob('pos/p*')):
 n,q,*r=map(int,open(k).read().split())
 D['coberturas'].append(dict(n=n,q=q,residuos=r))
D['exclusiones'].append([7,10,7,[7],[[a,[int((x-a)%7!=0) for x in range(1,8)]] for a in range(7)]])
for moduli,folder in [([7],'early/nogo'),([7],'nogo'),([7,11],'nogo2'),([7,11,13],'nogo3')]:
 for fn in sorted(glob.glob(folder+'/*.json'),key=lambda s:int(pathlib.Path(s).stem.lstrip('n'))):
  b,r,m,*more,L=json.load(open(fn))
  if more and more!=[moduli]:raise ValueError(more)
  D['exclusiones'].append([b,r,m,moduli,L])
for name,cases in D.items():
 with open(name+'.json','w') as f:
  f.write('[\n'+',\n'.join(json.dumps(t,separators=(',',':')) for t in cases)+'\n]\n')
