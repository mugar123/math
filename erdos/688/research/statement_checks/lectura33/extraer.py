"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[
    ('Blueprint', 'IsPrime'),
    ('RealBridge', 'Erdos688Prop epsilonFunction'),
    ('Overlap', 'testPrime hits total'),
    ('PrimeBridge', 'Admissible primes'),
    ('Bands', 'band'),
    ('LocalProblem', 'mods covered'),
    ('SeventhTail', 'wt kernel'),
    ('RowFractionBands', 'sites Uniform minimum fraction density'),
    ('TupleSieve', 'Omits Admissible Upper small retain mem_small omits_subset retain_nonneg keep_one keep'),
    ('TupleQuadratic', 'mean variance score barrier score_identity barrier_identity barrier_empty score_nonpos barrier_nonpos score_floor'),
    ('TupleMoments', 'small_cut mean_bounds variance_bound barrier_floor'),
    ('TupleBlocks', 'Allowed block mem_block mono_block divide_block split_block prime_allowed first_count'),
    ('TupleWindow', 'window log_barrier empty_bound'),
    ('TupleStep', 'Bound bound_large retain_step bound_step all_bound one_bound'),
    ('TupleShift', 'hits mem_hits hits_total shift omits_middle sift'),
    ('TupleTransfer', 'omits_above omits_band transfer occupied'),
    ('TupleDiameter', 'DiameterFloor large_card upper_of_diameter'),
    ('TupleGap', 'limit_of_upper numeric strict_of_upper strict_of_diameter short_tuples'),
]
premises=[
    ('Bands', 'mem_band'),
    ('PrimeMassFactorial', 'power_remainder_le'),
    ('PrimeMass', 'mertens_explicit'),
    ('MassLower', 'primeCounting_ratio_lower'),
    ('Capacity', 'primeCounting_ratio_upper'),
    ('RowFractionCut', 'limit'),
]

def recorte(entries, label):
    inputs=[]
    sections=[]
    for stem,names in entries:
        file=root/(stem+".lean")
        source=file.read_text()
        inputs.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.relative_to(root)}")
        for name in names.split():
            m=re.search(r"(?m)^(?:noncomputable )?(?:abbrev|structure|def|theorem) "+name+r"\b",source)
            if not m: raise ValueError(name)
            block=source[m.start():].split("\n\n")[0]
            if block.startswith("theorem "):
                block=block.split(" :=",1)[0]
            if block.startswith(('abbrev ','def ','noncomputable abbrev ','noncomputable def ')):
                block=re.split(r"\n(?=(?:noncomputable )?(?:instance |abbrev |def |theorem |lemma |private |/--|#print))",block)[0].rstrip()
            sections.append(block)
    if label in {"tipos","premisas"}:
        scopes=[]
        for stem,names in entries:
            file=root/(stem+".lean")
            source=file.read_text()
            namesp=re.search(r"(?m)^namespace ([\w.]+)$",source).group(1)
            scopes.append(f"{stem}.lean · {namesp} · {names}")
        sections.insert(0,"Espacios de nombres de las definiciones y declaraciones\n"+"\n".join(scopes))
    fragment="\n\n".join(sections)+"\n"
    return fragment,"\n".join(dict.fromkeys(inputs))+"\n"+hashlib.sha256(fragment.encode()).hexdigest()+"  "+label+".txt\n"
if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--generar",action="store_true")
    args=cli.parse_args()
    for label, inputs, manifest in [("tipos",data,"fuentes.sha256"), ("premisas",premises,"premisas.sha256")]:
        for name,val in zip((label+".txt",manifest),recorte(inputs,label)):
            file=Path(__file__).with_name(name)
            if args.generar:
                file.write_text(val)
            if file.read_text()!=val: raise SystemExit("Recorte desactualizado "+name)
            print(name,hashlib.sha256(val.encode()).hexdigest())
