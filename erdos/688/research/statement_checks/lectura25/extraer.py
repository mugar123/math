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
      ('OverlapKernel', 'hit charge weight diag off together'),
      ('RecoverScore', 'center distSq pay'),
      ('RecoverChoice', 'gain'),
      ('FirstSite', 'occupied fee extra degree_disjoint extra_sum fee_nonneg touch_le_extra fee_le extra_nonneg'),
      ('FirstIdentity', 'point_balance remainder balance'),
      ('FirstRound', 'toll toll_nonneg remainder_le balance_le lost_le_partial'),
      ('FirstBound', 'weighted_loss integer_gap extra_le twice_loss sharp_loss'),
      ('FirstChoice', 'Cheapest fee_split occupied_congr cheaper choose_min all_iff_cheapest'),
      ('FirstFinite', 'Barrier Waste barrier_waste waste_mono waste_barrier sharp_barrier choices_from_small'),
      ('FirstLoss', 'Span ratio ratio_pos prime_mem separate append_bands mass_gap toll_limit'),
      ('FirstInteger', 'small_gap mid_gap'),
      ('FirstCost', 'Rule rule_site rule_sum rule_loss'),
      ('FirstRatio', 'factor factor_pos low_rule mid_rule compare_loss compare_barrier'),
      ('FirstLimit', 'FirstMargin LossMargin first_to_loss scale scale_pos loss_margin_back positive_iff'),
      ('FirstBands', 'cut holes_eventually exclude_eventually upper_limit'),
      ('FirstTarget', 'below_baseline cut_lt spare below36 holes36')]
premises=[('OverlapKernel', 'together_round'),
          ('OverlapMoment', 'degree_mono charge_mono degree_add'),
          ('OverlapSync', 'diag_cost'),
          ('OverlapLimit', 'band_inside small_card_sq'),
          ('RecoverScore', 'charge_sum center_error dist_nonneg'),
          ('RecoverChoice', 'gain_reduce pay_split best_exists'),
          ('BandLoss', 'lost_le'),
          ('Bands', 'mem_band'),
          ('BandLimit', 'tendsto_band_mass tendsto_band_ceil'),
          ('RealBridge', 'sup_nonneg sup_le_of_no_cover'),
          ('MenuLoss', 'missing_empty')]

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
                block=re.split(r" :=(?= by|\n|$)",block)[0]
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
