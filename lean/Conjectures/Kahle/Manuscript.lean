import Conjectures.Kahle.Thresholds
import Conjectures.Kahle.PrintedEstimate
import Conjectures.Kahle.Products

/-! The second route to the printed deletion inequality uses exactly the
two roots of the manuscript and supplementary note. -/
namespace Kahle
open Finset
variable {k m : ℕ} {μ : Finset (Fin k) → ℝ} {C : Finset (Fin k)} {r : ℝ}

namespace Printed

private theorem scale_ge {x : ℝ} {n : ℕ} (hn : 3 ≤ n) (hx : 0 ≤ x)
    (hp : x ^ n ≤ paperM r n) : x ≤ scale r n := by
  calc
    x = (x ^ n) ^ ((n : ℝ)⁻¹) := (Real.pow_rpow_inv_natCast hx (by omega)).symm
    _ ≤ _ := Real.rpow_le_rpow (pow_nonneg hx _) hp (by positivity)

private theorem paperM_mono {j n : ℕ} (hj : 3 ≤ j) (hn : j ≤ n) :
    paperM r j ≤ paperM r n := by
  unfold paperM
  split
  · exact size_mono hj hn zero_le_one
  · simpa only [zero_mul, add_zero] using size_mono hj hn (show (0 : ℝ) ≤ 0 from le_rfl)

/-- Both comparisons in (4), for the normalized and free-intercept ranges. -/
theorem thresholds (hm : 7 ≤ m) (hrange : r = 1 ∨ 8 ≤ m) :
    (((m : ℝ) - 1) / ((m : ℝ) - 3)) ^ 2 ≤ scale r (m - 1) ∧
    (m : ℝ) / ((m : ℝ) - 2) ≤ scale r (m - 2) := by
  have hc : (7 : ℝ) ≤ m := by exact_mod_cast hm
  constructor
  · refine scale_ge (by omega) (sq_nonneg _) ?_
    rw [empty_power hm]
    by_cases hr : r = 1
    · refine (normalized_power (by omega)).trans (le_trans ?_
        (paperM_mono (by decide : 3 ≤ 6) (by omega)))
      norm_num [paperM, hr, M, a, b, q]
    · have h8 := hrange.resolve_left hr
      refine (literal_power (by omega)).trans (le_trans ?_
        (paperM_mono (by decide : 3 ≤ 7) (by omega)))
      norm_num [paperM, hr, a]
  · have h₂ : 0 < (m : ℝ) - 2 := by linarith
    refine scale_ge (by omega) (by positivity) ((second_power hm).le.trans (le_trans ?_
      (paperM_mono (by decide : 3 ≤ 5) (by omega))))
    unfold paperM
    split <;> norm_num [M, a, b, q]

end Printed

/-- The deletion lemma of the manuscript, with the free-intercept range
from the appendix. The hypothesis only concerns proper subsets of C. -/
theorem manuscript_deletion (hμ : Admissible 2 μ) (hr : 0 ≤ r)
    (hm : (r = 1 ∧ 6 ≤ C.card) ∨ 8 ≤ C.card)
    (hsub : ∀ D ⊂ C, 3 ≤ D.card → value (.printed r) 2 μ D ≤ 1) :
    value (.printed r) 2 μ C ≤ (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ∧
      (∑ i ∈ C, value (.printed r) 2 μ (C.erase i)) / C.card ≤ 1 := by
  by_cases h : C.card = 6
  · have he := (hm.resolve_right (by omega)).1
    subst r
    exact Printed.deletion_six hμ h hsub
  have h₇ : 7 ≤ C.card := by omega
  obtain ⟨ha, hp⟩ := Printed.thresholds h₇ (hm.imp_left And.left)
  obtain ⟨h₁, h₁'⟩ := Printed.scale_bounds hr (show 3 ≤ C.card - 1 by omega)
  obtain ⟨h₂, h₂'⟩ := Printed.scale_bounds hr (show 3 ≤ C.card - 2 by omega)
  exact Printed.deletion_of_bounds hμ hr (by omega) hsub h₁ h₂ h₁' h₂' ha hp

/-- Local sufficiency by the manuscript's varying-size estimates.
Tests on the subsets of one ambient set suffice to bound its value. -/
theorem manuscript_local (hμ : Admissible 2 μ) (hr : 0 ≤ r) {c : ℕ}
    (hc : (r = 1 ∧ 5 ≤ c) ∨ 7 ≤ c)
    (htest : ∀ D ⊆ C, 2 < D.card → D.card ≤ c → value (.printed r) 2 μ D ≤ 1)
    (hC : 2 < C.card) : value (.printed r) 2 μ C ≤ 1 := by
  induction C using Finset.strongInductionOn with
  | _ C ih =>
    by_cases h : C.card ≤ c
    · exact htest C (Subset.refl C) hC h
    have hm : (r = 1 ∧ 6 ≤ C.card) ∨ 8 ≤ C.card :=
      hc.imp (fun h => ⟨h.1, by omega⟩) (by omega)
    have hsub (D) (he : D ⊂ C) (hD : 3 ≤ D.card) : value (.printed r) 2 μ D ≤ 1 :=
      ih D he (fun T hs => htest T (hs.trans he.1)) hD
    obtain ⟨hl, hu⟩ := manuscript_deletion hμ hr hm hsub
    exact hl.trans hu

end Kahle
