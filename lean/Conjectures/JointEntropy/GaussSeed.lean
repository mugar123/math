import Conjectures.JointEntropy.Certificate
import Conjectures.JointEntropy.Gauss

/-!
# The undisplaced seed in phase space

The interference term is written as the real part of (x + ip)³.
-/

open MeasureTheory Real

namespace JointEntropy
noncomputable section

/-- Absolute integrability together with the value of the Lebesgue integral. -/
abbrev HasMoment (f : ℝ × ℝ → ℝ) (m : ℝ) : Prop :=
  Integrable f ∧ (∫ z, f z) = m

/-- Change from the vacuum density as a fraction of that density. -/
def seedZ (t : ℝ) (z : ℝ × ℝ) : ℝ :=
  t * A (z.1^2 + z.2^2) + Real.sqrt (14/3*t) * (z.1^3 - 3*z.1*z.2^2)

/-- Wigner function of the undisplaced seed. -/
def seedW (t : ℝ) (z : ℝ × ℝ) : ℝ := gauss z * (1 + seedZ t z)

theorem seedZ_pos {t : ℝ} (ht : 0 < t) (h : t ≤ T) (z : ℝ × ℝ) :
    0 < 1 + seedZ t z := by
  unfold seedZ
  rw [← add_assoc]
  refine wigner_positive (by positivity) ht h ?_
  rw [mul_pow, Real.sq_sqrt (by positivity)]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have he : (z.1^2 + z.2^2)^3 =
      (z.1^3 - 3*z.1*z.2^2)^2 + (3*z.1^2*z.2 - z.2^3)^2 := by ring
  rw [he]
  exact le_add_of_nonneg_right (sq_nonneg _)

theorem seedW_pos {t : ℝ} (ht : 0 < t) (h : t ≤ T) (z : ℝ × ℝ) : 0 < seedW t z :=
  mul_pos (gauss_pos z) (seedZ_pos ht h z)

end
end JointEntropy
