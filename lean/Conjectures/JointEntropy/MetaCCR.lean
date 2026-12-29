import Conjectures.JointEntropy.MetaDomain

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! The integrated canonical commutation relation and the nonnegative
oscillator number form on differentiable wavefunctions of finite energy. -/

variable {f : Wave}

lemma ket_XP_integral (h : f.InDomain) :
    ⟪h.xKet,h.pKet⟫_ℂ = ∫ x, conj (Xop f.ψ x) * Pop f.ψ x := by
  rw [L2.inner_def]
  apply integral_congr_ae
  filter_upwards [h.2.1.coeFn_toLp, h.memP.coeFn_toLp] with x hx hp
  rw [Wave.InDomain.xKet, Wave.InDomain.pKet, hx, hp, RCLike.inner_apply, mul_comm]

lemma weighted_norm_deriv (h : f.InDomain) (x : ℝ) :
    HasDerivAt (fun y => conj (Xop f.ψ y) * f.ψ y)
      (conj (f.ψ x) * f.ψ x + I * (conj (Xop f.ψ x) * Pop f.ψ x) -
        I * (conj (Pop f.ψ x) * Xop f.ψ x)) x := by
  have hd : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 x := by simpa using (hasDerivAt_id' x).ofReal_comp
  have df := (h.1 x).hasDerivAt
  have hx := Complex.conjCLE.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt _ (hd.fun_mul df)
  refine (hx.fun_mul df).congr_deriv ?_
  simp only [Function.comp_apply, ContinuousLinearEquiv.coe_coe, Complex.conjCLE_apply,
    Xop, Pop, map_add, map_mul, map_one, Complex.conj_ofReal, map_neg, Complex.conj_I]
  ring_nf
  rw [Complex.I_sq]
  ring

private theorem ibp_CCR {F A B C : ℝ → ℂ}
    (h : ∀ x, HasDerivAt F (A x + I * B x - I * C x) x)
    (ha : Integrable A) (hb : Integrable B) (hc : Integrable C) (hf : Integrable F) :
    (∫ x, A x) + I * (∫ x, B x) - I * (∫ x, C x) = 0 := by
  have he := integral_eq_zero_of_hasDerivAt_of_integrable h
    ((ha.add (hb.const_mul I)).sub (hc.const_mul I)) hf
  erw [integral_sub (ha.add (hb.const_mul I)) (hc.const_mul I),
    integral_add ha (hb.const_mul I), integral_const_mul, integral_const_mul] at he
  exact he

/-- Boundary terms vanish by integrability of the weighted density and
of its derivative, all four products being L² by L². -/
theorem integrated_CCR_complex (h : f.InDomain) :
    ⟪f.ket, f.ket⟫_ℂ + I * ⟪h.xKet,h.pKet⟫_ℂ - I * conj ⟪h.xKet,h.pKet⟫_ℂ = 0 := by
  have h₀ : Integrable fun x => conj (f.ψ x) * f.ψ x := f.mem.star.integrable_mul f.mem
  have h₁ : Integrable fun x => conj (Xop f.ψ x) * Pop f.ψ x :=
    h.2.1.star.integrable_mul h.memP
  have h₂ : Integrable fun x => conj (Pop f.ψ x) * Xop f.ψ x :=
    h.memP.star.integrable_mul h.2.1
  have h₃ : Integrable fun x => conj (Xop f.ψ x) * f.ψ x := h.2.1.star.integrable_mul f.mem
  have h₄ : (∫ x, conj (f.ψ x) * f.ψ x) = ⟪f.ket,f.ket⟫_ℂ := by
    rw [Wave.ket_inner]
    exact integral_congr_ae (ae_of_all _ fun x => mul_comm _ _)
  have h₅ : (∫ x, conj (Pop f.ψ x) * Xop f.ψ x) = conj ⟪h.xKet,h.pKet⟫_ℂ := by
    rw [ket_XP_integral, ← integral_conj]
    apply integral_congr_ae
    refine ae_of_all _ fun x => ?_
    dsimp only
    rw [map_mul, Complex.conj_conj, mul_comm]
  rw [← h₄, ← h₅, ket_XP_integral]
  exact ibp_CCR (weighted_norm_deriv h) h₀ h₁ h₂ h₃

theorem integrated_CCR (h : f.InDomain) :
    2 * (⟪h.xKet,h.pKet⟫_ℂ).im = ‖f.ket‖^2 := by
  have he := integrated_CCR_complex h
  have hr := congrArg Complex.re he
  simp only [Complex.sub_re, Complex.add_re, Complex.I_mul_re, Complex.conj_im,
    Complex.zero_re] at hr
  have hn : (⟪f.ket,f.ket⟫_ℂ).re = ‖f.ket‖^2 := inner_self_eq_norm_sq (𝕜 := ℂ) f.ket
  linarith

theorem oscillator_identity (h : f.InDomain) :
    ‖h.pKet - I • h.xKet‖^2 = ‖h.xKet‖^2 + ‖h.pKet‖^2 - ‖f.ket‖^2 := by
  rw [norm_sub_sq (𝕜 := ℂ), norm_smul, Complex.norm_I, one_mul, RCLike.re_to_complex,
    inner_smul_right, ← inner_conj_symm h.pKet h.xKet, Complex.I_mul_re,
    Complex.conj_im, neg_neg, integrated_CCR h]
  ring

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)

def formXX := ∑ i, ‖(h i).xKet‖^2
def formPP := ∑ i, ‖(h i).pKet‖^2
def oscillatorLoss := ∑ i, ‖(h i).pKet - I • (h i).xKet‖^2

theorem oscillator_nonneg : 0 ≤ oscillatorLoss u h :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem oscillator_zero (hz : oscillatorLoss u h = 0) (i : Fin n) :
    (h i).pKet = I • (h i).xKet := by
  have he := (Finset.sum_eq_zero_iff_of_nonneg
    (fun j (_ : j ∈ (Finset.univ : Finset (Fin n))) =>
      sq_nonneg ‖(h j).pKet - I • (h j).xKet‖)).mp hz i (Finset.mem_univ _)
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp he))

theorem oscillator_sum (ht : u.tr = 1) :
    oscillatorLoss u h = formXX u h + formPP u h - 1 := by
  have hm := congrArg Complex.re ht
  rw [Ensemble.tr, Complex.re_sum] at hm
  simp only [← RCLike.re_to_complex,
    inner_self_eq_norm_sq, RCLike.one_re] at hm
  simp only [oscillatorLoss, oscillator_identity, Finset.sum_sub_distrib,
    Finset.sum_add_distrib, formXX, formPP, hm]

end JointEntropy.Cov
