import Conjectures.Kahle.Basic

/-! Relating both intercept conventions to the source formulas. -/
noncomputable section
namespace Kahle
open Finset
variable {k d : ℕ} {μ : Finset (Fin k) → ℝ} {C B : Finset (Fin k)}

/-- The global intensity factor cancels even for support points. -/
theorem intensity_cancel {r : ℝ} (hr : 0 < r) (d : ℕ) (μ : Finset (Fin k) → ℝ)
    (C B : Finset (Fin k)) :
    (r * P d μ C) / (r * P d μ B) = P d μ C / P d μ B :=
  mul_div_mul_left _ _ hr.ne'

/-- Include the intercept at exactly the empty index. -/
def withIntercept (r : ℝ) (μ : Finset (Fin k) → ℝ) (A : Finset (Fin k)) :=
  if A = ∅ then r else μ A

def intensity (r : ℝ) (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :=
  ∏ A ∈ indices d C, withIntercept r μ A

/-- Equation (3.1), with a single excluded parameter in each term. -/
def equation31 (r : ℝ) (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :=
  ∑ B ∈ indices d C, W d C.card B.card *
    ∏ A ∈ (indices d C).erase B, withIntercept r μ A

theorem without_intercept (r : ℝ) (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    ∏ A ∈ (indices d C).erase ∅, withIntercept r μ A = P d μ C := by
  apply prod_congr rfl
  intro A h
  exact ite_eq_right (mem_erase.mp h).1

theorem intensity_eq (r : ℝ) (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    intensity r d μ C = r * P d μ C := by
  rw [intensity, ← mul_prod_erase _ _ (show ∅ ∈ indices d C by simp), without_intercept]
  simp [withIntercept]

theorem printed_factor (r : ℝ) (hμ : Admissible d μ) (hB : B ∈ indices d C) :
    (∏ A ∈ (indices d C).erase B, withIntercept r μ A) = P d μ C * coef (.printed r) d μ B := by
  by_cases hn : B = ∅
  · simp [hn, without_intercept]
  have hm := (hμ B (nonempty_iff_ne_empty.mpr hn) (mem_indices.mp hB).2).1
  have he := prod_erase_mul _ (withIntercept r μ) hB
  change _ * withIntercept r μ B = intensity r d μ C at he
  rw [intensity_eq, show withIntercept r μ B = μ B from ite_eq_right hn] at he
  rw [coef, ite_eq_right hn, ← mul_div_assoc, eq_div_iff hm.ne', mul_comm (P d μ C)]
  exact he

theorem equation31_eq (r : ℝ) (hμ : Admissible d μ) (C : Finset (Fin k)) :
    equation31 r d μ C = value (.printed r) d μ C := by
  apply sum_congr rfl
  intro B hB
  rw [printed_factor r hμ hB, mul_assoc]

theorem ratio_eq_intensities {r : ℝ} (hr : 0 < r) (d : ℕ) (μ : Finset (Fin k) → ℝ)
    (C : Finset (Fin k)) :
    value .ratio d μ C = ∑ B ∈ indices d C,
      W d C.card B.card * (intensity r d μ C / intensity r d μ B) := by
  apply sum_congr rfl
  intro B _
  rw [intensity_eq, intensity_eq, intensity_cancel hr, coef, ← mul_div_assoc, mul_one, mul_div_assoc]

end Kahle
