"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[('WindowBound', 'interval'),
      ('Energy', 'degree'),
      ('BandLoss', 'lost missing nominal'),
      ('Bands', 'band'),
      ('RealBridge', 'Erdos688Prop epsilonFunction'),
      ('WeightedRows','row load single Mixture'),
      ('WeightedLimit','cut'),
      ('CenterWeights','freePrimes location'),
      ('CenterDistribution','normFactor cumulative'),
      ('RepairGreedy','Hit missed'),
      ('UpperWitnessDeal', 'holes finalHoles Dealt fiber holes_subset final_subset holes_mono witness_mem exists_deal restrict_deal fiber_subset fiber_congruent fiber_card'),
      ('UpperWitnessPairs', 'doubles Matching pair_shape exists_matching endpoints doubles_restrict'),
      ('UpperWitnessPrice', 'Prices saving progression_price weight_le_card single_degree no_hit repeat_cost price_weight before before_card'),
      ('UpperWitnessGain', 'unused score positive gain gain_eq dealt_weight gain_le_card positive_double positive_pair'),
      ('UpperWitnessFinite', 'covered covered_subset covered_mono exists_full_deal finite_gain full_gain simultaneous'),
      ('UpperWitnessBands', 'allowed window shifted_cut allowed_zero free_allowed window_subset window_limit scale_pos saving_mono'),
      ('UpperWitnessLimit', 'Estimate estimate_of_totals extend_estimate eventual_holes fraction Demand eventual_pairs'),
      ('UpperWitnessNumbers', 'ProfileA ProfileB numerical_holes numerical_pairs nested_pairs')]
premises=[('RepairReserve','top_card'),
          ('RepairGreedy','mem_missed'),
          ('WeightedRows','single_valid sum_price'),
          ('Bands','mem_band'),
          ('RepairScale','below_half'),
          ('CenterPrimes','prime_cumulative')]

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
                block=re.split(r" :=",block)[0]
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
            scopes.extend(re.findall(r"(?m)^variable .+",source))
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
