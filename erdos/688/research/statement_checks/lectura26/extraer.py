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
      ('RecoverChoice', 'gain Best'),
      ('FirstSite', 'occupied fee extra'),
      ('FirstIdentity', 'remainder'),
      ('FirstRound', 'toll'),
      ('FirstChoice', 'Cheapest'),
      ('FirstFinite', 'Barrier Waste'),
      ('FirstLoss', 'Span ratio'),
      ('FirstRatio', 'factor'),
      ('FirstLimit', 'FirstMargin LossMargin scale'),
      ('FirstBands', 'cut'),
      ('RepairGreedy', 'Hit missed rate'),
      ('HarmonySite', 'gap reward pair gap_zero gap_low gap_high gap_eq square_bound'),
      ('HarmonyUpper', 'tilted large local_bound'),
      ('HarmonySharp', 'Rule attained total_coeff best'),
      ('HarmonySum', 'defect fee_le_defect pair_sum defect_le defect_round'),
      ('HarmonyScore', 'profile value split_value value_add_defect value_estimate value_up'),
      ('HarmonyPick', 'Maximal Ceiling profile_eq extend ceiling_iff'),
      ('HarmonyBands', 'Balanced target mass edge low high mass_limit edge_limit low_limit high_limit'),
      ('HarmonyFrame', 'separate_top lower_estimate upper_estimate'),
      ('HarmonyLimit', 'Margin margin_to_loss first_to_margin loss_to_margin positive_iff'),
      ('HarmonyCut', 'loss_holes loss_exclude loss_upper'),
      ('HarmonyTarget', 'upper_limit below_baseline ratio_geo geometric example_span'),
      ('HarmonyRange', 'value_nonneg margin_cap span_cap cut_above36'),
      ('HarmonyGreedy', 'missed_eq greedy_bound loss_cap'),
      ('HarmonyReach', 'reach ratio_floor loss_floor'),
      ('HarmonyBarrier', 'amplitude width exp_floor cut_floor')]
premises=[('OverlapKernel', 'together_round'),
          ('OverlapLimit', 'band_inside small_card_sq'),
          ('RecoverScore', 'charge_sum'),
          ('RecoverChoice', 'pay_split best_exists best_score'),
          ('BandLoss', 'lost_le'),
          ('Bands', 'mem_band'),
          ('BandLimit', 'tendsto_band_mass tendsto_band_ceil'),
          ('RealBridge', 'sup_nonneg sup_le_of_no_cover'),
          ('MenuLoss', 'missing_empty'),
          ('FirstSite', 'degree_disjoint'),
          ('FirstRound', 'remainder_le'),
          ('FirstChoice', 'all_iff_cheapest'),
          ('FirstFinite', 'waste_mono'),
          ('FirstLoss', 'prime_mem separate append_bands toll_limit'),
          ('FirstLimit', 'loss_margin_back'),
          ('RepairGreedy', 'mem_missed greedy'),
          ('RepairScale','rate_limit')]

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
