import Conjectures.Kahle.MatrixSupport
import Conjectures.Kahle.Source

/-! From the information matrix to the normalized sensitivity. The separate
Kiefer–Wolfowitz proof identifies the universal sensitivity test with
D-optimality. No polynomial cutoff depends on that equivalence. -/

noncomputable section
namespace Kahle
open Finset Matrix

variable {k : ℕ} {μ : Finset (Fin k) → ℝ} {C : Finset (Fin k)} {r : ℝ}

/-- The real scalar used to normalize the corner-design information matrix. -/
def supportSize (k : ℕ) : ℝ := Fintype.card (Corner k)

theorem supportSize_pos (k : ℕ) : 0 < supportSize k := by
  have : Nonempty (Corner k) := ⟨⟨∅, by simp⟩⟩
  exact Nat.cast_pos.mpr Fintype.card_pos

/-- Uniform masses on the support and intensities `λ(B) = r P(B)`. -/
def information (r : ℝ) (μ : Finset (Fin k) → ℝ) : Matrix (Corner k) (Corner k) ℝ :=
  (supportSize k)⁻¹ • ((supportMatrix k)ᵀ *
    diagonal (fun B : Corner k => r * P 2 μ B.val) * supportMatrix k)

theorem information_isUnit (hr : 0 < r) (hμ : Admissible 2 μ) :
    IsUnit (information r μ) :=
  Design.matrix_isUnit 2 (l := fun D => r * P 2 μ D) (fun D => mul_pos hr (P_pos hμ D))

/-- Normalized sensitivity `λ(C) f(C)ᵀ I⁻¹ f(C) / p`. -/
def sensitivity (r : ℝ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) : ℝ :=
  (r * P 2 μ C) * (feature C ⬝ᵥ ((information r μ)⁻¹ *ᵥ feature C)) / supportSize k

/-- Every sensitivity is a sum of squared coordinates times intensity ratios. -/
theorem sensitivity_sum (hr : 0 < r) (hμ : Admissible 2 μ) (C : Finset (Fin k)) :
    sensitivity r μ C =
      ∑ B : Corner k, ((r * P 2 μ C) / (r * P 2 μ B.val)) * coordinates C B ^ 2 :=
  Design.leverage_sum (l := fun D => r * P 2 μ D) (fun D => mul_pos hr (P_pos hμ D))
    (coordinates_solve C)

/-- For a support point only its own coordinate contributes. -/
theorem sensitivity_support (hr : 0 < r) (hμ : Admissible 2 μ) (hc : C.card ≤ 2) :
    sensitivity r μ C = 1 := by
  rw [sensitivity_sum hr hμ]
  let B : Corner k := ⟨C, hc⟩
  rw [sum_eq_single B]
  · have hb : coordinates C B = 1 := by simp [coordinates_support hc, B]
    rw [hb]
    change (r * P 2 μ C) / (r * P 2 μ C) * 1 ^ 2 = 1
    simp [(mul_pos hr (P_pos hμ C)).ne']
  · intro A _ hA
    have ha : coordinates C A = 0 := by
      rw [coordinates_support hc]
      exact Pi.single_eq_of_ne hA _
    simp [ha]
  · simp

/-- Off the support, the matrix calculation gives exactly the order-two
intensity-ratio polynomial, for every positive intercept. -/
theorem sensitivity_off (hr : 0 < r) (hμ : Admissible 2 μ) (hc : 2 < C.card) :
    sensitivity r μ C = value .ratio 2 μ C := by
  rw [sensitivity_sum hr hμ, value, ← sum_corner]
  refine sum_congr rfl ?_
  intro B _
  rw [intensity_cancel hr, coordinates_off hc]
  by_cases hs : B.val ⊆ C
  · rw [ite_eq_left hs, ite_eq_left hs, backCoefficient_sq hc B.property, coef]
    ring
  · simp [hs]

/-- The normalized sensitivity test at all predictor sets is equivalent
to the intensity-ratio inequalities on the sets of size greater than two. -/
theorem sensitivity_iff (hr : 0 < r) (hμ : Admissible 2 μ) :
    (∀ C, sensitivity r μ C ≤ 1) ↔
      ∀ C : Finset (Fin k), 2 < C.card → value .ratio 2 μ C ≤ 1 := by
  constructor
  · intro h C hc
    rw [← sensitivity_off hr hμ hc]
    exact h C
  · intro h C
    rcases le_or_gt C.card 2 with hc | hc
    · exact (sensitivity_support hr hμ hc).le
    · rw [sensitivity_off hr hμ hc]
      exact h C hc

/-- The equivalent unscaled comparison with the number of support points. -/
theorem sensitivity_test (hr : 0 < r) (hμ : Admissible 2 μ) :
    (∀ C, (r * P 2 μ C) * (feature C ⬝ᵥ ((information r μ)⁻¹ *ᵥ feature C))
      ≤ supportSize k) ↔
      ∀ C : Finset (Fin k), 2 < C.card → value .ratio 2 μ C ≤ 1 := by
  rw [← sensitivity_iff hr hμ]
  simp only [sensitivity, div_le_iff₀ (supportSize_pos k), one_mul]

end Kahle
