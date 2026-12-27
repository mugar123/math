"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Blueprint","IsPrime"),("PrimeBridge","Admissible"),
      ("RealBridge","Erdos688Prop epsilonFunction"),("Energy","degree"),
      ("OverlapKernel","weight diag"),("BandLoss","lost missing nominal"),
      ("Bands","band"),("AnchorTriples","B"),("AnchorTranslation","translate"),
      ("AnchorPair","density"),("AnchorCriterion","lowerCount upperCount Margin"),
      ("SieveQuadratic","constant"),
      ("MenuScale","factor left right scale_root scale_margin"),
      ("MenuData","u v σ P s α Q H r y z t diagScale Lists cap_identity y_identity Q_bound product_bound admissible density_range"),
      ("MenuLimits","tendsto_s tendsto_alpha tendsto_r tendsto_y tendsto_z tendsto_t tendsto_diag"),
      ("MenuMargin","tendsto_left tendsto_right margin_eventually pair_lower_eventually mass_upper mass_gap_eventually"),
      ("MenuLoss","loss_eventually subband extended_loss_eventually missing_empty"),
      ("MenuCapacity","gain threshold holes_eventually no_cover_eventually sup_eventually limsup_le_threshold"),
      ("MenuNumber","mass_lower gain24 gain49 threshold24_lt threshold49_lt room49"),
      ("MenuTarget","bound24 bound49 holes49 budget_eventually translated_necessary translated49")]
premises=[("SieveConclusion","menu_shift loss_forced"),("BandLimit","tendsto_band_length_pow tendsto_band_mass tendsto_band_ceil"),
          ("BandLoss","lost_le"),("RealBridge","rational_cut_iff sup_le_of_no_cover sup_nonneg prime_iff_isPrime"),
          ("Bands","mem_band"),("OverlapMoment","degree_mono"),("AnchorPair","diag_small")]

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
