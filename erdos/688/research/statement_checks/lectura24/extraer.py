"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[('WindowBound', 'interval'),
      ('Energy', 'degree'),
      ('BandLoss', 'lost'),
      ('OverlapKernel', 'hit charge weight diag off together'),
      ('OverlapMoment', 'cross'),
      ('RecoverScore', 'center distSq pay score charge_sum center_error charge_sq dist_nonneg point_score score_identity score_bounds'),
      ('RecoverChoice', 'gain Best gain_reduce pay_split best_exists best_score best_certificate'),
      ('RecoverMix', 'Blend Batch mean mean_const mean_add mean_sub mean_mul mean_sum mean_mono mean_nonneg member_le_mean unmarked rest mixed erase_one omit_two mixed_nonneg'),
      ('RecoverStop', 'total Sampled Stationary testPay mean_test two_anchors test_lower'),
      ('RecoverRows', 'query RowsBound query_reduce unmarked_sum query_sum test_upper mean_pay_lower'),
      ('RecoverBound', 'charge_nonneg score_charge mean_score recover_mean recover_member recover_five'),
      ('RecoverTransfer', 'dist_expand dist_scale dist_ratio dist_chain'),
      ('RecoverField', 'field cost field_nonneg cost_nonneg field_sum square_split dist_split field_fit allowance field_scaled'),
      ('RecoverExtend', 'field_bound recover_extension recover_prefix'),
      ('RecoverCeiling', 'charge_erase gain_ceiling deficit deficit_nonneg deficit_sum'),
      ('RecoverDeficit', 'dist_mean charge_le_degree vertex_polar pay_mean margin deficit_bound subfamily_bound'),
      ('RecoverCriterion', 'dist_zero field_energy deficit_reverse deficit_certificate deficit_criterion')]
premises=[("OverlapKernel","off_row hit_sum together_round"), ("OverlapMoment","cross_lower"),
          ("OverlapSync","diag_cost")]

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
