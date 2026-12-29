import Conjectures.JointEntropy.MixedMeasurement
import Conjectures.JointEntropy.MixedEnergy
import Conjectures.JointEntropy.BarrierFourier

/-!
A quadrature is measured in an arbitrary unitary representation. The
measurement probability of each Borel set can be computed directly from
the density operator. Thus different expansions give the same L¹ law.
-/

open MeasureTheory InnerProductSpace Filter Topology Real FourierTransform
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum
open Cov

variable {ι κ : Type} {ρ : H →L[ℂ] H} {u : ι → H} {v : κ → H}

namespace Mixed

def measured (U : H ≃ₗᵢ[ℂ] H) (u : ι → H) : ℝ → ℝ := law (fun i => U (u i))

variable {s : Set ℝ}

/-- Orthogonal projection onto wavefunctions supported on a measurable set. -/
def mask (hs : MeasurableSet s) (f : H) : H :=
  ((Lp.memLp f).indicator hs.nullMeasurableSet).toLp _

theorem mask_ae (hs : MeasurableSet s) (f : H) :
    ⇑(mask hs f) =ᵐ[volume] s.indicator (⇑f) :=
  ((Lp.memLp f).indicator hs.nullMeasurableSet).coeFn_toLp

theorem mask_norm_sq (hs : MeasurableSet s) (f : H) :
    ‖mask hs f‖ ^ 2 = ∫ x in s, ‖f x‖ ^ 2 := by
  rw [ket_norm_integral (mask_ae hs f), ← integral_indicator hs]
  apply integral_congr_ae
  refine ae_of_all _ fun x => ?_
  by_cases hx : x ∈ s <;> simp [hx]

theorem mask_inner (hs : MeasurableSet s) (f g : H) :
    ⟪mask hs f, g⟫_ℂ = ⟪f, mask hs g⟫_ℂ := by
  rw [L2.inner_def, L2.inner_def]
  apply integral_congr_ae
  filter_upwards [mask_ae hs f, mask_ae hs g] with x hf hg
  rw [hf, hg]
  by_cases hx : x ∈ s <;> simp [hx]

/-- The actual p-space amplitude has Fourier argument p/(2π) and
normalization (2π)^(-1/2). -/
def momentumRep : H ≃ₗᵢ[ℂ] H :=
  (Lp.fourierTransformₗᵢ ℝ ℂ).trans
    (triangularUnitary (by positivity : 0 < (2*π)⁻¹) 0)

theorem momentumRep_ae {w : Wave} (h : w.InDomain) :
    ⇑(momentumRep w.ket) =ᵐ[volume] w.momentum := by
  have ha : 0 < (2*π)⁻¹ := by positivity
  refine (action_ae ha 0 (Barrier.wave_fourier_ae h)).trans ?_
  refine ae_of_all _ fun p => ?_
  have he := momentum_scale w ((2*π)⁻¹*p)
  rw [mul_inv_cancel_left₀ (by positivity : 2*π ≠ 0)] at he
  simp [triangularAction, phase, he, Real.sqrt_inv, div_eq_inv_mul]

def positionRep : H ≃ₗᵢ[ℂ] H := LinearIsometryEquiv.refl ℂ H

/-- Operator-level measurement law, using the canonical expansion. -/
def born (ρ : H →L[ℂ] H) (U : H ≃ₗᵢ[ℂ] H) : ℝ → ℝ :=
  measured U (columns ρ)

end Mixed

open Mixed

namespace IsExpansion

