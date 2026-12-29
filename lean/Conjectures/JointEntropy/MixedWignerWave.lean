import Conjectures.JointEntropy.MixedWignerContinuous
import Conjectures.JointEntropy.MixedRaw
import Conjectures.JointEntropy.MixedBounds

/-!
# Continuous representatives for finite-energy vectors

Both a state vector and its Fourier transform lie in L¹. Fourier
inversion gives a continuous representative and a uniform bound whose
square is summable across a finite-energy expansion. Only the joint
quadrature form domain is required.
-/

open MeasureTheory InnerProductSpace Filter Topology Real FourierTransform
open scoped SchwartzMap TemperedDistribution InnerProductSpace ContDiff ENNReal
noncomputable section
namespace JointEntropy.Quantum.Mixed

variable {f : H}

/-- The L² transform agrees almost everywhere with the L¹ integral
transform. The testing argument extends the one for differentiable
waves in BarrierFourier to every vector in the intersection. -/
theorem fourier_ae_of_L1 (h : Integrable (⇑f)) :
    (⇑(𝓕 f : H)) =ᵐ[volume] 𝓕 (⇑f) := by
  have hc : Continuous (𝓕 (⇑f)) :=
    VectorFourier.fourierIntegral_continuous (L := innerₗ ℝ)
      continuous_fourierChar continuous_inner h
  apply ae_eq_of_integral_contDiff_smul_eq
    ((Lp.memLp _).locallyIntegrable (by norm_num)) hc.locallyIntegrable
  intro a ha hca
  have hg : HasCompactSupport (Complex.ofRealCLM ∘ a) := hca.comp_left rfl
  have hd : ContDiff ℝ ∞ (Complex.ofRealCLM ∘ a) := by fun_prop
  let s := hg.toSchwartzMap hd
  have ht := congrArg (fun T : 𝓢'(ℝ,ℂ) => T s) (Lp.fourier_toTemperedDistribution_eq f)
  rw [TemperedDistribution.fourier_apply, Lp.toTemperedDistribution_apply,
    Lp.toTemperedDistribution_apply] at ht
  have hu : (∫ x, (𝓕 s) x * f x) = ∫ x, s x * 𝓕 (⇑f) x := by
    simpa [SchwartzMap.fourier_coe, smul_eq_mul] using!
      VectorFourier.integral_fourierIntegral_smul_eq_flip (L := innerₗ ℝ)
        continuous_fourierChar continuous_inner (s.integrable (μ := volume)) h
  simp only [smul_eq_mul] at ht
  simpa [s, Complex.real_smul] using (ht.symm.trans hu)

theorem fourierInv_ae_of_L1 (h : Integrable (⇑f)) :
    (⇑(𝓕⁻ f : H)) =ᵐ[volume] 𝓕⁻ (⇑f) := by
  have hs : (𝓕⁻ f : H) = reflection (𝓕 f) := by
    refine (SchwartzMap.denseRange_toLpCLM (E := ℝ) (F := ℂ)
      (μ := volume) (p := 2) ENNReal.ofNat_ne_top).induction_on
      (p := fun g => (𝓕⁻ g : H) = reflection (𝓕 g)) f ?_ ?_
    · exact isClosed_eq continuous_fourierInv (reflection.continuous.comp continuous_fourier)
    · intro s
      rw [SchwartzMap.toLpCLM_apply, SchwartzMap.toLp_fourierInv_eq, SchwartzMap.toLp_fourier_eq]
      apply Lp.ext
      filter_upwards [(𝓕⁻ s).coeFn_toLp 2 volume,
        reflection_ae ((𝓕 s).toLp 2),
        (Measure.measurePreserving_neg volume).quasiMeasurePreserving.ae_eq_comp
          ((𝓕 s).coeFn_toLp 2 volume)] with t ht hr hs
      dsimp only [Function.comp_apply] at hs
      rw [ht, hr, hs, SchwartzMap.fourierInv_coe, SchwartzMap.fourier_coe, fourierInv_eq_fourier_neg]
  rw [hs]
  filter_upwards [reflection_ae (𝓕 f),
    (Measure.measurePreserving_neg volume).quasiMeasurePreserving.ae_eq_comp
      (fourier_ae_of_L1 h)] with t ht hu
  dsimp only [Function.comp_apply] at hu
  rw [ht, hu, fourierInv_eq_fourier_neg]

theorem vector_L1 (hf : Fock.FiniteEnergy f) :
    Integrable (⇑f) ∧ (∫ x, ‖f x‖)^2 ≤ 4 * (‖f‖^2 + ‖Fock.X f‖^2) := by
  have hs : (fun x => ‖f x‖ ^ 2 * x^2) =ᵐ[volume] fun x => ‖Fock.X f x‖ ^ 2 :=
    position_diagonal.second hf
  have h := amplitude_L1 (square_integrable f) ((square_integrable _).congr hs.symm)
  rw [square_integral, integral_congr_ae hs, square_integral] at h
  exact ⟨(integrable_norm_iff (Lp.memLp f).aestronglyMeasurable).mp h.1, h.2⟩

theorem fourier_L1 (hf : Fock.FiniteEnergy f) :
    Integrable (⇑(𝓕 f : H)) ∧
      (∫ ξ, ‖(𝓕 f : H) ξ‖)^2 ≤ 4 * (‖f‖^2 + ‖Fock.P f‖^2) := by
  have hs : (fun ξ => ‖(𝓕 f : H) ξ‖ ^ 2 * ξ^2) =ᵐ[volume]
      fun ξ => ‖(𝓕 (Fock.P f) : H) ξ‖ ^ 2 / (2*π)^2 := by
    filter_upwards [hf.graph.momentum] with ξ hξ
    rw [hξ, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]
    field_simp
  have h := amplitude_L1 (square_integrable (𝓕 f : H))
    (((square_integrable _).div_const _).congr hs.symm)
  rw [square_integral, integral_congr_ae hs, integral_div, square_integral, Lp.norm_fourier_eq,
    Lp.norm_fourier_eq] at h
  refine ⟨(integrable_norm_iff (Lp.memLp _).aestronglyMeasurable).mp h.1, h.2.trans ?_⟩
  have ht : 1 ≤ (2*π)^2 := by nlinarith only [Real.two_le_pi]
  gcongr
  exact div_le_self (sq_nonneg _) ht

private theorem inverse_ae (hf : Fock.FiniteEnergy f) :
    ⇑f =ᵐ[volume] 𝓕⁻ (⇑(𝓕 f : H)) := by
  simpa only [fourierInv_fourier_eq] using fourierInv_ae_of_L1 (fourier_L1 hf).1

/-- The continuous L¹ representative from the inverse Fourier integral. -/
def wave (hf : Fock.FiniteEnergy f) : Wave where
  ψ := 𝓕⁻ (⇑(𝓕 f : H))
  continuous := by
    have hc : Continuous (𝓕 (⇑(𝓕 f : H))) :=
      VectorFourier.fourierIntegral_continuous (L := innerₗ ℝ)
        continuous_fourierChar continuous_inner (fourier_L1 hf).1
    simp_rw [show 𝓕⁻ (⇑(𝓕 f : H)) = fun x => 𝓕 (⇑(𝓕 f : H)) (-x) from
      funext (fourierInv_eq_fourier_neg _)]
    exact hc.comp continuous_neg
  mem := (Lp.memLp f).ae_eq (inverse_ae hf)

theorem wave_ae (hf : Fock.FiniteEnergy f) : ⇑f =ᵐ[volume] (wave hf).ψ := inverse_ae hf

theorem wave_ket (hf : Fock.FiniteEnergy f) : (wave hf).ket = f :=
  Lp.ext ((wave hf).ae_ket.trans (wave_ae hf).symm)

theorem wave_L1 (hf : Fock.FiniteEnergy f) : Integrable (wave hf).ψ :=
  (vector_L1 hf).1.congr (wave_ae hf)

theorem wave_L1_le (hf : Fock.FiniteEnergy f) :
    (∫ x, ‖(wave hf).ψ x‖)^2 ≤ 4 * (‖f‖^2 + ‖Fock.X f‖^2) := by
  have h : (fun x => ‖f x‖) =ᵐ[volume] fun x => ‖(wave hf).ψ x‖ := by
    filter_upwards [wave_ae hf] with x hx using congrArg norm hx
  rw [← integral_congr_ae h]
  exact (vector_L1 hf).2

theorem wave_sup (hf : Fock.FiniteEnergy f) (x : ℝ) :
    ‖(wave hf).ψ x‖^2 ≤ 4 * (‖f‖^2 + ‖Fock.P f‖^2) := by
  change ‖𝓕⁻ (⇑(𝓕 f : H)) x‖^2 ≤ _
  rw [fourierInv_eq_fourier_neg]
  exact (pow_le_pow_left₀ (norm_nonneg _) (Real.norm_fourier_le_integral_norm _ _) 2).trans
    (fourier_L1 hf).2

theorem wave_momentum (hf : Fock.FiniteEnergy f) :
    ⇑(momentumRep f) =ᵐ[volume] (wave hf).momentum := by
  have ha : 0 < (2*π)⁻¹ := by positivity
  have hw : ⇑(𝓕 f : H) =ᵐ[volume] 𝓕 (wave hf).ψ :=
    (fourier_ae_of_L1 (vector_L1 hf).1).trans
      (ae_of_all _ (Real.fourier_congr_ae (wave_ae hf)))
  refine (Cov.action_ae ha 0 hw).trans ?_
  refine ae_of_all _ fun p => ?_
  have he := Cov.momentum_scale (wave hf) ((2*π)⁻¹*p)
  rw [mul_inv_cancel_left₀ (by positivity : 2*π ≠ 0)] at he
  simp [Cov.triangularAction, Cov.phase, he, Real.sqrt_inv, div_eq_inv_mul]










end JointEntropy.Quantum.Mixed
