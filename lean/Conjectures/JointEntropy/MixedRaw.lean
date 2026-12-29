import Conjectures.JointEntropy.MixedMoments

/-!
Identify the operator moments with the ordinary first and second
integrals of the measured position and momentum densities. This also
identifies the limiting covariances with the entries used for the
previously defined finite ensembles.
-/

open MeasureTheory InnerProductSpace Filter Topology Real FourierTransform
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

open Fock (Factor X)

variable {ρ : H →L[ℂ] H} {E : ℝ} {A : H → H} {U : H ≃ₗᵢ[ℂ] H}

namespace Mixed

/-- In the spectral representation U, A acts as multiplication by x. -/
def Diagonalizes (U : H ≃ₗᵢ[ℂ] H) (A : H → H) : Prop :=
  ∀ f : H, Fock.FiniteEnergy f → ⇑(U (A f)) =ᵐ[volume] fun x => (x:ℂ) * U f x

theorem position_diagonal : Diagonalizes positionRep X :=
  fun _ hf => hf.graph.position

theorem momentum_diagonal : Diagonalizes momentumRep Fock.P := by
  intro f hf
  have ha : 0 < (2*π)⁻¹ := by positivity
  have hp := Cov.action_ae ha 0 hf.graph.momentum
  have hu := Cov.triangularUnitary_ae ha 0 (𝓕 f : H)
  change ⇑(Cov.triangularUnitary ha 0 (𝓕 (Fock.P f) : H)) =ᵐ[volume]
    fun x => (x:ℂ) * Cov.triangularUnitary ha 0 (𝓕 f : H) x
  filter_upwards [hp, hu] with x hx hy
  rw [hx, hy, Cov.triangularAction, Cov.triangularAction,
    mul_inv_cancel_left₀ (by positivity : 2*π ≠ 0), mul_left_comm]

private theorem first_integrable {f : ℝ → ℝ} (hn : ∀ x, 0 ≤ f x)
    (hi : Integrable f) (hi₂ : Integrable (fun x => f x * x^2)) :
    Integrable (fun x => f x * x^1) ∧
    (∫ x, ‖f x * x^1‖) ≤ (∫ x, f x) + ∫ x, f x * x^2 := by
  have hb : ∀ᵐ x : ℝ, ‖f x * x^1‖ ≤ f x + f x * x^2 := by
    refine ae_of_all _ fun x => ?_
    rw [pow_one, Real.norm_eq_abs, abs_mul, abs_of_nonneg (hn x)]
    have h : |x| ≤ 1 + x^2 := by nlinarith only [sq_nonneg (|x|-1), sq_abs x, sq_nonneg x]
    simpa only [mul_add, mul_one] using mul_le_mul_of_nonneg_left h (hn x)
  have hm : AEStronglyMeasurable (fun x => f x * x^1) volume :=
    hi.aestronglyMeasurable.mul (by fun_prop)
  have h₁ := (hi.add hi₂).mono' hm hb
  exact ⟨h₁, (integral_mono_ae h₁.norm (hi.add hi₂) hb).trans_eq (integral_add hi hi₂)⟩

theorem Diagonalizes.second {f : H} (h : Diagonalizes U A) (hf : Fock.FiniteEnergy f) :
    (fun x => ‖U f x‖ ^ 2 * x^2) =ᵐ[volume] fun x => ‖U (A f) x‖ ^ 2 := by
  filter_upwards [h f hf] with x hx
  rw [hx, norm_mul, mul_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs, mul_comm]

theorem Diagonalizes.first {f : H} (h : Diagonalizes U A) (hf : Fock.FiniteEnergy f) :
    (∫ x, ‖U f x‖ ^ 2 * x^1) = (⟪f, A f⟫_ℂ).re := by
  rw [← U.inner_map_map f (A f), L2.inner_def, ← RCLike.re_to_complex,
    ← integral_re (L2.integrable_inner (𝕜 := ℂ) _ _)]
  apply integral_congr_ae
  filter_upwards [h f hf] with x hx
  rw [hx, ← smul_eq_mul (x:ℂ), inner_smul_right, RCLike.re_to_complex, Complex.re_ofReal_mul,
    ← RCLike.re_to_complex, inner_self_eq_norm_sq, pow_one, mul_comm]

end Mixed

open Mixed

namespace IsExpansion

variable {ι : Type} [Countable ι] {u : ι → H}

