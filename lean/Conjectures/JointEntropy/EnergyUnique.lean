import Conjectures.JointEntropy.EnergyWitness

/-! Strictness and endpoint values in the scalar optimization. -/
noncomputable section
open Set Real

namespace JointEntropy.Energy

variable {S m r : ℝ}

theorem upper_strict (hS : 1/2 < S) :
    StrictAntiOn (value S) (Icc (1/2) S) := by
  rintro x ⟨hx,_⟩ y ⟨hy,h⟩ hxy
  have hs : 0 < S := by linarith
  have hx' : 0 < x := by linarith
  have hy' : 0 < y := by linarith
  have hp : 0 < 2*S-y := by linarith
  have hq : 0 < 2*S-x := by linarith
  simp only [value, Cov.G, ite_eq_right (not_lt.mpr hx), ite_eq_right (not_lt.mpr hy), sub_zero]
  apply div_lt_div_of_pos_right _ (by norm_num)
  apply log_lt_log (by positivity)
  apply div_lt_div_of_pos_left (by positivity) (by positivity)
  nlinarith only [mul_pos (sub_pos.mpr hxy) (show 0 < 2*S-x-y by linarith)]

theorem low_strict (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) (hm : 0 < m) (hm' : m ≤ 1/2) (hne : m ≠ r) :
    value S m < value S r := by
  have hd := root_positive hS hr hz
  have hg := gapPoly_positive hr hu hd hm hm'
  have he :
      (r*((2*S-m)*(1+4*m^2)^2)-m*((2*S-r)*(1+4*r^2)^2)) * (12*r^2-1) =
      8*r*(m-r)^2*gapPoly r m := by
    have h : S*(12*r^2-1) = 8*r^3 := by unfold cubic at hz; linarith
    unfold gapPoly
    linear_combination (2*r*(1+4*m^2)^2 - 2*m*(1+4*r^2)^2)*h
  have hne' := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
  have hi := sub_pos.mp (pos_of_mul_pos_left (he.symm ▸
    (by positivity : 0 < 8*r*(m-r)^2*gapPoly r m)) hd.le)
  have hp : 0 < S := by linarith
  have hr' : 0 < 2*S-r := by linarith
  have hm'' : 0 < 2*S-m := by linarith
  have h : exp (2*value S m) < exp (2*value S r) := by
    rw [exp_low hp hm (by linarith) hm',exp_low hp hr (by linarith) hu.le,
      div_lt_div_iff₀ (by positivity) (by positivity)]
    linear_combination 16*S^2*hi
  linarith [exp_lt_exp.mp h]

theorem endpoints (hS : 1/2 < S) :
    value S (S-√(S^2-1/4)) = 0 ∧ 0 < value S (1/2) := by
  have hs : 0 ≤ S := by linarith
  have he : S*S-(√(S^2-1/4))^2 = 1/4 := by
    rw [sq_sqrt (by nlinarith : 0 ≤ S^2-1/4)]
    ring
  have hd : 1/4 < S*S-(S-1/2)^2 := by nlinarith
  have h₁ := Cov.optimum_saturated he
  have h₂ := Cov.optimum_pos (sub_ne_zero.mpr hS.ne') hd
  rw [value_eq (by linarith : 0 < S*S-(√(S^2-1/4))^2), Cov.small,
    sqrt_mul_self hs,abs_of_nonneg (sqrt_nonneg _)] at h₁
  rw [value_eq (by linarith : 0 < S*S-(S-1/2)^2), Cov.small,
    sqrt_mul_self hs,abs_of_pos (sub_pos.mpr hS),sub_sub_cancel] at h₂
  exact ⟨h₁,h₂⟩

theorem unique_maximum (hS : 1/2 < S) (hr : 0 < r) (hu : r < 1/2)
    (hz : cubic S r = 0) :
    r ∈ Ioo (S-√(S^2-1/4)) (1/2) ∧
    ∀ m ∈ Icc (S-√(S^2-1/4)) S, m ≠ r → value S m < value S r := by
  have hp : 0 < S := by linarith
  have hs := (at_root hS hr hu hz).1
  have hc : S-r < √(S^2-1/4) := lt_sqrt_of_sq_lt (by nlinarith)
  have hl : √(S^2-1/4) < S := sqrt_lt' hp |>.mpr (by linarith)
  refine ⟨⟨by linarith,hu⟩, ?_⟩
  rintro m ⟨h₁,h₂⟩ hn
  rcases le_total m (1/2) with h | h
  · exact low_strict hS hr hu hz (by linarith) h hn
  · exact (high_max hS h h₂).trans_lt
      (low_strict hS hr hu hz (by norm_num) le_rfl hu.ne')

end JointEntropy.Energy
