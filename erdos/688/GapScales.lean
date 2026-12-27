import GapCost
import GapFinite

/-!
# Transportar una potencia de huecos entre dos cortes

Se cuenta el gasto incluso en el primo de frontera y se permite
cambiar todas las clases. El umbral para n no depende de la elección.
-/

open Filter
namespace Erdos688.Gap
open Fractional Bands

theorem cost_scale {τ ρ : ℝ} (ht : 0 < τ) (ht' : τ < 1/4) (hr : τ < ρ) :
    ∀ᶠ n : ℕ in atTop, ∀ c d : ℝ, 1/4 ≤ c → d-c = (n:ℝ)^(-ρ) →
      (n:ℝ)^(1-ρ) + 2*n*((n:ℝ)^(d-c)-1+(n:ℝ)^(-c)) ≤ (n:ℝ)^(1-τ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),small_increment ht hr,
    smaller_scale (neg_lt_neg ht'),smaller_scale (sub_lt_sub_left hr (1:ℝ))]
    with n hn hi htiny hsmall c d hc hd
  rw [hd]
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hb := (Real.rpow_le_rpow_of_exponent_le hn'.le (neg_le_neg hc)).trans htiny
  have he : (n:ℝ)^(1-τ) = (n:ℝ)*(n:ℝ)^(-τ) := by
    rw [sub_eq_add_neg,Real.rpow_add hn0,Real.rpow_one]
  rw [he] at hsmall ⊢
  linarith only [hsmall,mul_le_mul_of_nonneg_left hb hn0.le,
    mul_le_mul_of_nonneg_left hi hn0.le,
    mul_pos hn0 (Real.rpow_pos_of_pos hn0 (-τ))]

theorem reduce_scale {τ ρ : ℝ} (ht : 0 < τ) (ht' : τ < 1/4) (hr : τ < ρ)
    (hh : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^(1-τ) < ((holes n (band n (exponent n) 1) a).card:ℝ)) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^(-ρ) ≤ exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (n:ℝ)^(-ρ) ≤ c → ∀ a : ℕ → ℕ,
        (n:ℝ)^(1-ρ) < ((holes n (band n c 1) a).card:ℝ) := by
  have hmin : 1/3 < Real.exp (-1) := by linarith only [exp_range.1]
  have hmax : Real.exp (-1) < 1 := by linarith only [exp_range.2]
  filter_upwards [eventually_gt_atTop (1:ℕ),hh,cost_scale ht ht' hr,
    tendsto_fractional.eventually_const_lt hmin,tendsto_fractional.eventually_lt_const hmax,
    (power_small (neg_lt_zero.mpr (ht.trans hr))).eventually_lt_const
      (show (0:ℝ) < 1/12 by norm_num)] with n hn h hcost hlow hhigh hδ
  let c := exponent n - (n:ℝ)^(-ρ)
  have hc : 1/4 ≤ c := by unfold c; linarith only [hlow,hδ]
  have hcd : c ≤ exponent n := sub_le_self _ (by positivity)
  have he := pass_holes hn.le hcd hhigh.le h (hcost c _ hc (by unfold c; ring))
  refine ⟨?_,he⟩
  have hi := integer_upper hn.le ((by norm_num : (0:ℝ) ≤ 1/4).trans hc)
    (show 0 ≤ (n:ℝ)^(1-ρ) by positivity) (he c le_rfl)
  unfold c at hi
  linarith only [hi]

#print axioms cost_scale
#print axioms reduce_scale

end Erdos688.Gap
