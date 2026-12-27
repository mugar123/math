import PassStep

/-!
# Transferencia en la misma potencia, incluido el caso de igualdad

El coeficiente A puede ser pequeño, pero es fijo y positivo.
-/

open Filter
namespace Erdos688.Pass
open Fractional Bands Gap Finset

theorem power_scale {A ρ : ℝ} (ha : 0 < A) (hr : 0 < ρ) (hr' : ρ < 3/20)
    (hc : ∀ᶠ n : ℕ in atTop, Cost n)
    (hh : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 1000 * A * (n:ℝ)^(1-ρ) <
      ((holes n (band n (exponent n) 1) a).card:ℝ)) :
    ∀ᶠ n : ℕ in atTop, A * (n:ℝ)^(-ρ) < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (3/2)*(A * (n:ℝ)^(-ρ)) ≤ c → ∀ a : ℕ → ℕ,
        40 * A * (n:ℝ)^(1-ρ) < ((holes n (band n c 1) a).card:ℝ) := by
  filter_upwards [eventually_gt_atTop (0:ℕ),at_endpoint, power_admits ha hr hr',hc,hh]
    with n hn ht hv hcost hholes
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have he (m : ℝ) : m * (n:ℝ) * (A * (n:ℝ)^(-ρ)) = m * A * (n:ℝ)^(1-ρ) := by
    rw [sub_eq_add_neg,Real.rpow_add hn',Real.rpow_one]
    ring
  have h := ht hcost _ hv
  simp only [he] at h
  exact h hholes

theorem exponent_range :
    0 < 3*Real.exp (-1)-1 ∧ 3*Real.exp (-1)-1 < 3/20 := by
  constructor <;> linarith only [exp_range.1,exp_range.2]

#print axioms power_scale
#print axioms exponent_range

end Erdos688.Pass
