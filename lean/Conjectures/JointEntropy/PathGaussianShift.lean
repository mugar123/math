import Conjectures.JointEntropy.PathGaussianAffine

/-! The exact position and momentum translation convention of `Wave.shift`
on Schwartz space, and its action on the Gaussian relation. -/

open Real MeasureTheory
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum

private def translateCLM (q : ℝ) : S →L[ℂ] S :=
  SchwartzMap.compCLMOfAntilipschitz ℂ (g := fun x : ℝ => x - q) (by fun_prop)
    (K := 1) (AntilipschitzWith.of_le_mul_dist fun x y => by
      simp [Real.dist_eq])

private lemma oscillation_temperate (p : ℝ) :
    (fun x : ℝ => Complex.exp (I * p * x)).HasTemperateGrowth := by
  have he : (fun x : ℝ => Complex.exp (I * p * x)) =
      (fun x : ℝ => Complex.exp (x * I)) ∘ (fun x : ℝ => p*x) := by
    funext x
    rw [Function.comp_apply, Complex.ofReal_mul]
    congr 1
    ring
  rw [he]
  exact Complex.hasTemperateGrowth_exp_mul_I.comp (by fun_prop)

private def oscillateCLM (p : ℝ) : S →L[ℂ] S :=
  SchwartzMap.smulLeftCLM ℂ (fun x : ℝ => Complex.exp (I * p * x))

private theorem oscillateCLM_apply (p : ℝ) (f : S) (x : ℝ) :
    oscillateCLM p f x = Complex.exp (I * p * x) * f x := by
  rw [oscillateCLM, SchwartzMap.smulLeftCLM_apply_apply (oscillation_temperate p), smul_eq_mul]

private theorem translateCLM_apply (q : ℝ) (f : S) (x : ℝ) :
    translateCLM q f x = f (x-q) := rfl

/-- Position displacement followed by momentum modulation. -/
def displace (q p : ℝ) : S ≃L[ℂ] S where
  toFun := (oscillateCLM p) ∘L (translateCLM q)
  invFun := (translateCLM (-q)) ∘L (oscillateCLM (-p))
  map_add' := map_add _
  map_smul' := map_smul _
  left_inv := by
    intro f
    ext x
    simp only [ContinuousLinearMap.comp_apply, translateCLM_apply, oscillateCLM_apply,
      sub_neg_eq_add, add_sub_cancel_right, ← mul_assoc, ← Complex.exp_add]
    push_cast
    ring_nf
    simp
  right_inv := by
    intro f
    ext x
    simp only [ContinuousLinearMap.comp_apply, translateCLM_apply, oscillateCLM_apply,
      sub_neg_eq_add, sub_add_cancel, ← mul_assoc, ← Complex.exp_add]
    push_cast
    ring_nf
    simp
  continuous_toFun := ((oscillateCLM p) ∘L (translateCLM q)).continuous
  continuous_invFun := ((translateCLM (-q)) ∘L (oscillateCLM (-p))).continuous

theorem displace_apply (q p : ℝ) (f : S) (x : ℝ) :
    displace q p f x = Complex.exp (I * p * x) * f (x-q) :=
  oscillateCLM_apply p (translateCLM q f) x

theorem displace_wave (q p : ℝ) (f : S) :
    Fock.asWave (displace q p f) = (Fock.asWave f).shift q p := by
  have h : ∀ u v : Wave, u.ψ = v.ψ → u = v := by
    rintro ⟨_,_,_⟩ ⟨_,_,_⟩ rfl
    rfl
  exact h _ _ (funext (displace_apply q p f))

theorem X_displace (q p : ℝ) (f : S) :
    X (displace q p f) = displace q p (X f + (q:ℂ) • f) := by
  ext x
  rw [X_apply, displace_apply, displace_apply, add_apply, smul_apply, smul_eq_mul, X_apply]
  push_cast
  ring

theorem P_displace (q p : ℝ) (f : S) :
    P (displace q p f) = displace q p (P f + (p:ℂ) • f) := by
  ext x
  have d : HasDerivAt (fun y : ℝ => (y : ℂ)) 1 x := by
    simpa using (hasDerivAt_id' x).ofReal_comp
  have h : HasDerivAt (displace q p f) (Complex.exp (I * p * x) *
      (I * p * f (x-q) + deriv f (x-q))) x := by
    rw [show ⇑(displace q p f) = _ from funext (displace_apply q p f)]
    have df := (f.differentiable (x-q)).hasDerivAt.scomp x ((hasDerivAt_id' x).sub_const q)
    refine (((d.const_mul (I * p)).cexp).fun_mul df).congr_deriv ?_
    simp only [Function.comp_apply, one_smul]
    ring
  rw [P_apply, h.deriv, displace_apply, add_apply, smul_apply, smul_eq_mul, P_apply]
  ring_nf
  rw [Complex.I_sq]
  ring

theorem IsGaussian.displace {f : S} (hf : IsGaussian f) (q p : ℝ) :
    IsGaussian (displace q p f) := by
  refine hf.affine (q := q) (p := p) (by norm_num : (1:ℝ)*1 - 0*0 ≠ 0) ?_ ?_
  · simpa using X_displace q p f
  · simpa using P_displace q p f






end JointEntropy.Path
