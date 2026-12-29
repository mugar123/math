import Conjectures.Kahle.Source
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! A direct formulation of the printed product in the original regression
coefficients. The set I specifies the allowed values of the intercept. -/
noncomputable section
namespace Kahle
open Finset
variable {k d c : ℕ} {μ β : Finset (Fin k) → ℝ}

/-- The product in (3.1) comes from all subsets of size at most d except B.
For every tested C these are automatically proper subsets. -/
def printedBeta (d : ℕ) (β : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :=
  ∑ B ∈ indices d C, W d C.card B.card *
    ∏ A ∈ (indices d C).erase B, Real.exp (β A)

def Negative (d : ℕ) (β : Finset (Fin k) → ℝ) :=
  ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → β A < 0

def BetaCutoff (I : Set ℝ) (d c : ℕ) : Prop :=
  ∀ (k : ℕ), d ≤ k → ∀ (β : Finset (Fin k) → ℝ), β ∅ ∈ I → Negative d β →
    (∀ C : Finset (Fin k), d < C.card → C.card ≤ c → printedBeta d β C ≤ 1) →
    ∀ C : Finset (Fin k), d < C.card → printedBeta d β C ≤ 1

theorem negative_iff_exp_strict :
    Negative d β ↔ Strict d (fun A => Real.exp (β A)) := by
  simp [Negative, Strict, Real.exp_pos, Real.exp_lt_one_iff]

/-- At every setting, including support points, (2.3) is the exponential of
the sum of coefficients on the included features. -/
theorem exp_intensity (d : ℕ) (β : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    Real.exp (∑ A ∈ indices d C, β A) =
      Real.exp (β ∅) * P d (fun A => Real.exp (β A)) C := by
  rw [Real.exp_sum, ← mul_prod_erase _ _ (show ∅ ∈ indices d C by simp)]
  rfl

theorem printedBeta_eq (hμ : Admissible d μ)
    (he : ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → Real.exp (β A) = μ A)
    (C : Finset (Fin k)) :
    printedBeta d β C = value (.printed (Real.exp (β ∅))) d μ C := by
  rw [← equation31_eq _ hμ]
  refine sum_congr rfl fun B _ => congrArg (_ * ·) ?_
  refine prod_congr rfl fun A hA => ?_
  by_cases hn : A = ∅
  · simp [hn, withIntercept]
  rw [withIntercept, ite_eq_right hn]
  exact he A (nonempty_iff_ne_empty.mpr hn) (mem_indices.mp (mem_erase.mp hA).2).2

/-- The change of variables works independently for each model parameter.
The reverse substitution needs positivity only on active indices. -/
theorem betaCutoff_iff (I : Set ℝ) :
    BetaCutoff I d c ↔ ∀ u ∈ I, StrictSufficient (.printed (Real.exp u)) d c := by
  constructor
  · intro h u hu k hk μ hμ
    let β (A : Finset (Fin k)) := if A = ∅ then u else Real.log (μ A)
    have h₀ : β ∅ = u := by simp [β]
    have hn : Negative d β := by
      intro A ha hc
      rw [show β A = Real.log (μ A) from ite_eq_right ha.ne_empty]
      exact Real.log_neg (hμ A ha hc).1 (hμ A ha hc).2
    have he (C) : printedBeta d β C = value (.printed (Real.exp u)) d μ C := by
      rw [printedBeta_eq (β := β) hμ.admissible, h₀]
      intro A ha hc
      rw [show β A = Real.log (μ A) from ite_eq_right ha.ne_empty]
      exact Real.exp_log (hμ A ha hc).1
    simpa only [he] using h k hk β (h₀.symm ▸ hu) hn
  · intro h k hk β h₀ hn
    have hμ := negative_iff_exp_strict.mp hn
    simp only [printedBeta_eq (β := β) hμ.admissible (fun _ _ _ => rfl)]
    exact h _ h₀ k hk _ hμ

end Kahle
