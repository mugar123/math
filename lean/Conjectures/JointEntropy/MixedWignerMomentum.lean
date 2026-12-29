import Conjectures.JointEntropy.MixedWignerWave

/-!
# Momentum marginal and total mass

The finite-energy assumption makes the sum of the squared L¹ norms of
the continuous representatives finite. For fixed momentum, this controls
the sum of the absolute Wigner integrals in the position variable. It
allows the single-wave Fourier marginal identity to be summed. For a
nonnegative Wigner function, the marginal gives its total mass.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Quantum

variable {ι : Type} {ρ : H →L[ℂ] H} {u : ι → H} {E : ℝ}

namespace Mixed

theorem columnWigner_wave (w : Wave) (x p : ℝ) :
    (columnWigner w.ket (x,p) : ℂ) = (∫ y, w.pair x p y) / π := by
  rw [columnWigner_complex, parity_kernel]
  refine congrArg (fun z : ℂ => z / π) (integral_congr_ae ?_)
  filter_upwards [(measurePreserving_add_left volume x).quasiMeasurePreserving.ae_eq_comp w.ae_ket,
    (Measure.measurePreserving_sub_left volume x).quasiMeasurePreserving.ae_eq_comp w.ae_ket]
      with y hl hr
  dsimp only [Function.comp_apply] at hl hr
  rw [kernelTerm, Wave.pair, hl, hr]

/-- Taking absolute values of the wave and setting momentum to zero
replaces the complex kernel integrand by its norm. -/
private def modulus (w : Wave) : Wave where
  ψ x := (‖w.ψ x‖ : ℂ)
  continuous := by fun_prop
  mem := w.mem.congr_norm (by fun_prop) (ae_of_all _ fun x => by simp)

private theorem modulus_pair (w : Wave) (x p y : ℝ) :
    (modulus w).pair x 0 y = (‖w.pair x p y‖ : ℂ) := by
  simp [modulus, Wave.pair, Complex.norm_exp]

private theorem modulus_bound (w : Wave) (x p : ℝ) :
    ‖columnWigner w.ket (x,p)‖ ≤ columnWigner (modulus w).ket (x,0) := by
  have hh : columnWigner (modulus w).ket (x,0) = (∫ y, ‖w.pair x p y‖) / π := by
    apply Complex.ofReal_injective
    rw [columnWigner_wave, Complex.ofReal_div, ← integral_complex_ofReal]
    simp_rw [modulus_pair w x p]
  rw [hh, ← Complex.norm_real, columnWigner_wave, norm_div, Complex.norm_real,
    Real.norm_of_nonneg pi_pos.le]
  exact div_le_div_of_nonneg_right (norm_integral_le_integral_norm _) pi_pos.le

theorem columnWigner_slice {w : Wave} (hw : Integrable w.ψ) (p : ℝ) :
    Integrable fun x => columnWigner w.ket (x,p) := by
  have hm : Continuous fun x => columnWigner w.ket (x,p) :=
    (continuous_columnWigner w.ket).comp (continuous_id.prodMk continuous_const)
  rw [← integrable_norm_iff hm.aestronglyMeasurable]
  simp_rw [← Complex.norm_real, columnWigner_wave]
  exact ((Wave.int_pair_outer hw p).div_const _).norm

theorem columnWigner_momentum {w : Wave} (hw : Integrable w.ψ) (p : ℝ) :
    (∫ x, columnWigner w.ket (x,p)) = ‖w.momentum p‖ ^ 2 := by
  apply Complex.ofReal_injective
  rw [← integral_complex_ofReal]
  simp_rw [columnWigner_wave, integral_div]
  exact Wave.int_pair hw p

theorem columnWigner_integral_norm {w : Wave} (hw : Integrable w.ψ) (p : ℝ) :
    (∫ x, ‖columnWigner w.ket (x,p)‖) ≤ (∫ x, ‖w.ψ x‖) ^ 2 := by
  have hm : Integrable (modulus w).ψ := hw.norm.ofReal
  refine (integral_mono (columnWigner_slice hw p).norm (columnWigner_slice hm 0)
    (fun x => modulus_bound w x p)).trans ?_
  rw [columnWigner_momentum hm]
  have hi : 0 ≤ ∫ x, ‖w.ψ x‖ := integral_nonneg fun _ => norm_nonneg _
  apply pow_le_pow_left₀ (norm_nonneg _) _ 2
  simp only [Wave.momentum, Wave.modulated, modulus, Complex.ofReal_zero, mul_zero, zero_mul,
    Complex.exp_zero, one_mul, integral_complex_ofReal, norm_div, Complex.norm_real,
    Real.norm_of_nonneg hi, Real.norm_of_nonneg (sqrt_nonneg _)]
  exact div_le_self hi (Real.one_le_sqrt.mpr (by linarith only [Real.two_le_pi]))

