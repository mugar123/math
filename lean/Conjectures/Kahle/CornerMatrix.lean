import Conjectures.Kahle.Basic
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

/-! The corner design of any interaction order. Both rows and columns are indexed by subsets
of at most d elements. We use inclusion and cardinality directly, without
fixing an arbitrary ordering within each layer. -/

noncomputable section
namespace Kahle.Design
open Finset Matrix

abbrev Index (d k : ℕ) := {B : Finset (Fin k) // B.card ≤ d}

variable {d k : ℕ} {C : Finset (Fin k)}

def row (d : ℕ) (C : Finset (Fin k)) (A : Index d k) : ℝ :=
  if A.val ⊆ C then 1 else 0

def incidence (d k : ℕ) : Matrix (Index d k) (Index d k) ℝ :=
  Matrix.of fun B => row d B.val

/-- Inclusion makes the support matrix block triangular by set size.
In each diagonal block, inclusion is equality. -/
theorem incidence_det (d k : ℕ) : (incidence d k).det = 1 := by
  let layer : Index d k → ℕᵒᵈ := fun B => OrderDual.toDual B.val.card
  have ht : (incidence d k).BlockTriangular layer := by
    intro i j h
    change i.val.card < j.val.card at h
    exact ite_eq_right (fun hs : j.val ⊆ i.val => h.not_ge (card_le_card hs))
  rw [ht.det]
  refine prod_eq_one ?_
  intro n _
  have hid : (incidence d k).toSquareBlock layer n = 1 := by
    ext i j
    rw [one_apply]
    change (if j.val.val ⊆ i.val.val then (1 : ℝ) else 0) = _
    by_cases h : i = j
    · simp [h]
    have hc : i.val.val.card = j.val.val.card :=
      congrArg OrderDual.ofDual (i.property.trans j.property.symm)
    have hn : ¬ j.val.val ⊆ i.val.val :=
      fun hs => h (Subtype.ext (Subtype.ext (eq_of_subset_of_card_le hs hc.le).symm))
    simp [h, hn]
  rw [hid, det_one]

/-- Reindex the sum over support points whose predictor sets are subsets of C. -/
theorem sum_index (d : ℕ) (C : Finset (Fin k)) (g : Finset (Fin k) → ℝ) :
    (∑ B : Index d k, if B.val ⊆ C then g B.val else 0) = ∑ B ∈ indices d C, g B := by
  rw [← sum_filter]
  refine sum_bij (fun B _ => B.val) ?_ ?_ ?_ ?_
  · intro B hB
    exact mem_indices.mpr ⟨(mem_filter.mp hB).2, B.property⟩
  · intro B _ D _ h
    exact Subtype.ext h
  · intro B hB
    obtain ⟨hs, hc⟩ := mem_indices.mp hB
    exact ⟨⟨B, hc⟩, mem_filter.mpr ⟨mem_univ _, hs⟩, rfl⟩
  · intros
    rfl

/-- The real scalar used to normalize the corner-design information matrix. -/
def dimension (d k : ℕ) : ℝ := Fintype.card (Index d k)

theorem dimension_pos (d k : ℕ) : 0 < dimension d k := by
  have : Nonempty (Index d k) := ⟨⟨∅, by simp⟩⟩
  exact Nat.cast_pos.mpr Fintype.card_pos

variable {l : Finset (Fin k) → ℝ}

/-- The factored information matrix at uniform weights on the corner. -/
def matrix (d : ℕ) (l : Finset (Fin k) → ℝ) : Matrix (Index d k) (Index d k) ℝ :=
  (dimension d k)⁻¹ • ((incidence d k)ᵀ *
    diagonal (fun B : Index d k => l B.val) * incidence d k)

theorem matrix_isUnit (d : ℕ) (hl : ∀ B, 0 < l B) :
    IsUnit (matrix d l) := by
  rw [Matrix.isUnit_iff_isUnit_det, matrix, det_smul, det_mul, det_mul,
    det_transpose, incidence_det, det_diagonal, one_mul, mul_one]
  rw [isUnit_iff_ne_zero]
  exact mul_ne_zero (pow_ne_zero _ (inv_pos.mpr (dimension_pos d k)).ne')
    (prod_ne_zero_iff.mpr fun B _ => (hl B.val).ne')

/-- Normalized sensitivity `λ(C) f(C)ᵀ I⁻¹ f(C) / p`. -/
def leverage (d : ℕ) (l : Finset (Fin k) → ℝ) (C : Finset (Fin k)) : ℝ :=
  l C * (row d C ⬝ᵥ ((matrix d l)⁻¹ *ᵥ row d C)) / dimension d k

variable {q : Index d k → ℝ}

/-- For the inverse-information solution `x` the support evaluations satisfy
`diag(λ) H x / p = q`, by cancelling the common factor `Hᵀ`. -/
private theorem support_solve (hl : ∀ B, 0 < l B)
    (hq : (incidence d k)ᵀ *ᵥ q = row d C)
    (x : Index d k → ℝ) (hx : x = (matrix d l)⁻¹ *ᵥ row d C) :
    (dimension d k)⁻¹ • (diagonal (fun B : Index d k => l B.val) *ᵥ
      (incidence d k *ᵥ x)) = q := by
  have hinv := (Matrix.isUnit_iff_isUnit_det _).mp (matrix_isUnit d hl)
  have ht : IsUnit (incidence d k)ᵀ := by
    rw [Matrix.isUnit_iff_isUnit_det, det_transpose, incidence_det]
    exact isUnit_one
  apply mulVec_injective_of_isUnit ht
  rw [hq, mulVec_smul, mulVec_mulVec, mulVec_mulVec, ← smul_mulVec]
  change matrix d l *ᵥ x = row d C
  rw [hx, mulVec_mulVec, mul_nonsing_inv _ hinv, one_mulVec]

/-- Every sensitivity is a sum of squared coordinates times intensity ratios. -/
theorem leverage_sum (hl : ∀ B, 0 < l B) (hq : (incidence d k)ᵀ *ᵥ q = row d C) :
    leverage d l C =
      ∑ B : Index d k, (l C / (l B.val)) * q B ^ 2 := by
  let x := (matrix d l)⁻¹ *ᵥ row d C
  have h := support_solve hl hq x rfl
  have he : row d C ⬝ᵥ x = q ⬝ᵥ (incidence d k *ᵥ x) := by
    rw [dotProduct_comm, ← hq, dotProduct_transpose_mulVec]
  change l C * (row d C ⬝ᵥ x) / dimension d k = _
  rw [he, dotProduct, mul_sum, div_eq_mul_inv, sum_mul]
  refine sum_congr rfl ?_
  intro B _
  have hb := congrFun h B
  rw [Pi.smul_apply, smul_eq_mul, mulVec_diagonal] at hb
  rw [← hb]
  field_simp [(hl B.val).ne', (dimension_pos d k).ne']

/-- The contribution at a support point is exactly one, independent of l. -/
theorem leverage_on (hl : ∀ B, 0 < l B) (hc : C.card ≤ d) : leverage d l C = 1 := by
  let B : Index d k := ⟨C, hc⟩
  have hq : (incidence d k)ᵀ *ᵥ Pi.single B (1 : ℝ) = row d C := by
    rw [mulVec_single_one]
    rfl
  rw [leverage_sum hl hq, sum_eq_single B]
  · simp [B, (hl C).ne']
  · intro A _ hA
    simp [Pi.single_eq_of_ne hA]
  · simp

end Kahle.Design
