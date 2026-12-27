"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Blueprint","IsPrime"),("PrimeBridge","Admissible"),("Energy","degree"),
      ("TenLocal","incident"),("OverlapKernel","weight diag"),("BandLoss","lost"),
      ("AnchorTriples","B triples edges position_unique edges_card edges_cut"),
      ("AnchorTranslation","translate accepted success translation menu_translation sum_translations"),
      ("AnchorTail","degree_round pairs_round edges_add_lost edges_round pairs_tail edges_trim"),
      ("AnchorFibers","order_edges square_budget"),
      ("AnchorAverage","QuadraticBound flag centered paired pairTotal err tally retained dual paired_sq err_eq total_tally total_retained"),
      ("AnchorSelect","target flag_sum mass_square retained_le oversized capped_total select_shift"),
      ("AnchorPair","origin individual density origin_iff flag_assemble two_classes pair_round diag_small"),
      ("AnchorCriterion","lowerCount upperCount Margin finite_edges finite_pair target_le finite_shift")]
premises=[("PrimeBridge","classMembers class_lower"),("RealBridge","prime_iff_isPrime"),
    ("WindowBound","interval"),("RowMass","row length_bound"),
    ("OverlapKernel","together together_round off_row"),("OverlapMoment","degree_mono"),
    ("concentracion/Centers","one_center")]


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
