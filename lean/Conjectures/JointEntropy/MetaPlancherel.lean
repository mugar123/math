import Conjectures.JointEntropy.MetaDomain
import Mathlib.Analysis.Fourier.LpSpace

open FourierTransform
open scoped SchwartzMap
open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Weak Plancherel identity for the momentum operator. We test against
Schwartz functions so that an integrable derivative need not be assumed. -/

variable {f : Wave}

/-- A finite position second moment makes the continuous wavefunction L¹. -/
theorem domain_L1 (h : f.InDomain) : Integrable f.ψ := by
  have h₀ := (memLp_two_iff_integrable_sq_norm f.mem.aestronglyMeasurable).mp f.mem
  have h₁ := (memLp_two_iff_integrable_sq_norm h.2.1.aestronglyMeasurable).mp h.2.1
  refine ((h₀.add h₁).add integrable_inv_one_add_sq).mono'
    f.mem.aestronglyMeasurable (ae_of_all _ fun x => ?_)
  simp only [Pi.add_apply, Xop, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs]
  have hp : 0 < 1+x^2 := by positivity
  field_simp
  nlinarith only [sq_nonneg ((1+x^2)*‖f.ψ x‖-1/2)]

private theorem test_duality {ψ : ℝ → ℂ} (hi : Integrable ψ) (s : 𝓢(ℝ,ℂ)) :
    (∫ ξ, ⟪𝓕 ψ ξ, (𝓕 s) ξ⟫_ℂ) = ∫ x, ⟪ψ x, s x⟫_ℂ := by
  have hd (g : 𝓢(ℝ,ℂ)) : (∫ ξ, ⟪𝓕 ψ ξ, g ξ⟫_ℂ) = ∫ x, ⟪ψ x, (𝓕⁻ g) x⟫_ℂ := by
    simpa [SchwartzMap.fourierInv_coe] using!
      VectorFourier.integral_sesq_fourierIntegral_eq_neg_flip (innerSL ℂ (E := ℂ))
        (L := innerₗ ℝ) continuous_fourierChar continuous_inner hi (g.integrable (μ := volume))
  simpa only [fourierInv_fourier_eq] using hd (𝓕 s)

private def ps (s : 𝓢(ℝ,ℂ)) : 𝓢(ℝ,ℂ) :=
  (-I) • SchwartzMap.derivCLM ℂ ℂ s

private lemma ps_eval (s : 𝓢(ℝ,ℂ)) (x : ℝ) :
    ps s x = Pop s x := by
  simp [ps, Pop, SchwartzMap.derivCLM_apply]

private lemma fourier_ps (s : 𝓢(ℝ,ℂ)) (ξ : ℝ) :
    (𝓕 (ps s)) ξ = Complex.ofReal (2*π*ξ) * (𝓕 s) ξ := by
  have hi : Integrable (deriv s) := by
    simpa only [show (SchwartzMap.derivCLM ℂ ℂ s : ℝ → ℂ) = deriv s from
      funext (SchwartzMap.derivCLM_apply ℂ s)] using
      (SchwartzMap.derivCLM ℂ ℂ s).integrable (μ := volume)
  rw [ps, fourier_smul, smul_apply, SchwartzMap.fourier_coe,
    show (SchwartzMap.derivCLM ℂ ℂ s : ℝ → ℂ) = deriv s from
      funext (SchwartzMap.derivCLM_apply ℂ s), fourier_deriv s.integrable s.differentiable hi,
      SchwartzMap.fourier_coe, smul_eq_mul]
  simp only [smul_eq_mul]
  push_cast
  ring_nf
  rw [Complex.I_sq]
  ring

