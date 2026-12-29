import Conjectures.JointEntropy.SymplecticGenerators
import Conjectures.JointEntropy.Violation
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

/-!
Symplectic covariance of the actual mixed-state Wigner transform.
A single unitary implements a given matrix for all density operators,
irrespective of energy, rank or the sign of the Wigner function.
-/

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace Matrix
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed

abbrev Operator := H →L[ℂ] H

/-- UρU⁻¹ on the whole Hilbert space. -/
def transport (U : UnitaryMap) (ρ : Operator) : Operator :=
  (U : Operator).comp (ρ.comp (U.symm : Operator))

theorem transport_apply (U : UnitaryMap) (ρ : Operator) (f : H) :
    transport U ρ f = U (ρ (U.symm f)) := rfl

theorem transport_comp (U V : UnitaryMap) (ρ : Operator) :
    transport U (transport V ρ) = transport (V.trans U) ρ := rfl

theorem transport_inverse (U : UnitaryMap) (ρ : Operator) :
    transport U.symm (transport U ρ) = ρ := by
  ext1 f
  simp only [transport_apply, LinearIsometryEquiv.symm_symm, LinearIsometryEquiv.symm_apply_apply]

variable {ρ : Operator} {a b c d : ℝ} {U : UnitaryMap}

theorem transport_expansion (U : UnitaryMap) {ι : Type} {u : ι → H} (h : IsExpansion ρ u) :
    IsExpansion (transport U ρ) (fun i => U (u i)) := by
  let c := ContinuousLinearMap.compL ℂ H H H
  refine ⟨h.unitary_mass U,
    (h.op.mapL ((c (U : Operator)).comp (c.flip (U.symm : Operator)))).congr_fun ?_⟩
  intro i
  apply ContinuousLinearMap.ext
  intro f
  change _ = U (rankOne ℂ (u i) (u i) (U.symm f))
  rw [rankOne_apply, rankOne_apply, U.inner_map_eq_flip, map_smul]

theorem transport_density (U : UnitaryMap) (h : IsDensity ρ) :
    IsDensity (transport U ρ) :=
  (transport_expansion U h.columns_expansion).isDensity

theorem transport_rank (U : UnitaryMap) (ρ : Operator) :
    Module.finrank ℂ (LinearMap.range (transport U ρ).toLinearMap) =
      Module.finrank ℂ (LinearMap.range ρ.toLinearMap) := by
  have he : LinearMap.range (transport U ρ).toLinearMap =
      (LinearMap.range ρ.toLinearMap).map U.toLinearEquiv.toLinearMap := by
    ext f
    constructor
    · rintro ⟨g, rfl⟩
      exact ⟨_, ⟨U.symm g, rfl⟩, rfl⟩
    · rintro ⟨_, ⟨g,rfl⟩, rfl⟩
      refine ⟨U g, ?_⟩
      change transport U ρ (U g) = U (ρ g)
      rw [transport_apply, LinearIsometryEquiv.symm_apply_apply]
  rw [he, LinearEquiv.finrank_map_eq]

theorem wigner_of_parity (h : IsDensity ρ) {z w : ℝ × ℝ}
    (hu : ∀ f : H, parity w (U f) = U (parity z f)) :
    wigner (transport U ρ) w = wigner ρ z := by
  have hc := h.columns_expansion
  refine ((transport_expansion U hc).wigner_sum w).unique ((hc.wigner_sum z).congr_fun ?_)
  intro i
  rw [columnWigner, columnWigner, hu, LinearIsometryEquiv.inner_map_map]

theorem displacement_wigner (h : IsDensity ρ) (q k : ℝ) :
    wigner (transport (displacement q k) ρ) = fun z => wigner ρ (z-(q,k)) := by
  funext z
  rcases z with ⟨x,p⟩
  simpa only [add_sub_cancel_right, sub_add_cancel, Prod.mk_sub_mk] using
    wigner_of_parity (U := displacement q k) (z := (x-q,p-k))
      (w := (x-q+q,p-k+k)) h (displacement_parity q k (x-q) (p-k))

