import Conjectures.JointEntropy.CovBounds

/-! The limiting argument of Section 2, including the boundary m = 1/2. -/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.Cov
open Quantum

theorem internal_limit : Tendsto internal (𝓝[>] 0) (𝓝 (1/2)) := by
  have hc : ContinuousAt internal 0 := by unfold internal; fun_prop
  simpa [internal] using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)

theorem joint_lower_limit : Tendsto (fun t => jointLower t / t) (𝓝[>] 0) (𝓝 1) := by
  have hc : ContinuousAt (fun t : ℝ => 1-t^2) 0 := by fun_prop
  have hw : Tendsto (fun t : ℝ => 1-t^2) (𝓝[>] 0) (𝓝 1) := by
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) hc.tendsto)
  simpa only [one_mul,sub_zero,jointLower,vacEntropy,← mul_div_assoc,← sub_div] using
    (hw.mul tendsto_seed_deficit).sub tendsto_binary_sq_div

theorem binary_limit : Tendsto (fun t : ℝ => binary (t^2)) (𝓝[>] 0) (𝓝 0) := by
  have ht : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hl := tendsto_binary_sq_div.mul ht
  rw [zero_mul] at hl
  refine hl.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with t ht
  exact div_mul_cancel₀ _ (show 0 < t from ht).ne'

theorem expense_limit {m : ℝ} (hm : 0 < m) :
    Tendsto (expense m) (𝓝[>] 0) (𝓝 (G m)) := by
  have hc : ContinuousAt (factor m) (1/2) := by unfold factor; fun_prop
  have hl := (hc.tendsto.comp internal_limit).log (factor_pos hm (by norm_num)).ne'
  rw [G_eq hm]
  unfold expense
  simpa only [mul_zero,zero_add,Function.comp_def] using
    (binary_limit.const_mul 2).add hl

theorem marginal_lower_limit {X Y C : ℝ} (hd : 0 < X*Y-C^2) :
    Tendsto (marginalLower X Y C) (𝓝[>] 0) (𝓝 (optimum X Y C)) :=
  (expense_limit (small_pos hd)).const_sub _

/-- Admissibility is stated entirely in the quantum and phase-space definitions.
Both proposed deficits must be strictly positive. -/
structure Strict (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (X Y C : ℝ) : Prop where
  quantum : Realizes u w C
  positive : ∀ z, 0 < w z
  moments : Moments w 0 0 X Y C
  jointInt : EntropyIntegrable w
  posInt : EntropyIntegrable (posLaw w)
  momInt : EntropyIntegrable (momLaw w)
  joint : 0 < wignerDeficit w
  marginal : 0 < marginalDeficit w

/-- The actual density operator and Wigner function exist for every sufficiently
small t. The estimates approach 1 after scaling by t and I_G - G(m), respectively. -/
theorem eventual_fixed_covariance {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, ∃ a b x y : ℝ, ∃ u : Ensemble 3,
      Split X Y C (small X Y C) (internal t) a b x y ∧
      Strict u (family a b t x y) X Y C ∧
      jointLower t ≤ wignerDeficit (family a b t x y) ∧
      marginalLower X Y C t ≤ marginalDeficit (family a b t x y) := by
  have hl := (internal_limit.pow 2).eventually_lt_const
    (show (1/2:ℝ)^2 < X*Y-C^2 by linarith)
  have hw := joint_lower_limit.eventually_const_lt zero_lt_one
  have hm := (marginal_lower_limit (show 0 < X*Y-C^2 by linarith)).eventually_const_lt
    (optimum_pos hc hd)
  filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T]), hl, hw, hm] with t ht htℓ htw htm
  have hp : 0 < t := ht.1
  have hw' : 0 < jointLower t := (div_pos_iff_of_pos_right hp).mp htw
  obtain ⟨a,b,x,y,s⟩ := decompose hx hc (internal_pos hp ht.2) htℓ
  obtain ⟨u,hu⟩ := family_realized hp ht.2 s
  obtain ⟨iw,ix,ip,bw,bm⟩ := family_bounds hp ht.2 s
  exact ⟨a,b,x,y,u,s,⟨hu,family_pos hp ht.2 a b x y,family_moments hp ht.2 s,iw,ix,ip,
    hw'.trans_le bw,htm.trans_le bm⟩,bw,bm⟩

/-- Any target strictly below the sharp formula is exceeded by a state of
rank three with positive Wigner density and both violations. -/
theorem fixed_covariance_above {X Y C r : ℝ} (hx : 0 < X) (hc : C ≠ 0)
    (hd : 1/4 < X*Y-C^2) (hr : r < optimum X Y C) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ),
      Strict u w X Y C ∧ r < marginalDeficit w := by
  have hm := (marginal_lower_limit (show 0 < X*Y-C^2 by linarith)).eventually_const_lt hr
  obtain ⟨t, ⟨a,b,x,y,u,_,hs,_,hb⟩, ht⟩ :=
    ((eventual_fixed_covariance hx hc hd).and hm).exists
  exact ⟨u, family a b t x y, hs, ht.trans_le hb⟩

theorem fixed_covariance {X Y C : ℝ} (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ), Strict u w X Y C := by
  obtain ⟨u,w,hs,_⟩ := fixed_covariance_above hx hc hd (optimum_pos hc hd)
  exact ⟨u,w,hs⟩

/-- Every positive mean photon number occurs exactly in this family. -/
theorem exact_energy {E : ℝ} (hE : 0 < E) :
    ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ),
      Strict u w (1/2+E) (1/2+E) E ∧
      HasMoment (fun z => w z * ((z.1^2+z.2^2-1)/2)) E := by
  obtain ⟨u,w,hs⟩ := fixed_covariance (X := 1/2+E) (Y := 1/2+E) (by positivity)
    hE.ne' (by linarith)
  have he := hs.moments.energy
  rw [show (1/2+E+(1/2+E)-1)/2 = E by ring] at he
  exact ⟨u,w,hs,he⟩

end JointEntropy.Cov
