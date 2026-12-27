"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Blueprint","IsPrime"),("PrimeBridge","Admissible"),("Energy","degree"),
      ("OverlapKernel","weight diag"),("BandLoss","lost"),("AnchorTriples","B"),
      ("AnchorTranslation","translate"),("AnchorAverage","QuadraticBound flag centered"),
      ("AnchorPair","density"),("AnchorCriterion","lowerCount upperCount Margin"),
      ("SieveGrid","root tone wave orthogonal grid_energy"),
      ("SievePerturb","step wave_split norm_sq_split step_energy perturb"),
      ("SieveNodes","node node_inj phase shiftAngle angle_bounds phase_factor phase_close"),
      ("SieveMenus","menuSum coeff modes one_term complete_wave centered_wave coeff_energy"),
      ("SieveQuadratic","Label labels primeWave weightCoeff constant label_expansion label_energy separated quadratic"),
      ("SieveConclusion","menu_shift loss_forced")]
premises=[("AnchorCriterion","finite_shift"),("RealBridge","prime_iff_isPrime")]

def recorte(entries, label):
    inputs=[]
    sections=["variable {ι : Type*}"]
    for stem,names in entries:
        file=root/(stem+".lean")
        source=file.read_text()
        inputs.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.relative_to(root)}")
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
