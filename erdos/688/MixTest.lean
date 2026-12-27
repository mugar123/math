import MixTrim

/-!
# Aplicación del recuento de ternas al corte fraccionario

La interfaz conserva la cota sin peso sobre las ternas. No se suponen
coberturas enteras al estimar cuántos huecos quedan.
-/

namespace Erdos688.Mix
open Finset Energy Sync Fractional Gap Bands

theorem trimmed_eq (n : ℕ) (S : Finset ℕ) (a : ℕ → ℕ) :
    trimmed n S a =
    ∑ i ∈ Icc 1 n with (degree S a i)^2 ≤ 4*S.card,
      pairs (degree S a i) * (degree S a i - 2) := by
  rw [trimmed, sum_filter]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : (degree S a i)^2 ≤ 4*S.card <;> simp [h,cut,pairs]

theorem trimmed_cost_mono {n h : ℕ} {T : Finset ℕ} {b L G H : ℝ}
    (hb : 0 ≤ b) (hl : 0 ≤ L) (hg : 0 ≤ G) (hh : G ≤ H) :
    trimmedCost n h T b L G ≤ trimmedCost n h T b L H := by
  unfold trimmedCost
  have hH := hg.trans hh
  gcongr

theorem trimmed_critical {n h : ℕ} (hh : 1 ≤ h) {S T : Finset ℕ}
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ band n (exponent n) 1)
    {b κ δ H L : ℝ} {w M : ℕ → ℝ}
    (hc : Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hk : 0 ≤ κ) (hδ : 0 ≤ δ)
    (hround : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - (κ + δ)))
    (he : (b * (2*(S.card:ℝ)^2)) * (b * ((n:ℝ) * weight T^2 + (T.card:ℝ)^2) + 1) ≤ δ^2)
    (hL : ∀ a : ℕ → ℕ, (trimmed n S a:ℝ) ≤ L)
    (hcost : trimmedCost n h T b L H < κ^3) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  intro a
  by_contra! hle
  have pos := modules_pos n (exponent n)
  have hl := (Nat.cast_nonneg _).trans (hL a)
  have hr := trimmed_bound a hh hs ht hd sub pos hc hu hb hk hδ hround he hL
  exact hcost.not_ge (hr.trans (trimmed_cost_mono hb hl (Nat.cast_nonneg _) hle))

#print axioms trimmed_eq
#print axioms trimmed_cost_mono
#print axioms trimmed_critical

end Erdos688.Mix
