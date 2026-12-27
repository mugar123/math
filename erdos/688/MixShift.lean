import MixTranslate
import GapFinite

/-!
# Límite finito de los huecos por el recuento en dos franjas

Se traslada la elección completa con los precios del corte antiguo.
No se presupone que los huecos sean los mismos para distintos traslados.
-/

namespace Erdos688.Mix
open Finset Energy Sync Fractional Gap Weighted

theorem charge_shift {n h j : ℕ} {S P : Finset ℕ}
    (a : ℕ → ℕ) {w M : ℕ → ℝ} {b : ℝ} (hj : j ≤ h)
    (sub : S ⊆ P) (pos : ∀ p ∈ P, 0 < p) (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * charge S (fun p => a p + j) i) <
      b * (h + ((holes n P a).card:ℝ)) := by
  let c := fun p => a p + j
  have hcard : ((holes n P c).card:ℝ) ≤ h + ((holes n P a).card:ℝ) := by
    exact_mod_cast (shift_card n j P a).trans (Nat.add_le_add_right hj _)
  exact (charge_le_holes pos sub hc hu c).trans_le (mul_le_mul_of_nonneg_left hcard hb)

theorem shift_bound {n h : ℕ} {S T P : Finset ℕ}
    (a : ℕ → ℕ) {w M : ℕ → ℝ} {b κ : ℝ} (hh : 1 ≤ h)
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (sub : S ∪ T ⊆ P)
    (pos : ∀ p ∈ P, 0 < p) (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hk : 0 ≤ κ)
    (hround : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - κ)) :
    κ^3 ≤ (4*b*(S.card:ℝ)^3+8) *
      (b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) + b * (h + ((holes n P a).card:ℝ))) *
      (b * (h + ((holes n P a).card:ℝ))) := by
  have hp : ∀ p ∈ S, p.Prime :=
    fun p hmem => (prime_iff_isPrime p).mpr (hs p hmem).1
  obtain ⟨j,hj,hpair⟩ := pick a hh hp ht hd hc.nonneg hc.mass hround
  let c := fun p => a p + j
  exact of_moments hd c ht hc.nonneg hu hb (x := degree S c)
    (fun _ _ => le_rfl) hk hpair (cube_total c hs hc.nonneg hc.mass hu hb)
    (charge_shift a (mem_Icc.mp hj).2 sub pos hc hu hb).le

#print axioms charge_shift
#print axioms shift_bound

end Erdos688.Mix
