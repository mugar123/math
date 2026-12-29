import Conjectures.JointEntropy.EnergyFormula

/-! The calculus formulas in Section 4, alongside the algebraic global
maximum proof. The variables range over positive admissible variances. -/
open Filter Topology Real
noncomputable section
namespace JointEntropy.Energy

variable {m v : ℝ}

theorem vertical_deriv (hm : 0 < m) (hv : m ≤ v) :
    HasDerivAt (fun x => value x m) ((v-m)/(v*(2*v-m))) v ∧ 0 ≤ (v-m)/(v*(2*v-m)) := by
  have hv' := hm.trans_le hv
  have h2 : 0 < 2*v-m := by linarith
  refine ⟨?_, div_nonneg (sub_nonneg.mpr hv) (by positivity)⟩
  have hx := hasDerivAt_id' v
  have hd := (hx.fun_pow 2).fun_div (((hx.const_mul 2).sub_const m).const_mul m)
    (by positivity)
  refine (((hd.log (by change v^2/(m*(2*v-m)) ≠ 0; positivity)).div_const 2).sub_const (Cov.G m)).congr_deriv ?_
  norm_num
  field_simp
  ring

lemma ratio_deriv (hm : 0 < m) (hv : m ≤ v) :
    HasDerivAt (fun x => log (v^2/(x*(2*v-x))) / 2)
      ((m-v)/(m*(2*v-m))) m := by
  have hp := hm.trans_le hv
  have h2 : 0 < 2*v-m := by linarith
  have hx := hasDerivAt_id' m
  have hd := (hasDerivAt_const m (v^2)).fun_div (hx.fun_mul (hx.const_sub (2*v))) (by positivity)
  refine ((hd.log (by change v^2/(m*(2*v-m)) ≠ 0; positivity)).div_const 2).congr_deriv ?_
  field_simp
  ring

theorem active_deriv (hm : 0 < m) (hu : m < 1/2) (hv : m ≤ v) :
    HasDerivAt (value v) (cubic v m / (m*(2*v-m)*(1+4*m^2))) m := by
  have hp : 0 < 2*v-m := by linarith
  have hx := hasDerivAt_id' m
  have hd := (hx.fun_add ((hasDerivAt_const m (1:ℝ)).fun_div (hx.const_mul 4) (by positivity))).log
    (by positivity)
  refine ((ratio_deriv hm hv).fun_sub hd).congr_of_eventuallyEq ?_ |>.congr_deriv ?_
  · filter_upwards [gt_mem_nhds hu] with t ht
    rw [value,Cov.G,ite_eq_left ht]
  · unfold cubic
    have hv' : 0 < v := hm.trans_le hv
    field_simp [hp.ne']
    ring_nf
    field_simp [show -m + v * 2 ≠ 0 by linarith]
    ring

theorem inactive_deriv (hu : 1/2 < m) (hv : m ≤ v) :
    HasDerivAt (value v) ((m-v)/(m*(2*v-m))) m ∧ (m-v)/(m*(2*v-m)) ≤ 0 := by
  have hm : 0 < m := by linarith
  have hp : 0 < 2*v-m := by linarith
  refine ⟨(ratio_deriv hm hv).congr_of_eventuallyEq ?_,
    div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hv) (by positivity)⟩
  filter_upwards [lt_mem_nhds hu] with t ht
  rw [value, Cov.G, ite_eq_right ht.not_gt, sub_zero]

end JointEntropy.Energy
