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
      ('RecoverMix', 'Blend Batch mean unmarked rest mixed'),
      ('RecoverStop', 'total'),
      ('RecoverField', 'cost'),
      ('PriceWeights', 'rise slope adjust chip rise_next rise_cost rise_small rise_half rise_step slope_mul slope_nonneg twice_step'),
      ('PricePoint', 'lead change pairDiff slack slack_zero slack_one slack_mono tilt slack_expand slack_early'),
      ('PriceSquare', 'squarePart offset square_nonneg slack_square offset_nonneg square_two square_five slack_late point'),
      ('PriceBound', 'slope_four slope_step slope_anti curve curve_between tangent'),
      ('PriceSites', 'shared shared_left shared_right shared_hits offBoth off_both_sum pair_diff_sum'),
      ('PriceCRT', 'pair_diff_row pair_diff_bound'),
      ('PricePenalty', 'fee motion fee_hit motion_eq base tariff tariff_hit lead_eq'),
      ('PriceQuery', 'estimated reference Queries Sample bill probe estimated_sum reference_sum probe_bound probe_mean'),
      ('PriceMean', 'target shiftCost correction lost_sum vertex_bound average_bound query_mean'),
      ('PriceStop', 'direction Stopped direction_bound true_test stopped_mean'),
      ('PriceFactor', 'rounded_bound recover_price dictionary'),
      ('PriceFamily', 'select_all Tested from_outputs tested_loss'),
      ('PriceLimit', 'Margin targetCut holes_eventually exclude_eventually upper_limit'),
      ('PriceTarget', 'cut_lt spare below36 holes36')]
premises=[('OverlapKernel', 'off_row hit_sum off_hit'),
          ('OverlapMoment', 'degree_mono'),
          ('RecoverScore', 'charge_sum'),
          ('RecoverMix', 'mean_const mean_add mean_sub mean_mul mean_sum mean_mono mean_nonneg member_le_mean mixed_nonneg'),
          ('RecoverRows', 'unmarked_sum'),
          ('BandLoss', 'lost_le'),
          ('Bands', 'mem_band'),
          ('BandLimit', 'tendsto_band_ceil'),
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
