import Conjectures.JointEntropy.CovConverge

/-! Sharp limit of the actual deficits along one family of density operators.
The covariance is exact throughout and the joint deficit is asymptotic to t. -/
open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov
open Quantum

theorem joint_upper_limit : Tendsto (fun t => jointUpper t / t) (𝓝[>] 0) (𝓝 1) := by
  have hc : ContinuousAt (fun t : ℝ => 1-t^2) 0 := by fun_prop
  have hw : Tendsto (fun t : ℝ => 1-t^2) (𝓝[>] 0) (𝓝 1) := by
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  simpa only [one_mul,jointUpper,vacEntropy,← mul_div_assoc] using hw.mul tendsto_seed_deficit

theorem joint_upper_zero : Tendsto jointUpper (𝓝[>] 0) (𝓝 0) := by
  have ht : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have he := joint_upper_limit.mul ht
  rw [mul_zero] at he
  refine he.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with t ht
  exact div_mul_cancel₀ _ (show 0 < t from ht).ne'

theorem marginal_upper_limit {X Y C : ℝ} (hd : 0 < X*Y-C^2) :
    Tendsto (marginalUpper X Y C) (𝓝[>] 0) (𝓝 (optimum X Y C)) := by
  have hm := small_pos hd
  have hc : ContinuousAt (factor (small X Y C)) (1/2) := by unfold factor; fun_prop
  have hl := (hc.tendsto.comp internal_limit).log (factor_pos hm (by norm_num)).ne'
  have ha := (internal_limit.const_mul 2).log (by norm_num)
  have hc' : ContinuousAt (fun t : ℝ => (1-t^2)*log (1+6*t)) 0 := by
    fun_prop (disch := norm_num)
  have hb : Tendsto (fun t : ℝ => (1-t^2)*log (1+6*t)) (𝓝[>] 0) (𝓝 0) := by
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc'.tendsto)
  unfold marginalUpper optimum
  rw [G_eq hm]
  simpa only [Function.comp_def,show (2:ℝ)*(1/2) = 1 by norm_num,log_one,mul_zero,add_zero] using
    (((hl.const_sub (information X Y C)).add ha).add hb).add (joint_upper_zero.const_mul 2)

/-- The intervals below shrink down to the two target values. -/
private def withinBounds (X Y C t : ℝ) (u : Ensemble 3) (w : ℝ × ℝ → ℝ) : Prop :=
  Strict u w X Y C ∧ jointLower t ≤ wignerDeficit w ∧ wignerDeficit w ≤ jointUpper t ∧
  marginalLower X Y C t ≤ marginalDeficit w ∧ marginalDeficit w ≤ marginalUpper X Y C t

private theorem path_selection {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) :
    ∃ (u : ℝ → Ensemble 3) (w : ℝ → ℝ × ℝ → ℝ),
      (∀ t, Strict (u t) (w t) X Y C) ∧
      ∀ᶠ t : ℝ in 𝓝[>] 0, withinBounds X Y C t (u t) (w t) := by
  classical
  have hgood : ∀ᶠ t : ℝ in 𝓝[>] 0, ∃ u w, withinBounds X Y C t u w := by
    filter_upwards [eventual_fixed_covariance hx hc hd,
      Ioc_mem_nhdsGT (show 0 < T by norm_num [T])] with t h ht
    obtain ⟨a,b,x,y,u,s,hs,hw,hm⟩ := h
    obtain ⟨h₁,h₂⟩ := family_upper ht.1 ht.2 s
    exact ⟨u, family a b t x y, hs,hw,h₁,hm,h₂⟩
  have hall (t : ℝ) : ∃ u w, Strict u w X Y C ∧
      ((∃ u w, withinBounds X Y C t u w) → withinBounds X Y C t u w) := by
    by_cases h : ∃ u w, withinBounds X Y C t u w
    · obtain ⟨u,w,h⟩ := h
      exact ⟨u,w,h.1,fun _ => h⟩
    · obtain ⟨u,w,s⟩ := fixed_covariance hx hc hd
      exact ⟨u,w,s,fun hh => False.elim (h hh)⟩
  choose u w hu using hall
  exact ⟨u,w,fun t => (hu t).1,hgood.mono (fun t h => (hu t).2 h)⟩

/-- Each state has the prescribed covariance and both deficits strictly
positive. As t tends down to zero, D_W/t tends to 1 and D₃ tends to I_G-G(m).
No upper-bound theorem about arbitrary quantum states is invoked here. -/
theorem fixed_covariance_path {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) :
    ∃ (u : ℝ → Ensemble 3) (w : ℝ → ℝ × ℝ → ℝ),
      (∀ t, Strict (u t) (w t) X Y C) ∧
      Tendsto (fun t => wignerDeficit (w t) / t) (𝓝[>] 0) (𝓝 1) ∧
      Tendsto (fun t => marginalDeficit (w t)) (𝓝[>] 0) (𝓝 (optimum X Y C)) := by
  obtain ⟨u,w,hs,h⟩ := path_selection hx hc hd
  have hd' : 0 < X*Y-C^2 := by linarith
  refine ⟨u,w,hs,tendsto_of_tendsto_of_tendsto_of_le_of_le' joint_lower_limit
    joint_upper_limit ?_ ?_, tendsto_of_tendsto_of_tendsto_of_le_of_le'
    (marginal_lower_limit hd') (marginal_upper_limit hd') ?_ ?_⟩
  · filter_upwards [h,self_mem_nhdsWithin] with t ht h₀
    exact div_le_div_of_nonneg_right ht.2.1 (show 0 < t from h₀).le
  · filter_upwards [h,self_mem_nhdsWithin] with t ht h₀
    exact div_le_div_of_nonneg_right ht.2.2.1 (show 0 < t from h₀).le
  · exact h.mono (fun _ ht => ht.2.2.2.1)
  · exact h.mono (fun _ ht => ht.2.2.2.2)

end JointEntropy.Cov
