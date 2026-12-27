import MobileInput

/-!
# Pérdida en el propio corte fraccionario

La asignación se elige después del tamaño y es arbitraria.
La constante no depende ni del tamaño ni de la asignación.
-/

open Filter
namespace Erdos688.Mobile
open Finset Bands Gap Fractional

theorem holes_at_endpoint :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^2 / (20000000000 * ((n:ℝ)^(exponent n))^3) <
        ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  filter_upwards [prepared] with n he
  obtain ⟨w,M,hc,hu⟩ := he.cert
  have hp := he.hp
  have hcost : 20000000000 * allowance n * (base n)^3 ≤ (n:ℝ)^2 := by
    unfold allowance
    rw [mul_comm (20000000000:ℝ), mul_assoc]
    exact (div_mul_cancel₀ _ (by positivity)).le
  exact Mix.quantitative he.hn he.hh he.hs he.ht he.hd he.sub hc hu hp he.hS
    he.hT he.hT' he.htn he.hl he.hr he.hh' he.hH hcost

#print axioms holes_at_endpoint

end Erdos688.Mobile
