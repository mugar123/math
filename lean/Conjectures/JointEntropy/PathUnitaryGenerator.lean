import Conjectures.JointEntropy.PathUnitary

/-!
The infinitesimal operators in the original and rotated coordinates.
All compositions here are continuous on Schwartz space.
-/

open Real MeasureTheory
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path

abbrev D : S →L[ℂ] S := SchwartzMap.derivCLM ℂ ℂ

/-- Schrödinger right hand side for Hamiltonian (P²−X²)/2. -/
def generator : S →L[ℂ] S := (-I/2) • (P ∘L P - X ∘L X)

theorem generator_eq (f : S) :
    generator f = (-I/2) • (P (P f) - X (X f)) := rfl

/-- The order of P and X interchanges under the physical Fourier transform. -/
theorem physical_generator (f : S) : physical (generator f) = -generator (physical f) := by
  rw [generator_eq, generator_eq, P_physical, X_physical, map_neg, P_physical, X_physical,
    map_smul, map_sub]
  module

theorem generator_apply (f : S) (x : ℝ) :
    generator f x = (I/2) * (deriv (deriv f) x + (x:ℂ)^2 * f x) := by
  have he : ⇑(P f) = fun t => -I * deriv f t := funext (P_apply f)
  have hd : DifferentiableAt ℝ (deriv f) x := (D f).differentiable x
  rw [generator_eq, smul_apply, sub_apply, smul_eq_mul, P_apply, he, deriv_const_mul _ hd,
    X_apply, X_apply]
  ring_nf
  rw [show I ^ 3 = -I by rw [pow_succ, Complex.I_sq, neg_one_mul]]
  ring

/-- Schrödinger right hand side in Q coordinates. -/
def dilationGenerator : S →L[ℂ] S :=
  (-1/2 : ℂ) • ContinuousLinearMap.id ℂ S - X ∘L D

theorem dilationGenerator_eq (f : S) :
    dilationGenerator f = (-1/2:ℂ) • f - X (D f) := rfl

theorem dilationGenerator_apply (f : S) (x : ℝ) :
    dilationGenerator f x = (-1/2:ℂ) * f x - (x:ℂ) * deriv f x := by
  rw [dilationGenerator_eq, sub_apply, smul_apply, smul_eq_mul, X_apply]
  rfl

theorem D_X (f : S) : D (X f) = f + X (D f) := by
  ext x
  have he : ⇑(X f) = fun t : ℝ => (t:ℂ) * f t := funext (X_apply f)
  have hd : HasDerivAt (fun t : ℝ => (t:ℂ)) 1 x := by
    simpa using (hasDerivAt_id' x).ofReal_comp
  rw [D, SchwartzMap.derivCLM_apply, he, (hd.fun_mul (f.hasDerivAt x)).deriv,
    add_apply, X_apply, SchwartzMap.derivCLM_apply, one_mul]

theorem D_dilationGenerator (f : S) :
    D (dilationGenerator f) = dilationGenerator (D f) - D f := by
  rw [dilationGenerator_eq, dilationGenerator_eq, map_sub, map_smul, D_X]
  module

theorem D_dilation (r : ℝ) (f : S) :
    D (dilation r f) = (exp (-r) : ℂ) • dilation r (D f) := by
  have hp := P_dilation r f
  change -I • D (dilation r f) = dilation r ((exp (-r) : ℂ) • (-I • D f)) at hp
  apply smul_right_injective S (by simp : -I ≠ 0)
  dsimp only
  rw [hp, map_smul, map_smul]
  module

theorem dilationGenerator_dilation (r : ℝ) (f : S) :
    dilationGenerator (dilation r f) = dilation r (dilationGenerator f) := by
  rw [dilationGenerator_eq, D_dilation, map_smul, X_dilation, map_smul, Real.exp_neg,
    Complex.ofReal_inv, inv_smul_smul₀ (Complex.ofReal_ne_zero.mpr (Real.exp_pos r).ne'), dilationGenerator_eq, map_sub, map_smul]

theorem dilationGenerator_symmetric (f : S) :
    dilationGenerator f = (-I/2) • (X (P f) + P (X f)) := by
  rw [dilationGenerator_eq]
  change _ = (-I/2) • (X (-I • D f) + -I • D (X f))
  rw [D_X, map_smul]
  match_scalars <;> ring_nf
  all_goals rw [Complex.I_sq]
  ring

private lemma half_square : (↑((√2)⁻¹) : ℂ)^2 = 1/2 := by
  rw [← Complex.ofReal_pow, inv_pow, Real.sq_sqrt (by norm_num)]
  simp [one_div]

theorem generator_turn (f : S) : dilationGenerator (turn f) = turn (generator f) := by
  rw [dilationGenerator_symmetric, X_turn, P_turn, X_turn, P_turn, generator_eq]
  simp only [map_smul, map_add, map_sub]
  match_scalars <;> ring_nf
  all_goals rw [← Complex.ofReal_inv, half_square]
  ring








end JointEntropy.Path
