import MenuCapacity
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Certificados racionales para los dos factores de las listas

La aproximación a log(99/74) es unilateral por defecto. Los límites
para el exponente se redondean hacia arriba.
-/
namespace Erdos688.MenuBound
open Finset

theorem mass_lower : 29105475/100000000 < s := by
  have hh := Real.sum_range_le_log_div (x:=(25:ℝ)/173) (by norm_num) (by norm_num) 5
  rw [show (1+(25:ℝ)/173)/(1-25/173) = v/u by norm_num [v,u]] at hh
  norm_num [sum_range_succ] at hh
  unfold s
  linarith only [hh]

theorem gain24 : (68976:ℝ)/100000000 < gain 24 := by
  have he := pow_le_pow_left₀ (by norm_num) mass_lower.le 2
  unfold gain
  linarith only [he]

theorem gain49 : (2194827:ℝ)/100000000 < gain 49 := by
  have he := pow_le_pow_left₀ (by norm_num) mass_lower.le 2
  unfold gain
  linarith only [he]

theorem threshold24_lt : threshold 24 < 3676258/10000000 := by
  rw [threshold,show (-1:ℝ) - gain 24 = -(1+gain 24) by ring, Real.exp_neg, ← one_div]
  apply (div_lt_iff₀ (Real.exp_pos _)).mpr
  have hh : 1 < (3676258:ℝ)/10000000 * Real.exp (1+68976/100000000) := by
    refine lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left
      (Real.sum_le_exp_of_nonneg (by norm_num) 13) (by norm_num))
    norm_num [sum_range_succ,Nat.factorial]
  exact hh.trans (mul_lt_mul_of_pos_left
    (Real.exp_lt_exp.mpr (by linarith only [gain24])) (by norm_num))

theorem threshold49_lt : threshold 49 < 3598931/10000000 := by
  rw [threshold,show (-1:ℝ) - gain 49 = -(1+gain 49) by ring, Real.exp_neg, ← one_div]
  apply (div_lt_iff₀ (Real.exp_pos _)).mpr
  have hh : 1 < (3598931:ℝ)/10000000 * Real.exp (1+2194827/100000000) := by
    refine lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left
      (Real.sum_le_exp_of_nonneg (by norm_num) 13) (by norm_num))
    norm_num [sum_range_succ,Nat.factorial]
  exact hh.trans (mul_lt_mul_of_pos_left
    (Real.exp_lt_exp.mpr (by linarith only [gain49])) (by norm_num))

theorem room49 : 297/1000000 < 1 + gain 49 - Real.log (1/((9:ℝ)/25)) := by
  have hh : Real.log (1/((9:ℝ)/25)) < 102165125/100000000 := by
    apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 1/(9/25))).mpr
    refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 13)
    norm_num [sum_range_succ,Nat.factorial]
  linarith only [hh,gain49]

#print axioms mass_lower
#print axioms gain24
#print axioms gain49
#print axioms threshold24_lt
#print axioms threshold49_lt
#print axioms room49

end Erdos688.MenuBound
