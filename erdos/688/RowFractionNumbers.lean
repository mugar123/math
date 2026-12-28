import RowFraction
import RowFractionPowers
import FixedUnion
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Erdős 688 · Una séptima parte y un octavo

Para la franja de FixedUnion basta una densidad local 0,10504 en el
límite inferior para bajar de 0,36. Con la hipótesis original de 1/8
se baja de 0,35798. La hipótesis de los cubos da menos de 0,359986.
Los tres resultados siguen siendo condicionales.
-/

namespace Erdos688.RowFraction
open Finset Filter

private theorem log_lower {x z : ℝ} (hx : 1 ≤ x)
    (h : z < ∑ k ∈ range 4, 2 * (1 / (2 * (k:ℝ) + 1)) *
      ((x-1)/(x-1+2))^(2*k+1)) :
    z < Real.log x := by
  have hx' := sub_nonneg.mpr hx
  have hs := Real.hasSum_log_one_add hx'
  rw [show 1+(x-1) = x by ring] at hs
  rw [← hs.tsum_eq]
  exact h.trans_le (hs.summable.sum_le_tsum (range 4) (fun k _ => by positivity))

private theorem log_upper {x z : ℝ} (n : ℕ) (hx : 0 < x) (hz : 0 ≤ z)
    (h : x < ∑ i ∈ range n, z^i / (i.factorial:ℝ)) :
    Real.log x < z :=
  (Real.log_lt_iff_lt_exp hx).mpr (h.trans_le (Real.sum_le_exp_of_nonneg hz n))

private theorem test {a v δ s c : ℝ} (hd : δ < 1) (hv : v = a/(1+a))
    (hv0 : 0 < v) (hs : s = a/(1+a-δ)) (hc : 0 < c)
    (h : Real.log (1/c) < 1 + δ * Real.log (v/c) +
      Real.log (s/v) - (1-δ)/a * Real.log ((1-v)/(1-s))) :
    improvedCut a δ < c := by
  rw [one_div,Real.log_inv,Real.log_div hv0.ne' hc.ne'] at h
  unfold improvedCut
  rw [← hs,← hv,← Real.log_lt_log_iff (Real.exp_pos _) hc,Real.log_exp,
    div_lt_iff₀ (sub_pos.mpr hd)]
  unfold tailGain
  linarith only [h]

theorem cut_10504 : improvedCut (3/4) (10504/100000) < 9/25 := by
  have h₁ : (174353387:ℝ)/1000000000 < Real.log ((3/7)/(9/25)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₂ : (61899720:ℝ)/1000000000 < Real.log ((3125/6854)/(3/7)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₃ : Real.log ((1-3/7)/(1-3125/6854)) < (49076535:ℝ)/1000000000 := by
    apply log_upper 6 (by norm_num) (by norm_num)
    norm_num [sum_range_succ,Nat.factorial]
  refine test (v:=3/7) (s:=3125/6854) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) ?_
  rw [show (1:ℝ)/(9/25) = 25/9 by norm_num]
  linarith only [h₁,h₂,h₃,Color.log_capacity_precise]

theorem cut_eighth : improvedCut (3/4) (1/8) < 35798/100000 := by
  have h₁ : (179980299:ℝ)/1000000000 < Real.log ((3/7)/(35798/100000)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₂ : (74107972:ℝ)/1000000000 < Real.log ((6/13)/(3/7)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₃ : Real.log ((1-3/7)/(1-6/13)) < (59423421:ℝ)/1000000000 := by
    apply log_upper 6 (by norm_num) (by norm_num)
    norm_num [sum_range_succ,Nat.factorial]
  have h₄ : Real.log (1/(35798/100000)) < (1027278161:ℝ)/1000000000 := by
    apply log_upper 14 (by norm_num) (by norm_num)
    norm_num [sum_range_succ,Nat.factorial]
  refine test (v:=3/7) (s:=6/13) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) ?_
  linarith only [h₁,h₂,h₃,h₄]

theorem cut_seventh : improvedCut (2/3) (1/7) < 359986/1000000 := by
  have h₁ : (105399405:ℝ)/1000000000 < Real.log ((2/5)/(359986/1000000)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₂ : (89612158:ℝ)/1000000000 < Real.log ((7/16)/(2/5)) := by
    apply log_lower (by norm_num)
    norm_num [sum_range_succ]
  have h₃ : Real.log ((1-2/5)/(1-7/16)) < (64538522:ℝ)/1000000000 := by
    apply log_upper 6 (by norm_num) (by norm_num)
    norm_num [sum_range_succ,Nat.factorial]
  have h₄ : Real.log (1/(359986/1000000)) < (1021690138:ℝ)/1000000000 := by
    apply log_upper 14 (by norm_num) (by norm_num)
    norm_num [sum_range_succ,Nat.factorial]
  refine test (v:=2/5) (s:=7/16) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) ?_
  linarith only [h₁,h₂,h₃,h₄]

private theorem three_quarters : 1/(Real.exp 1 - 1) ≤ 3/4 := by
  have he := Real.exp_one_gt_d9
  rw [div_le_iff₀ (by linarith : 0 < Real.exp 1 - 1)]
  linarith only [he]

/-- Este criterio es suficiente incluso si la cota se alcanza solo al límite. -/
theorem below36 (h : 10504/100000 ≤ density (3/4) (99/100)) :
    limsup epsilonFunction atTop < (9:ℝ)/25 :=
  (improved three_quarters (by norm_num) (by norm_num) (by norm_num) h).1.trans_lt cut_10504

theorem limit_of_eighth (h : Local.OneEighth) :
    limsup epsilonFunction atTop < (35798:ℝ)/100000 := by
  have hu : Uniform (3/4) (99/100) (1/8) := by
    filter_upwards [h] with M hm z
    have hh : (M:ℝ) ≤ 8 * ((sites (3/4) (99/100) M z).card : ℝ) := by
      have he : sites (3/4) (99/100) M z = Local.target M z := by
        ext i
        simp only [sites,Local.target,mem_filter]
      rw [he]
      exact_mod_cast hm z
    linarith only [hh]
  exact (improved three_quarters (by norm_num) (by norm_num) (by norm_num)
    (le_density_of_uniform hu)).1.trans_lt cut_eighth

theorem limit_of_cubes (h : Seventh.Cubes) :
    limsup epsilonFunction atTop < (359986:ℝ)/1000000 := by
  have ha : 1/(Real.exp 1 - 1) ≤ 2/3 := by
    have he := Real.exp_one_gt_d9
    rw [div_le_iff₀ (by linarith : 0 < Real.exp 1 - 1)]
    linarith only [he]
  exact (improved ha (by norm_num) le_rfl (by norm_num) (cubes_iff.mp h)).1.trans_lt cut_seventh

#print axioms cut_10504
#print axioms cut_eighth
#print axioms cut_seventh
#print axioms below36
#print axioms limit_of_eighth
#print axioms limit_of_cubes
end Erdos688.RowFraction
