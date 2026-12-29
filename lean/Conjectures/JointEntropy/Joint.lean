import Conjectures.JointEntropy.EntropySeed
import Conjectures.JointEntropy.GaussShift

/-! Marginals of the actual phase-space density and the joint entropy estimate. -/

namespace JointEntropy
open Real MeasureTheory
noncomputable section

def posLaw (w : ℝ × ℝ → ℝ) (x : ℝ) := ∫ p : ℝ, w (x,p)
def momLaw (w : ℝ × ℝ → ℝ) (p : ℝ) := ∫ x : ℝ, w (x,p)
def vacEntropy : ℝ := log π + 1

def varianceX (w : ℝ × ℝ → ℝ) : ℝ :=
  (∫ z, w z * z.1^2) - (∫ z, w z * z.1)^2
def varianceP (w : ℝ × ℝ → ℝ) : ℝ :=
  (∫ z, w z * z.2^2) - (∫ z, w z * z.2)^2
def covariance (w : ℝ × ℝ → ℝ) : ℝ :=
  (∫ z, w z * (z.1*z.2)) - (∫ z, w z * z.1) * (∫ z, w z * z.2)
def correction (w : ℝ × ℝ → ℝ) : ℝ :=
  log (varianceX w * varianceP w / (varianceX w * varianceP w - covariance w ^ 2)) / 2

theorem mix_covariance :
    varianceX mixW = b+1 ∧ varianceP mixW = b+1 ∧ covariance mixW = 1 := by
  simp only [varianceX, varianceP, covariance, mixW_x.2, mixW_p.2, mixW_xx.2, mixW_pp.2,
    mixW_xp.2, zero_pow (by decide : (2:ℕ) ≠ 0), zero_mul, sub_zero, and_self]

theorem mix_correction : correction mixW = log ratio / 2 := by
  unfold correction
  rw [mix_covariance.1, mix_covariance.2.1, mix_covariance.2.2, ← sq, one_pow, determinant]
  rfl

theorem joint_bound :
    EntropyIntegrable mixW ∧
    (1-P)*seedBound T - binary P ≤ vacEntropy - entropy mixW := by
  have ht : 0 < T := by norm_num [T]
  obtain ⟨ife, low⟩ := entropy_seed ht le_rfl
  have mix := entropy_mix_shift (show 0 < P by norm_num [P]) (show P < 1 by norm_num [P])
    (seedW_pos ht le_rfl) gauss_pos (seedW_mass T).1 gauss_integrable (seedW_mass T).2
    gauss_integral ife entropy_gauss.1 (shift0,shift0) (shift1,shift1)
  have he : entropy mixW ≤ (1-P)*entropy (seedW T) + P*entropy gauss + binary P := mix.2
  refine ⟨mix.1, ?_⟩
  rw [entropy_gauss.2] at he
  unfold vacEntropy
  linarith only [he, mul_le_mul_of_nonneg_left low (show 0 ≤ 1 - P by norm_num [P])]

def mixOnLine (f : ℝ → ℝ) (x : ℝ) := (1-P)*f (x-shift0) + P*g1 (x-shift1)

theorem slice_shift {f g : ℝ → ℝ} (hf : Integrable f) (hg : Integrable g) :
    (∫ x, ((1-P)*f (x-shift0) + P*g (x-shift1))) =
      (1-P)*(∫ x, f x) + P*(∫ x, g x) := by
  rw [integral_add ((integrable_shift hf shift0).const_mul _) ((integrable_shift hg shift1).const_mul _),
    integral_const_mul, integral_const_mul, integral_sub_right_eq_self, integral_sub_right_eq_self]

end
end JointEntropy
