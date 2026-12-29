import Conjectures.JointEntropy.HighPolar

/-! Angular and Cartesian conventions at photon level three, including
the origin. The square-completion constants hold over the full t interval. -/

open Real
open Complex (I)
noncomputable section
namespace JointEntropy.High

theorem third_angular (z : ℝ × ℝ) :
    R z ^ (3/2:ℝ) * cos (3*angle z) = z.1^3 - 3*z.1*z.2^2 := by
  let w := (z.1:ℂ) + I*z.2
  have hn : ‖w‖^2 = R z := by
    rw [Complex.sq_norm,Complex.normSq_apply]
    simp [R,w,pow_two]
  have hr : R z ^ (3/2:ℝ) = ‖w‖^3 := by
    rw [show (3/2:ℝ) = 1/2 * (↑(3:ℕ) : ℝ) by norm_num,
      rpow_mul_natCast (R_nonneg z), ← sqrt_eq_rpow, ← hn, sqrt_sq (norm_nonneg _)]
  rw [hr, angle, show (3:ℝ) = ↑(3:ℕ) by norm_num, ← pow_re]
  simp only [w, pow_succ, pow_zero, one_mul, Complex.mul_re, Complex.mul_im, Complex.add_re,
    Complex.add_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im]
  ring

theorem seed_polar (t : ℝ) (z : ℝ × ℝ) :
    seedZ t z = t*JointEntropy.A (R z) + √(14*t/3)*R z^(3/2:ℝ)*cos (3*angle z) := by
  rw [mul_assoc, third_angular, seedZ, show (14:ℝ)*t/3 = 14/3*t by ring]
  rfl

theorem radial_identity (r : ℝ) :
    r^3/12 - 6*r^2 + 4608 = (r-48)^2*(r+24)/12 := by ring

theorem seed_margin {t : ℝ} (ht : 0 < t) (hu : t ≤ T) (z : ℝ × ℝ) :
    1/20 < 1/15-4610*t ∧ 1/15-4610*t ≤ 1+seedZ t z := by
  have hr := R_nonneg z
  let u := √(14/3*t)*(z.1^3-3*z.1*z.2^2)
  have hb : u^2 ≤ 14/3*t*R z^3 := by
    unfold u
    rw [mul_pow,sq_sqrt (by positivity)]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    unfold R
    nlinarith only [sq_nonneg (3*z.1^2*z.2-z.2^3)]
  have h₁ : -u ≤ 5/4*t*R z^3 + 14/15 := by
    apply le_of_sq_le_sq _ (by positivity)
    nlinarith only [hb, sq_nonneg (5/4*t*R z^3 - 14/15)]
  have h₂ : -4610 ≤ JointEntropy.A (R z) - 5/4*R z^3 := by
    unfold JointEntropy.A
    nlinarith only [hr, mul_nonneg (sq_nonneg (R z - 48)) (show 0 ≤ R z+24 by linarith)]
  refine ⟨by unfold T at hu; linarith, ?_⟩
  change _ ≤ 1+(t*JointEntropy.A (R z) + u)
  linarith only [h₁,mul_le_mul_of_nonneg_left h₂ ht.le]

end JointEntropy.High