/-- First and second raw moments, with absolute integrability in both cases. -/
theorem measured_moments (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hA : Factor A) (hU : Diagonalizes U A) :
    HasRaw (measured U u) 1 (Mixed.mean ρ A) ∧
    HasRaw (measured U u) 2 (moment ρ A A).re := by
  have hf := (h.hasEnergy_iff.mp he).1
  have hs : HasSum (fun i => ‖U (A (u i))‖ ^ 2) (moment ρ A A).re := by
    simpa only [LinearIsometryEquiv.norm_map] using h.square_moment he hA
  have h₂ : (fun x => measured U u x * x^2) =ᵐ[volume]
      law (fun i => U (A (u i))) := by
    filter_upwards [ae_all_iff.mpr (fun i => hU.second (hf i))] with x hx
    simp only [measured, law, ← tsum_mul_right, hx]
  have i₂ := (law_integrable hs.summable).congr h₂.symm
  have i₁ := (first_integrable (law_nonneg _) (h.measured_integrable U) i₂).1
  refine ⟨⟨i₁, ?_⟩, ⟨i₂, (integral_congr_ae h₂).trans (law_mass hs)⟩⟩
  have hc (i) := first_integrable (f := fun x => ‖U (u i) x‖^2)
    (fun _ => sq_nonneg _) (square_integrable _)
    ((square_integrable _).congr (hU.second (hf i)).symm)
  have ht : Summable (fun i => ∫ x, ‖‖U (u i) x‖^2 * x^1‖) := by
    apply ((h.unitary_mass U).add hs).summable.of_nonneg_of_le
      (fun _ => integral_nonneg (fun _ => norm_nonneg _))
    intro i
    apply (hc i).2.trans_eq
    rw [square_integral, integral_congr_ae (hU.second (hf i)), square_integral]
  have hi := hasSum_integral_of_summable_integral_norm
    (F := fun i x => ‖U (u i) x‖^2 * x^1) (fun i => (hc i).1) ht
  have hx := hi.unique ((h.real_moment he .identity hA).congr_fun fun i => hU.first (hf i))
  simpa only [raw, measured, law, Mixed.mean, tsum_mul_right] using hx

end IsExpansion

namespace IsDensity

theorem position_moments (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasRaw (born ρ positionRep) 1 (Mixed.mean ρ X) ∧
    HasRaw (born ρ positionRep) 2 (moment ρ X X).re :=
  h.columns_expansion.measured_moments he .position position_diagonal

theorem momentum_moments (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasRaw (born ρ momentumRep) 1 (Mixed.mean ρ Fock.P) ∧
    HasRaw (born ρ momentumRep) 2 (moment ρ Fock.P Fock.P).re :=
  h.columns_expansion.measured_moments he .momentum momentum_diagonal

/-- The spectral mean agrees with the usual formula in terms of the
uncentered position and momentum measurements. -/
theorem energy_eq_raw (h : IsDensity ρ) (he : HasEnergy ρ E) :
    raw (born ρ positionRep) 2 + raw (born ρ momentumRep) 2 = 2*E + 1 := by
  rw [(h.position_moments he).2.2, (h.momentum_moments he).2.2]
  exact h.columns_expansion.quadrature_energy he

/-- The centered covariance trace is smaller by the two squared means. -/
theorem covariance_trace (h : IsDensity ρ) (he : HasEnergy ρ E) :
    covEntry ρ X X + covEntry ρ Fock.P Fock.P =
      2*E + 1 - (Mixed.mean ρ X)^2 - (Mixed.mean ρ Fock.P)^2 := by
  unfold covEntry
  rw [← h.columns_expansion.quadrature_energy he]
  ring

end IsDensity

private theorem raw_eq_of_ae {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) (k : ℕ) :
    raw f k = raw g k := by
  unfold raw
  exact integral_congr_ae (h.mul EventuallyEq.rfl)

namespace Ensemble
variable {n : ℕ} (w : Ensemble n)

theorem hasEnergy (hd : IsDensity w.op) (hw : ∀ i, (w i).InDomain) :
    HasEnergy w.op (∑ i, Fock.energy (w i).ket) :=
  (w.isExpansion hd).hasEnergy_iff.mpr
    ⟨fun i => (Fock.wave_forms (hw i)).finiteEnergy, hasSum_fintype _⟩

/-- The operator-level centered moments extend the existing formulas,
including the mean subtraction in the mixed entry. -/
theorem entries_eq (hd : IsDensity w.op) (hw : ∀ i, (w i).InDomain) :
    w.vx = covEntry w.op X X ∧ w.vp = covEntry w.op Fock.P Fock.P ∧
    w.cxp hw = covEntry w.op X Fock.P := by
  have he := w.hasEnergy hd hw
  have hx := hd.position_moments he
  have hp := hd.momentum_moments he
  have hf := (w.moment_eq_forms hd he hw).2.2
  have h₁ := w.born_position hd
  have h₂ := w.born_momentum hd hw
  simp only [vx, vp, cxp, ← raw_eq_of_ae h₁, ← raw_eq_of_ae h₂, hx.1.2, hx.2.2,
    hp.1.2, hp.2.2, ← hf, covEntry, sq, and_self]

end Ensemble

/-- Position and momentum variances and the centered cross covariance
of the finite, normalized approximants converge to the prescribed entries. -/
theorem IsExpansion.approx_entries {u : ℕ → H} (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    Tendsto (fun n => (approx u n).vx) atTop (𝓝 (covEntry ρ X X)) ∧
    Tendsto (fun n => (approx u n).vp) atTop (𝓝 (covEntry ρ Fock.P Fock.P)) ∧
    Tendsto (fun n => (approx u n).cxp (approx_domain u n)) atTop (𝓝 (covEntry ρ X Fock.P)) := by
  have ha (n) := (approx u n).entries_eq (h.approx_density n) (approx_domain u n)
  simp_rw [(ha _).1, (ha _).2.1, (ha _).2.2]
  exact ⟨h.approx_covariance he .position .position, h.approx_covariance he .momentum .momentum,
    h.approx_covariance he .position .momentum⟩







end JointEntropy.Quantum
