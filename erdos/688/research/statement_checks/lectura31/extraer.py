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
    ('PairCount', 'smallPrimes'),
    ('Rows', 'redundancy'),
    ('Bands', 'band'),
    ('Energy', 'degree'),
    ('BandLoss', 'lost missing nominal'),
    ('LocalProblem', 'mods covered rowActive'),
    ('RepairGreedy', 'Hit missed'),
    ('SeventhCompletion', 'toll conserve missed_card complete'),
    ('SeventhProduct', 'toll_upper'),
    ('SeventhTail', 'wt kernel kernel_eventually'),
    ('SeventhCubes', 'Cubes'),
    ('FixedUnion', 'target OneEighth'),
    ('RowFractionBands', 'sites Uniform minimum fraction density attained minimum_le fraction_bounds le_density_of_uniform le_density_iff'),
    ('RowFractionRows', 'charged sum_charged length_bounds scale transfer'),
    ('RowFractionLoss', 'lower finite_charged tendsto_lower charged_lower loss'),
    ('RowFractionCut', 'holes_of_margin holes exclude_of_holes exclude limit_of_exclusion limit_of_liminf limit critical below_baseline_of_liminf below_baseline'),
    ('RowFractionProfile', 'product_bound completed density_le'),
    ('RowFractionTail', 'tailGain tail_charged'),
    ('RowFraction', 'combined_loss combined_holes tail_positive improvedCut improved strict shifted'),
    ('RowFractionPowers', 'trim blocks powers_iff cubes_iff'),
    ('RowFractionNumbers', 'cut_10504 cut_eighth cut_seventh below36 limit_of_eighth limit_of_cubes'),
]
premises=[
    ('PrimeBridge', 'testPrime_iff mem_primes primes_nodup'),
    ('Bands', 'mem_band'),
    ('RepairGreedy', 'mem_missed'),
    ('PrimeMass', 'mertens_explicit'),
    ('AbelPrime', 'abs_sum_inv_sub_log_log_le'),
    ('BandLimit', 'tendsto_band_mass tendsto_band_ceil primes_eq_band smallPrimes_eq_band'),
    ('OutsideResidue', 'residue_surj'),
    ('LocalRow', 'transfer sum_active'),
    ('LocalReduction', 'row_parameters row_length'),
    ('OverlapLimit', 'band_inside'),
    ('EnergyPeak', 'degree_hits'),
    ('FirstRound', 'lost_le_partial'),
    ('BandLoss', 'lost_le'),
    ('MenuLoss', 'missing_empty'),
    ('RealBridge', 'sup_le_of_no_cover sup_nonneg'),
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
