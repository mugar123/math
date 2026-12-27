import CutEstimateLimit

/-!
# Erdős 688 · El factor cúbico del coste de los huecos

Con P = n^F, se acotan n/P³ y n²/P³ por abajo. La segunda cantidad
es la que aparece en la condición de coste de Mix.quantitative.
-/

open Filter
namespace Erdos688.CutEstimate
open Fractional

private theorem scale_aux {n : ℕ} (hn : 1 < n) {K : ℝ}
    (hu : (n : ℝ) ^ exponent n ≤ Real.exp K * (n : ℝ) ^ Real.exp (-1)) (b : ℝ) :
    Real.exp (-(3 * K)) * (n : ℝ) ^ (b - 3 * Real.exp (-1)) ≤
      (n : ℝ) ^ b / ((n : ℝ) ^ exponent n) ^ 3 := by
  have hn0 : (0 : ℝ) < n := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have hc := pow_le_pow_left₀ (Real.rpow_nonneg (Nat.cast_nonneg n) _) hu 3
  rw [mul_pow, ← Real.exp_nat_mul, ← Real.rpow_mul_natCast hn0.le (Real.exp (-1)),
    Nat.cast_ofNat, mul_comm (Real.exp (-1))] at hc
  calc
    _ = (n : ℝ) ^ b / (Real.exp (3 * K) * (n : ℝ) ^ (3 * Real.exp (-1))) := by
      rw [Real.exp_neg, Real.rpow_sub hn0, inv_mul_eq_div, div_div]
      ring
    _ ≤ _ := div_le_div_of_nonneg_left (by positivity) (by positivity) hc

/-- La misma constante controla la escala relativa y la escala en número de sitios. -/
theorem scale_of_power {n : ℕ} (hn : 1 < n) {K : ℝ}
    (hu : (n : ℝ) ^ exponent n ≤ Real.exp K * (n : ℝ) ^ Real.exp (-1)) :
    Real.exp (-(3 * K)) * (n : ℝ) ^ (1 - 3 * Real.exp (-1)) ≤
      (n : ℝ) / ((n : ℝ) ^ exponent n) ^ 3 ∧
    Real.exp (-(3 * K)) * (n : ℝ) ^ (2 - 3 * Real.exp (-1)) ≤
      (n : ℝ) ^ 2 / ((n : ℝ) ^ exponent n) ^ 3 := by
  simpa only [Real.rpow_one, Real.rpow_two] using
    And.intro (scale_aux hn hu 1) (scale_aux hn hu 2)

theorem finite_scale {n : ℕ} (hn : 1 < n) :
    Real.exp (-(3 * (3 + 2 * Real.log 4))) * (n : ℝ) ^ (1 - 3 * Real.exp (-1)) ≤
      (n : ℝ) / ((n : ℝ) ^ exponent n) ^ 3 ∧
    Real.exp (-(3 * (3 + 2 * Real.log 4))) * (n : ℝ) ^ (2 - 3 * Real.exp (-1)) ≤
      (n : ℝ) ^ 2 / ((n : ℝ) ^ exponent n) ^ 3 :=
  scale_of_power hn (power_upper hn)

theorem eventually_scale {K : ℝ} (hK : 3 + Real.log 4 + Real.exp (-1) < K) :
    ∀ᶠ n : ℕ in atTop,
      Real.exp (-(3 * K)) * (n : ℝ) ^ (1 - 3 * Real.exp (-1)) ≤
        (n : ℝ) / ((n : ℝ) ^ exponent n) ^ 3 ∧
      Real.exp (-(3 * K)) * (n : ℝ) ^ (2 - 3 * Real.exp (-1)) ≤
        (n : ℝ) ^ 2 / ((n : ℝ) ^ exponent n) ^ 3 := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), eventually_upper hK] with n hn hu
  exact scale_of_power hn (power_upper_of hn hu)

theorem exp_fifteen_lt : Real.exp 15 < 4000000 := by
  have he : Real.exp 1 ≤ 11 / 4 := by linarith only [Real.exp_one_lt_d9]
  have h := pow_le_pow_left₀ (Real.exp_pos _).le he 15
  rw [← Real.exp_nat_mul, Nat.cast_ofNat, mul_one] at h
  exact h.trans_lt (by norm_num)

/-- Coeficiente común de las dos cotas al tomar K = 5. -/
theorem numerical_scale :
    ∀ᶠ n : ℕ in atTop,
      (n : ℝ) ^ (1 - 3 * Real.exp (-1)) / 4000000 <
        (n : ℝ) / ((n : ℝ) ^ exponent n) ^ 3 ∧
      (n : ℝ) ^ (2 - 3 * Real.exp (-1)) / 4000000 <
        (n : ℝ) ^ 2 / ((n : ℝ) ^ exponent n) ^ 3 := by
  have hK : 3 + Real.log 4 + Real.exp (-1) < 5 := by
    rw [Real.log_four_eq]
    linarith only [Real.log_two_lt_d9, Real.exp_neg_one_lt_d9]
  filter_upwards [eventually_gt_atTop (0 : ℕ), eventually_scale hK] with n hn h
  have hlt (b : ℝ) : (n : ℝ) ^ b / 4000000 < Real.exp (-(3 * 5)) * (n : ℝ) ^ b := by
    rw [show (3 : ℝ) * 5 = 15 by norm_num, Real.exp_neg, inv_mul_eq_div]
    exact div_lt_div_of_pos_left (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _)
      (Real.exp_pos _) exp_fifteen_lt
  exact ⟨(hlt _).trans_le h.1, (hlt _).trans_le h.2⟩

#print axioms scale_of_power
#print axioms finite_scale
#print axioms eventually_scale
#print axioms exp_fifteen_lt
#print axioms numerical_scale

end Erdos688.CutEstimate
