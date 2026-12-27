import GapTail

/-!
# Coste elemental de un pequeño cambio de exponente

El control logarítmico es suficiente cuando la potencia de la
separación puede ser estrictamente menor que la de la pérdida.
-/

open Filter
namespace Erdos688.Gap

theorem smaller_scale {a b : ℝ} (h : a < b) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^a ≤ (n:ℝ)^b / 8 := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    (power_small (sub_neg.mpr h)).eventually_lt_const
      (show (0:ℝ) < 1 / 8 by norm_num)] with n hn hs
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  change (n:ℝ)^(a-b) < 1/8 at hs
  rw [Real.rpow_sub hn',div_lt_iff₀ (by positivity)] at hs
  linarith only [hs]

theorem exp_linear {x : ℝ} (hx : 0 ≤ x) (hb : x ≤ 1/2) :
    Real.exp x - 1 ≤ 2*x := by
  have hp : 0 < 1-x := by linarith
  have he := Real.exp_bound_div_one_sub_of_interval hx (by linarith)
  rw [sub_le_iff_le_add]
  exact he.trans ((div_le_iff₀ hp).mpr (by nlinarith only [mul_le_mul_of_nonneg_left hb hx]))

theorem small_increment {τ ρ : ℝ} (ht : 0 < τ) (hr : τ < ρ) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^((n:ℝ)^(-ρ)) - 1 ≤ (n:ℝ)^(-τ) / 8 := by
  have hlog := (isLittleO_log_rpow_atTop (sub_pos.mpr hr)).bound (by norm_num : (0:ℝ) < 1/16)
  have hnat : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  filter_upwards [eventually_gt_atTop (1:ℕ),hnat.eventually hlog] with n hn he
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  change ‖Real.log n‖ ≤ 1/16 * ‖(n:ℝ)^(ρ-τ)‖ at he
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hl,
    abs_of_pos (Real.rpow_pos_of_pos hn0 _)] at he
  have hm := mul_le_mul_of_nonneg_right he (Real.rpow_pos_of_pos hn0 (-ρ)).le
  rw [mul_assoc, ← Real.rpow_add hn0,show ρ-τ + -ρ = -τ by ring] at hm
  have hs : (n:ℝ)^(-τ) ≤ 1 := by
    simpa using Real.rpow_le_rpow_of_exponent_le hn'.le (neg_nonpos.mpr ht.le)
  rw [Real.rpow_def_of_pos hn0]
  exact (exp_linear (by positivity) (by linarith only [hm,hs])).trans (by linarith only [hm])

#print axioms smaller_scale
#print axioms exp_linear
#print axioms small_increment

end Erdos688.Gap
