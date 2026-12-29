import Conjectures.JointEntropy.LargeShift
import Conjectures.JointEntropy.CovConverge

/-!
For fixed, sufficiently small positive t the Wigner deficit stays uniformly
positive as d grows. The two measured entropies stay in a fixed interval while
the centered Gaussian correction and the resulting marginal deficit diverge.
-/

open Real MeasureTheory Filter Topology
noncomputable section
namespace JointEntropy.LargeShift
open Cov Quantum

def lower (t : ℝ) :=
  (1-t^2)*(entropy (posLaw (seedW t)) + entropy (momLaw (seedW t))) +
    t^2*(entropy (posLaw gauss) + entropy (momLaw gauss))

def upper (t : ℝ) := vacEntropy + (1-t^2)*log (1+6*t) + 2*binary (t^2)

def measuredDeficit (t d : ℝ) :=
  vacEntropy + (displaced t d).measuredCorrection (domain t d)
    - entropy (displaced t d).bornX - entropy (displaced t d).bornP

theorem small_parameters :
    ∀ᶠ t in 𝓝[>] (0:ℝ), 0 < t ∧ t ≤ T ∧
      0 < wignerDeficit (seedW t) ∧ 0 < jointLower t := by
  filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T]),
    tendsto_seed_deficit.eventually_const_lt zero_lt_one,
    joint_lower_limit.eventually_const_lt zero_lt_one] with t ht hs hj
  exact ⟨ht.1, ht.2, (div_pos_iff_of_pos_right ht.1).mp hs,
    (div_pos_iff_of_pos_right ht.1).mp hj⟩

private theorem component_one (s : ℝ) : component 1 0 s = seedW s := by
  funext z
  simp [component, body]

variable {t : ℝ} (ht : 0 < t) (h : t ≤ T)

include ht h

theorem wigner_bound (d : ℝ) :
    EntropyIntegrable (density t d) ∧ jointLower t ≤ wignerDeficit (density t d) := by
  rw [as_mixture]
  exact mixture_joint one_pos ht h 0 (0,0) (d,d)

private theorem line_bounds {f g : ℝ → ℝ} (hf : MarginalBound f (1+6*t))
    (hg : MarginalBound g 1) (d : ℝ) :
    let l := fun x => (1-t^2)*f (x-0) + t^2*g (x-d)
    EntropyIntegrable l ∧
    (1-t^2)*entropy f + t^2*entropy g ≤ entropy l ∧ entropy l ≤ upper t/2 := by
  have hp := sq_pos_of_pos ht
  have hp1 := weight_lt ht h
  have hb := entropy_mix_shift hp hp1 hf.pos hg.pos hf.integrable hg.integrable
    hf.mass hg.mass hf.entropyInt hg.entropyInt 0 d
  refine ⟨hb.1, entropy_shift_lower hp hp1 hf.pos hg.pos hf.entropyInt hg.entropyInt 0 d hb.1,
    hb.2.trans ?_⟩
  have h₀ := hg.entropy_le
  rw [log_one] at h₀
  unfold upper vacEntropy
  linarith only [mul_le_mul_of_nonneg_left hf.entropy_le (sub_pos.mpr hp1).le,
    mul_le_mul_of_nonneg_left h₀ hp.le]

/-- Both bounds are independent of the displacement. -/
theorem marginal_bounds (d : ℝ) :
    let u := displaced t d
    EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
    lower t ≤ entropy u.bornX + entropy u.bornP ∧
    entropy u.bornX + entropy u.bornP ≤ upper t := by
  have hz : 0 ≤ T := by norm_num [T]
  have hx : MarginalBound (posLaw gauss) 1 := by
    simpa [sx, component_one, seed_zero] using component_bound_x one_pos le_rfl hz 0
  have hp : MarginalBound (momLaw gauss) 1 := by
    simpa [sy, component_one, seed_zero] using component_bound_p one_pos le_rfl hz 0
  have bx := line_bounds ht h (f := posLaw (seedW t)) (seed_marginal_x ht h) hx d
  have bp := line_bounds ht h (f := momLaw (seedW t)) (seed_marginal_p ht h) hp d
  dsimp only
  rw [position ht h, momentum ht h, as_mixture, mixture_x one_pos, mixture_p one_pos ht.le h,
    component_one, component_one, seed_zero]
  refine ⟨bx.1, bp.1, ?_, ?_⟩
  · unfold lower
    linarith only [bx.2.1, bp.2.1]
  · linarith only [bx.2.2, bp.2.2]

theorem deficit_eq (d : ℝ) : measuredDeficit t d = marginalDeficit (density t d) := by
  rw [measuredDeficit, measured_correction ht h, position ht h, momentum ht h]
  rfl

