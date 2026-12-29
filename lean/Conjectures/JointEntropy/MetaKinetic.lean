import Conjectures.JointEntropy.MetaPlancherel
import Conjectures.JointEntropy.MetaForms
import Conjectures.JointEntropy.QuantumObservables

open FourierTransform
open scoped SchwartzMap
open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Finite Born second moments agree with the unbounded quadratic forms
on the common domain, via normalized Fourier transformation. -/

variable {f : Wave}

theorem domain_fourier_cont (h : f.InDomain) : Continuous (𝓕 f.ψ) :=
  VectorFourier.fourierIntegral_continuous (L := innerₗ ℝ)
    continuous_fourierChar continuous_inner (domain_L1 h)

lemma momentum_scale (f : Wave) (ξ : ℝ) :
    f.momentum (2*π*ξ) = 𝓕 f.ψ ξ / ↑(√(2*π)) := by
  have he (x : ℝ) : f.modulated (2*π*ξ) x =
      Complex.exp (↑(-2 * π * x * ξ) * I) • f.ψ x := by
    simp only [Wave.modulated, smul_eq_mul]
    push_cast
    ring_nf
  rw [Wave.momentum, fourier_real_eq_integral_exp_smul]
  simp_rw [he]

theorem momentum_cont (h : f.InDomain) : Continuous f.momentum := by
  have he : f.momentum = fun p => 𝓕 f.ψ (p/(2*π)) / ↑(√(2*π)) := by
    funext p
    have hh := momentum_scale f (p/(2*π))
    rwa [mul_div_cancel₀ _ (by positivity : 2*π ≠ 0)] at hh
  rw [he]
  have hc := domain_fourier_cont h
  fun_prop

def kineticDensity (f : Wave) (p : ℝ) : ℝ := ‖f.momentum p‖^2 * p^2

lemma kinetic_scale (f : Wave) (ξ : ℝ) :
    ‖kineticFourier f ξ‖^2 = (2*π)*kineticDensity f (2*π*ξ) := by
  rw [kineticFourier, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs,
    kineticDensity, momentum_scale, norm_div, div_pow, Complex.norm_real, Real.norm_eq_abs,
    sq_abs, Real.sq_sqrt (by positivity)]
  field_simp

lemma kinetic_mem (h : f.InDomain) (hi : Integrable (kineticDensity f)) :
    MemLp (kineticFourier f) 2 volume := by
  have hc := domain_fourier_cont h
  apply (memLp_two_iff_integrable_sq_norm (by unfold kineticFourier; fun_prop)).mpr
  simp_rw [kinetic_scale]
  exact (hi.comp_mul_left' (by positivity : 2*π ≠ 0)).const_mul _

lemma ket_norm_integral {g : H} {ψ : ℝ → ℂ} (hg : (g : ℝ → ℂ) =ᵐ[volume] ψ) :
    ‖g‖^2 = ∫ x, ‖ψ x‖^2 := by
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ), L2.inner_def,
    ← integral_re (L2.integrable_inner (𝕜 := ℂ) g g)]
  apply integral_congr_ae
  filter_upwards [hg] with x hx
  rw [hx, inner_self_eq_norm_sq]

theorem pKet_energy (h : f.InDomain) (hi : Integrable (kineticDensity f)) :
    ‖h.pKet‖^2 = ∫ p, kineticDensity f p := by
  have hg := kinetic_mem h hi
  rw [← Lp.norm_fourier_eq h.pKet, ← p_fourier_eq h hg, ket_norm_integral hg.coeFn_toLp]
  simp_rw [kinetic_scale, integral_const_mul]
  rw [Measure.integral_comp_mul_left, abs_of_pos (by positivity),
    smul_eq_mul, mul_inv_cancel_left₀ (by positivity)]

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)

include h in
lemma kinetic_integrable (hi : Integrable fun p => u.bornP p * p^2) (i : Fin n) :
    Integrable (kineticDensity (u i)) := by
  have hc := momentum_cont (h i)
  apply hi.mono_nonneg (by unfold kineticDensity; fun_prop)
    (ae_of_all _ fun p => by unfold kineticDensity; positivity)
  refine ae_of_all _ fun p => ?_
  unfold kineticDensity
  exact mul_le_mul_of_nonneg_right
    (Finset.single_le_sum (f := fun j => ‖(u j).momentum p‖^2)
      (fun j _ => sq_nonneg _) (Finset.mem_univ i)) (sq_nonneg _)

theorem formPP_eq_raw (hi : Integrable fun p => u.bornP p * p^2) :
    formPP u h = raw u.bornP 2 := by
  have he (i : Fin n) := pKet_energy (h i) (kinetic_integrable u h hi i)
  simp_rw [formPP, he, raw, Ensemble.bornP, Finset.sum_mul]
  exact (integral_finsetSum _ (fun i _ => kinetic_integrable u h hi i)).symm

theorem formXX_eq_raw : formXX u h = raw u.bornX 2 := by
  have hi (i : Fin n) : Integrable fun x => ‖Xop (u i).ψ x‖^2 :=
    (memLp_two_iff_integrable_sq_norm (h i).2.1.aestronglyMeasurable).mp (h i).2.1
  have he (i : Fin n) : ‖(h i).xKet‖^2 = ∫ x, ‖Xop (u i).ψ x‖^2 :=
    ket_norm_integral (h i).2.1.coeFn_toLp
  simp_rw [formXX, he, raw, Ensemble.bornX, Finset.sum_mul]
  rw [← integral_finsetSum _ (fun i _ => hi i)]
  apply integral_congr_ae
  refine ae_of_all _ fun x => ?_
  apply Finset.sum_congr rfl
  intro i _
  rw [Xop, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs, mul_comm]

end JointEntropy.Cov
