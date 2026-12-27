"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Overlap","testPrime hits total"),("PrimeBridge","primes"),("Peak","holes"),
      ("WindowBound","interval"),("Bands","band"),("TenBands","lower middle upper"),
      ("TenGrid","rank good corners"),("TenLocal","incident points"),
      ("TenGroups","GroupPair groups tips collections sites"),
      ("TenMass","eventual_margin eventual_corners"),
      ("TenGroups","eventual_groups eventual_sites"),("TenSets","eventual_ten_sets")]
premises=[("Blueprint","IsPrime"),("PrimeBridge","testPrime_iff mem_primes Admissible capacity smallHits pairCount"),
    ("RealBridge","prime_iff_isPrime"),("Energy","degree"),("Bands","mem_band eventually_band_mass"),
    ("BandProducts","eventually_band_product"),("BandLimit","primes_eq_band smallPrimes_eq_band"),
    ("OverlapKernel","weight diag together together_round"),("RampNumber","log_minor"),
    ("PairLimit","eventually_pairCount_mem"),("ColorTight","eventually_capacity_precise"),
    ("Rows","redundancy redundancy_le"),("Eleven","floor_crossing"),
    ("Staircase","edge Q R block stair"),("StairLocal","atPoint stair_cut floor_le stair_nodup"),
    ("StairEnergy","eventually_atPoint"),("EnergyPeak","charge eventually_charge degree_hits"),
    ("BandFusion","degree_partition"),("PairCount","pairHit jointCount"),
    ("concentracion/Centers","one_center")]


def recorte(entries, label):
    inputs=[]
    sections=[]
    for stem,names in entries:
        file=root/(stem+".lean")
        source=file.read_text()
        inputs.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}")
        for name in names.split():
            m=re.search(r"(?m)^(?:noncomputable )?(?:abbrev|structure|def|theorem) "+name+r"\b",source)
            if not m: raise ValueError(name)
            block=source[m.start():].split("\n\n")[0]
            if block.startswith("theorem "):
                block=block.split(' :=')[0]
            if block.startswith(('abbrev ','def ','noncomputable def ')):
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
