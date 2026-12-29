import Conjectures.JointEntropy.Certificate

/-! Matrix determinant and half-logarithm series in the explicit certificate. -/
open Real
noncomputable section
namespace JointEntropy

theorem seed_determinant {t : ℝ} (ht : 0 ≤ t) :
    (1-t)*t - (√(7*t/8))^2 = t*(1/8-t) := by
  rw [sq_sqrt (by positivity)]
  ring

theorem half_log_ratio :
    let y := (ratio-1)/(ratio+1)
    0 < y ∧ y < 1 ∧
    HasSum (fun k : ℕ => y^(2*k+1) / (2*k+1:ℝ)) (log ratio / 2) ∧
    2938917324/10000000000 < ∑ k ∈ Finset.range 8, y^(2*k+1) / (2*k+1:ℝ) := by
  intro y
  refine ⟨by norm_num [y,ratio,b,T,P], by norm_num [y,ratio,b,T,P], ?_,
    by norm_num [y, Finset.sum_range_succ,ratio,b,T,P]⟩
  have h := (Real.hasSum_log_one_add (show 0 ≤ ratio - 1 by norm_num [ratio,b,T,P])).div_const 2
  rw [add_sub_cancel, show ratio-1+2 = ratio+1 by ring] at h
  apply h.congr_fun
  intro k
  unfold y
  ring

end JointEntropy
