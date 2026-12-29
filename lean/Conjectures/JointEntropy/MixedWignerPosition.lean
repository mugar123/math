import Conjectures.JointEntropy.MixedWignerMomentum

/-!
# Position marginal of an integrable Wigner function

Finite mean photon number gives uniform convergence of the series of
continuous rank-one kernels. For each integrable momentum slice, Fourier
inversion evaluates the kernel at relative coordinate zero. Nonnegative
Wigner functions are integrable by the momentum marginal.
-/

open MeasureTheory InnerProductSpace Filter Topology Real FourierTransform
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

variable {ι : Type} {ρ : H →L[ℂ] H} {u : ι → H} {E : ℝ}

namespace Mixed

/-- Representative obtained by choosing the continuous wavefunction
of each finite-energy vector before summing. -/
def waveKernel (u : ι → H) (hf : ∀ i, Fock.FiniteEnergy (u i)) (s t : ℝ) : ℂ :=
  ∑' i, (wave (hf i)).ψ s * conj ((wave (hf i)).ψ t)

theorem waveKernel_ae [Countable ι] (hf : ∀ i, Fock.FiniteEnergy (u i)) (x : ℝ) :
    (fun y => kernel u (x+y) (x-y)) =ᵐ[volume]
      fun y => waveKernel u hf (x+y) (x-y) := by
  have hs := ae_all_iff.mpr (fun i => wave_ae (hf i))
  filter_upwards [(measurePreserving_add_left volume x).quasiMeasurePreserving.ae hs,
    (Measure.measurePreserving_sub_left volume x).quasiMeasurePreserving.ae hs] with y hl hr
  simp only [kernel, waveKernel, hl, hr]

theorem waveKernel_diagonal [Countable ι] (hf : ∀ i, Fock.FiniteEnergy (u i)) :
    (fun x => waveKernel u hf x x) =ᵐ[volume]
      fun x => (measured positionRep u x : ℂ) := by
  filter_upwards [ae_all_iff.mpr (fun i => wave_ae (hf i))] with x hx
  change waveKernel u hf x x = ↑(∑' i, ‖u i x‖ ^ 2)
  simp only [waveKernel, Complex.ofReal_tsum, hx, Complex.mul_conj, Complex.sq_norm]

end Mixed
open Mixed

namespace IsExpansion

theorem waveKernel_continuous (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    Continuous (fun z : ℝ × ℝ => waveKernel u (h.hasEnergy_iff.mp he).1 z.1 z.2) := by
  have hf := (h.hasEnergy_iff.mp he).1
  have hs := (h.mass.add (h.square_moment he .momentum)).mul_left 4
  refine continuous_tsum
    (f := fun i (z : ℝ × ℝ) => (wave (hf i)).ψ z.1 * conj ((wave (hf i)).ψ z.2))
    (fun i => ((wave (hf i)).continuous.comp continuous_fst).mul (continuous_star.comp ((wave (hf i)).continuous.comp continuous_snd))) hs.summable (fun i z => ?_)
  rw [norm_mul, Complex.norm_conj]
  nlinarith only [wave_sup (hf i) z.1, wave_sup (hf i) z.2,
    sq_nonneg (‖(wave (hf i)).ψ z.1‖ - ‖(wave (hf i)).ψ z.2‖)]

variable [Countable ι]

theorem waveKernel_fourier (h : IsExpansion ρ u) (he : HasEnergy ρ E) (x : ℝ) :
    𝓕 (fun y => waveKernel u (h.hasEnergy_iff.mp he).1 (x+y) (x-y)) =
      fun ξ : ℝ => (π:ℂ) * (wigner ρ (x,π*ξ) : ℂ) := by
  funext ξ
  rw [fourier_real_eq_integral_exp_smul, h.wigner_kernel,
    mul_div_cancel₀ _ (Complex.ofReal_ne_zero.mpr pi_ne_zero)]
  apply integral_congr_ae
  filter_upwards [waveKernel_ae (h.hasEnergy_iff.mp he).1 x] with y hy
  rw [smul_eq_mul, hy]
  push_cast
  ring_nf

/-- Inversion at a fixed position requires integrability only along
the corresponding momentum slice. -/
theorem wigner_position_slice (h : IsExpansion ρ u) (he : HasEnergy ρ E) (x : ℝ)
    (hi : Integrable (fun p => wigner ρ (x,p))) :
    (posLaw (wigner ρ) x : ℂ) = waveKernel u (h.hasEnergy_iff.mp he).1 x x := by
  let f := fun y => waveKernel u (h.hasEnergy_iff.mp he).1 (x+y) (x-y)
  have hc := (h.waveKernel_continuous he).comp
    (show Continuous (fun y : ℝ => (x+y,x-y)) by fun_prop)
  change Continuous f at hc
  have hu : Integrable (fun y => kernel u (x+y) (x-y)) := by
    simpa using h.wigner_integrable x 0
  have hf : Integrable f := hu.congr (waveKernel_ae (h.hasEnergy_iff.mp he).1 x)
  have ht : Integrable (𝓕 f) := by
    unfold f
    rw [h.waveKernel_fourier he]
    exact ((hi.ofReal (𝕜 := ℂ)).comp_mul_left' pi_ne_zero).const_mul _
  have hv := hf.fourierInv_fourier_eq ht (hc.continuousAt (x := 0))
  unfold f at hv
  rw [fourierInv_eq', h.waveKernel_fourier he] at hv
  simp only [inner_zero_right, mul_zero, Complex.ofReal_zero, zero_mul, Complex.exp_zero,
    one_smul, add_zero, sub_zero, integral_const_mul] at hv
  rw [Measure.integral_comp_mul_left (fun p => (wigner ρ (x,p) : ℂ)) π,
    abs_of_pos (inv_pos.mpr pi_pos), Complex.real_smul, Complex.ofReal_inv, ← mul_assoc,
    mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr pi_ne_zero), one_mul, integral_complex_ofReal] at hv
  exact hv

theorem wigner_position (h : IsExpansion ρ u) (he : HasEnergy ρ E)
    (hi : Integrable (wigner ρ)) :
    posLaw (wigner ρ) =ᵐ[volume] measured positionRep u := by
  rw [Measure.volume_eq_prod] at hi
  filter_upwards [hi.prod_right_ae, waveKernel_diagonal (h.hasEnergy_iff.mp he).1] with x hx hw
  exact Complex.ofReal_injective ((h.wigner_position_slice he x hx).trans hw)

end IsExpansion

namespace IsDensity

theorem wigner_position_of_integrable (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hi : Integrable (wigner ρ)) :
    posLaw (wigner ρ) =ᵐ[volume] born ρ positionRep :=
  h.columns_expansion.wigner_position he hi

theorem wigner_position (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    posLaw (wigner ρ) =ᵐ[volume] born ρ positionRep :=
  h.wigner_position_of_integrable he (h.wigner_mass he hw).1

theorem wigner_laws (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (wigner ρ) 1 ∧ posLaw (wigner ρ) =ᵐ[volume] born ρ positionRep ∧
      momLaw (wigner ρ) =ᵐ[volume] born ρ momentumRep :=
  ⟨h.wigner_mass he hw, h.wigner_position he hw, h.wigner_momentum he⟩

end IsDensity








end JointEntropy.Quantum
