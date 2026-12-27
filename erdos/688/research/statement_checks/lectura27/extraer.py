"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[('WeightedRows','row load Mixture single'),
      ('Bands','band'),
      ('RealBridge','Erdos688Prop epsilonFunction'),
      ('Fractional', 'Feasible Certificate upper_price excludes load_nonneg enlarge no_positions no_modules'),
      ('FractionalBand', 'Covers exponent mem_primes modules_pos of_integer lower_cut at_zero at_one bounded le_exponent nonneg integer_le'),
      ('FractionalCut', 'upper_of_failure below criterion strict_endpoint positive_sup'),
      ('FractionalStep', 'preceding_power endpoint_prime'),
      ('DualSpace', 'box box_single box_valid box_compact box_convex'),
      ('DualBox', 'points loads loads_compact loads_convex separated'),
      ('DualLevels', 'axis coeff expand_axes evaluate coeff_nonneg coeff_mass'),
      ('DualRows', 'maximizing chosen_price maximum_price'),
      ('DualPrice', 'normalized certificate_of_failure'),
      ('DualStrict', 'failure_iff feasible_iff one_position'),
      ('DualCut', 'critical_certificate jump exact_jump')]
premises=[('WeightedRows','single_valid load_of_hit sum_price'),
          ('Bands','mem_band'),
          ('RealBridge','admissible_iff_lt_sup')]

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
