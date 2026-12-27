"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[
    ('Blueprint', 'IsPrime'),
    ('PrimeBridge', 'Admissible classMembers'),
    ('RealBridge', 'Erdos688Prop epsilonFunction'),
    ('Overlap', 'pairs'),
    ('Energy', 'degree'),
    ('Bands', 'band'),
    ('OverlapKernel', 'hit charge weight diag together'),
    ('RepairGreedy', 'Hit missed'),
    ('WeightedRows', 'row load Mixture single'),
    ('Fractional', 'Feasible Certificate'),
    ('FractionalBand', 'Covers exponent'),
    ('GapHoles', 'holes'),
    ('MixLarge', 'cut'),
    ('MixTrim', 'trimmed'),
    ('MobileCount', 'dyadic'),
    ('MobileBounds', 'base'),
    ('MobileSupport', 'lower upper'),
    ('MobileWindow', 'width allowance'),
    ('PassWindow', 'Cost Admits'),
    ('EdgePower', 'cost endpoint separation'),
    ('EdgeCoeff', 'coefficient coefficient_pos with_coefficient scaled'),
    ('EdgeResult', 'positive witness'),
    ('EdgeTrim', 'from_triples'),
]
premises=[
    ('Bands', 'mem_band'),
    ('FractionalBand', 'mem_primes'),
    ('FractionalCut', 'criterion positive_sup'),
    ('GapHoles', 'mem_holes subset_holes'),
    ('GapProof', 'integer_positive_sup'),
    ('MixTest', 'trimmed_eq'),
    ('MobileHoles', 'holes_at_endpoint'),
    ('MobileTrim', 'holes_with_triples'),
    ('CutEstimateScale', 'eventually_scale numerical_scale'),
    ('SieveSlice', 'cost'),
    ('PassStep', 'at_endpoint'),
    ('PassScale', 'power_scale exponent_range'),
    ('PassRange', 'positive_range'),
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
