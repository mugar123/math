import Conjectures.JointEntropy.QuantumMarginals
import Mathlib.Analysis.Fourier.FourierTransformDeriv

open scoped FourierTransform
open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-! Relation between the Wigner cross moment and the symmetrized
position-momentum quadratic form in the Schrödinger representation. -/

def Xop (ψ : ℝ → ℂ) (x : ℝ) : ℂ := ↑x * ψ x
def Pop (ψ : ℝ → ℂ) (x : ℝ) : ℂ := -I * deriv ψ x

theorem canonical_commutator {ψ : ℝ → ℂ} (h : Differentiable ℝ ψ) (x : ℝ) :
    Xop (Pop ψ) x - Pop (Xop ψ) x = I * ψ x := by
  have hd : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 x := by
    simpa using (hasDerivAt_id' x).ofReal_comp
  have hx : HasDerivAt (Xop ψ) (1 * ψ x + (x:ℂ) * deriv ψ x) x :=
    hd.mul (h x).hasDerivAt
  unfold Pop
  rw [hx.deriv]
  unfold Xop
  ring

theorem witness_differentiable (t ε q₀ k₀ q₁ k₁ : ℝ) (i : Fin 3) :
    Differentiable ℝ (witness t ε q₀ k₀ q₁ k₁ i).ψ := by
  fin_cases i <;>
    simp [witness, mix, Ensemble.shift, seed, ground, Wave.shift, Wave.scale, Wave.plus,
      vacuum, third, normalized, v3, h3, v0] <;> fun_prop

namespace Ensemble

variable {n : ℕ} (u : Ensemble n)

lemma kernel_inverse (x : ℝ) (hi : Integrable (u.wigner x)) (y : ℝ) :
    u.kernel (x+y) (x-y) = 𝓕 (u.wigner x) (-y / π) := by
  let f := fun y => u.kernel (x+y) (x-y)
  have hc : Continuous f := by unfold f kernel; fun_prop
  have hf : Integrable f := by simpa [f] using u.wigner_integrable x 0
  have ht : Integrable (𝓕 f) := by
    unfold f
    rw [kernel_fourier]
    exact (hi.comp_mul_left' pi_ne_zero).const_mul _
  have h := hf.fourierInv_fourier_eq ht (hc.continuousAt (x := y))
  unfold f at h
  rw [fourierInv_eq_fourier_neg, kernel_fourier, fourier_real_eq_integral_exp_smul] at h
  rw [← h, fourier_real_eq_integral_exp_smul]
  let g := fun t : ℝ => Complex.exp (↑(-2 * π * t * (-y/π)) * I) * u.wigner x t
  have hs : (∫ t, g (π*t)) = (π:ℂ)⁻¹ * ∫ t, g t := by
    rw [Measure.integral_comp_mul_left, abs_of_pos (inv_pos.mpr pi_pos), Complex.real_smul,
      Complex.ofReal_inv]
  have hc' : (π:ℂ) * (∫ t, g (π*t)) = ∫ t, g t := by
    rw [hs, ← mul_assoc, mul_inv_cancel₀ (Complex.ofReal_ne_zero.mpr pi_ne_zero), one_mul]
  simp only [smul_eq_mul]
  change _ = ∫ t, g t
  rw [← hc', ← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun t => ?_)
  dsimp only [g]
  rw [show -2 * π * (π*t) * (-y/π) = -2 * π * t * -y by field_simp]
  ring


lemma kernel_deriv_fourier (x : ℝ) (hi : Integrable (u.wigner x))
    (hip : Integrable (fun p : ℝ => p • u.wigner x p)) :
    HasDerivAt (fun y => u.kernel (x+y) (x-y))
      (2*I*(∫ p : ℝ, u.wigner x p * ↑p)) 0 := by
  have hd := (hasDerivAt_fourier hi hip 0).scomp_of_eq 0
    ((hasDerivAt_id' (0:ℝ)).neg.div_const π) (by simp)
  have he : (fun y => u.kernel (x+y) (x-y)) =
      (𝓕 (u.wigner x)) ∘ (fun y => -y/π) := funext (u.kernel_inverse x hi)
  rw [he]
  refine hd.congr_deriv ?_
  rw [fourier_real_eq_integral_exp_smul, Complex.real_smul]
  simp only [mul_zero, Complex.ofReal_zero, zero_mul, Complex.exp_zero,
    smul_eq_mul, ← integral_const_mul]
  apply integral_congr_ae
  refine ae_of_all _ fun p => ?_
  dsimp only
  push_cast
  have hπ := Complex.ofReal_ne_zero.mpr pi_ne_zero
  field_simp

private lemma wave_pair_deriv (f : Wave) (hd : Differentiable ℝ f.ψ) (x : ℝ) :
    HasDerivAt (fun y => f.ψ (x+y) * conj (f.ψ (x-y)))
      (2*I*↑((conj (f.ψ x) * Pop f.ψ x).re)) 0 := by
  have ha := (hd x).hasDerivAt.scomp_of_eq 0 ((hasDerivAt_id' (0:ℝ)).const_add x) (by simp)
  have hb := (hd x).hasDerivAt.scomp_of_eq 0 ((hasDerivAt_id' (0:ℝ)).const_sub x) (by simp)
  have hc := Complex.conjCLE.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt _ hb
  refine (ha.fun_mul hc).congr_deriv ?_
  change (1:ℝ) • deriv f.ψ x * conj (f.ψ (x-0)) +
    f.ψ (x+0) * conj ((-1:ℝ) • deriv f.ψ x) = _
  rw [sub_zero, add_zero, one_smul, neg_smul, one_smul, map_neg, mul_neg,
    ← sub_eq_add_neg, mul_comm (deriv f.ψ x)]
  have he := Complex.sub_conj (conj (f.ψ x) * deriv f.ψ x)
  rw [map_mul, Complex.conj_conj] at he
  rw [he, Pop, mul_left_comm (conj (f.ψ x)) (-I), neg_mul,
    Complex.neg_re, Complex.I_mul_re, neg_neg]
  push_cast
  ring

def current (x : ℝ) : ℝ := ∑ i, (conj ((u i).ψ x) * Pop (u i).ψ x).re

theorem kernel_deriv_current (hd : ∀ i, Differentiable ℝ (u i).ψ) (x : ℝ) :
    HasDerivAt (fun y => u.kernel (x+y) (x-y)) (2*I*↑(u.current x)) 0 := by
  unfold kernel current
  rw [Complex.ofReal_sum, Finset.mul_sum]
  exact HasDerivAt.fun_sum fun i _ => wave_pair_deriv (u i) (hd i) x

theorem current_eq (hd : ∀ i, Differentiable ℝ (u i).ψ) (x : ℝ)
    {w : ℝ → ℝ} (hw : ∀ p, u.wigner x p = ↑(w p)) (hi : Integrable w)
    (hp : Integrable fun p => w p * p) :
    u.current x = ∫ p, w p * p := by
  have hc : Integrable (u.wigner x) := by
    refine (hi.ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => ?_)
    exact (hw p).symm
  have hd' : Integrable (fun p : ℝ => p • u.wigner x p) := by
    refine (hp.ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => ?_)
    change (↑(w p * p) : ℂ) = p • u.wigner x p
    rw [Complex.ofReal_mul, hw, Complex.real_smul, mul_comm]
  have he := (u.kernel_deriv_current hd x).unique (u.kernel_deriv_fourier x hc hd')
  simp only [hw, ← Complex.ofReal_mul, integral_complex_ofReal] at he
  exact Complex.ofReal_injective (mul_left_cancel₀ (by simp : (2:ℂ)*I ≠ 0) he)

/-- Real part of the quadratic form ⟨Xψ,Pψ⟩ summed over the ensemble.
Equivalently this is the symmetrization of XP and PX. -/
def symXP (x : ℝ) : ℝ :=
  ∑ i, (conj (Xop (u i).ψ x) * Pop (u i).ψ x).re

theorem symXP_eq_current (x : ℝ) : u.symXP x = x * u.current x := by
  simp only [symXP, Xop, map_mul, Complex.conj_ofReal, mul_assoc,
    Complex.re_ofReal_mul, current, Finset.mul_sum]

theorem symXP_anticommutator (hd : ∀ i, Differentiable ℝ (u i).ψ) (x : ℝ) :
    u.symXP x =
      ∑ i, (conj ((u i).ψ x) * ((Xop (Pop (u i).ψ) x + Pop (Xop (u i).ψ) x)/2)).re := by
  apply Finset.sum_congr rfl
  intro i _
  have hc := canonical_commutator (hd i) x
  have he : conj ((u i).ψ x) * ((Xop (Pop (u i).ψ) x + Pop (Xop (u i).ψ) x)/2)
      = conj (Xop (u i).ψ x) * Pop (u i).ψ x -
        (conj ((u i).ψ x) * (u i).ψ x) * I / 2 := by
    unfold Xop at hc ⊢
    rw [map_mul, Complex.conj_ofReal]
    linear_combination -(conj ((u i).ψ x) / 2) * hc
  rw [he, Complex.conj_mul', ← Complex.ofReal_pow, Complex.sub_re]
  simp [-Complex.ofReal_pow]

/-- Fubini, Fourier inversion and differentiation yield an absolutely
integrable symmetrized cross moment with the expected Wigner value. -/
theorem symXP_moment (hd : ∀ i, Differentiable ℝ (u i).ψ)
    {w : ℝ × ℝ → ℝ} (hw : ∀ x p, u.wigner x p = ↑(w (x,p))) (hi : Integrable w)
    (hp : Integrable fun z => w z * z.2)
    {a : ℝ} (hxp : HasMoment (fun z => w z * (z.1*z.2)) a) :
    Integrable u.symXP ∧ (∫ x, u.symXP x) = a := by
  obtain ⟨hxp, he⟩ := hxp
  rw [Measure.volume_eq_prod] at hi hp hxp he
  have h : u.symXP =ᵐ[volume] fun x => ∫ p, w (x,p) * (x*p) := by
    filter_upwards [hi.prod_right_ae, hp.prod_right_ae] with x hx hpx
    rw [u.symXP_eq_current, u.current_eq hd x (hw x) hx hpx, ← integral_const_mul]
    exact integral_congr_ae (ae_of_all _ fun p => by dsimp; ring)
  refine ⟨hxp.integral_prod_left.congr h.symm, ?_⟩
  rw [integral_congr_ae h]
  exact (integral_prod _ hxp).symm.trans he

end Ensemble

theorem witness_symXP {t ε : ℝ} (q₀ k₀ q₁ k₁ : ℝ)
    {w : ℝ × ℝ → ℝ} (hw : ∀ x p, (witness t ε q₀ k₀ q₁ k₁).wigner x p = ↑(w (x,p)))
    (hi : Integrable w) (hp : Integrable fun z => w z * z.2)
    {a : ℝ} (hxp : HasMoment (fun z => w z * (z.1*z.2)) a) :
    Integrable (witness t ε q₀ k₀ q₁ k₁).symXP ∧
      (∫ x, (witness t ε q₀ k₀ q₁ k₁).symXP x) = a :=
  Ensemble.symXP_moment _ (witness_differentiable _ _ _ _ _ _) hw hi hp hxp

end JointEntropy.Quantum
