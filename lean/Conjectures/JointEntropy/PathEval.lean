import Conjectures.JointEntropy.PathDecay
import Conjectures.JointEntropy.PathTime
import Conjectures.JointEntropy.PathUnitaryFlow

/-! Time derivatives of the actual physical waves on both axes. -/
open Real Filter Topology
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Barrier

variable {n : ℕ} {A c σ : ℝ}

def atPoint (x : ℝ) : S →L[ℝ] ℂ :=
  (BoundedContinuousFunction.evalCLM ℝ x).comp
    (SchwartzMap.toBoundedContinuousFunctionCLM ℝ ℝ ℂ)

lemma atPoint_apply (x : ℝ) (f : S) : atPoint x f = f x := rfl

theorem eval_deriv {f : ℝ → Fin n → S} {g : Fin n → S} {u : ℝ}
    (hf : ∀ i, HasDerivAt (fun t => f t i) (g i) u) (x : ℝ) :
    HasDerivAt (fun t => (WithLp.toLp 2 (fun i => f t i x) : EuclideanSpace ℂ (Fin n)))
      (WithLp.toLp 2 (fun i => g i x)) u := by
  have hd : HasDerivAt (fun t i => f t i x) (fun i => g i x) u :=
    hasDerivAt_pi.mpr fun i => map_hasDerivAt (atPoint x) (hf i)
  exact (PiLp.continuousLinearEquiv 2 ℝ (fun _ : Fin n => ℂ)).symm.toContinuousLinearMap
    |>.hasFDerivAt.comp_hasDerivAt u hd

def speed (A σ u : ℝ) (f : S) : S := (1/(2*V A u)) • (σ • generator f)

theorem speed_apply (A σ u : ℝ) (f : S) (x : ℝ) :
    speed A σ u f x = ((σ : ℂ) * Complex.I / (4 * (V A u : ℂ))) *
      (D (D f) x + (x:ℂ)^2 * f x) := by
  rw [speed, smul_apply, smul_apply, generator_apply,
    Complex.real_smul, Complex.real_smul, Complex.ofReal_div, Complex.ofReal_one,
    Complex.ofReal_mul, Complex.ofReal_ofNat]
  change _ = _ * (deriv (deriv f) x + _)
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

theorem speed_continuous (hA : 0 ≤ A) (σ : ℝ) {f : ℝ → S} (hf : Continuous f) :
    Continuous (fun u => speed A σ u (f u)) := by
  exact (continuous_const.div (continuous_const.mul
    (continuous_iff_continuousAt.mpr fun u => (V_deriv hA u).continuousAt))
      (fun u => mul_ne_zero (by norm_num) (V_pos hA u).ne')).smul
    ((continuous_const (y := σ)).smul (generator.continuous.comp hf))

def propagated (A c : ℝ) (f : Fin n → S) (u : ℝ) : Fin n → S :=
  evol (time A c u) ∘ f

theorem propagated_deriv (hA : 0 ≤ A) (c : ℝ) (f : Fin n → S) (u : ℝ) (i : Fin n) :
    HasDerivAt (fun t => propagated A c f t i) (speed A 1 u (propagated A c f u i)) u := by
  rw [speed, one_smul]
  exact reparam_hasDerivAt (evol_hasDerivAt (f i) _) (time_deriv hA c u)

theorem rotated_deriv (hA : 0 ≤ A) (c : ℝ) (f : Fin n → S) (u : ℝ) (i : Fin n) :
    HasDerivAt (fun t => physical (propagated A c f t i))
      (speed A (-1) u (physical (propagated A c f u i))) u := by
  rw [speed, neg_one_smul]
  exact reparam_hasDerivAt (physical_evol_hasDerivAt (f i) _) (time_deriv hA c u)

end JointEntropy.Path
