import Conjectures.JointEntropy.MixedSaturationPure
import Conjectures.JointEntropy.MixedWignerKernel
import Conjectures.JointEntropy.Violation

/-!
The determinant equality case for arbitrary finite-energy density
operators. The state is a pure, displaced, chirped and squeezed vacuum.
Its Wigner function is an affine image of the vacuum Gaussian, with
absolutely integrable entropy density and zero joint deficit.
-/

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Quantum
open Cov
open Fock (X)

namespace Mixed

variable {a : ℝ} (ha : 0 < a) (b q k : ℝ)

/-- The single normalized wave obtained by the canonical triangular
transformation, followed by displacement. -/
def gaussianState : Ensemble 1 := (lift ha b ground).shift q k

theorem gaussianState_projector :
    (gaussianState ha b q k).op =
      let f := displacement q k (triangularUnitary ha b vacuum.ket)
      rankOne ℂ f f := by
  simp only [gaussianState, Ensemble.op, Fin.sum_univ_one, Ensemble.shift, lift,
    ground, Wave.shift_ket, liftWave_ket]

theorem gaussianState_gaussian :
    ∃ f : Path.S, Path.IsGaussian f ∧ ‖f.toLp 2 volume‖ = 1 ∧
      (gaussianState ha b q k).op = rankOne ℂ (f.toLp 2) (f.toLp 2) := by
  refine ⟨Path.displace q k (Path.tri ha b (Fock.levelSchwartz 0)),
    (Path.gaussian_vacuum.tri ha b).displace q k, ?_, ?_⟩
  · rw [Path.displace_toLp, Path.tri_toLp, Fock.levelSchwartz_ket, High.level_zero,
      LinearIsometryEquiv.norm_map, LinearIsometryEquiv.norm_map]
    apply (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ), vacuum_norm, RCLike.one_re, one_pow]
  · rw [Path.displace_toLp, Path.tri_toLp, Fock.levelSchwartz_ket, High.level_zero,
      gaussianState_projector]

theorem gaussianState_rank :
    Module.finrank ℂ (LinearMap.range (gaussianState ha b q k).op.toLinearMap) = 1 := by
  rw [gaussianState, shift_finrank, lift_finrank, ground_rank]

theorem gaussianState_wigner :
    wigner (gaussianState ha b q k).op = fun z => gauss (body a b (z-(q,k))) := by
  have hd : IsDensity (gaussianState ha b q k).op := by
    apply Ensemble.isDensity
    rw [gaussianState, Ensemble.trace_shift, lift_trace, ground_trace]
  apply Ensemble.wigner_eq_real _ hd
  intro x p
  rw [gaussianState, Ensemble.wigner_shift, lift_wigner, ground_wigner]
  rfl

end Mixed

open Mixed

namespace IsDensity

variable {ρ : H →L[ℂ] H} {E : ℝ}

/-- The dilation and chirp are fixed explicitly by the position variance
and cross covariance. The translations are the state's own means. -/
theorem saturation_explicit (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4)
    {a : ℝ} (ha : 0 < a) (ha₂ : a^2 = 2*covEntry ρ X X) :
    ρ = (gaussianState (inv_pos.mpr ha)
      (a * covEntry ρ X Fock.P / covEntry ρ X X) (mean ρ X) (mean ρ Fock.P)).op := by
  rw [gaussianState_projector]
  refine h.columns_expansion.rankOne_of_collinear ?_
    (h.columns_expansion.saturation_columns he hd ha ha₂)
  rw [LinearIsometryEquiv.norm_map, LinearIsometryEquiv.norm_map,
    ← inner_self_eq_norm_sq (𝕜 := ℂ), vacuum_norm, RCLike.one_re]

theorem determinant_saturation (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4) :
    ∃ (a b : ℝ) (ha : 0 < a),
      ρ = (gaussianState ha b (mean ρ X) (mean ρ Fock.P)).op := by
  have hv := (h.variance_pos he).1
  have ha : 0 < √(2*covEntry ρ X X) := by positivity
  exact ⟨_, _, inv_pos.mpr ha, h.saturation_explicit he hd ha (sq_sqrt (by positivity))⟩

theorem saturation_gaussian (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4) :
    ∃ f : Path.S, Path.IsGaussian f ∧ ‖f.toLp 2 volume‖ = 1 ∧
      ρ = rankOne ℂ (f.toLp 2) (f.toLp 2) := by
  obtain ⟨a, b, ha, heq⟩ := h.determinant_saturation he hd
  rw [heq]
  exact gaussianState_gaussian _ _ _ _

theorem saturation_rank (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4) :
    Module.finrank ℂ (LinearMap.range ρ.toLinearMap) = 1 := by
  obtain ⟨a, b, ha, heq⟩ := h.determinant_saturation he hd
  rw [heq, gaussianState_rank]

theorem saturation_wigner (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4) :
    ∃ a b : ℝ, 0 < a ∧ wigner ρ =
      fun z => gauss (body a b (z - (mean ρ X, mean ρ Fock.P))) := by
  obtain ⟨a, b, ha, heq⟩ := h.determinant_saturation he hd
  exact ⟨a, b, ha, (congrArg wigner heq).trans (gaussianState_wigner _ _ _ _)⟩

theorem saturation_entropy (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hd : covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 = 1/4) :
    (∀ z, 0 < wigner ρ z) ∧ EntropyIntegrable (wigner ρ) ∧ entropy (wigner ρ) = vacEntropy := by
  obtain ⟨a, b, ha, hw⟩ := h.saturation_wigner he hd
  obtain ⟨hi, hh⟩ := body_entropy ha b entropy_gauss.1
  rw [hw]
  refine ⟨fun z => gauss_pos _, integrable_shift hi _, ?_⟩
  rw [entropy_shift (fun z => gauss (body a b z)), hh]
  exact entropy_gauss.2

/-- A positive joint deficit excludes determinant equality. -/
theorem determinant_strict_of_wignerDeficit_pos (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : 0 < wignerDeficit (wigner ρ)) :
    1/4 < covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 := by
  refine lt_of_le_of_ne (h.determinant_bound he) (fun hd => ?_)
  rw [wignerDeficit, (h.saturation_entropy he hd.symm).2.2, sub_self] at hw
  exact lt_irrefl _ hw

end IsDensity













end JointEntropy.Quantum
