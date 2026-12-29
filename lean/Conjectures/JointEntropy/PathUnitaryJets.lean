import Conjectures.JointEntropy.PathUnitaryGenerator

/-!
Derivatives of every spatial order along the dilation path, with weighted
uniform bounds on bounded time intervals.
-/

open Real MeasureTheory Filter Topology Set
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path

/-- Spatial derivatives viewed as continuous maps of Schwartz space. -/
def spatial : ℕ → (S →L[ℂ] S)
  | 0 => ContinuousLinearMap.id ℂ S
  | n+1 => spatial n ∘L D

theorem spatial_apply (n : ℕ) (f : S) (x : ℝ) :
    spatial n f x = iteratedDeriv n f x := by
  induction n generalizing f with
  | zero => rw [iteratedDeriv_zero]; rfl
  | succ n ih =>
    rw [spatial, ContinuousLinearMap.comp_apply, ih, iteratedDeriv_succ']
    rfl

theorem spatial_dilation (n : ℕ) (r : ℝ) (f : S) :
    spatial n (dilation r f) = (exp (-r) : ℂ)^n • dilation r (spatial n f) := by
  induction n generalizing f with
  | zero => simp [spatial]
  | succ n ih =>
    rw [spatial, ContinuousLinearMap.comp_apply, D_dilation, map_smul, ih, smul_smul, pow_succ']
    rfl

theorem dilation_deriv_point (f : S) (x r : ℝ) :
    HasDerivAt (fun t => dilation t f x) (dilation r (dilationGenerator f) x) r := by
  simp only [dilation_apply, ← Real.exp_half, dilationGenerator_apply]
  have h₁ := (((hasDerivAt_id' r).neg.div_const 2).exp).ofReal_comp
  have h₂ := (f.hasDerivAt _).scomp r ((hasDerivAt_id' r).neg.exp.mul_const x)
  refine (h₁.fun_mul h₂).congr_deriv ?_
  simp only [Complex.real_smul, Function.comp_apply, Pi.neg_apply]
  push_cast
  ring

/-- Time differentiation commutes with every spatial derivative. -/
theorem spatial_dilation_deriv (n : ℕ) (f : S) (x r : ℝ) :
    HasDerivAt (fun t => spatial n (dilation t f) x)
      (spatial n (dilation r (dilationGenerator f)) x) r := by
  induction n generalizing f with
  | zero => exact dilation_deriv_point f x r
  | succ n ih =>
    simp only [spatial, ContinuousLinearMap.comp_apply, D_dilation, D_dilationGenerator, map_smul,
      map_sub, smul_apply, smul_eq_mul, sub_apply]
    have h := (hasDerivAt_id' r).neg.exp.ofReal_comp
    refine (h.fun_mul (ih (D f))).congr_deriv ?_
    simp only [Pi.neg_apply]
    push_cast
    ring

/-- The linear functional appearing in the k,n Schwartz seminorm. -/
def probe (k n : ℕ) (x : ℝ) : S →ₗ[ℝ] ℂ where
  toFun f := |x|^k • spatial n f x
  map_add' f g := by rw [map_add, add_apply, smul_add]
  map_smul' a f := by
    change |x|^k • ((spatial n).restrictScalars ℝ (a • f)) x = a • (|x|^k • spatial n f x)
    rw [map_smul, smul_apply, smul_comm]
    rfl

theorem norm_probe (k n : ℕ) (x : ℝ) (f : S) :
    ‖probe k n x f‖ = |x|^k * ‖iteratedDeriv n f x‖ := by
  change ‖|x|^k • spatial n f x‖ = _
  rw [norm_smul, Real.norm_of_nonneg (by positivity), spatial_apply]

theorem probe_deriv (k n : ℕ) (x : ℝ) (f : S) (r : ℝ) :
    HasDerivAt (fun t => probe k n x (dilation t f))
      (probe k n x (dilation r (dilationGenerator f))) r :=
  (spatial_dilation_deriv n f x r).const_smul (|x|^k)

theorem norm_probe_dilation_le (k n : ℕ) (x t : ℝ) (f : S) :
    ‖probe k n x (dilation t f)‖ ≤
      exp t ^ k * exp (-t) ^ n * √(exp (-t)) * SchwartzMap.seminorm ℝ k n f := by
  have hb := SchwartzMap.le_seminorm' ℝ k n f (exp (-t)*x)
  rw [← spatial_apply, abs_mul, abs_of_pos (exp_pos _), mul_pow] at hb
  rw [norm_probe, ← spatial_apply, spatial_dilation, smul_apply, norm_smul, norm_pow,
    Complex.norm_real, Real.norm_of_nonneg (exp_pos _).le, dilation_apply, norm_mul,
    Complex.norm_real, Real.norm_of_nonneg (sqrt_nonneg _)]
  refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left hb (by positivity))
  rw [show exp t ^ k * exp (-t)^n * √(exp (-t)) *
      (exp (-t)^k * |x|^k * ‖spatial n f (exp (-t)*x)‖) =
      (exp t * exp (-t))^k * (|x|^k *
        (exp (-t)^n * (√(exp (-t)) * ‖spatial n f (exp (-t)*x)‖))) by rw [mul_pow]; ring,
    ← Real.exp_add, add_neg_cancel, Real.exp_zero, one_pow, one_mul]




end JointEntropy.Path
