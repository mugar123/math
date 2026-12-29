import Conjectures.JointEntropy.QuantumMomentum
import Mathlib.Analysis.Fourier.Inversion
import Conjectures.JointEntropy.EntropyMarginal
import Conjectures.JointEntropy.Joint

open scoped FourierTransform
open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

namespace Ensemble

variable {n : ℕ} (u : Ensemble n)

/-- Position densities from the wavefunctions, including the ensemble weights. -/
def bornX (x : ℝ) : ℝ := ∑ i, ‖(u i).ψ x‖^2

lemma kernel_self (x : ℝ) : u.kernel x x = ↑(u.bornX x) := by
  simp only [kernel, bornX, Complex.mul_conj, Complex.ofReal_sum, Complex.sq_norm]

lemma kernel_fourier (x : ℝ) :
    𝓕 (fun y => u.kernel (x+y) (x-y)) = fun ξ : ℝ => (π:ℂ) * u.wigner x (π * ξ) := by
  funext ξ
  rw [fourier_real_eq_integral_exp_smul, wigner, mul_div_cancel₀ _ (Complex.ofReal_ne_zero.mpr pi_ne_zero)]
  apply integral_congr_ae
  refine ae_of_all _ fun y => ?_
  simp only [smul_eq_mul]
  push_cast
  ring_nf

/-- At every position where the Wigner slice is integrable, apply Fourier
inversion directly to the kernel at relative coordinate zero. -/
theorem position_marginal (x : ℝ) (hi : Integrable (u.wigner x)) :
    (∫ p, u.wigner x p) = ↑(u.bornX x) := by
  let f := fun y => u.kernel (x+y) (x-y)
  have hc : Continuous f := by unfold f kernel; fun_prop
  have hf : Integrable f := by
    simpa [f] using u.wigner_integrable x 0
  have ht : Integrable (𝓕 f) := by
    unfold f
    rw [kernel_fourier]
    exact (hi.comp_mul_left' pi_ne_zero).const_mul _
  have h := hf.fourierInv_fourier_eq ht (hc.continuousAt (x := 0))
  unfold f at h
  rw [fourierInv_eq', kernel_fourier] at h
  simp only [inner_zero_right, mul_zero, Complex.ofReal_zero, zero_mul,
    Complex.exp_zero, one_smul, add_zero, sub_zero, kernel_self, integral_const_mul] at h
  rw [Measure.integral_comp_mul_left, abs_of_pos (inv_pos.mpr pi_pos), Complex.real_smul,
    Complex.ofReal_inv, ← mul_assoc, mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr pi_ne_zero),
    one_mul] at h
  exact h

end Ensemble

theorem witness_position {t ε : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε) (he' : ε < 1)
    (q₀ k₀ q₁ k₁ : ℝ) :
    (witness t ε q₀ k₀ q₁ k₁).bornX =
      posLaw (fun z => (1-ε)*seedW t (z.1-q₀,z.2-k₀) + ε*gauss (z.1-q₁,z.2-k₁)) := by
  funext x
  have hi : Integrable ((witness t ε q₀ k₀ q₁ k₁).wigner x) := by
    have hs := ((seedW_slice_x t (x-q₀)).comp_sub_right k₀).const_mul (1-ε)
    have hv := ((gauss_slice_x (x-q₁)).comp_sub_right k₁).const_mul ε
    refine ((hs.add hv).ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => ?_)
    exact (witness_wigner ht h he he' q₀ k₀ q₁ k₁ x p).symm
  apply Complex.ofReal_injective
  rw [← Ensemble.position_marginal _ x hi, posLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ (witness_wigner ht h he he' q₀ k₀ q₁ k₁ x))

theorem witness_momentum {t ε : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε) (he' : ε < 1)
    (q₀ k₀ q₁ k₁ : ℝ) :
    (witness t ε q₀ k₀ q₁ k₁).bornP =
      momLaw (fun z => (1-ε)*seedW t (z.1-q₀,z.2-k₀) + ε*gauss (z.1-q₁,z.2-k₁)) := by
  funext p
  apply Complex.ofReal_injective
  rw [← Ensemble.momentum_marginal _ (witness_L1 t ε q₀ k₀ q₁ k₁) p,
    momLaw, ← integral_complex_ofReal]
  exact integral_congr_ae (ae_of_all _ fun x => witness_wigner ht h he he' q₀ k₀ q₁ k₁ x p)

end JointEntropy.Quantum
