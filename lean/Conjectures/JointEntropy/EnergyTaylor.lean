import Conjectures.JointEntropy.EnergyLimit

/-! Uniform remainder estimates for the two logarithms of the low-energy
objective. We retain the signs of both remainders. The logarithm is trapped
between its upper tangent and the lower tangent obtained by inversion. -/

open Real Set
noncomputable section
namespace JointEntropy.Energy

private lemma log_ratio_bounds {A D : ℝ} (ha : 0 < A) (hd : 0 < D) :
    (A-D)/A ≤ log (A/D) ∧ log (A/D) ≤ (A-D)/D := by
  have hl := log_lower (div_pos ha hd)
  have hu := log_le_sub_one_of_pos (div_pos ha hd)
  rw [inv_div, one_sub_div ha.ne'] at hl
  rw [div_sub_one hd.ne'] at hu
  exact ⟨hl, hu⟩

variable {E c r : ℝ}

/-- The coefficient 10 works throughout the physical interval, independently
of the cross covariance. The upper bound by the quadratic part is exact. -/
theorem information_expansion (he : 0 ≤ E) (hs : E ≤ 1/16) (hc : c^2 ≤ E + E^2) :
    Cov.information (1/2+E) (1/2+E) c ∈ Icc (2*c^2 - 10*E^2) (2*c^2) := by
  let A := (1/2+E)*(1/2+E)
  have ha : 1/4 ≤ A := by dsimp [A]; nlinarith
  have hd : 1/4 ≤ A - c^2 := by dsimp [A]; linarith
  obtain ⟨hl, hu⟩ := log_ratio_bounds (by linarith : 0 < A) (by linarith : 0 < A-c^2)
  rw [sub_sub_cancel] at hl hu
  have hb : E + E^2 ≤ 17/16 * E := by nlinarith
  have hk : 4*c^2*(E+E^2) ≤ 5*E^2 := by
    have h := mul_le_mul (hc.trans hb) hb (by positivity) (by positivity)
    linarith only [h, sq_nonneg E]
  have h₁ : 4*c^2 - 20*E^2 ≤ c^2/A := by
    rw [le_div_iff₀ (by linarith : 0 < A)]
    have h := mul_le_mul_of_nonneg_right ha (sq_nonneg E)
    dsimp only [A] at h ⊢
    linarith only [h, hk]
  have h₂ : c^2/(A-c^2) ≤ 4*c^2 := by
    rw [div_le_iff₀ (by linarith : 0 < A-c^2)]
    linarith only [mul_le_mul_of_nonneg_left hd (sq_nonneg c)]
  change 2*c^2 - 10*E^2 ≤ log (A/(A-c^2))/2 ∧ log (A/(A-c^2))/2 ≤ 2*c^2
  exact ⟨by linarith only [h₁, hl], by linarith only [h₂, hu]⟩

/-- At the junction and up to a quarter unit below it, the error of the
cubic expansion of G is nonnegative and at most sixteen times r⁴. -/
theorem G_expansion (hr : 0 ≤ r) (hu : r ≤ 1/4) :
    Cov.G (1/2-r) ∈ Icc (2*r^2 + 4*r^3) (2*r^2 + 4*r^3 + 16*r^4) := by
  rcases hr.eq_or_lt with h | h
  · subst r
    norm_num [Cov.G]
  have hd : 0 < 1-2*r := by linarith
  have ha : 0 < 1-2*r+2*r^2 := by positivity
  have he : (1/2-r) + 1/(4*(1/2-r)) = (1-2*r+2*r^2)/(1-2*r) := by
    have hm : 0 < 1/2-r := by linarith
    field_simp
    ring
  rw [Cov.G, ite_eq_left (by linarith : 1/2-r < 1/2), he]
  obtain ⟨hl, hh⟩ := log_ratio_bounds ha hd
  refine ⟨le_trans ?_ hl, hh.trans ?_⟩
  · rw [le_div_iff₀ ha]
    linarith only [mul_nonneg hd.le (pow_nonneg hr 4)]
  · rw [div_le_iff₀ hd]
    linarith only [mul_nonneg (show 0 ≤ 1-4*r by linarith) (pow_nonneg hr 4)]

theorem balanced_small (he : 0 ≤ E) (hc : 0 ≤ c) :
    Cov.small (1/2+E) (1/2+E) c = 1/2-(c-E) := by
  rw [Cov.small, Real.sqrt_mul_self (by positivity), abs_of_nonneg hc]
  ring

/-- In the active branch, the physical determinant bound gives r² ≤ E,
so the fourth-order remainder is uniform in c. -/
theorem G_uniform (he : 0 ≤ E) (hs : E ≤ 1/16)
    (hc : E < c) (hd : c^2 ≤ E + E^2) :
    let r := c-E
    Cov.G (Cov.small (1/2+E) (1/2+E) c) ∈
      Icc (2*r^2 + 4*r^3) (2*r^2 + 4*r^3 + 16*E^2) := by
  have hr := sub_nonneg.mpr hc.le
  have hh : (c-E)^2 ≤ E := by linarith only [hd, mul_nonneg he hr]
  have hu : c-E ≤ 1/4 := by nlinarith only [hh, hs]
  have hq : (c-E)^4 ≤ E^2 := by
    rw [show (c-E)^4 = ((c-E)^2)^2 by ring]
    exact pow_le_pow_left₀ (sq_nonneg _) hh 2
  dsimp only
  rw [balanced_small he (he.trans hc.le)]
  obtain ⟨hl, hb⟩ := G_expansion hr hu
  exact ⟨hl, by linarith only [hb, hq]⟩





end JointEntropy.Energy