theorem displacement_entropy (h : IsDensity ρ) (q k : ℝ) :
    entropy (wigner (transport (displacement q k) ρ)) = entropy (wigner ρ) := by
  rw [displacement_wigner h, entropy_shift]

namespace Implements

theorem wigner_apply (hu : Implements a b c d U) (h : IsDensity ρ) (z : ℝ × ℝ) :
    wigner (transport U ρ) (act a b c d z) = wigner ρ z :=
  wigner_of_parity h (hu.parity_map z)

theorem pullback (hu : Implements a b c d U) (h : IsDensity ρ) :
    wigner (transport U ρ) = wigner ρ ∘ act d (-b) (-c) a := by
  funext z
  simpa only [Function.comp_apply, inverse_right hu.det] using
    hu.wigner_apply h (act d (-b) (-c) a z)

theorem entropy_integrable (hu : Implements a b c d U) (h : IsDensity ρ) :
    EntropyIntegrable (wigner (transport U ρ)) ↔ EntropyIntegrable (wigner ρ) := by
  have hm : MeasurableEmbedding (act a b c d) := (planeEquiv hu.det).measurableEmbedding
  unfold EntropyIntegrable
  rw [← hu.preserves.integrable_comp_emb hm]
  simp only [Function.comp_def, hu.wigner_apply h]

theorem entropy_eq (hu : Implements a b c d U) (h : IsDensity ρ) :
    entropy (wigner (transport U ρ)) = entropy (wigner ρ) := by
  have hm : MeasurableEmbedding (act a b c d) := (planeEquiv hu.det).measurableEmbedding
  unfold entropy
  rw [← hu.preserves.integral_comp hm]
  simp only [hu.wigner_apply h]

theorem deficit_eq (hu : Implements a b c d U) (h : IsDensity ρ) :
    wignerDeficit (wigner (transport U ρ)) = wignerDeficit (wigner ρ) := by
  rw [wignerDeficit, wignerDeficit, hu.entropy_eq h]

end Implements

abbrev Mat := Matrix (Fin 2) (Fin 2) ℝ

def matrixAct (A : Mat) : ℝ × ℝ → ℝ × ℝ := act (A 0 0) (A 0 1) (A 1 0) (A 1 1)

def J : Mat := !![0,1;-1,0]

theorem matrix_symplectic {A : Mat} (hA : A.det = 1) : Aᵀ * J * A = J := by
  rw [Matrix.det_fin_two] at hA
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, J] <;> linarith

theorem matrix_inv {A : Mat} (hA : A.det = 1) :
    matrixAct A⁻¹ = act (A 1 1) (-(A 0 1)) (-(A 1 0)) (A 0 0) := by
  rw [Matrix.inv_def, hA, Ring.inverse_one, one_smul, Matrix.adjugate_fin_two]
  rfl

/-- The same implementing unitary works for every state. -/
theorem covariance {A : Mat} (hA : A.det = 1) :
    Aᵀ * J * A = J ∧ ∃ U : UnitaryMap, Implements (A 0 0) (A 0 1) (A 1 0) (A 1 1) U ∧
      ∀ ρ : Operator, IsDensity ρ →
        IsDensity (transport U ρ) ∧
        wigner (transport U ρ) = wigner ρ ∘ matrixAct A⁻¹ ∧
        (EntropyIntegrable (wigner (transport U ρ)) ↔ EntropyIntegrable (wigner ρ)) ∧
        entropy (wigner (transport U ρ)) = entropy (wigner ρ) := by
  obtain ⟨U, hu⟩ := implementation ((Matrix.det_fin_two A).symm.trans hA)
  refine ⟨matrix_symplectic hA, U, hu, fun ρ h =>
    ⟨transport_density U h, ?_, hu.entropy_integrable h, hu.entropy_eq h⟩⟩
  rw [matrix_inv hA, hu.pullback h]















end JointEntropy.Symplectic