private lemma weak_P (h : f.InDomain) (s : 𝓢(ℝ,ℂ)) :
    (∫ x, ⟪f.ψ x, ps s x⟫_ℂ) = ∫ x, ⟪Pop f.ψ x, s x⟫_ℂ := by
  have ha : Integrable fun x => ⟪f.ψ x, ps s x⟫_ℂ :=
    ((ps s).memLp 2 volume).integrable_mul f.mem.star
  have hb : Integrable fun x => ⟪Pop f.ψ x,s x⟫_ℂ :=
    (s.memLp 2 volume).integrable_mul h.memP.star
  have hc : Integrable fun x => s x * conj (f.ψ x) :=
    (s.memLp 2 volume).integrable_mul f.mem.star
  have hd (x : ℝ) : HasDerivAt (fun y => -I * (s y * conj (f.ψ y)))
      (⟪f.ψ x, ps s x⟫_ℂ - ⟪Pop f.ψ x, s x⟫_ℂ) x := by
    have d := Complex.conjCLE.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt _ (h.1 x).hasDerivAt
    refine (((s.differentiable x).hasDerivAt.fun_mul d).const_mul (-I)).congr_deriv ?_
    simp only [ps_eval, Pop, RCLike.inner_apply, map_mul, map_neg, Complex.conj_I,
      ContinuousLinearEquiv.coe_coe, Complex.conjCLE_apply, Function.comp_apply]
    ring
  have he := integral_eq_zero_of_hasDerivAt_of_integrable hd (ha.sub hb) (hc.const_mul (-I))
  rwa [integral_sub ha hb, sub_eq_zero] at he

def kineticFourier (f : Wave) (ξ : ℝ) : ℂ := Complex.ofReal (2*π*ξ) * 𝓕 f.ψ ξ

private theorem p_test (h : f.InDomain) (s : 𝓢(ℝ,ℂ)) :
    (∫ ξ, ⟪kineticFourier f ξ, (𝓕 s) ξ⟫_ℂ) = ∫ x, ⟪Pop f.ψ x, s x⟫_ℂ := by
  rw [← weak_P h s, ← test_duality (domain_L1 h) (ps s)]
  apply integral_congr_ae
  refine ae_of_all _ fun ξ => ?_
  simp only [kineticFourier, fourier_ps, RCLike.inner_apply, map_mul, Complex.conj_ofReal]
  ring

private lemma inner_right_integral {g : H} {ψ : ℝ → ℂ}
    (hg : (g : ℝ → ℂ) =ᵐ[volume] ψ) (s : 𝓢(ℝ,ℂ)) :
    ⟪g, s.toLp 2⟫_ℂ = ∫ x, ⟪ψ x, s x⟫_ℂ := by
  rw [L2.inner_def]
  apply integral_congr_ae
  filter_upwards [hg, s.coeFn_toLp 2 volume] with x hx hs
  rw [hx, hs]

theorem p_fourier_eq (h : f.InDomain) (hg : MemLp (kineticFourier f) 2 volume) :
    hg.toLp (kineticFourier f) = 𝓕 h.pKet := by
  let g := hg.toLp (kineticFourier f)
  have he (v : H) : ⟪g, 𝓕 v⟫_ℂ = ⟪𝓕 h.pKet, 𝓕 v⟫_ℂ := by
    rw [Lp.inner_fourier_eq]
    refine (SchwartzMap.denseRange_toLpCLM (E := ℝ) (F := ℂ)
      (μ := volume) (p := 2) ENNReal.ofNat_ne_top).induction_on
      (p := fun v => ⟪g, 𝓕 v⟫_ℂ = ⟪h.pKet, v⟫_ℂ) v ?_ ?_
    · exact isClosed_eq
        (continuous_const.inner (𝕜 := ℂ) (Lp.fourierTransformₗᵢ ℝ ℂ).continuous)
        (continuous_const.inner (𝕜 := ℂ) continuous_id)
    · intro s
      rw [SchwartzMap.toLpCLM_apply, SchwartzMap.toLp_fourier_eq]
      exact (inner_right_integral hg.coeFn_toLp _).trans
        ((p_test h s).trans (inner_right_integral h.memP.coeFn_toLp s).symm)
  have hz := he (𝓕⁻ (g - 𝓕 h.pKet))
  rw [fourier_fourierInv_eq, ← sub_eq_zero, ← inner_sub_left,
    inner_self_eq_zero, sub_eq_zero] at hz
  exact hz
