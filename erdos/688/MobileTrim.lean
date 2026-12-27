import MobileHoles

/-!
# Versión que admite cotas más económicas para las ternas

El enunciado cuantifica L y H después de n. La premisa de las
ternas se refiere exactamente a los primos en (P,2P].
-/

open Filter
namespace Erdos688.Mobile
open Finset Bands Gap Fractional

theorem holes_with_triples :
    ∀ᶠ n : ℕ in atTop, ∀ L H : ℝ, (n:ℝ) ≤ L → allowance n ≤ H → H ≤ n →
      (∀ a : ℕ → ℕ, (Mix.trimmed n (lower n) a:ℝ) ≤ L) →
      20000000000 * H * (base n)^3 * L ≤ (n:ℝ)^2 * ((lower n).card:ℝ)^3 →
      ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  filter_upwards [prepared] with n he L H hl hh hH hL hcost
  obtain ⟨w,M,hc,hu⟩ := he.cert
  have hs : 0 < ((lower n).card:ℝ) := by
    by_contra! h
    have hz := le_antisymm h (Nat.cast_nonneg _)
    have h' := he.hn.trans_le he.hl
    simp [hz] at h'
  exact Mix.quantitative_trimmed he.hn he.hh he.hs he.ht he.hd he.sub hc hu he.hp he.hS
    hs he.hT he.hT' he.htn hl he.hr (he.hh'.trans hh) hH he.hm hL hcost

#print axioms holes_with_triples

end Erdos688.Mobile
