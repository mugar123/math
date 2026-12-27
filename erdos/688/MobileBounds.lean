import MobileCount

/-!
# Localizar la franja móvil y contar suficientes primos

Basta la convergencia cualitativa del exponente fraccionario F.
Como 0,36 > 1/3, la franja contiene al menos la raíz cúbica de n
primos para todo n suficientemente grande.
-/

open Filter Topology
namespace Erdos688.Mobile
open Fractional Gap

noncomputable def base (n : ℕ) : ℝ := (n:ℝ)^(exponent n)

theorem power_eventually {a b C : ℝ} (hab : a < b) (hc : 0 < C) :
    ∀ᶠ n : ℕ in atTop, C * (n:ℝ)^a ≤ (n:ℝ)^b := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    (power_small (sub_neg.mpr hab)).eventually_lt_const (inv_pos.mpr hc)] with n hn he
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  change (n:ℝ)^(a-b) < C⁻¹ at he
  rw [Real.rpow_sub hn', div_lt_iff₀ (by positivity), inv_mul_eq_div,
    lt_div_iff₀ hc, mul_comm] at he
  exact he.le

theorem base_bounds :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^(9/25:ℝ) ≤ base n ∧ base n ≤ (n:ℝ)^(3/8:ℝ) := by
  filter_upwards [eventually_ge_atTop (1:ℕ), above (by norm_num) exp_range.1,
    at_most exp_range.2 (by norm_num)] with n hn hl hu
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  exact ⟨Real.rpow_le_rpow_of_exponent_le hn' hl.le, Real.rpow_le_rpow_of_exponent_le hn' hu⟩

theorem base_atTop : Tendsto base atTop atTop := by
  have ht := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  exact tendsto_atTop_mono' atTop (base_bounds.mono fun _ h => h.1) ht

theorem cube_size :
    ∀ᶠ n : ℕ in atTop, (n:ℝ) ≤ ((dyadic (base n)).card:ℝ)^3 := by
  have hlog := (isLittleO_log_rpow_atTop (by norm_num : (0:ℝ) < 9/25-1/3)).bound
    (by norm_num : (0:ℝ) < 1/4)
  have hnat : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  filter_upwards [eventually_gt_atTop (1:ℕ), base_bounds, hnat.eventually hlog,
    base_atTop.eventually (eventually_gt_atTop 1), base_atTop.eventually dyadic_lower]
    with n hn hb he hp hs
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  change ‖Real.log n‖ ≤ 1/4 * ‖(n:ℝ)^(9/25-1/3:ℝ)‖ at he
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos (Real.log_pos hn'),
    abs_of_pos (Real.rpow_pos_of_pos hn0 _)] at he
  have hm := mul_le_mul_of_nonneg_right he (Real.rpow_pos_of_pos hn0 (1/3)).le
  rw [mul_assoc, ← Real.rpow_add hn0,sub_add_cancel] at hm
  have hu : base n ≤ (n:ℝ) := by
    simpa using hb.2.trans (Real.rpow_le_rpow_of_exponent_le hn'.le
      (by norm_num : (3:ℝ)/8 ≤ 1))
  have hk : (n:ℝ)^(1/3:ℝ) ≤ ((dyadic (base n)).card:ℝ) := by
    refine le_trans ((le_div_iff₀ (mul_pos (by norm_num) (Real.log_pos hp))).mpr ?_) hs
    have hl := Real.log_le_log (zero_lt_one.trans hp) hu
    linarith only [hb.1, hm, mul_le_mul_of_nonneg_right hl (Real.rpow_pos_of_pos hn0 (1/3)).le]
  have h3 := pow_le_pow_left₀ (Real.rpow_pos_of_pos hn0 _).le hk 3
  rw [← Real.rpow_mul_natCast hn0.le, show (1/3:ℝ)*(↑(3:ℕ):ℝ) = 1 by norm_num,
    Real.rpow_one] at h3
  exact h3

#print axioms power_eventually
#print axioms base_bounds
#print axioms base_atTop
#print axioms cube_size

end Erdos688.Mobile
