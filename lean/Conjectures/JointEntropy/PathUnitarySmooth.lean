import Conjectures.JointEntropy.PathUnitaryJets

/-!
The scalar Taylor estimate is uniform over the spatial coordinate after
weighting by each Schwartz seminorm. This gives a derivative in the actual
Schwartz topology, to which the fixed inverse rotation can be applied.
-/

open Real MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path

private theorem remainder_bound {F G K : ℝ → ℂ} {r t M : ℝ}
    (h₁ : ∀ u, HasDerivAt F (G u) u) (h₂ : ∀ u, HasDerivAt G (K u) u)
    (hM : 0 ≤ M) (hb : ∀ u ∈ closedBall r 1, ‖K u‖ ≤ M) (ht : t ∈ closedBall r 1) :
    ‖F t - F r - (t-r) • G r‖ ≤ M * ‖t-r‖ * ‖t-r‖ := by
  let s := closedBall r ‖t-r‖
  have hr : r ∈ s := mem_closedBall_self (norm_nonneg _)
  have ht' : t ∈ s := by simp only [s, mem_closedBall, dist_eq_norm, le_refl]
  have hs : Convex ℝ s := convex_closedBall _ _
  have hs' : s ⊆ closedBall r 1 :=
    closedBall_subset_closedBall (by rwa [← dist_eq_norm, ← mem_closedBall])
  have hg (u : ℝ) (hu : u ∈ s) : ‖G u - G r‖ ≤ M * ‖t-r‖ := by
    refine (hs.norm_image_sub_le_of_norm_hasDerivWithin_le
      (fun v _ => (h₂ v).hasDerivWithinAt) (fun v hv => hb v (hs' hv)) hr hu).trans ?_
    exact mul_le_mul_of_nonneg_left (by rw [← dist_eq_norm]; exact mem_closedBall.mp hu) hM
  have hd (u : ℝ) : HasDerivAt (fun v => F v - F r - (v-r) • G r) (G u - G r) u := by
    simpa only [one_smul] using! ((h₁ u).sub_const (F r)).sub
      (((hasDerivAt_id' u).sub_const r).smul_const (G r))
  simpa only [sub_self, zero_smul, sub_zero] using hs.norm_image_sub_le_of_norm_hasDerivWithin_le
    (fun u _ => (hd u).hasDerivWithinAt) hg hr ht'

/-- A sufficient criterion for a Schwartz-space derivative. The local
second-derivative majorant may depend on the weight and derivative order. -/
theorem hasDerivAt_of_probe {F G K : ℝ → S} {r : ℝ}
    (h₁ : ∀ k n x t, HasDerivAt (fun u => probe k n x (F u)) (probe k n x (G t)) t)
    (h₂ : ∀ k n x t, HasDerivAt (fun u => probe k n x (G u)) (probe k n x (K t)) t)
    (hb : ∀ k n, ∃ M : ℝ, 0 ≤ M ∧ ∀ t ∈ closedBall r 1, ∀ x, ‖probe k n x (K t)‖ ≤ M) :
    HasDerivAt F (G r) r := by
  rw [hasDerivAt_iff_hasFDerivAt, hasFDerivAt_iff_isLittleOTVS]
  apply (Asymptotics.isLittleOTVS_iff_tendsto_inv_smul ?_).mpr
  · apply ((schwartz_withSeminorms ℝ ℝ ℂ).tendsto_nhds _ _).mpr
    rintro ⟨k,n⟩ ε hε
    obtain ⟨M, hM, hm⟩ := hb k n
    have hl : Tendsto (fun t => M * ‖t-r‖) (𝓝 r) (𝓝 0) := by
      simpa only [id_eq, sub_self, norm_zero, mul_zero] using
        ((tendsto_id (x := 𝓝 r)).sub_const r).norm.const_mul M
    filter_upwards [hl.eventually (gt_mem_nhds hε), closedBall_mem_nhds r one_pos] with t he ht
    rw [sub_zero]
    refine lt_of_le_of_lt (SchwartzMap.seminorm_le_bound' ℝ k n _ (by positivity) ?_) he
    intro x
    rw [← norm_probe, map_smul, map_sub, map_sub, ContinuousLinearMap.toSpanSingleton_apply,
      map_smul, norm_smul, norm_inv]
    have h := remainder_bound (h₁ k n x) (h₂ k n x) hM (fun u hu => hm u hu x) ht
    refine (mul_le_mul_of_nonneg_left h (by positivity)).trans ?_
    by_cases hz : t = r
    · simp [hz]
    · have hp : ‖t-r‖ ≠ 0 := norm_ne_zero_iff.mpr (sub_ne_zero.mpr hz)
      rw [mul_comm (M * ‖t-r‖), inv_mul_cancel_left₀ hp]
  · exact Eventually.of_forall fun t ht => by simp [sub_eq_zero.mp ht]

theorem dilation_hasDerivAt (f : S) (r : ℝ) :
    HasDerivAt (fun t => dilation t f) (dilationGenerator (dilation r f)) r := by
  rw [dilationGenerator_dilation]
  let g := dilationGenerator (dilationGenerator f)
  refine hasDerivAt_of_probe (G := fun t => dilation t (dilationGenerator f))
    (K := fun t => dilation t g) (fun k n x => probe_deriv k n x f)
    (fun k n x => probe_deriv k n x (dilationGenerator f)) ?_
  intro k n
  let B (t : ℝ) := exp t ^ k * exp (-t) ^ n * √(exp (-t)) * SchwartzMap.seminorm ℝ k n g
  have hc : Continuous B := by unfold B; fun_prop
  obtain ⟨M, hm⟩ := (isCompact_closedBall r 1).bddAbove_image hc.continuousOn
  exact ⟨max M 0, le_max_right _ _, fun t ht x =>
    (norm_probe_dilation_le k n x t g).trans ((hm ⟨t, ht, rfl⟩).trans (le_max_left _ _))⟩




end JointEntropy.Path
