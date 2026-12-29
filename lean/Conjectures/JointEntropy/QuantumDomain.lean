import Conjectures.JointEntropy.QuantumCovariance

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-! Verifying the quadratic form domains for the displaced seed and the vacuum.
Both multiplication by x and the derivative give L² vectors. -/

private def ψn (n : ℕ) (x : ℝ) : ℂ := ↑(x^n * v0 x)

private theorem ψn_L2 (n : ℕ) : MemLp (ψn n) 2 volume := by
  apply (memLp_two_iff_integrable_sq_norm (by unfold ψn; fun_prop)).mpr
  refine (g1_monomial_integrable (n*2)).congr (ae_of_all _ fun x => ?_)
  simp only [ψn, Complex.norm_real, Real.norm_eq_abs, sq_abs, mul_pow, v0_sq, pow_mul]
  ring

private theorem v0_deriv (x : ℝ) : HasDerivAt v0 (-x * v0 x) x := by
  have hd := ((((hasDerivAt_id' x).pow 2).neg.div_const 2).exp).div_const (√(√π))
  refine hd.congr_deriv ?_
  simp only [v0]
  norm_num
  ring

private theorem v3_deriv (x : ℝ) :
    HasDerivAt v3 (((-2*x^4 + 9*x^2 - 3)/√3) * v0 x) x := by
  have h := hasDerivAt_id' x
  have h₃ := (((h.pow 3).const_mul 2).sub (h.const_mul 3)).div_const (√3)
  refine (h₃.mul (v0_deriv x)).congr_deriv ?_
  simp only [Pi.pow_apply]
  norm_num
  ring

namespace Wave

def InDomain (f : Wave) : Prop :=
  Differentiable ℝ f.ψ ∧ MemLp (Xop f.ψ) 2 volume ∧ MemLp (deriv f.ψ) 2 volume

theorem InDomain.memP {f : Wave} (h : f.InDomain) :
    MemLp (Pop f.ψ) 2 volume := h.2.2.const_mul _

theorem vacuum_domain : vacuum.InDomain := by
  refine ⟨fun x => (v0_deriv x).ofReal_comp.differentiableAt, ?_, ?_⟩
  · refine (ψn_L2 1).ae_eq (ae_of_all _ fun x => ?_)
    simp [Xop, vacuum, normalized, ψn]
  · have h : deriv vacuum.ψ = fun x => (↑(-x * v0 x):ℂ) :=
      funext fun x => (v0_deriv x).ofReal_comp.deriv
    rw [h]
    refine (ψn_L2 1).neg.ae_eq (ae_of_all _ fun x => ?_)
    simp [ψn]

theorem third_domain : third.InDomain := by
  refine ⟨fun x => (v3_deriv x).ofReal_comp.differentiableAt, ?_, ?_⟩
  · have h := (((ψn_L2 4).const_mul 2).sub ((ψn_L2 2).const_mul 3)).const_mul
      ((↑(√3 : ℝ) : ℂ)⁻¹)
    refine h.ae_eq (ae_of_all _ fun x => ?_)
    simp only [Pi.sub_apply, Xop, third, normalized, ψn, v3, h3]
    push_cast
    ring
  · have h := ((((ψn_L2 4).const_mul (-2)).add ((ψn_L2 2).const_mul 9)).sub
      ((ψn_L2 0).const_mul 3)).const_mul ((↑(√3 : ℝ) : ℂ)⁻¹)
    refine h.ae_eq (ae_of_all _ fun x => ?_)
    have hd : deriv third.ψ x = Complex.ofReal (((-2*x^4 + 9*x^2 - 3)/√3) * v0 x) :=
      (v3_deriv x).ofReal_comp.deriv
    rw [hd]
    simp only [Pi.sub_apply, Pi.add_apply, ψn]
    push_cast
    ring

theorem InDomain.scale {f : Wave} (h : f.InDomain) (a : ℝ) : (f.scale a).InDomain := by
  refine ⟨h.1.const_mul _, ?_, ?_⟩
  · refine (h.2.1.const_mul (a:ℂ)).ae_eq (ae_of_all _ fun x => ?_)
    dsimp only [Xop, Wave.scale]
    ring
  · refine (h.2.2.const_mul (a:ℂ)).ae_eq (ae_of_all _ fun x => ?_)
    exact ((h.1 x).hasDerivAt.const_mul (a:ℂ)).deriv.symm

theorem InDomain.plus {f g : Wave} (h : f.InDomain) (h' : g.InDomain) :
    (f.plus g).InDomain := by
  refine ⟨h.1.add h'.1, ?_, ?_⟩
  · refine (h.2.1.add h'.2.1).ae_eq (ae_of_all _ fun x => ?_)
    dsimp only [Pi.add_apply, Xop, Wave.plus]
    ring
  · refine (h.2.2.add h'.2.2).ae_eq (ae_of_all _ fun x => ?_)
    exact ((h.1 x).hasDerivAt.add (h'.1 x).hasDerivAt).deriv.symm

private theorem shift_L2 {g : ℝ → ℂ} (h : MemLp g 2 volume) (q k : ℝ) :
    MemLp (fun x : ℝ => Complex.exp (I * k * x) * g (x-q)) 2 volume := by
  have he := h.comp_measurePreserving (measurePreserving_sub_right volume q)
  have hc : Continuous (fun x : ℝ => Complex.exp (I * k * x)) := by fun_prop
  refine he.congr_norm (hc.aestronglyMeasurable.mul he.aestronglyMeasurable)
    (ae_of_all _ fun x => ?_)
  simp [Complex.norm_exp]

theorem InDomain.shift {f : Wave} (h : f.InDomain) (q k : ℝ) :
    (f.shift q k).InDomain := by
  have hd (x : ℝ) : HasDerivAt (f.shift q k).ψ (Complex.exp (I * k * x) *
      (I * k * f.ψ (x-q) + deriv f.ψ (x-q))) x := by
    have d : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 x := by
      simpa using (hasDerivAt_id' x).ofReal_comp
    have de := (d.const_mul (I * k)).cexp
    have df := (h.1 (x-q)).hasDerivAt.scomp x ((hasDerivAt_id' x).sub_const q)
    refine (de.fun_mul df).congr_deriv ?_
    simp only [Function.comp_apply, one_smul]
    ring
  refine ⟨fun x => (hd x).differentiableAt, ?_, ?_⟩
  · refine (shift_L2 (h.2.1.add (f.mem.const_mul (q:ℂ))) q k).ae_eq
      (ae_of_all _ fun x => ?_)
    dsimp only [Xop, Wave.shift, Pi.add_apply]
    push_cast
    ring
  · refine (shift_L2 ((f.mem.const_mul (I*k)).add h.2.2) q k).ae_eq
      (ae_of_all _ fun x => ?_)
    exact (hd x).deriv.symm

end Wave

theorem witness_domain (t ε q₀ k₀ q₁ k₁ : ℝ) (i : Fin 3) :
    (witness t ε q₀ k₀ q₁ k₁ i).InDomain := by
  fin_cases i
  · exact (((Wave.vacuum_domain.scale _).shift _ _).scale _)
  · exact ((((Wave.vacuum_domain.scale _).plus (Wave.third_domain.scale _)).shift _ _).scale _)
  · exact (Wave.vacuum_domain.shift _ _).scale _

def Wave.InDomain.xKet {f : Wave} (h : f.InDomain) : H := h.2.1.toLp (Xop f.ψ)
def Wave.InDomain.pKet {f : Wave} (h : f.InDomain) : H := h.memP.toLp (Pop f.ψ)

def Ensemble.symMoment {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain) : ℝ :=
  ∑ i, (⟪(h i).xKet, (h i).pKet⟫_ℂ).re

theorem Ensemble.symMoment_eq {n : ℕ} (u : Ensemble n) (h : ∀ i, (u i).InDomain) :
    u.symMoment h = ∫ x, u.symXP x := by
  have hint (i : Fin n) : Integrable fun x => conj (Xop (u i).ψ x) * Pop (u i).ψ x :=
    (h i).2.1.star.integrable_mul (h i).memP
  have hre (i : Fin n) : Integrable fun x => (conj (Xop (u i).ψ x) * Pop (u i).ψ x).re :=
    (hint i).re
  unfold symMoment symXP
  rw [integral_finsetSum _ (fun i _ => hre i)]
  apply Finset.sum_congr rfl
  intro i _
  rw [L2.inner_def]
  have h₀ : (∫ x, ⟪(h i).xKet x, (h i).pKet x⟫_ℂ) =
      ∫ x, conj (Xop (u i).ψ x) * Pop (u i).ψ x := by
    apply integral_congr_ae
    filter_upwards [(h i).2.1.coeFn_toLp, (h i).memP.coeFn_toLp] with x hx hp
    rw [Wave.InDomain.xKet, Wave.InDomain.pKet, hx, hp, RCLike.inner_apply, mul_comm]
  rw [h₀]
  exact (integral_re (hint i)).symm


/-- Differential expression for the oscillator number operator. -/
def numberOp (ψ : ℝ → ℂ) (x : ℝ) : ℂ :=
  ((x:ℂ)^2 * ψ x - deriv (deriv ψ) x - ψ x) / 2

lemma numberOp_quadratures {ψ : ℝ → ℂ} (h : Differentiable ℝ (deriv ψ)) (x : ℝ) :
    numberOp ψ x = (Xop (Xop ψ) x + Pop (Pop ψ) x - ψ x) / 2 := by
  have hd : deriv (Pop ψ) x = -I * deriv (deriv ψ) x :=
    ((h x).hasDerivAt.const_mul (-I)).deriv
  unfold numberOp Xop
  rw [show Pop (Pop ψ) x = -I * deriv (Pop ψ) x from rfl, hd,
    ← mul_assoc (-I) (-I), neg_mul_neg, Complex.I_mul_I]
  ring

theorem vacuum_number (x : ℝ) : numberOp vacuum.ψ x = 0 := by
  have h : deriv vacuum.ψ = fun y => Complex.ofReal (-y * v0 y) :=
    funext fun y => (v0_deriv y).ofReal_comp.deriv
  have h' := (((hasDerivAt_id' x).neg).fun_mul (v0_deriv x)).ofReal_comp
  simp only [Pi.neg_apply] at h'
  rw [numberOp, h, h'.deriv]
  simp only [vacuum, normalized]
  push_cast
  ring

theorem third_number (x : ℝ) : numberOp third.ψ x = 3 * third.ψ x := by
  have h : deriv third.ψ = fun y => Complex.ofReal (((-2*y^4 + 9*y^2 - 3)/√3) * v0 y) :=
    funext fun y => (v3_deriv y).ofReal_comp.deriv
  have h₀ := hasDerivAt_id' x
  have h₁ := ((((h₀.pow 4).const_mul (-2)).add
    ((h₀.pow 2).const_mul 9)).sub_const 3).div_const (√3)
  have h₂ := (h₁.fun_mul (v0_deriv x)).ofReal_comp
  rw [numberOp, h]
  have h₃ : deriv (fun y => Complex.ofReal (((-2*y^4 + 9*y^2 - 3)/√3) * v0 y)) x =
      Complex.ofReal (((-2*(4*x^3) + 9*(2*x))/√3) * v0 x +
        ((-2*x^4 + 9*x^2 - 3)/√3) * (-x * v0 x)) := by
    simpa only [Pi.pow_apply, Pi.add_apply, Nat.reduceSub, Nat.cast_ofNat,
      mul_one, pow_one] using h₂.deriv
  rw [h₃]
  simp only [third, normalized, v3, h3]
  push_cast
  ring

end JointEntropy.Quantum
