"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[
    ('Blueprint', 'IsPrime'),
    ('PrimeBridge', 'Admissible classMembers'),
    ('RealBridge', 'Erdos688Prop epsilonFunction'),
    ('Overlap', 'pairs'),
    ('Energy', 'degree'),
    ('Bands', 'band'),
    ('OverlapKernel', 'hit charge weight diag together'),
    ('RepairGreedy', 'Hit missed'),
    ('WeightedRows', 'row load Mixture single'),
    ('Fractional', 'Feasible Certificate'),
    ('FractionalBand', 'Covers exponent'),
    ('GapMoment', 'force_charge'),
    ('GapTranslate', 'pick'),
    ('GapPrices', 'single_site cap_by_size charge_bounded'),
    ('GapRepetitions', 'point_balance balance charge_le_holes'),
    ('GapHoles', 'holes mem_holes subset_holes shift_subset shift_card integer_empty'),
    ('GapShift', 'finite_shift'),
    ('GapBudget', 'old_holes slice_card slice_class slice_cost'),
    ('GapFinite', 'weight_cap critical_holes pass_holes integer_upper'),
    ('GapUniform', 'uniform_cover constant_price nominal_price'),
    ('GapRange', 'exp_range above at_most tendsto_fractional'),
    ('GapTail', 'power_small band_mass_card tail_size'),
    ('GapCost', 'smaller_scale exp_linear small_increment'),
    ('GapScales', 'cost_scale reduce_scale'),
    ('GapBand', 'band_admissible band_max pairs_limit room_pairs'),
    ('GapWindow', 'window_bound square_size window_pairs'),
    ('GapPowers', 'cost_identity power_cost'),
    ('GapBound', 'band_holes choose_band endpoint_holes'),
    ('GapProof', 'near_holes separation integer_positive_sup'),
    ('GapResult', 'separation_positive separated_cut witness numerical'),
]
premises=[
    ('Bands', 'mem_band eventually_band_mass'),
    ('BandLimit', 'tendsto_band_mass tendsto_band_ceil'),
    ('PrimeBridge', 'mem_classMembers class_upper'),
    ('RealBridge', 'rational_cut_iff prime_iff_isPrime exponent_le_sup sup_nonneg sup_le_of_no_cover admissible_iff_lt_sup'),
    ('Redundancy', 'triple_moment second_identity'),
    ('OverlapKernel', 'hit_sum together_round'),
    ('OverlapMoment', 'charge_mono'),
    ('OverlapLimit', 'band_inside'),
    ('PairCount', 'offDiag'),
    ('PairLimit', 'pairMass pairMass_offDiag tendsto_pairMass_offDiag'),
    ('RepairGreedy', 'mem_missed'),
    ('OutsideCharge', 'one_price'),
    ('MomentPrimes', 'cut_lt_exp_neg_one'),
    ('WeightedRows', 'single_valid sum_price'),
    ('WeightedBalance', 'price_cover'),
    ('FractionalBand', 'mem_primes modules_pos'),
    ('FractionalCut', 'upper_of_failure below criterion positive_sup'),
    ('DualCut', 'critical_certificate'),
]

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
            if stem == "OutsideCharge" and name == "one_price":
                block=re.search(r"(?m)^variable .+$",source[:m.start()]).group(0)+"\n"+block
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
