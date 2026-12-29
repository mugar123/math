import Conjectures.JointEntropy.EnergyTaylor

/-! The two branches of the covariance objective and the maximum of the
low-energy cubic. All constants hold at the branch boundary and also at
zero energy. -/

open Real Set
noncomputable section
namespace JointEntropy.Energy

variable {E c : ℝ}

/-- The correction vanishes when c ≤ E. -/
theorem inactive_branch (he : 0 ≤ E) (hs : E ≤ 1/16) (hc : 0 ≤ c) (hu : c ≤ E) :
    Cov.G (Cov.small (1/2+E) (1/2+E) c) = 0 ∧
    Cov.optimum (1/2+E) (1/2+E) c ∈ Icc 0 (2*E^2) := by
  have hh : c^2 ≤ E^2 := pow_le_pow_left₀ hc hu 2
  have hz : Cov.G (Cov.small (1/2+E) (1/2+E) c) = 0 := by
    rw [balanced_small he hc, Cov.G, ite_eq_right (by linarith : ¬1/2-(c-E) < 1/2)]
  refine ⟨hz, ?_⟩
  rw [Cov.optimum, hz, sub_zero]
  have hd : 0 < (1/2+E)*(1/2+E) - c^2 := by linarith
  refine ⟨div_nonneg (Real.log_nonneg ((one_le_div hd).mpr
    (sub_le_self _ (sq_nonneg c)))) (by norm_num), ?_⟩
  exact (information_expansion he hs (show c^2 ≤ E+E^2 by linarith)).2.trans
    (by linarith only [hh])

/-- When c > E, replacing the cubic in r = c-E by the cubic in c costs
at most 11 E² on the upper side and 2 E² on the lower side. -/
theorem cubic_remainder (he : 0 ≤ E) (hs : E ≤ 1/16)
    (hc : E < c) (hd : c^2 ≤ E + E^2) :
    2*c^2 - (2*(c-E)^2 + 4*(c-E)^3) - 4*c*(E-c^2) ∈ Icc (-(2*E^2)) (11*E^2) := by
  constructor
  · have hh := pow_le_pow_left₀ (sub_nonneg.mpr hc.le) (sub_le_self c he) 3
    linarith only [hh]
  · have h₁ := mul_nonneg he (sub_nonneg.mpr hd)
    have h₂ := mul_nonneg (sq_nonneg E) (sub_nonneg.mpr hc.le)
    have h₃ := mul_nonneg (sq_nonneg E) (show 0 ≤ 1-4*E by linarith)
    linarith only [h₁, h₂, h₃]

theorem active_branch (he : 0 ≤ E) (hs : E ≤ 1/16)
    (hc : E < c) (hd : c^2 ≤ E + E^2) :
    Cov.optimum (1/2+E) (1/2+E) c - 4*c*(E-c^2) ∈ Icc (-(28*E^2)) (11*E^2) := by
  obtain ⟨hl, hu⟩ := information_expansion he hs hd
  obtain ⟨gl, gu⟩ := G_uniform he hs hc hd
  obtain ⟨rl, ru⟩ := cubic_remainder he hs hc hd
  rw [Cov.optimum]
  exact ⟨by linarith only [hl, gu, rl], by linarith only [hu, gl, ru]⟩

/-- A single two-sided estimate covering the whole physical interval. -/
theorem uniform_expansion (he : 0 ≤ E) (hs : E ≤ 1/16)
    (hc : 0 ≤ c) (hd : c^2 ≤ E + E^2) :
    Cov.optimum (1/2+E) (1/2+E) c - 4*c*(E-c^2) ∈ Icc (-(28*E^2)) (11*E^2) := by
  rcases le_or_gt c E with h | h
  · obtain ⟨_, hl, hu⟩ := inactive_branch he hs hc h
    have hh : c^2 ≤ E := (pow_le_pow_left₀ hc h 2).trans (by nlinarith)
    have hn : 0 ≤ 4*c*(E-c^2) := mul_nonneg (by positivity) (sub_nonneg.mpr hh)
    have hb : 4*c*(E-c^2) ≤ 4*E^2 := by
      linarith only [mul_le_mul_of_nonneg_right h he, mul_nonneg hc (sq_nonneg c)]
    exact ⟨by linarith only [hl, hb, sq_nonneg E], by linarith only [hu, hn, sq_nonneg E]⟩
  · exact active_branch he hs h hd

/-- The factorization keeps the full loss from using a different c. -/
theorem cubic_peak_gap (he : 0 ≤ E) (c : ℝ) :
    8/(3*√3)*(E*√E) - 4*c*(E-c^2) = 4*(c-√(E/3))^2*(c+2*√(E/3)) := by
  have h : 8/(3*√3)*(E*√E) = 8*√(E/3)*(E/3) := by rw [Real.sqrt_div he]; ring
  rw [h]
  linear_combination (12*c - 8*√(E/3)) * Real.sq_sqrt (by positivity : 0 ≤ E/3)

theorem cubic_maximum (he : 0 ≤ E) (hc : 0 ≤ c) :
    4*c*(E-c^2) ≤ 8/(3*√3)*(E*√E) := by
  rw [← sub_nonneg, cubic_peak_gap he c]
  positivity

theorem cubic_maximum_iff (he : 0 ≤ E) (hc : 0 ≤ c) :
    4*c*(E-c^2) = 8/(3*√3)*(E*√E) ↔ c = √(E/3) := by
  rw [eq_comm, ← sub_eq_zero, cubic_peak_gap he c]
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h | h
    · exact sub_eq_zero.mp (sq_eq_zero_iff.mp
        ((mul_eq_zero.mp h).resolve_left (by norm_num)))
    · linarith only [h, hc, Real.sqrt_nonneg (E/3)]
  · rintro rfl
    simp

/-- The maximizing cubic parameter belongs to the physical interval. -/
theorem cubic_peak_feasible (he : 0 ≤ E) :
    0 ≤ √(E/3) ∧ (√(E/3))^2 ≤ E + E^2 ∧
      4*√(E/3)*(E-(√(E/3))^2) = 8/(3*√3)*(E*√E) := by
  refine ⟨Real.sqrt_nonneg _, ?_, (cubic_maximum_iff he (Real.sqrt_nonneg _)).mpr rfl⟩
  rw [Real.sq_sqrt (by positivity)]
  linarith only [he, sq_nonneg E]

/-- Uniform one-sided error for the marginal deficit envelope. -/
theorem uniform_upper (he : 0 ≤ E) (hs : E ≤ 1/16)
    (hc : 0 ≤ c) (hd : c^2 ≤ E + E^2) :
    Cov.optimum (1/2+E) (1/2+E) c ≤ 8/(3*√3)*(E*√E) + 11*E^2 := by
  linarith only [(uniform_expansion he hs hc hd).2, cubic_maximum he hc]










end JointEntropy.Energy
