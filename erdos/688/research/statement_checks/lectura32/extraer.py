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
    ('RowFractionTail', 'tailGain'),
    ('RowFraction', 'improvedCut'),
    ('FixedDivisor', 'value at_neg_one divisor divisor_dvd dvd_divisor divisor_ne_zero divisor_spec fiber least least_le least_attained least_pow_dvd least_le_order'),
    ('FixedLift', 'count_bound lift_missing pair_order value_order order_eq'),
    ('FixedCost', 'order_zero_of_miss orderSum cost minimum_le_cost orderSum_sites cost_sites minimum_isLeast minimum_eq'),
    ('FixedLog', 'part part_pos log_part log_bounds part_subsites part_sites log_lower'),
    ('FixedCriterion', 'Budget budget_of_uniform uniform_of_budget le_density_of_budget density_iff positive_iff strict_of_budget shifted_of_budget below36_of_budget'),
    ('FixedFactorial', 'dvd_difference divisor_dvd_card_factorial'),
    ('FixedHead', 'divisor_dvd_factorial head_upper log_divisor total_card_upper total_upper'),
    ('FixedTotal', 'Total budget_of_total density_of_total strict_of_total strict_of_total_classical below36_of_total'),
    ('FixedSlice', 'Slice witness_of_small uniform_of_slice density_of_slice strict_of_slice below36_of_slice'),
]
premises=[
    ('Bands', 'mem_band'),
    ('PrimeMassFactorial', 'valuation_bounds power_remainder_le'),
    ('PrimeMass', 'mertens_bounds'),
    ('RowFractionBands', 'attained minimum_le fraction_bounds le_density_of_uniform le_density_iff'),
    ('RowFraction', 'improved strict shifted'),
    ('RowFractionNumbers', 'cut_10504 cut_seventh below36'),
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
