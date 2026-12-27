import MixDiscard

/-!
# Certificado finito bajo una cota para las ternas recortadas

La cota se pide para todas las elecciones enteras, sin pesos.
El producto de grados se estima después de un traslado y se descuenta
el coste del recorte en ese mismo traslado.
-/

namespace Erdos688.Mix
open Finset Energy Sync Fractional Gap

def trimmed (n : ℕ) (S : Finset ℕ) (a : ℕ → ℕ) : ℕ :=
  ∑ i ∈ Icc 1 n, pairs (cut S a i) * (cut S a i - 2)

noncomputable def trimmedCost (n h : ℕ) (T : Finset ℕ) (b L H : ℝ) :=
  (4*b*L+8) * (b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) + b * (h + H)) *
    (b * (h + H))

theorem trimmed_bound {n h : ℕ} {S T P : Finset ℕ}
    (a : ℕ → ℕ) {w M : ℕ → ℝ} {b κ δ L : ℝ} (hh : 1 ≤ h)
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ P)
    (pos : ∀ p ∈ P, 0 < p) (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hk : 0 ≤ κ) (hδ : 0 ≤ δ)
    (hround : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - (κ + δ)))
    (he : (b * (2*(S.card:ℝ)^2)) * (b * ((n:ℝ) * weight T^2 + (T.card:ℝ)^2) + 1) ≤ δ^2)
    (hL : ∀ c : ℕ → ℕ, (trimmed n S c:ℝ) ≤ L) :
    κ^3 ≤ trimmedCost n h T b L ((holes n P a).card:ℝ) := by
  have hp : ∀ p ∈ S, p.Prime :=
    fun p hmem => (prime_iff_isPrime p).mpr (hs p hmem).1
  obtain ⟨j,hj,hpair⟩ := pick a hh hp ht hd hc.nonneg hc.mass hround
  let c := fun p => a p + j
  have hsub : T ⊆ P := Subset.trans subset_union_right sub
  have hp' := kept_cross c hs ht hsub pos hc hu hb hδ he hpair
  have hcount := hL c
  rw [trimmed, Nat.cast_sum] at hcount
  exact of_moments hd c ht hc.nonneg hu hb (fun i _ => cut_le S c i) hk hp'
    (cube_of_count _ hc.nonneg hc.mass hu hb hcount)
    (charge_shift a (mem_Icc.mp hj).2 sub pos hc hu hb).le

#print axioms trimmed_bound

end Erdos688.Mix
