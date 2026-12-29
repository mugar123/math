import Conjectures.JointEntropy.EnergyTaylorCubic

/-! Explicit bounds at an energy cap and a two-sided expansion for the
optimized marginal envelope. The cap estimate uses no information about
the maximizing root. The matching lower estimate tests c = √(E/3). -/

open Real Set Filter Topology Asymptotics
noncomputable section
namespace JointEntropy.Energy

variable {E X Y C : ℝ}

/-- The covariance objective under an arbitrary energy cap. This also covers
nonzero means since discarding their squares only relaxes the trace bound. -/
theorem capped_upper (he : 0 ≤ E) (hs : E ≤ 1/16) (hx : 0 < X)
    (hd : 1/4 ≤ X*Y-C^2) (hcap : X+Y ≤ 2*(1/2+E)) :
    Cov.optimum X Y C ≤ 8/(3*√3)*(E*√E) + 11*E^2 := by
  let v := √(X*Y)
  let m := Cov.small X Y C
  have hd' : 0 < X*Y-C^2 := by linarith
  have hxy : 0 < X*Y := by linarith only [hd', sq_nonneg C]
  have hy : 0 < Y := pos_of_mul_pos_right hxy hx.le
  have hv : v ≤ 1/2+E := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    linarith only [sq_nonneg (X-Y), mul_nonneg (sub_nonneg.mpr hcap)
      (by positivity : 0 ≤ 2*(1/2+E)+(X+Y))]
  have hm : 0 < m := Cov.small_pos hd'
  have hmv : m ≤ v := sub_le_self _ (abs_nonneg _)
  have hc : 0 ≤ 1/2+E-m := sub_nonneg.mpr (hmv.trans hv)
  have heq : (v-m)^2 = C^2 := by
    simp only [m, Cov.small, v, sub_sub_cancel, sq_abs]
  have hsq : (1/2+E-m)^2 ≤ E+E^2 := by
    have hh : v^2 = X*Y := Real.sq_sqrt hxy.le
    linarith only [hh, heq, hd, mul_nonneg hm.le (sub_nonneg.mpr hv)]
  have hu := uniform_upper he hs hc hsq
  have hD : 0 < (1/2+E)*(1/2+E)-(1/2+E-m)^2 := by linarith only [hsq]
  rw [value_eq hD, Cov.small, Real.sqrt_mul_self (by positivity),
    abs_of_nonneg hc, sub_sub_cancel] at hu
  rw [value_eq hd']
  exact (increase_variance hv hm hmv).trans hu

/-- Two-sided O(E²) control of the exact root formula, without using the
asymptotic for the root itself. -/
theorem envelope_expansion (he : 0 ≤ E) (hs : E ≤ 1/16) :
    best E - 8/(3*√3)*(E*√E) ∈ Icc (-(28*E^2)) (11*E^2) := by
  rcases he.eq_or_lt with h | h
  · subst E
    norm_num [best, root, value, Cov.G]
  obtain ⟨⟨hr, hu⟩, hz⟩ := root_spec h
  have hS : 1/2 < 1/2+E := by linarith
  obtain ⟨hd, hc, hv⟩ := at_root hS hr hu hz
  have hx : 0 < 1/2+E := by positivity
  obtain ⟨ha, hp, hpeak⟩ := cubic_peak_feasible he
  have hD : 0 < (1/2+E)*(1/2+E) - (√(E/3))^2 := by linarith only [hp]
  have hl := (uniform_expansion he hs ha hp).1
  rw [hpeak] at hl
  have hmax := fixed_energy_max hS hr hu hz hD (by linarith) hx
  have hh := uniform_upper he hs hc.le (by linarith only [hd])
  rw [hv] at hh
  unfold best
  exact ⟨by linarith only [hl, hmax], by linarith only [hh]⟩

private lemma norm_remainder {x : ℝ} (h : x ∈ Icc (-(28*E^2)) (11*E^2)) :
    ‖x‖ ≤ 28 * ‖E^2‖ := by
  rw [Real.norm_eq_abs, Real.norm_of_nonneg (sq_nonneg _), abs_le]
  exact ⟨h.1, by linarith only [h.2, sq_nonneg E]⟩

/-- The constant is independent of the choice of admissible c(E), with
no regularity hypothesis on that choice. -/
theorem uniform_bigO {c : ℝ → ℝ}
    (hc : ∀ᶠ E in 𝓝[>] (0:ℝ), 0 ≤ c E ∧ (c E)^2 ≤ E + E^2) :
    IsBigOWith 28 (𝓝[>] (0:ℝ))
      (fun E => Cov.optimum (1/2+E) (1/2+E) (c E) - 4*c E*(E-(c E)^2))
      (fun E => E^2) := by
  apply isBigOWith_iff.mpr
  filter_upwards [hc, self_mem_nhdsWithin,
    mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds (by norm_num : (0:ℝ) < 1/16))] with E h he hs
  exact norm_remainder (uniform_expansion (mem_Ioi.mp he).le (mem_Iio.mp hs).le h.1 h.2)

theorem envelope_bigO :
    IsBigOWith 28 (𝓝[>] (0:ℝ))
      (fun E => best E - 8/(3*√3)*(E*√E)) (fun E => E^2) := by
  apply isBigOWith_iff.mpr
  filter_upwards [self_mem_nhdsWithin,
    mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds (by norm_num : (0:ℝ) < 1/16))] with E he hs
  exact norm_remainder (envelope_expansion (mem_Ioi.mp he).le (mem_Iio.mp hs).le)






end JointEntropy.Energy
