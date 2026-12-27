import re, yaml, pathlib, sys
p=pathlib.Path('sources')
for prob in yaml.safe_load((p/'problems.yaml').read_text()):
    num=prob['number']
    st=prob['status']['state']
    if not re.fullmatch('open|decidable|falsifiable|verifiable',st): continue
    lean=p/'ErdosProblems'/(num+'.lean')
    if not lean.exists(): print(num,'?'); continue
    txt=lean.read_text()
    docs=re.findall(r'/--((?:(?!-/).)+)-/\s*@\[category research open',txt,flags=re.S)
    if not docs: docs=re.findall(r'/--((?:(?!-/).)+)-/\s*@\[category research',txt,flags=re.S)
    if not docs: docs=re.findall(r'/--((?:(?!-/).)+)-/',txt,flags=re.S)
    if not docs: docs=['???']
    desc=' | '.join(' '.join(d.split()) for d in docs)
    claims=prob.get('forum',{}).get('proof_claims',0)
    print(num,st,claims,','.join(prob.get('tags',[])).replace(' ','_'),desc,sep='\t')
