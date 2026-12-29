import Conjectures.JointEntropy.MetaUnitary
import Conjectures.JointEntropy.QuantumDomain

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace ENNReal
noncomputable section
namespace JointEntropy.Cov
open Quantum

/-! Action of the triangular unitary on the position and momentum forms. -/

variable {a : ℝ} (ha : 0 < a) (b : ℝ)

lemma phase_deriv (x : ℝ) :
    HasDerivAt (phase a b) (phase a b x * (I*a*b*x)) x := by
  have d : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 x := by
    simpa using (hasDerivAt_id' x).ofReal_comp
  have de := (((d.pow 2).const_mul (I*a*b)).div_const 2).cexp
  refine de.congr_deriv ?_
  simp only [phase, Pi.pow_apply, Nat.cast_ofNat, Nat.reduceSub]
  ring

lemma lift_X (f : Wave) (x : ℝ) :
    Xop (liftWave ha b f).ψ x =
      triangularAction a b (fun y => (↑(a⁻¹) : ℂ) * Xop f.ψ y) x := by
  simp only [Xop, liftWave, triangularAction]
  push_cast
  have h := Complex.ofReal_ne_zero.mpr ha.ne'
  field_simp

lemma lift_deriv {f : Wave} (hd : Differentiable ℝ f.ψ) (x : ℝ) :
    HasDerivAt (liftWave ha b f).ψ
      (triangularAction a b (fun y => I*b * Xop f.ψ y + a * deriv f.ψ y) x) x := by
  have hd' := (hd (a*x)).hasDerivAt.scomp x ((hasDerivAt_id' x).const_mul a)
  have he := (phase_deriv b x (a := a)).const_mul (↑(√a):ℂ)
  refine (he.fun_mul hd').congr_deriv ?_
  simp only [triangularAction, Xop, Function.comp_apply, Complex.real_smul]
  push_cast
  ring

lemma lift_P {f : Wave} (hd : Differentiable ℝ f.ψ) (x : ℝ) :
    Pop (liftWave ha b f).ψ x =
      triangularAction a b (fun y => (b:ℂ)*Xop f.ψ y + a*Pop f.ψ y) x := by
  unfold Pop
  rw [(lift_deriv ha b hd x).deriv]
  unfold triangularAction
  ring_nf
  rw [Complex.I_sq]
  ring

theorem lift_domain {f : Wave} (h : f.InDomain) : (liftWave ha b f).InDomain := by
  refine ⟨fun x => (lift_deriv ha b h.1 x).differentiableAt, ?_, ?_⟩
  · exact (triangularAction_L2 ha b (h.2.1.const_mul (↑(a⁻¹):ℂ))).ae_eq
      (ae_of_all _ fun x => (lift_X ha b f x).symm)
  · exact (triangularAction_L2 ha b
      ((h.2.1.const_mul (I*b)).add (h.2.2.const_mul (a:ℂ)))).ae_eq
        (ae_of_all _ fun x => (lift_deriv ha b h.1 x).deriv.symm)

lemma action_ae {f : H} {ψ : ℝ → ℂ} (h : (f : ℝ → ℂ) =ᵐ[volume] ψ) :
    (triangularUnitary ha b f : ℝ → ℂ) =ᵐ[volume] triangularAction a b ψ := by
  refine (triangularUnitary_ae ha b f).trans ?_
  filter_upwards [(dilation_quasi ha).ae_eq_comp h] with x hx
  dsimp only [Function.comp_apply] at hx
  rw [triangularAction, triangularAction, hx]

/-- Pulling X through the unitary gives X/a. -/
theorem lift_xKet {f : Wave} (h : f.InDomain) :
    (lift_domain ha b h).xKet = triangularUnitary ha b ((↑(a⁻¹):ℂ) • h.xKet) := by
  have he : (((↑(a⁻¹):ℂ) • h.xKet : H) : ℝ → ℂ) =ᵐ[volume]
      (fun y => (↑(a⁻¹):ℂ) * Xop f.ψ y) := by
    filter_upwards [Lp.coeFn_smul (↑(a⁻¹):ℂ) h.xKet, h.2.1.coeFn_toLp] with x hx hy
    rw [hx, Pi.smul_apply, Wave.InDomain.xKet, hy, smul_eq_mul]
  apply Lp.ext
  exact ((lift_domain ha b h).2.1.coeFn_toLp.trans
    (ae_of_all _ (lift_X ha b f))).trans (action_ae ha b he).symm

/-- Pulling P through the unitary gives bX+aP. -/
theorem lift_pKet {f : Wave} (h : f.InDomain) :
    (lift_domain ha b h).pKet = triangularUnitary ha b
      ((b:ℂ) • h.xKet + (a:ℂ) • h.pKet) := by
  have he : (((b:ℂ) • h.xKet + (a:ℂ) • h.pKet : H) : ℝ → ℂ) =ᵐ[volume]
      (fun y => (b:ℂ)*Xop f.ψ y + a*Pop f.ψ y) := by
    filter_upwards [Lp.coeFn_add ((b:ℂ) • h.xKet) ((a:ℂ) • h.pKet),
      Lp.coeFn_smul (b:ℂ) h.xKet, Lp.coeFn_smul (a:ℂ) h.pKet, h.2.1.coeFn_toLp,
      h.memP.coeFn_toLp] with x hx hy hz ht hu
    rw [hx, Pi.add_apply, hy, hz, Pi.smul_apply, Pi.smul_apply, Wave.InDomain.xKet,
      Wave.InDomain.pKet, ht, hu, smul_eq_mul, smul_eq_mul]
  apply Lp.ext
  exact ((lift_domain ha b h).memP.coeFn_toLp.trans
    (ae_of_all _ (lift_P ha b h.1))).trans (action_ae ha b he).symm

/-- The transformation preserves the expectation of the commutator form. -/
theorem lift_commutator {f : Wave} (h : f.InDomain) :
    (⟪(lift_domain ha b h).xKet, (lift_domain ha b h).pKet⟫_ℂ).im =
    (⟪h.xKet, h.pKet⟫_ℂ).im := by
  rw [lift_xKet, lift_pKet, LinearIsometryEquiv.inner_map_map,
    inner_smul_left, Complex.conj_ofReal, inner_add_right, inner_smul_right,
    inner_smul_right]
  simp only [Complex.im_ofReal_mul, Complex.add_im]
  have hi : (⟪h.xKet, h.xKet⟫_ℂ).im = 0 := by
    rw [inner_self_eq_norm_sq_to_K, ← RCLike.ofReal_pow]
    rfl
  rw [hi, mul_zero, zero_add, inv_mul_cancel_left₀ ha.ne']

end JointEntropy.Cov