private theorem integrable_of_sum [Countable ι] {F : ι → ℝ → ℝ} {g : ℝ → ℝ}
    (hi : ∀ i, Integrable (F i)) (hs : Summable (fun i => ∫ x, ‖F i x‖))
    (he : ∀ x, HasSum (fun i => F i x) (g x)) : Integrable g := by
  let v (i : ι) : D := (hi i).toL1 (F i)
  have hv (i : ι) : ⇑(v i) =ᵐ[volume] F i := (hi i).coeFn_toL1
  have ht : Summable fun i => ‖v i‖ := by
    refine hs.congr fun i => ?_
    rw [L1.norm_eq_integral_norm]
    apply integral_congr_ae
    filter_upwards [hv i] with x hx using congrArg norm hx.symm
  have hj := Lp.hasSum_coeFn_tsum (f := v)
    (ENNReal.tsum_coe_ne_top_iff_summable.2 (NNReal.summable_coe.1 ht))
  refine (L1.integrable_coeFn (∑' i, v i)).congr ?_
  filter_upwards [hj, ae_all_iff.mpr hv] with x hx ha
  exact hx.unique ((he x).congr_fun (fun i => ha i))

end Mixed
open Mixed

namespace IsExpansion

theorem wigner_momentum_summable (h : IsExpansion ρ u) (he : HasEnergy ρ E) (p : ℝ) :
    Summable (fun i => ∫ x, ‖columnWigner (u i) (x,p)‖) := by
  have hf := (h.hasEnergy_iff.mp he).1
  have hs := (h.mass.add (h.square_moment he .position)).mul_left 4
  apply hs.summable.of_nonneg_of_le (fun _ => integral_nonneg (fun _ => norm_nonneg _))
  intro i
  have hl := (columnWigner_integral_norm (wave_L1 (hf i)) p).trans (wave_L1_le (hf i))
  rw [wave_ket] at hl
  exact hl

variable [Countable ι]

theorem wigner_momentum_slice (h : IsExpansion ρ u) (he : HasEnergy ρ E) (p : ℝ) :
    Integrable (fun x => wigner ρ (x,p)) := by
  refine integrable_of_sum (F := fun i x => columnWigner (u i) (x,p)) ?_
    (h.wigner_momentum_summable he p) (fun x => h.wigner_sum (x,p))
  intro i
  simpa only [wave_ket] using columnWigner_slice (wave_L1 ((h.hasEnergy_iff.mp he).1 i)) p

theorem wigner_momentum (h : IsExpansion ρ u) (he : HasEnergy ρ E) :
    momLaw (wigner ρ) =ᵐ[volume] measured momentumRep u := by
  have hf := (h.hasEnergy_iff.mp he).1
  have hi (i : ι) (p : ℝ) : Integrable fun x => columnWigner (u i) (x,p) := by
    simpa only [wave_ket] using columnWigner_slice (wave_L1 (hf i)) p
  filter_upwards [ae_all_iff.mpr (fun i => wave_momentum (hf i))] with p hp
  have ht := hasSum_integral_of_summable_integral_norm
    (F := fun i x => columnWigner (u i) (x,p)) (fun i => hi i p)
    (h.wigner_momentum_summable he p)
  simp_rw [(h.wigner_sum _).tsum_eq] at ht
  unfold momLaw measured law
  rw [← ht.tsum_eq]
  exact tsum_congr fun i => by
    rw [hp i]
    simpa only [wave_ket] using columnWigner_momentum (wave_L1 (hf i)) p

end IsExpansion

namespace IsDensity

theorem wigner_momentum (h : IsDensity ρ) (he : HasEnergy ρ E) :
    momLaw (wigner ρ) =ᵐ[volume] born ρ momentumRep :=
  h.columns_expansion.wigner_momentum he

theorem wigner_mass (h : IsDensity ρ) (he : HasEnergy ρ E) (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (wigner ρ) 1 := by
  have hm := h.wigner_momentum he
  have hi : Integrable (wigner ρ) (volume.prod volume) := by
    refine (integrable_prod_iff' h.wigner_continuous.aestronglyMeasurable).mpr
      ⟨ae_of_all _ (h.columns_expansion.wigner_momentum_slice he), ?_⟩
    simp only [Real.norm_of_nonneg (hw _)]
    exact (h.born_integrable momentumRep).congr hm.symm
  unfold HasMoment
  rw [Measure.volume_eq_prod, integral_prod_symm _ hi]
  exact ⟨hi, (integral_congr_ae hm).trans (h.born_mass momentumRep)⟩

end IsDensity








end JointEntropy.Quantum
