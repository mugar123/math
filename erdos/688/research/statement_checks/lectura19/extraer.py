"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Blueprint","IsPrime"),("Overlap","testPrime hits total"),
      ("PrimeBridge","Admissible primes Covers capacity"),("Peak","holes"),
      ("RealBridge","Erdos688Prop epsilonFunction"),("Energy","degree"),
      ("WindowBound","interval"),("Bands","band"),("BandLoss","lost"),
      ("Rows","redundancy"),("CrossCut","low left right point low_le_lost lost_le_total "
                        "low_le_budget eventual_cover_bound eventual_holes eventual_sup_of_low "
                        "limsup_of_low split_disjoint split_subset limsup_of_split")]
premises=[("RowMass","coefficient low_degree"),("OverlapMoment","degree_add degree_mono"),
          ("EnergyPeak","degree_hits"),("PrimeBridge","primes_nodup testPrime_iff mem_primes"),
          ("Rows","redundancy_le"),("Eleven","zero_holes"),("ColorTight","eventually_capacity_precise"),
          ("CutBridge","exists_covers_iff_prop exists_covers_iff_lt_sup"),("RealBridge","sup_nonneg admissible_bounded admissible_iff_lt_sup prime_iff_isPrime"),
          ("BandLimit","primes_eq_band"),("Bands","mem_band")]


def recorte(entries, label):
    inputs=[]
    sections=[]
    for stem,names in entries:
        file=root/(stem+".lean")
        source=file.read_text()
        inputs.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}")
        for name in names.split():
            m=re.search(r"(?m)^(?:noncomputable )?(?:structure|def|theorem) "+name+r"\b",source)
            if not m: raise ValueError(name)
            block=source[m.start():].split("\n\n")[0]
            if block.startswith("theorem "):
                block=block.split(' :=')[0]
            if block.startswith(('def ','noncomputable def ')):
                block=re.split(r"\n(?=(?:noncomputable )?(?:def |theorem |lemma |private |/--|#print))",block)[0].rstrip()
            sections.append(block)
    if label=="premisas":
        scopes=[]
        for stem,names in [*data,*premises]:
            file=root/(stem+".lean")
            source=file.read_text()
            namesp=re.search(r"(?m)^namespace ([\w.]+)$",source).group(1)
            scopes.append(f"{stem}.lean · {namesp} · {names}")
        sections.insert(0,"Espacios de nombres de las definiciones y declaraciones\n"+"\n".join(scopes))
    fragment="\n\n".join(sections)+"\n"
    return fragment,"\n".join(inputs)+"\n"+hashlib.sha256(fragment.encode()).hexdigest()+"  "+label+".txt\n"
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
