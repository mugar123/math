import CutEstimateFinite
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Erdős 688 · Factores absolutos para la altura del primo del corte

El paso a potencias reales se hace con el mismo n en ambos lados.
-/

open Filter
namespace Erdos688.CutEstimate
open Fractional

/-- La corrección aditiva en el exponente equivale a un factor sobre la potencia. -/
theorem power_shift {n : ℕ} (hn : 1 < n) (K : ℝ) :
    (n : ℝ) ^ (Real.exp (-1) + K / Real.log n) =
      Real.exp K * (n : ℝ) ^ Real.exp (-1) := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  rw [Real.rpow_def_of_pos hn0, Real.rpow_def_of_pos hn0,
    mul_add, mul_div_cancel₀ _ (Real.log_pos hn').ne', add_comm, Real.exp_add]

theorem power_upper_of {n : ℕ} (hn : 1 < n) {K : ℝ}
    (h : exponent n ≤ Real.exp (-1) + K / Real.log n) :
    (n : ℝ) ^ exponent n ≤ Real.exp K * (n : ℝ) ^ Real.exp (-1) := by
  rw [← power_shift hn]
  exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) h

theorem power_lower_of {n : ℕ} (hn : 1 < n) {K : ℝ}
    (h : Real.exp (-1) - K / Real.log n ≤ exponent n) :
    Real.exp (-K) * (n : ℝ) ^ Real.exp (-1) ≤ (n : ℝ) ^ exponent n := by
  rw [← power_shift hn, neg_div, ← sub_eq_add_neg]
  exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) h

theorem power_upper {n : ℕ} (hn : 1 < n) :
    (n : ℝ) ^ exponent n ≤ Real.exp (3 + 2 * Real.log 4) * (n : ℝ) ^ Real.exp (-1) :=
  power_upper_of hn (upper hn)

theorem power_lower {n : ℕ} (hn : 1 < n) :
    Real.exp (-(Real.exp 1 * (3 + Real.log 4))) * (n : ℝ) ^ Real.exp (-1) ≤
      (n : ℝ) ^ exponent n :=
  power_lower_of hn (lower hn)

/-- Constantes enteras para todo tamaño no degenerado. -/
theorem explicit_bounds {n : ℕ} (hn : 1 < n) :
    Real.exp (-1) - 12 / Real.log n ≤ exponent n ∧
    exponent n ≤ Real.exp (-1) + 6 / Real.log n := by
  have hl := (Real.log_pos (show 1 < (n : ℝ) by exact_mod_cast hn)).le
  have h4 : Real.log 4 ≤ 7 / 5 := by
    rw [Real.log_four_eq]
    linarith only [Real.log_two_lt_d9]
  have hD : 3 + Real.log 4 ≤ 22 / 5 := by linarith only [h4]
  have he : Real.exp 1 * (3 + Real.log 4) ≤ 12 := by
    linarith only [mul_le_mul_of_nonneg_left hD (Real.exp_pos 1).le, Real.exp_one_lt_d9]
  exact ⟨le_trans (sub_le_sub_left (div_le_div_of_nonneg_right he hl) _) (lower hn),
    (upper hn).trans (add_le_add_right
      (div_le_div_of_nonneg_right (by linarith only [h4]) hl) _)⟩

/-- Las cuatro formas eventuales de B-249. -/
theorem upper24 :
    ∀ᶠ n : ℕ in atTop, exponent n ≤ Real.exp (-1) + 24 / Real.log n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ)] with n hn
  exact (explicit_bounds hn).2.trans (add_le_add_right
    (div_le_div_of_nonneg_right (by norm_num) (Real.log_natCast_nonneg n)) _)

theorem lower24 :
    ∀ᶠ n : ℕ in atTop, Real.exp (-1) - 24 / Real.log n ≤ exponent n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ)] with n hn
  exact le_trans (sub_le_sub_left
    (div_le_div_of_nonneg_right (by norm_num) (Real.log_natCast_nonneg n)) _) (explicit_bounds hn).1

theorem power_upper24 :
    ∀ᶠ n : ℕ in atTop, (n : ℝ) ^ exponent n ≤ Real.exp 24 * (n : ℝ) ^ Real.exp (-1) := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), upper24] with n hn hu
  exact power_upper_of hn hu

theorem power_lower24 :
    ∀ᶠ n : ℕ in atTop, Real.exp (-24) * (n : ℝ) ^ Real.exp (-1) ≤ (n : ℝ) ^ exponent n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), lower24] with n hn hl
  exact power_lower_of hn hl

#print axioms power_shift
#print axioms power_upper_of
#print axioms power_lower_of
#print axioms power_upper
#print axioms power_lower
#print axioms explicit_bounds
#print axioms upper24
#print axioms lower24
#print axioms power_upper24
#print axioms power_lower24

end Erdos688.CutEstimate
