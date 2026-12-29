import Conjectures.JointEntropy.MetaForms

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Equality in the determinant bound forces a one-dimensional Gaussian
support after the triangular unitary. -/

variable {f : Wave}

/-- A differentiable function with derivative zero almost everywhere is
constant. The derivative is integrable since it agrees with zero. -/
private theorem const_of_ae_deriv_zero {g g' : ℝ → ℂ}
    (hd : ∀ x, HasDerivAt g (g' x) x) (h : g' =ᵐ[volume] 0) (x : ℝ) :
    g x = g 0 := by
  have hi := (integrable_zero ℝ ℂ volume).congr h.symm
  apply sub_eq_zero.mp
  rw [← intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => hd y)
    hi.intervalIntegrable]
  have h₀ : (∫ y in (0:ℝ)..x, g' y) = ∫ _y in (0:ℝ)..x, (0:ℂ) := by
    apply intervalIntegral.integral_congr_ae
    filter_upwards [h] with y hy _
    exact hy
  rw [h₀, intervalIntegral.integral_zero]

lemma annihilated_ae (h : f.InDomain) (hz : h.pKet = I • h.xKet) :
    ∀ᵐ x : ℝ, deriv f.ψ x = -((x:ℂ) * f.ψ x) := by
  have hm := Lp.coeFn_smul I h.xKet
  rw [← hz] at hm
  filter_upwards [hm, h.2.1.coeFn_toLp, h.memP.coeFn_toLp] with x hx hx' hp
  rw [Wave.InDomain.xKet, Wave.InDomain.pKet, Pi.smul_apply, hx', hp, smul_eq_mul, Pop,
    Xop] at hx
  apply mul_left_cancel₀ Complex.I_ne_zero
  rw [neg_mul] at hx
  rw [mul_neg]
  exact neg_eq_iff_eq_neg.mp hx

lemma annihilated_wave (h : f.InDomain) (hz : h.pKet = I • h.xKet) :
    ∃ c : ℂ, ∀ x, f.ψ x = c * vacuum.ψ x := by
  let g (x : ℝ) := f.ψ x * (↑(exp (x^2/2)) : ℂ)
  let g' (x : ℝ) := deriv f.ψ x * (↑(exp (x^2/2)) : ℂ) +
    f.ψ x * ((↑(exp (x^2/2)) : ℂ) * (x:ℂ))
  have hd (x : ℝ) : HasDerivAt g (g' x) x := by
    have he := (((hasDerivAt_id' x).pow 2).div_const 2).exp.ofReal_comp
    refine ((h.1 x).hasDerivAt.fun_mul he).congr_deriv ?_
    dsimp only [g', Pi.pow_apply]
    push_cast
    ring
  have h₀ : g' =ᵐ[volume] 0 := by
    filter_upwards [annihilated_ae h hz] with x hx
    dsimp only [g', Pi.zero_apply]
    rw [hx]
    ring
  refine ⟨g 0 * ↑(√(√π)), ?_⟩
  intro x
  rw [← const_of_ae_deriv_zero hd h₀ x]
  simp only [g, vacuum, normalized, v0, neg_div, exp_neg, Complex.ofReal_div,
    Complex.ofReal_inv]
  have hπ := Complex.ofReal_ne_zero.mpr (show √(√π) ≠ 0 by positivity)
  have he := Complex.ofReal_ne_zero.mpr (exp_pos (x^2/2)).ne'
  field_simp

variable {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain)

theorem oscillator_zero_kernel (ht : u.tr = 1) (hz : oscillatorLoss u h = 0) :
    u.kernel = ground.kernel := by
  choose c hc using fun i => annihilated_wave (h i) (oscillator_zero u h hz i)
  let S := ∑ i, c i * conj (c i)
  have he (x y : ℝ) : u.kernel x y = S * ground.kernel x y := by
    simp only [S, Ensemble.kernel, ground, Fin.sum_univ_one, Finset.sum_mul, hc, map_mul]
    exact Finset.sum_congr rfl fun i _ => mul_mul_mul_comm _ _ _ _
  have hs : S = 1 := by
    have hg := ground_trace
    rw [Ensemble.trace_integral] at ht hg
    simp_rw [he, integral_const_mul, hg, mul_one] at ht
    exact ht
  funext x y
  rw [he, hs, one_mul]

theorem oscillator_zero_wigner (ht : u.tr = 1) (hz : oscillatorLoss u h = 0) (x p : ℝ) :
    u.wigner x p = ↑(gauss (x,p)) := by
  rw [← ground_wigner, Ensemble.wigner, oscillator_zero_kernel u h ht hz]
  rfl

theorem form_saturation (ht : u.tr = 1) (he : formDet u h = 1/4) :
    ∃ (c d : ℝ) (hc : 0 < c), ∀ x p : ℝ,
      (lift hc d u).wigner x p = ↑(gauss (x,p)) := by
  obtain ⟨c,d,hc,hl⟩ := oscillator_reduce u h ht
  rw [he, sub_self, mul_zero] at hl
  exact ⟨c,d,hc, oscillator_zero_wigner _ _ ((lift_trace hc d u).trans ht) hl⟩

theorem form_saturation_entropy (ht : u.tr = 1) {w : ℝ × ℝ → ℝ}
    (hw : ∀ x p : ℝ, u.wigner x p = ↑(w (x,p))) (hi : EntropyIntegrable w)
    (he : formDet u h = 1/4) : entropy w = log π + 1 := by
  obtain ⟨c,d,hc,hg⟩ := form_saturation u h ht he
  have heq : (fun z => w (body c d z)) = gauss := by
    funext z
    have hh := hg z.1 z.2
    rw [lift_wigner, hw] at hh
    exact Complex.ofReal_injective hh
  rw [← (body_entropy hc d hi).2, heq]
  exact entropy_gauss.2

end JointEntropy.Cov
