import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Tactic.Linarith

/-!
# Parámetros de la criba en dos niveles

Dos tangentes en 2 bastan para comprobar los márgenes de C-20.
Se enuncian con logaritmos reales. La integral que origina la
segunda expresión y las estimaciones de distribución quedan fuera.
-/
namespace Erdos688.Dense
open Real

noncomputable def width : ℝ := 3/500
noncomputable def gap : ℝ := 21/500
noncomputable def first : ℝ := 1/6
noncomputable def last : ℝ := 251/1000
noncomputable def bonus : ℝ := 1/2 + 2*width/3

theorem admissible :
    0 < width ∧ width < gap ∧ 68*width+14*gap < 1 ∧ gap < first ∧
      2*last < 499/1000 + gap := by
  norm_num [gap,width,first,last]

theorem tangent {x : ℝ} (hx : 0 < x) :
    log x ≤ log 2 + (x/2-1) := by
  have h := log_le_sub_one_of_pos (div_pos hx (by norm_num : (0:ℝ) < 2))
  rw [log_div hx.ne' (by norm_num)] at h
  linarith only [h]

theorem loss :
    57/100*log ((first+gap)/(3*(gap-width))) + log (4/3) < 2/3 := by
  have h := tangent (x := (first+gap)/(3*(gap-width))) (by norm_num [width,gap,first])
  rw [log_div (by norm_num : (4:ℝ) ≠ 0) (by norm_num : (3:ℝ) ≠ 0),log_four_eq]
  unfold gap first width at *
  linarith only [h,log_two_lt_d9,log_three_gt_d9]

theorem survival_margin :
    3/1000 < 2*log 2 - log (last*(bonus-first)/(first*(bonus-last)))/bonus := by
  have he : last*(bonus-first)/(first*(bonus-last)) = 251/125 := by
    norm_num [last,first,bonus,width]
  rw [he,show bonus = 63/125 by norm_num [bonus,width]]
  have h := tangent (x := 251/125) (by norm_num)
  linarith only [h,log_two_gt_d9]

#print axioms admissible
#print axioms loss
#print axioms survival_margin
end Erdos688.Dense