theorem unitary_mass (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    HasSum (fun i => ‖U (u i)‖ ^ 2) 1 := by
  simpa only [LinearIsometryEquiv.norm_map] using h.mass

variable [Countable ι]

theorem measured_integrable (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    Integrable (measured U u) := law_integrable (h.unitary_mass U).summable

theorem measured_mass (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    (∫ x, measured U u x) = 1 := law_mass (h.unitary_mass U)

/-- Parseval applied to the vectors masked by the event, after the
chosen unitary transformation. The summands involve only ρ. -/
theorem event_probability (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H)
    {s : Set ℝ} (hs : MeasurableSet s) (b : HilbertBasis κ ℂ H) :
    HasSum (fun j =>
      (⟪U.symm (mask hs (b j)), ρ (U.symm (mask hs (b j)))⟫_ℂ).re)
      (∫ x in s, measured U u x) := by
  have ht : HasSum (fun i => ‖mask hs (U (u i))‖ ^ 2)
      (∫ x in s, measured U u x) :=
    (law_setIntegral (u := fun i => U (u i)) (h.unitary_mass U).summable s).congr_fun
      fun i => mask_norm_sq hs (U (u i))
  refine (trace_parseval (u := fun i => mask hs (U (u i))) ht b).congr_fun ?_
  intro j
  rw [← (h.diagonal_re _).tsum_eq]
  apply tsum_congr
  intro i
  rw [U.symm.inner_map_eq_flip, LinearIsometryEquiv.symm_symm, mask_inner]

/-- Measurement is independent, almost everywhere, of the particular
ensemble representation, even for different index sets. -/
theorem measured_eq [Countable κ] (h : IsExpansion ρ u) (hv : IsExpansion ρ v)
    (U : H ≃ₗᵢ[ℂ] H) :
    measured U u =ᵐ[volume] measured U v := by
  apply Integrable.ae_eq_of_forall_setIntegral_eq _ _
    (h.measured_integrable U) (hv.measured_integrable U)
  intro s hs _
  exact (h.event_probability U hs Fock.basis).unique (hv.event_probability U hs Fock.basis)

theorem born_eq (h : IsExpansion ρ u) (U : H ≃ₗᵢ[ℂ] H) :
    born ρ U =ᵐ[volume] measured U u :=
  h.isDensity.columns_expansion.measured_eq h U

end IsExpansion

namespace IsDensity

theorem born_integrable (h : IsDensity ρ) (U : H ≃ₗᵢ[ℂ] H) :
    Integrable (born ρ U) := h.columns_expansion.measured_integrable U

theorem born_mass (h : IsDensity ρ) (U : H ≃ₗᵢ[ℂ] H) :
    (∫ x, born ρ U x) = 1 := h.columns_expansion.measured_mass U

theorem born_nonneg (ρ : H →L[ℂ] H) (U : H ≃ₗᵢ[ℂ] H) (x : ℝ) :
    0 ≤ born ρ U x := law_nonneg _ _

end IsDensity

namespace Ensemble
variable {n : ℕ} (w : Ensemble n)

theorem measured_position :
    measured positionRep (fun i => (w i).ket) =ᵐ[volume] w.bornX := by
  filter_upwards [ae_all_iff.mpr (fun i => (w i).ae_ket)] with x hx
  change (∑' i, ‖(w i).ket x‖ ^ 2) = _
  simp only [tsum_fintype, hx, bornX]

theorem measured_momentum (hw : ∀ i, (w i).InDomain) :
    measured momentumRep (fun i => (w i).ket) =ᵐ[volume] w.bornP := by
  filter_upwards [ae_all_iff.mpr (fun i => momentumRep_ae (hw i))] with x hx
  simp only [measured, law, tsum_fintype, hx, bornP]

theorem born_position (hd : IsDensity w.op) : born w.op positionRep =ᵐ[volume] w.bornX :=
  ((w.isExpansion hd).born_eq positionRep).trans w.measured_position

theorem born_momentum (hd : IsDensity w.op) (hw : ∀ i, (w i).InDomain) :
    born w.op momentumRep =ᵐ[volume] w.bornP :=
  ((w.isExpansion hd).born_eq momentumRep).trans (w.measured_momentum hw)

end Ensemble

/-- Simultaneous truncation of the oscillator levels and of an arbitrary
expansion converges in the L¹ norm after any fixed unitary measurement. -/
theorem IsExpansion.cut_measured_tendsto {w : ℕ → H} (h : IsExpansion ρ w)
    (U : H ≃ₗᵢ[ℂ] H) :
    Tendsto (fun n => ∫ x, |measured U (cut n w) x - measured U w x|) atTop (𝓝 0) := by
  apply law_tendsto h.mass.summable
  · intro n i
    rw [LinearIsometryEquiv.norm_map]
    exact pow_le_pow_left₀ (norm_nonneg _) (norm_cut_le w n i) _
  · exact fun i => (U.continuous.tendsto _).comp (cut_tendsto w i)








end JointEntropy.Quantum