theorem between_limit : Tendsto (between t) atTop atTop :=
  (tendsto_pow_atTop (by decide : (2:ℕ) ≠ 0)).const_mul_atTop
    (mul_pos (sq_pos_of_pos ht) (sub_pos.mpr (weight_lt ht h)))

theorem determinant (d : ℝ) :
    0 < diagonal t d * diagonal t d - (between t d)^2 := by
  have hl := internal_pos ht h
  have hc : 0 ≤ between t d :=
    mul_nonneg (mul_nonneg (sq_nonneg t) (sub_pos.mpr (weight_lt ht h)).le) (sq_nonneg d)
  rw [diagonal, show (internal t + between t d) * (internal t + between t d) -
      between t d ^ 2 = internal t * (internal t + 2*between t d) by ring]
  positivity

theorem ratio_lower (d : ℝ) :
    between t d / (2*internal t) ≤
      diagonal t d * diagonal t d / (diagonal t d * diagonal t d - (between t d)^2) := by
  have hl := internal_pos ht h
  have hc : 0 ≤ between t d :=
    mul_nonneg (mul_nonneg (sq_nonneg t) (sub_pos.mpr (weight_lt ht h)).le) (sq_nonneg d)
  apply (div_le_div_iff₀ (by positivity) (determinant ht h d)).mpr
  unfold diagonal
  linarith only [show 0 ≤ (internal t)^2 * (2*internal t + 3*between t d) by positivity]

theorem correction_limit : Tendsto (fun d => correction (density t d)) atTop atTop := by
  have hl := internal_pos ht h
  have hr := tendsto_atTop_mono (ratio_lower ht h)
    ((between_limit ht h).atTop_div_const (show 0 < 2*internal t by positivity))
  simp_rw [correction_eq, information]
  exact (Real.tendsto_log_atTop.comp hr).atTop_div_const (by norm_num)

theorem measured_limit :
    Tendsto (fun d => (displaced t d).measuredCorrection (domain t d)) atTop atTop := by
  simp_rw [measured_correction ht h]
  exact correction_limit ht h

theorem deficit_limit : Tendsto (measuredDeficit t) atTop atTop := by
  refine tendsto_atTop_mono ?_ (tendsto_atTop_add_const_right _ (vacEntropy - upper t)
    (measured_limit ht h))
  intro d
  unfold measuredDeficit
  linarith only [(marginal_bounds ht h d).2.2.2]

theorem marginal_limit : Tendsto (fun d => marginalDeficit (density t d)) atTop atTop := by
  simp_rw [← deficit_eq ht h]
  exact deficit_limit ht h

omit ht h in
/-- Fix the weight t² first. Every sufficiently large positive d then gives a
rank-three density operator with a uniform Wigner violation and an arbitrarily
large violation of the measured marginal inequality. -/
theorem coexistence :
    ∀ᶠ t : ℝ in 𝓝[>] 0,
      0 < t ∧ t ≤ T ∧ 0 < t^2 ∧ t^2 < 1 ∧
      IsDensity (seed t).op ∧ (∀ x p, (seed t).wigner x p = ↑(seedW t (x,p))) ∧
      (∀ z, 0 < seedW t z) ∧ Moments (seedW t) 0 0 (1/2+3*t) (1/2+3*t) 0 ∧
      EntropyIntegrable (seedW t) ∧ 0 < wignerDeficit (seedW t) ∧
      0 < jointLower t ∧
      ∀ R : ℝ, 0 ≤ R → ∀ᶠ d : ℝ in atTop,
        let u := displaced t d
        let w := density t d
        Realizes u w (t^2*d^2) ∧ (∀ z, 0 < w z) ∧
        EntropyIntegrable w ∧ EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
        jointLower t ≤ wignerDeficit w ∧
        entropy u.bornX + entropy u.bornP ≤ upper t ∧
        R < u.measuredCorrection (domain t d) ∧
        R < measuredDeficit t d ∧ R < marginalDeficit w := by
  filter_upwards [small_parameters] with t hs
  obtain ⟨ht,h,hs,hj⟩ := hs
  refine ⟨ht, h, sq_pos_of_pos ht, weight_lt ht h, Ensemble.isDensity _ (seed_trace ht h),
    seed_wigner ht h, seedW_pos ht h, seed_moments t, (entropy_seed ht h).1, hs, hj, ?_⟩
  intro R _
  filter_upwards [eventually_gt_atTop (0:ℝ),
    (measured_limit ht h).eventually (eventually_gt_atTop R),
    (deficit_limit ht h).eventually (eventually_gt_atTop R)] with d hd hc hm
  obtain ⟨iw,hw⟩ := wigner_bound ht h d
  obtain ⟨ix,ip,_,hb⟩ := marginal_bounds ht h d
  exact ⟨realized ht h d hd.ne', positive ht h d, iw, ix, ip, hw, hb, hc, hm,
    hm.trans_eq (deficit_eq ht h d)⟩

end JointEntropy.LargeShift
