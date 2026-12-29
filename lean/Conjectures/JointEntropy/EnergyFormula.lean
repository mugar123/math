import Conjectures.JointEntropy.EnergyLimit
import Mathlib.Analysis.Asymptotics.AsymptoticEquivalent

/-! Conventional form of the optimized expression and the small
positive energy asymptotic with exponent three halves. -/

open Filter Topology Real Asymptotics
noncomputable section
namespace JointEntropy.Energy

theorem best_formula {E : ℝ} (he : 0 < E) :
    let S := 1/2+E
    let m := root E
    best E = log (S / √(m*(2*S-m))) - Cov.G m := by
  let S := 1/2+E
  let m := root E
  have hs : 0 < S := by unfold S; positivity
  have hm : 0 < m := (root_spec he).1.1
  have ht : m < 1/2 := (root_spec he).1.2
  have hp : 0 < m*(2*S-m) := mul_pos hm (by unfold S; linarith)
  change log (S^2/(m*(2*S-m))) / 2 - Cov.G m = _
  rw [log_div (pow_pos hs 2).ne' hp.ne', log_div hs.ne' (sqrt_pos_of_pos hp).ne',
    log_sqrt hp.le, log_pow]
  norm_num
  ring

theorem rate_equivalent {f : ℝ → ℝ}
    (h : Tendsto (fun x => f x / (x*√x)) (𝓝[>] 0) (𝓝 (8/(3*√3)))) :
    f ~[𝓝[>] 0] (fun E : ℝ => (8/(3*√3))*E^(3/2:ℝ)) := by
  have hc : (8/(3*√3):ℝ) ≠ 0 := by positivity
  have t := h.div_const (8/(3*√3))
  rw [div_self hc] at t
  apply isEquivalent_of_tendsto_one
  refine t.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  change 0 < x at hx
  rw [Pi.div_apply, show (3/2:ℝ) = 1+1/2 by norm_num, rpow_add hx, rpow_one,
    ← sqrt_eq_rpow]
  simp only [div_eq_mul_inv, mul_inv_rev, inv_inv]
  ring

end JointEntropy.Energy
