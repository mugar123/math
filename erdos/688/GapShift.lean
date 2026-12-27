import GapRepetitions
import GapHoles
import GapMoment
import GapTranslate

/-!
# Un límite inferior para los huecos en el corte fraccionario

Los módulos de S cuentan parejas y ternas. El certificado se aplica
a los de P. Se utiliza un único traslado para todas las posiciones.
-/

namespace Erdos688.Gap
open Finset Sync Fractional Weighted

theorem finite_shift {n h : ℕ} {S P : Finset ℕ}
    (a : ℕ → ℕ) {w M : ℕ → ℝ} {b κ : ℝ} (hh : 1 ≤ h)
    (hs : ∀ p ∈ S, PrimeBridge.Admissible n p) (sub : S ⊆ P)
    (pos : ∀ p ∈ P, 0 < p) (hc : Certificate P (Icc 1 n) 1 w M)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) (hk : 0 < κ)
    (hround : (S.card:ℝ)^2 ≤ h * (weight S * weight S - Sync.diag S - κ)) :
    κ^2 < b * (h + ((holes n P a).card:ℝ)) * (b * (S.card:ℝ)^3 + 2*κ) := by
  have hp : ∀ p ∈ S, p.Prime :=
    fun p hmem => (prime_iff_isPrime p).mpr (hs p hmem).1
  obtain ⟨j,hj,hpair⟩ := GapTranslate.pick a hh hp hc.nonneg hc.mass hround
  let c := fun p => a p + j
  have hsquare := GapMoment.force_charge c hs hc.nonneg hu hb hk hpair
  have hcard : ((holes n P c).card:ℝ) ≤ h + ((holes n P a).card:ℝ) := by
    exact_mod_cast (shift_card n j P a).trans (Nat.add_le_add_right (mem_Icc.mp hj).2 _)
  have he := (charge_le_holes pos sub hc hu c).trans_le (mul_le_mul_of_nonneg_left hcard hb)
  exact hsquare.trans_lt (mul_lt_mul_of_pos_right he (by positivity))

#print axioms finite_shift

end Erdos688.Gap
