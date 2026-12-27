import DualRows
import Mathlib.Algebra.BigOperators.Field

/-!
# Normalización del precio y existencia de un certificado estricto
-/

namespace Erdos688.Fractional
open Finset Weighted

theorem normalized {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) {t : ℝ}
    (h : ¬ Feasible P X t) :
    ∃ w : ℕ → ℝ, (∀ x ∈ X, 0 ≤ w x) ∧ (∑ x ∈ X, w x = 1) ∧
      ∀ c : ℕ → ℕ, (∑ x ∈ X, w x * load P (single c) x) < t := by
  obtain ⟨f,m,lo,hi⟩ := separated pos h
  let s := ∑ x ∈ X, coeff f x
  have hs : 0 < s := coeff_mass pos lo hi
  refine ⟨fun x => coeff f x / s,
    fun x _ => div_nonneg (coeff_nonneg hi x) hs.le, ?_, ?_⟩
  · rw [← sum_div]
    exact div_self hs.ne'
  · intro c
    have hu := lo _ (box_single pos c)
    have hv := hi (fun _ => t) (fun _ => le_rfl)
    have hu' := (evaluate f (load P (single c))).symm.trans_lt hu
    have hv' : m < s*t := by
      rw [show s = ∑ x ∈ X, coeff f x by rfl, sum_mul]
      exact hv.trans_eq (evaluate f (fun _ => t))
    simp only [div_mul_eq_mul_div, ← sum_div]
    exact (div_lt_iff₀ hs).mpr ((hu'.trans hv').trans_eq (mul_comm s t))

theorem certificate_of_failure {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) {t : ℝ}
    (h : ¬ Feasible P X t) :
    ∃ w M : ℕ → ℝ, Certificate P X t w M := by
  obtain ⟨w,hn,hm,hc⟩ := normalized pos h
  obtain ⟨M,c,hcap,ht,hv⟩ := maximum_price (X := X) pos w
  exact ⟨w,M,hn,hm,hcap,ht,hv.symm.trans_lt (hc c)⟩

#print axioms normalized
#print axioms certificate_of_failure

end Erdos688.Fractional
