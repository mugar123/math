import Conjectures.JointEntropy.HighPolar

/-! Eventual strict positivity is uniform in the whole phase plane, for
each fixed n. No estimate uniform in n is needed. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Filter Topology

@[fun_prop] theorem continuous_diag (n : ℕ) : Continuous (diag n) := by
  have hc : Continuous (laguerre n) := by
    induction n using Nat.twoStepInduction with
    | zero => simp only [laguerre]; fun_prop
    | one => simp only [laguerre]; fun_prop
    | more n h h' => simp only [laguerre]; fun_prop
  unfold diag
  fun_prop

theorem diag_limit (n : ℕ) :
    Tendsto (fun s : ℝ => diag n s / s^n) atTop (𝓝 (1/(n.factorial:ℝ))) := by
  have hi := (tendsto_inv_atTop_zero (𝕜 := ℝ))
  induction n using Nat.twoStepInduction with
  | zero => simp
  | one =>
    have hh := hi.const_sub 1
    rw [sub_zero] at hh
    simp only [Nat.factorial_one,Nat.cast_one,div_one]
    refine hh.congr' ?_
    filter_upwards [eventually_gt_atTop (0:ℝ)] with s hs
    rw [diag_one,pow_one]
    field_simp
  | more n h h' =>
    have ht := ((((hi.const_mul (2*n+3:ℝ)).const_sub 1).mul h').sub
      (((hi.pow 2).const_mul (n+1:ℝ)).mul h)).div_const (n+2:ℝ)
    simp only [mul_zero,zero_pow (by decide : (2:ℕ) ≠ 0),zero_mul,sub_zero,one_mul] at ht
    rw [Nat.factorial_succ (n+1),Nat.cast_mul,Nat.cast_succ,Nat.cast_succ,
      show (n:ℝ)+1+1 = (n:ℝ)+2 by ring,
      show 1 / (((n:ℝ)+2)*((n+1).factorial:ℝ)) =
        1 / ((n+1).factorial:ℝ) / ((n:ℝ)+2) by rw [div_div, mul_comm]]
    refine ht.congr' ?_
    filter_upwards [eventually_gt_atTop (0:ℝ)] with s hs
    have hc : 0 < (n:ℝ)+2 := by positivity
    rw [show diag (n+2) s = ((s-2*n-3)*diag (n+1) s - (n+1:ℝ)*diag n s)/(n+2:ℝ)
      from (eq_div_iff hc.ne').mpr ((mul_comm _ _).trans (diag_succ n s))]
    simp only [pow_succ]
    field_simp
    ring

theorem radial_bound {n : ℕ} (hn : 0 < n) :
    ∃ K : ℝ, 0 ≤ K ∧ ∀ z, 15/16 * (interference n z)^2 - K ≤ radial n z := by
  have hi := (tendsto_inv_atTop_zero (𝕜 := ℝ)).comp (tendsto_pow_atTop hn.ne')
  have hh := (diag_limit n).sub hi
  rw [sub_zero] at hh
  have hf := fact_pos n
  have hlt : 15/16 / (n.factorial:ℝ) < 1 / (n.factorial:ℝ) :=
    div_lt_div_of_pos_right (by norm_num) hf
  obtain ⟨r,hr⟩ := eventually_atTop.mp ((hh.eventually_const_lt hlt).and
    (eventually_gt_atTop (0:ℝ)))
  let f (s : ℝ) := diag n s - 1 - 15/16*(s^n / n.factorial)
  have hc : Continuous f := by unfold f; fun_prop
  obtain ⟨k,hk⟩ := (isCompact_Icc (a := 0) (b := r)).bddBelow_image hc.continuousOn
  refine ⟨max 0 (-k), le_max_left _ _, ?_⟩
  intro z
  let s := 2*R z
  have he : 15/16 * interference n z ^ 2 ≤ 15/16*(s^n/n.factorial) :=
    mul_le_mul_of_nonneg_left (interference_sq_le n z) (by norm_num)
  change _ ≤ diag n s - 1
  rcases le_total s r with hs | hs
  · have hb : k ≤ f s := hk ⟨s,⟨mul_nonneg (by norm_num) (R_nonneg _), hs⟩,rfl⟩
    unfold f at hb
    linarith only [hb,he,le_max_right (0:ℝ) (-k)]
  · obtain ⟨hl,hp⟩ := hr s hs
    change 15/16 / (n.factorial:ℝ) < diag n s / s^n - (s^n)⁻¹ at hl
    have hd := mul_lt_mul_of_pos_right hl (pow_pos hp n)
    rw [sub_mul,div_mul_cancel₀ _ (pow_pos hp n).ne',inv_mul_cancel₀ (pow_pos hp n).ne'] at hd
    rw [div_mul_eq_mul_div, mul_div_assoc] at hd
    exact (sub_le_self _ (le_max_left _ _)).trans (he.trans hd.le)

theorem highZ_lower {n : ℕ} (hn : 0 < n) :
    ∃ K : ℝ, 0 ≤ K ∧ ∀ t : ℝ, 0 < t → ∀ z, 1/15-t*K ≤ 1 + highZ n t z := by
  obtain ⟨K,hK,hb⟩ := radial_bound hn
  refine ⟨K,hK,?_⟩
  intro t ht z
  have hmul := mul_le_mul_of_nonneg_left (hb z) ht.le
  have ha := sq_nonneg (√(7*t/8)*interference n z + 14/15)
  have hs : √(7*t/8)^2 = 7*t/8 := Real.sq_sqrt (by positivity)
  rw [add_sq,mul_pow,hs] at ha
  unfold highZ
  linarith only [ha,hmul]

theorem high_positive {n : ℕ} (hn : 0 < n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ z, 0 < highW n t z := by
  obtain ⟨K,_,hb⟩ := highZ_lower hn
  have ht : Tendsto (fun t : ℝ => t*K) (𝓝[>] 0) (𝓝 0) := by
    have hh : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
    simpa using hh.mul_const K
  filter_upwards [self_mem_nhdsWithin,ht.eventually_lt_const (show (0:ℝ) < 1/15 by norm_num)]
    with t ht0 htk
  intro z
  exact mul_pos (gauss_pos _) ((sub_pos.mpr htk).trans_le (hb t ht0 z))

end JointEntropy.High
