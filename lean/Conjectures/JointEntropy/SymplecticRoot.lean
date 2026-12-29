import Conjectures.JointEntropy.SymplecticMoments
import Mathlib.Analysis.Matrix.Order

/-!
The symmetric determinant-one square root and its inverse. With
det B = ℓ² and ℓ > 0, the positive square root of B/ℓ maps ℓI to B by
congruence, and its inverse maps B to ℓI. These are the symmetric
choices of symplectic matrix used in the paper.
-/

open Real MeasureTheory
open scoped Matrix MatrixOrder
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed
open Fock (X)

variable {ℓ : ℝ} {B : Mat} {ρ : Operator} {E : ℝ}

theorem gamma_positive (h : IsDensity ρ) (he : HasEnergy ρ E) : (gamma ρ).PosDef := by
  apply Matrix.posDef_iff_dotProduct_mulVec.mpr
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [gamma]
  intro x hx
  have hn : x 0 ≠ 0 ∨ x 1 ≠ 0 := by
    by_contra! hh
    apply hx
    ext i
    fin_cases i <;> simp [hh.1, hh.2]
  have hc := h.covariance_positive he hn
  simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, gamma]
  linarith

def rootMatrix (B : Mat) (ℓ : ℝ) : Mat := CFC.sqrt (ℓ⁻¹ • B)

theorem root_symmetric (B : Mat) (ℓ : ℝ) : (rootMatrix B ℓ)ᵀ = rootMatrix B ℓ := by
  have hh : (rootMatrix B ℓ).IsHermitian :=
    (Matrix.nonneg_iff_posSemidef.mp (CFC.sqrt_nonneg (ℓ⁻¹ • B))).isHermitian
  ext i j
  simpa only [Matrix.transpose_apply, star_trivial] using hh.apply i j

theorem root_det (hB : B.PosSemidef) (hl : 0 < ℓ) (hd : B.det = ℓ^2) :
    (rootMatrix B ℓ).det = 1 := by
  have hh := hB.smul (inv_pos.mpr hl).le
  rw [rootMatrix, hh.det_sqrt, Matrix.det_smul, hd, Fintype.card_fin,
    ← mul_pow, inv_mul_cancel₀ hl.ne', one_pow]
  simp

theorem root_congruence (hB : B.PosSemidef) (hl : 0 < ℓ) :
    rootMatrix B ℓ * (ℓ • (1 : Mat)) * (rootMatrix B ℓ)ᵀ = B := by
  rw [root_symmetric, mul_smul_comm, mul_one, smul_mul_assoc, rootMatrix,
    CFC.sqrt_mul_sqrt_self _ (hB.smul (inv_pos.mpr hl).le).nonneg,
    smul_inv_smul₀ hl.ne']

theorem inverse_root_det (hB : B.PosSemidef) (hl : 0 < ℓ) (hd : B.det = ℓ^2) :
    (rootMatrix B ℓ)⁻¹.det = 1 := by
  rw [Matrix.det_nonsing_inv, root_det hB hl hd, Ring.inverse_one]

theorem inverse_root_congruence (hB : B.PosSemidef) (hl : 0 < ℓ) (hd : B.det = ℓ^2) :
    (rootMatrix B ℓ)⁻¹ * B * ((rootMatrix B ℓ)⁻¹)ᵀ = ℓ • (1 : Mat) := by
  let S := rootMatrix B ℓ
  have hu : IsUnit S.det := by rw [show S.det = 1 from root_det hB hl hd]; exact isUnit_one
  have hs : Sᵀ = S := root_symmetric _ _
  have hx : S * (ℓ • (1 : Mat)) * Sᵀ = B := root_congruence hB hl
  change S⁻¹ * B * S⁻¹ᵀ = _
  rw [← hx, ← mul_assoc, Matrix.nonsing_inv_mul_cancel_left _ _ hu, hs,
    Matrix.transpose_nonsing_inv, hs, Matrix.mul_nonsing_inv_cancel_right _ _ hu]

/-- A common implementation of the paper's symmetric map. Any input
with covariance ℓI transforms to B, regardless of its means or its rank. -/
theorem symmetric_lift (hB : B.PosSemidef) (hl : 0 < ℓ) (hd : B.det = ℓ^2) :
    let S := rootMatrix B ℓ
    S.det = 1 ∧ Sᵀ = S ∧ ∃ U : UnitaryMap, Implements (S 0 0) (S 0 1) (S 1 0) (S 1 1) U ∧
      ∀ {ρ E}, IsDensity ρ → HasEnergy ρ E → gamma ρ = ℓ • (1 : Mat) →
        IsDensity (transport U ρ) ∧ (∃ E', HasEnergy (transport U ρ) E') ∧
        gamma (transport U ρ) = B ∧
        wigner (transport U ρ) = wigner ρ ∘ matrixAct S⁻¹ ∧
        entropy (wigner (transport U ρ)) = entropy (wigner ρ) := by
  intro S
  have hs : S.det = 1 := root_det hB hl hd
  obtain ⟨_, U, hu, hw⟩ := covariance hs
  refine ⟨hs, root_symmetric _ _, U, hu, ?_⟩
  intro ρ E h he hg
  obtain ⟨h',hw',_,hh⟩ := hw ρ h
  refine ⟨h', ⟨_, Affine.energy hu.affine h he⟩, ?_, hw', hh⟩
  rw [Affine.gamma_eq (A := S) hu.affine h he, hg]
  exact root_congruence hB hl

theorem inverse_symmetric_lift (h : IsDensity ρ) (he : HasEnergy ρ E) (hl : 0 < ℓ)
    (hd : (gamma ρ).det = ℓ^2) :
    let S := (rootMatrix (gamma ρ) ℓ)⁻¹
    S.det = 1 ∧ Sᵀ = S ∧ ∃ U : UnitaryMap, Implements (S 0 0) (S 0 1) (S 1 0) (S 1 1) U ∧
      IsDensity (transport U ρ) ∧ (∃ E', HasEnergy (transport U ρ) E') ∧
      gamma (transport U ρ) = ℓ • (1 : Mat) ∧
      wigner (transport U ρ) = wigner ρ ∘ matrixAct S⁻¹ ∧
      entropy (wigner (transport U ρ)) = entropy (wigner ρ) := by
  intro S
  have hB := (gamma_positive h he).posSemidef
  have hs : S.det = 1 := inverse_root_det hB hl hd
  have ht : Sᵀ = S := by unfold S; rw [Matrix.transpose_nonsing_inv, root_symmetric]
  obtain ⟨_, U, hu, hw⟩ := covariance hs
  obtain ⟨h',hw',_,hh⟩ := hw ρ h
  refine ⟨hs, ht, U, hu, h', ⟨_, Affine.energy hu.affine h he⟩, ?_, hw', hh⟩
  rw [Affine.gamma_eq (A := S) hu.affine h he]
  exact inverse_root_congruence hB hl hd










end JointEntropy.Symplectic
