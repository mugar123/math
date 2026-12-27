import EdgePower

/-!
# Coeficientes admisibles sin fijar K=5

Cada A se fija antes de elegir el primer tamaño.
-/

open Filter
namespace Erdos688.Edge
open Fractional Bands Gap Finset

noncomputable def coefficient : ℝ :=
  Real.exp (-(3 * (3 + Real.log 4 + Real.exp (-1)))) / 20000000000000

theorem coefficient_pos : 0 < coefficient := by
  unfold coefficient
  positivity

theorem with_coefficient {A : ℝ} (ha : 0 < A) (ha' : A < coefficient) :
    ∀ᶠ n : ℕ in atTop,
      A * (n:ℝ)^(1 - 3*Real.exp (-1)) < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (3/2)*(A*(n:ℝ)^(1 - 3*Real.exp (-1))) ≤ c →
        ∀ a : ℕ → ℕ, 40 * A * (n:ℝ)^(2 - 3*Real.exp (-1)) <
          ((holes n (band n c 1) a).card:ℝ) := by
  let K := -Real.log (A * 20000000000000) / 3
  have hp : 0 < A * 20000000000000 := by positivity
  have hk : 3 + Real.log 4 + Real.exp (-1) < K := by
    unfold coefficient at ha'
    rw [lt_div_iff₀ (by norm_num)] at ha'
    have h := Real.log_lt_log hp ha'
    rw [Real.log_exp] at h
    unfold K
    linarith only [h]
  have hid : Real.exp (-(3*K)) = A * 20000000000000 := by
    rw [show -(3*K) = Real.log (A * 20000000000000) by unfold K; ring,Real.exp_log hp]
  rw [show 1 - 3*Real.exp (-1) = -(3*Real.exp (-1)-1) by ring,
      show 2 - 3*Real.exp (-1) = 1 - (3*Real.exp (-1)-1) by ring]
  apply Pass.power_scale ha Pass.exponent_range.1 Pass.exponent_range.2
    (Eventually.of_forall cost)
  filter_upwards [Mobile.holes_at_endpoint, CutEstimate.eventually_scale hk] with n he hs a
  have ht := div_le_div_of_nonneg_right hs.2 (by norm_num : (0:ℝ) ≤ 20000000000)
  rw [hid,div_div,mul_comm _ (20000000000:ℝ)] at ht
  refine lt_of_le_of_lt ?_ (ht.trans_lt (he a))
  rw [show 1 - (3*Real.exp (-1)-1) = 2 - 3*Real.exp (-1) by ring]
  exact (by ring : 1000 * A * (n:ℝ)^(2 - 3*Real.exp (-1)) =
    A * 20000000000000 * (n:ℝ)^(2 - 3*Real.exp (-1)) / 20000000000).le

theorem scaled {A : ℝ} (ha : 0 < A) (ha' : A < coefficient) :
    ∀ᶠ n : ℕ in atTop, A <
      (n:ℝ)^(3*Real.exp (-1) - 1) * (exponent n - epsilonFunction n) := by
  filter_upwards [eventually_gt_atTop (0:ℕ),with_coefficient ha ha'] with n hn he
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  have h := he.1
  rw [show 1 - 3*Real.exp (-1) = -(3*Real.exp (-1)-1) by ring,
    Real.rpow_neg hn'.le, ← div_eq_mul_inv,div_lt_iff₀ (by positivity),mul_comm] at h
  exact h

#print axioms coefficient_pos
#print axioms with_coefficient
#print axioms scaled

end Erdos688.Edge
