import Conjectures.JointEntropy.PathSchrodinger
import Conjectures.JointEntropy.PathIdentities

/-! Pointwise Heisenberg equations on the Schwartz core, the two
boundary terms, and the logarithmic Fisher bound. -/
open Real MeasureTheory Filter Topology
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Transport

theorem heisenberg_X (f : S) (x r : ℝ) :
    HasDerivAt (fun s => (evol s).symm (X (evol s f)) x)
      ((evol r).symm (P (evol r f)) x) r := by
  simp only [X_evol, P_evol, ContinuousLinearEquiv.symm_apply_apply, add_apply,
    smul_apply, smul_eq_mul]
  exact ((Real.hasDerivAt_cosh r).ofReal_comp.mul_const (X f x)).add
    ((Real.hasDerivAt_sinh r).ofReal_comp.mul_const (P f x))

theorem heisenberg_P (f : S) (x r : ℝ) :
    HasDerivAt (fun s => (evol s).symm (P (evol s f)) x)
      ((evol r).symm (X (evol r f)) x) r := by
  simp only [X_evol, P_evol, ContinuousLinearEquiv.symm_apply_apply, add_apply,
    smul_apply, smul_eq_mul]
  exact ((Real.hasDerivAt_sinh r).ofReal_comp.mul_const (X f x)).add
    ((Real.hasDerivAt_cosh r).ofReal_comp.mul_const (P f x))

/-- The off-diagonal moment of a balanced state evolves at twice
the instantaneous variance. -/
theorem covariance_deriv (v c r : ℝ) :
    HasDerivAt (fun s => (cosh s^2+sinh s^2)*c + 2*cosh s*sinh s*v)
      (2*((cosh r^2+sinh r^2)*v + 2*cosh r*sinh r*c)) r := by
  have hx := Real.hasDerivAt_cosh r
  have hp := Real.hasDerivAt_sinh r
  refine ((((hx.fun_pow 2).fun_add (hp.fun_pow 2)).mul_const c).fun_add
    (((hx.const_mul 2).fun_mul hp).mul_const v)).congr_deriv ?_
  norm_num
  ring

variable {n : ℕ}

lemma amp_decay (f : Fin n → S) : Tendsto (amp f) (cocompact ℝ) (𝓝 0) := by
  have ht : Tendsto (fun x i => f i x) (cocompact ℝ) (𝓝 0) :=
    tendsto_pi_nhds.mpr fun i => (f i).tendsto_cocompact
  have h := (PiLp.continuousLinearEquiv 2 ℝ (fun _ : Fin n => ℂ)).symm.continuous.tendsto 0
  rw [map_zero] at h
  exact h.comp ht

theorem boundary_current (σ : ℝ) {f : Fin n → S} (hp : ∀ x, 0 < ‖amp f x‖) :
    Tendsto (fun x => current σ (amp f x) (amp (D ∘ f) x) * log (‖amp f x‖^2))
      (cocompact ℝ) (𝓝 0) := by
  have ht := amp_decay (D ∘ f)
  have hf := amp_decay f
  have hj : Tendsto (fun x => current σ (amp f x) (amp (D ∘ f) x)) (cocompact ℝ) (𝓝 0) := by
    have h := (Complex.continuous_im.tendsto _ |>.comp (hf.inner (𝕜 := ℂ) ht)).const_mul σ
    simpa [current,Function.comp_def] using h
  have h : Tendsto (fun x => current σ (amp f x) (amp (D ∘ f) x) * slope (amp f x))
      (cocompact ℝ) (𝓝 0) := by
    have hd := ht.norm.const_mul (|σ| * (3*(1+(1:ℝ)^2)))
    rw [norm_zero, mul_zero] at hd
    refine squeeze_zero_norm' ?_ hd
    filter_upwards [hf.norm.eventually (gt_mem_nhds (by simp : ‖(0:EuclideanSpace ℂ (Fin n))‖ < 1))]
      with x hx
    exact current_bound (hp x) hx.le _
  simpa only [Transport.slope, mul_add, mul_one, add_sub_cancel_right, sub_zero] using h.sub hj

end JointEntropy.Path

namespace JointEntropy.Barrier

theorem fisher_log {h : ℝ → ℝ} {A u J : ℝ} (hA : 0 ≤ A) (hJ : 0 < J)
    (hb : exp (2*D A h u) ≤ V A u * J) :
    log (2*π*exp 1/J)/2 ≤ h u := by
  have hv := V_pos hA u
  rw [← Real.le_log_iff_exp_le (by positivity), D,
    Real.log_mul hv.ne' hJ.ne', Real.log_mul (by positivity) hv.ne'] at hb
  rw [Real.log_div (by positivity) hJ.ne']
  linarith only [hb]

end JointEntropy.Barrier
