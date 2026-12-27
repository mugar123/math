import MixShift

/-!
# Criterio de dos franjas en el supremo fraccionario

La cota b se exige solo para un certificado. El tamaño de la familia
completa da una versión independiente de cualquier precio suministrado.
-/

namespace Erdos688.Mix
open Finset Energy Sync Fractional Gap Weighted Bands

noncomputable def cost (n h : ℕ) (S T : Finset ℕ) (b H : ℝ) :=
  (4*b*(S.card:ℝ)^3+8) *
    (b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) + b * (h + H)) * (b * (h + H))

theorem cost_mono {n h : ℕ} {S T : Finset ℕ} {b G H : ℝ}
    (hb : 0 ≤ b) (hg : 0 ≤ G) (hh : G ≤ H) :
    cost n h S T b G ≤ cost n h S T b H := by
  unfold cost
  have hH := hg.trans hh
  gcongr

theorem critical {n h : ℕ} (hh : 1 ≤ h) {S T : Finset ℕ}
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ band n (exponent n) 1)
    {b κ H : ℝ} {w M : ℕ → ℝ}
    (hc : Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hk : 0 ≤ κ)
    (hround : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - κ))
    (hcost : cost n h S T b H < κ^3) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  intro a
  by_contra! hle
  have pos := modules_pos n (exponent n)
  have he := shift_bound a hh hs ht hd sub pos hc hu hb hk hround
  exact hcost.not_ge (he.trans (cost_mono hb (Nat.cast_nonneg _) hle))

theorem by_size {n h : ℕ} (hn : 1 < n) (hh : 1 ≤ h) {S T : Finset ℕ}
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ band n (exponent n) 1) {b κ H : ℝ}
    (hb : 0 ≤ b) (hsize : 1 ≤ ((band n (exponent n) 1).card:ℝ) * b)
    (hk : 0 ≤ κ)
    (hround : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - κ))
    (hcost : cost n h S T b H < κ^3) :
    ∀ a : ℕ → ℕ, H < ((holes n (band n (exponent n) 1) a).card:ℝ) := by
  obtain ⟨w,M,hc⟩ := critical_certificate hn
  have hu := weight_cap (modules_pos n (exponent n)) hc hsize
  exact critical hh hs ht hd sub hc hu hb hk hround hcost

#print axioms cost_mono
#print axioms critical
#print axioms by_size

end Erdos688.Mix
