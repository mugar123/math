import Conjectures.Kahle.WeightedRegression
import Conjectures.Kahle.CornerMatrix
import Conjectures.Kahle.Inclusion

/-!
# Optimality of the corner design

The candidate has uniform masses on the points of cardinality at most d.
Competitors are arbitrary approximate designs on the entire binary cube.
-/

noncomputable section
namespace Kahle.Design
open Finset Matrix Optimal

variable {k d : ℕ} {l : Finset (Fin k) → ℝ} {C : Finset (Fin k)}

/-- Definition 3.1, with p equal to the dimension of the model. -/
def mass (d : ℕ) (C : Finset (Fin k)) : ℝ :=
  if C.card ≤ d then (dimension d k)⁻¹ else 0

private theorem sum_mass {E : Type*} [AddCommMonoid E] [Module ℝ E]
    (d : ℕ) (g : Finset (Fin k) → E) :
    ∑ C, mass d C • g C = (dimension d k)⁻¹ • ∑ B : Index d k, g B.val := by
  simp only [mass, ite_smul, zero_smul, ← sum_filter, ← Finset.smul_sum]
  rw [sum_subtype _ (p := fun C : Finset (Fin k) => C.card ≤ d) (by simp)]

theorem mass_mem (d k : ℕ) : (mass d : Finset (Fin k) → ℝ) ∈ weights _ := by
  constructor
  · intro C
    unfold mass
    split
    · exact (inv_pos.mpr (dimension_pos d k)).le
    · exact le_rfl
  · have h := sum_mass (k := k) d (fun _ => (1 : ℝ))
    simp only [smul_eq_mul, mul_one, sum_const, card_univ, nsmul_eq_mul] at h
    exact h.trans (inv_mul_cancel₀ (dimension_pos d k).ne')

/-- Equation (2.4) for any weights w and intensity function l. -/
def fisher (d : ℕ) (l w : Finset (Fin k) → ℝ) : Matrix (Index d k) (Index d k) ℝ :=
  info (pointInfo l (row d)) w

theorem fisher_eq (d : ℕ) (l w : Finset (Fin k) → ℝ) :
    fisher d l w = ∑ C, (w C * l C) • vecMulVec (row d C) (row d C) := by
  simp only [fisher, info, pointInfo, mul_smul]

/-- The factorization used to solve the sensitivity system really is the
Fisher information of the stated probability vector. -/
theorem fisher_mass (d : ℕ) (l : Finset (Fin k) → ℝ) : fisher d l (mass d) = matrix d l := by
  rw [fisher, info, sum_mass, matrix]
  congr 1
  ext i j
  rw [Matrix.sum_apply, Matrix.mul_apply]
  refine sum_congr rfl fun B _ => ?_
  rw [mul_diagonal, transpose_apply, pointInfo, Matrix.smul_apply, vecMulVec_apply,
    smul_eq_mul]
  change l B.val * (row d B.val i * row d B.val j) = row d B.val i * l B.val * row d B.val j
  ring

/-- D-optimality compared directly with every real probability vector.
No restriction to saturated designs or to a fixed support is imposed. -/
def CornerDOptimal (d : ℕ) (l : Finset (Fin k) → ℝ) : Prop :=
  ∀ w : Finset (Fin k) → ℝ, (∀ C, 0 ≤ w C) → ∑ C, w C = 1 →
    (fisher d l w).det ≤ (fisher d l (mass d)).det

theorem corner_iff (d : ℕ) (l : Finset (Fin k) → ℝ) :
    CornerDOptimal d l ↔ DOptimal (pointInfo l (row d)) (mass d) :=
  ⟨fun h w hw => h w hw.1 hw.2, fun h w hw hs => h w ⟨hw, hs⟩⟩

/-- The actual corner design is nonsingular for any positive intensities. -/
theorem fisher_isUnit (d : ℕ) (hl : ∀ B, 0 < l B) : IsUnit (fisher d l (mass d)) := by
  rw [fisher_mass]
  exact matrix_isUnit d hl

/-- Application of Kiefer–Wolfowitz to the corner design. -/
theorem corner_iff_leverage (d : ℕ) (hl : ∀ B, 0 < l B) :
    CornerDOptimal d l ↔ ∀ C, leverage d l C ≤ 1 := by
  have : Nonempty (Index d k) := ⟨⟨∅, by simp⟩⟩
  rw [corner_iff, finite_regression (fun B => (hl B).le) (mass_mem d k) (fisher_isUnit d hl)]
  change (∀ C, l C * (row d C ⬝ᵥ ((fisher d l (mass d))⁻¹ *ᵥ row d C)) ≤ dimension d k) ↔ _
  rw [fisher_mass]
  simp only [leverage, div_le_iff₀ (dimension_pos d k), one_mul]

theorem corner_iff_G (d : ℕ) (hl : ∀ B, 0 < l B) :
    CornerDOptimal d l ↔ GOptimal (pointInfo l (row d)) (mass d) := by
  have : Nonempty (Index d k) := ⟨⟨∅, by simp⟩⟩
  exact (corner_iff d l).trans (finite_equivalence
    (pointInfo_psd (fun B => (hl B).le) (row d)) (mass_mem d k) (fisher_isUnit d hl)).1

/-- Signed coordinates off the support at an arbitrary interaction order. -/
def back (d : ℕ) (C : Finset (Fin k)) (B : Index d k) : ℝ :=
  if B.val ⊆ C then (-1 : ℝ) ^ (d - B.val.card) *
    ((C.card - B.val.card - 1).choose (d - B.val.card) : ℝ) else 0

theorem back_solve (hc : d < C.card) :
    (incidence d k)ᵀ *ᵥ back d C = row d C := by
  funext A
  let g (B : Finset (Fin k)) := if A.val ⊆ B then
    (-1 : ℝ) ^ (d - B.card) * ((C.card - B.card - 1).choose (d - B.card) : ℝ) else 0
  calc
    _ = ∑ B : Index d k, if B.val ⊆ C then g B.val else 0 := by
      unfold mulVec dotProduct
      refine sum_congr rfl ?_
      intro B _
      change row d B.val A * back d C B = _
      rw [row, back]
      unfold g
      split_ifs <;> simp
    _ = ∑ B ∈ indices d C, g B := sum_index d C g
    _ = _ := interval_sum hc A.property

/-- The sensitivity is exactly the squared-binomial sum with the full
intensity ratios. On the support `leverage_on` gives one. -/
theorem leverage_off (hl : ∀ B, 0 < l B) (hc : d < C.card) :
    leverage d l C = ∑ B ∈ indices d C, W d C.card B.card * (l C / l B) := by
  rw [leverage_sum hl (back_solve hc), ← sum_index]
  refine sum_congr rfl ?_
  intro B _
  rw [back]
  by_cases hs : B.val ⊆ C
  · rw [ite_eq_left hs, ite_eq_left hs, mul_pow, ← pow_mul, Nat.mul_comm, pow_mul,
      neg_one_sq, one_pow, one_mul, mul_comm, W]
  · simp [hs]

/-- An exact ratio test for determinant optimality with any positive
intensities, without sign restrictions on regression coefficients. -/
theorem corner_iff_ratios (d : ℕ) (hl : ∀ B, 0 < l B) :
    CornerDOptimal d l ↔ ∀ C : Finset (Fin k), d < C.card →
      ∑ B ∈ indices d C, W d C.card B.card * (l C / l B) ≤ 1 := by
  rw [corner_iff_leverage d hl]
  constructor
  · intro h C hc
    rw [← leverage_off hl hc]
    exact h C
  · intro h C
    rcases le_or_gt C.card d with hc | hc
    · exact (leverage_on hl hc).le
    · rw [leverage_off hl hc]
      exact h C hc

end Kahle.Design
