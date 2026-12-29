import Conjectures.JointEntropy.LowPath

/-! Convergence of both rationally controlled entropy margins along the
exact-energy path. Each limit holds with n fixed. -/

open Real Filter Topology
noncomputable section
namespace JointEntropy.Low
open High

theorem excess_limit (n : ℕ) :
    Tendsto (fun x => excess n x / x^3) (𝓝[>] 0) (𝓝 (rate n)) := by
  have h0 : Tendsto (fun x : ℝ => x) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hc := coeff_limit n
  have hp := ((h0.pow 3).mul hc).add_const 1
  norm_num at hp
  have hl := (hc.div hp (by norm_num)).div_const (2:ℝ)
  have hu := hc.div_const (2:ℝ)
  rw [div_one,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)] at hl
  rw [mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)] at hu
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hl hu ?_ ?_
  · filter_upwards [path_feasible n] with x hx
    obtain ⟨hx,hm,_⟩ := hx
    have h := normalized_excess n hx hm
    have hs := log_lower (exp_pos (2*excess n x))
    rw [Real.log_exp] at hs
    have he : x^3*coeff n x + 1 = exp (2*excess n x) := by linarith
    have hi : 1 - (exp (2*excess n x))⁻¹ = (exp (2*excess n x)-1)/exp (2*excess n x) := by
      field_simp
    rw [hi,h] at hs
    change coeff n x / (x^3*coeff n x + 1) / 2 ≤ excess n x / x^3
    rw [he,le_div_iff₀ (by positivity)]
    rw [div_eq_mul_inv] at hs
    rw [div_eq_mul_inv (coeff n x)]
    linarith only [hs]
  · filter_upwards [path_feasible n] with x hx
    obtain ⟨hx,hm,_⟩ := hx
    have h := log_le_sub_one_of_pos (exp_pos (2*excess n x))
    rw [log_exp,normalized_excess n hx hm] at h
    change excess n x / x^3 ≤ coeff n x / 2
    rw [div_le_iff₀ (by positivity)]
    linarith only [h]

theorem joint_limit {n : ℕ} (hn : 3 ≤ n) :
    Tendsto (fun x => jointLower n (weight n x) / x^3) (𝓝[>] 0) (𝓝 (rate n)) := by
  rw [← rate_eq]
  apply (((joint_lower_limit hn).comp (tendsto_weight n)).mul_const (a n)).congr'
  filter_upwards [self_mem_nhdsWithin] with x hx
  change jointLower n (weight n x) / weight n x * a n = _
  have hp : 0 < x := hx
  have ha := a_pos n
  unfold weight
  field_simp

theorem marginal_limit (n : ℕ) :
    Tendsto (fun x => marginalLower n (S x) (S x) x (weight n x) / x^3)
      (𝓝[>] 0) (𝓝 (rate n)) := by
  have hb := (tendsto_binary_sq_div.comp (tendsto_weight n)).mul_const (2*a n)
  have h := (excess_limit n).sub hb
  rw [zero_mul,sub_zero] at h
  apply h.congr'
  filter_upwards [self_mem_nhdsWithin] with x hx
  have hp : 0 < x := hx
  have ha := a_pos n
  change excess n x / x^3 - binary (weight n x ^ 2) / weight n x * (2*a n) = _
  rw [marginalLower,expense,small_eq hp,excess,ell]
  unfold weight
  field_simp
  ring

theorem rate_limit : Tendsto rate atTop (𝓝 8) := by
  have h := tendsto_pow_const_div_const_pow_of_one_lt 1 (by norm_num : (1:ℝ) < 2)
  have hh := tendsto_const_nhds (x := (8:ℝ)) |>.sub (h.mul_const (128/7))
  rw [zero_mul,sub_zero] at hh
  apply hh.congr'
  filter_upwards with n
  simp only [rate,a,pow_one]
  field_simp
  ring

def xE (E : ℝ) := √(E/3)

lemma xE_pos {E : ℝ} (h : 0 < E) : 0 < xE E := by unfold xE; positivity

lemma xE_energy {E : ℝ} (h : 0 < E) : 3 * xE E ^ 2 = E := by
  rw [xE,sq_sqrt (by positivity)]
  ring

lemma xE_scale {E : ℝ} (h : 0 < E) : E*√E = (3*√3) * xE E ^ 3 := by
  have he := xE_energy h
  conv_lhs => rw [← he]
  rw [Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 3),Real.sqrt_sq (xE_pos h).le]
  ring

theorem xE_limit : Tendsto xE (𝓝[>] 0) (𝓝[>] 0) := by
  refine tendsto_nhdsWithin_iff.mpr ⟨?_,?_⟩
  · have h : ContinuousAt xE 0 := by unfold xE; fun_prop
    simpa [xE] using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) h.tendsto)
  · filter_upwards [self_mem_nhdsWithin] with E h
    exact xE_pos h

/-- First choose the photon level for a prescribed tolerance. Only then
take energy small, with no estimate uniform in n. -/
theorem choose_level {r : ℝ} (hr : r < 8/(3*√3)) :
    ∃ n : ℕ, 3 ≤ n ∧ max r 0 * (3*√3) < rate n := by
  have h : max r 0 * (3*√3) < 8 :=
    (lt_div_iff₀ (by positivity)).mp (max_lt hr (by positivity))
  obtain ⟨n, hn, hn'⟩ := ((eventually_ge_atTop 3).and (rate_limit.eventually_const_lt h)).exists
  exact ⟨n,hn,hn'⟩

end JointEntropy.Low
