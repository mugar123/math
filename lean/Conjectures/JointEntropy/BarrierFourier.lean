import Conjectures.JointEntropy.MetaKinetic
import Conjectures.JointEntropy.ContinuityBound

/-! Section 3. The auxiliary real amplitude used for the Fisher estimate
has an L² derivative. We identify its momentum second moment without a
prior assumption of integrability in momentum space. The two Fourier
identifications follow by testing against compactly supported smooth
functions and then using the existing kinetic energy formula. -/

open Real MeasureTheory FourierTransform
open Complex (I)
open scoped SchwartzMap TemperedDistribution InnerProductSpace ContDiff
noncomputable section
namespace JointEntropy.Barrier

open Quantum Cov

private lemma fourier_test {g : H} {k : ℝ → ℂ} (hc : Continuous k)
    (ht : ∀ s : 𝓢(ℝ,ℂ), (∫ x, (𝓕 s) x * g x) = ∫ x, s x * k x) :
    (⇑(𝓕 g : H)) =ᵐ[volume] k := by
  apply ae_eq_of_integral_contDiff_smul_eq
      ((Lp.memLp _).locallyIntegrable (by norm_num)) hc.locallyIntegrable
  intro a ha hca
  have hg : HasCompactSupport (Complex.ofRealCLM ∘ a) := hca.comp_left rfl
  have hs : ContDiff ℝ ∞ (Complex.ofRealCLM ∘ a) := by fun_prop
  let s := hg.toSchwartzMap hs
  have h := congrArg (fun T : 𝓢'(ℝ,ℂ) => T s) (Lp.fourier_toTemperedDistribution_eq g)
  rw [TemperedDistribution.fourier_apply, Lp.toTemperedDistribution_apply,
    Lp.toTemperedDistribution_apply] at h
  simp only [smul_eq_mul] at h
  simpa [s, Complex.real_smul] using (h.symm.trans (ht s))

variable {f : Wave}

private lemma test_integral (h : f.InDomain) (s : 𝓢(ℝ,ℂ)) :
    (∫ x, (𝓕 s) x * f.ψ x) = ∫ x, s x * 𝓕 f.ψ x := by
  simpa [SchwartzMap.fourier_coe, smul_eq_mul] using!
    VectorFourier.integral_fourierIntegral_smul_eq_flip (L := innerₗ ℝ)
      continuous_fourierChar continuous_inner (s.integrable (μ := volume)) (domain_L1 h)

lemma wave_fourier_ae (h : f.InDomain) : (⇑(𝓕 f.ket : H)) =ᵐ[volume] 𝓕 f.ψ := by
  apply fourier_test (domain_fourier_cont h)
  intro s
  refine Eq.trans (integral_congr_ae ?_) (test_integral h s)
  filter_upwards [f.ae_ket] with x hx
  rw [hx]

/-- The weak identity also gives the multiplier as an L² function. -/
theorem momentum_fourier_ae (h : f.InDomain) :
    (⇑(𝓕 h.pKet : H)) =ᵐ[volume] kineticFourier f := by
  have hc := domain_fourier_cont h
  apply fourier_test (by unfold kineticFourier; fun_prop)
  intro s
  let t := -(2 * π * I) • SchwartzMap.smulLeftCLM ℂ (inner ℝ · (1:ℝ)) s
  have ht (x : ℝ) : I * t x = ↑(2*π*x) * s x := by
    have hh : (inner ℝ · (1:ℝ)).HasTemperateGrowth := by fun_prop
    unfold t
    rw [smul_apply, SchwartzMap.smulLeftCLM_apply_apply hh]
    simp only [smul_eq_mul, Real.inner_apply, mul_one, Complex.real_smul]
    push_cast
    ring_nf
    rw [Complex.I_sq]
    ring
  have dt (x : ℝ) : deriv ⇑(𝓕 s : 𝓢(ℝ,ℂ)) x = (𝓕 t) x := by
    unfold t
    rw [← SchwartzMap.lineDerivOp_fourier_eq, SchwartzMap.lineDerivOp_apply_eq_fderiv]
    rfl
  have hi : Integrable fun x => (𝓕 s) x * Pop f.ψ x :=
    ((𝓕 s).memLp 2 volume).integrable_mul h.memP
  have hj : Integrable fun x => (𝓕 t) x * f.ψ x :=
    ((𝓕 t).memLp 2 volume).integrable_mul f.mem
  have hk : Integrable fun x => (𝓕 s) x * f.ψ x :=
    ((𝓕 s).memLp 2 volume).integrable_mul f.mem
  have hd (x : ℝ) : HasDerivAt (fun y => -I * ((𝓕 s) y * f.ψ y))
      ((𝓕 s) x * Pop f.ψ x - I * ((𝓕 t) x * f.ψ x)) x := by
    refine ((((𝓕 s).differentiable x).hasDerivAt.fun_mul
      (h.1 x).hasDerivAt).const_mul (-I)).congr_deriv ?_
    rw [dt x, Pop]
    ring
  have he := integral_eq_zero_of_hasDerivAt_of_integrable hd
    (hi.sub (hj.const_mul I)) (hk.const_mul (-I))
  rw [integral_sub hi (hj.const_mul I), sub_eq_zero, integral_const_mul, test_integral h t,
    ← integral_const_mul] at he
  refine Eq.trans (integral_congr_ae ?_) (he.trans (integral_congr_ae ?_))
  · filter_upwards [h.memP.coeFn_toLp] with x hx
    rw [Wave.InDomain.pKet,hx]
  · refine ae_of_all _ fun x => ?_
    dsimp only
    rw [← mul_assoc, ht, kineticFourier]
    ring




private lemma scaled_square {k : ℝ → ℂ} {g : ℝ → ℝ} {r : H}
    (hr : (⇑(𝓕 r : H)) =ᵐ[volume] k) (he : ∀ x, ‖k x‖^2 = 2*π*g (2*π*x)) :
    Integrable g ∧ (∫ x, g x) = ‖r‖^2 := by
  have hp : 0 < 2*π := by positivity
  have hm := (Lp.memLp _).ae_eq hr
  have hi := (memLp_two_iff_integrable_sq_norm hm.aestronglyMeasurable).mp hm
  simp_rw [he] at hi
  refine ⟨(integrable_comp_mul_left_iff g hp.ne').mp ?_, ?_⟩
  · simpa only [inv_mul_cancel_left₀ hp.ne'] using hi.const_mul ((2*π)⁻¹)
  · rw [← Lp.norm_fourier_eq r, ket_norm_integral hr]
    simp_rw [he, integral_const_mul]
    rw [Measure.integral_comp_mul_left, abs_of_pos (inv_pos.mpr hp), smul_eq_mul,
      mul_inv_cancel_left₀ hp.ne']

theorem momentum_mass (h : f.InDomain) :
    Integrable (fun p => ‖f.momentum p‖^2) ∧
    (∫ p, ‖f.momentum p‖^2) = ∫ x, ‖f.ψ x‖^2 := by
  rw [← ket_norm_integral f.ae_ket]
  apply scaled_square (wave_fourier_ae h)
  intro x
  rw [momentum_scale, norm_div, div_pow, Complex.norm_real, Real.norm_eq_abs,
    sq_abs, Real.sq_sqrt (by positivity)]
  field_simp

theorem momentum_second (h : f.InDomain) :
    Integrable (kineticDensity f) ∧ (∫ p, kineticDensity f p) = ‖h.pKet‖^2 :=
  scaled_square (momentum_fourier_ae h) (kinetic_scale f)

/-- In particular the momentum entropy integral is finite even at zeros
of the Fourier transform. -/
theorem momentum_entropy_integrable (h : f.InDomain) :
    EntropyIntegrable (fun p => ‖f.momentum p‖^2) := by
  let M := (∫ y, ‖f.ψ y‖) / √(2*π)
  apply entropyIntegrable_of_bounded_second_moment (M := M^2) _
    (momentum_mass h).1 (momentum_second h).1
  refine ae_of_all _ fun p => ⟨sq_nonneg _, ?_⟩
  apply pow_le_pow_left₀ (norm_nonneg _)
  rw [Wave.momentum, norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sqrt_nonneg _)]
  apply div_le_div_of_nonneg_right _ (sqrt_nonneg _)
  refine (norm_integral_le_integral_norm _).trans_eq (integral_congr_ae ?_)
  refine ae_of_all _ fun y => ?_
  simp [Wave.modulated, Complex.norm_exp]





end JointEntropy.Barrier
