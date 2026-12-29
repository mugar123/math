import Conjectures.JointEntropy.Barrier

/-! Parametrizing the hyperbolic evolution by the physical covariance. -/
open Real
noncomputable section
namespace JointEntropy.Path
open Barrier

def time (A c u : ℝ) := (log (m A c) - log (m A u))/2

lemma time_end (A c : ℝ) : time A c c = 0 := by simp [time]

variable {A : ℝ}

theorem time_deriv (hA : 0 ≤ A) (c u : ℝ) :
    HasDerivAt (time A c) (1 / (2 * V A u)) u := by
  have hp := m_pos hA u
  have hv := V_pos hA u
  refine ((((m_deriv hA u).log hp.ne').const_sub (log (m A c))).div_const 2).congr_deriv ?_
  field_simp

theorem time_scales (hA : 0 ≤ A) (c u : ℝ) :
    (cosh (time A c u) + sinh (time A c u))^2 * (V A c + c) = V A u + u ∧
    (cosh (time A c u) - sinh (time A c u))^2 * (V A c - c) = V A u - u := by
  have hc := m_pos hA c
  have hu := m_pos hA u
  rw [cosh_add_sinh, cosh_sub_sinh, ← exp_nat_mul, ← exp_nat_mul]
  norm_num only [Nat.cast_ofNat]
  rw [show 2*time A c u = log (m A c) - log (m A u) by unfold time; ring,
    show 2 * -time A c u = log (m A u) - log (m A c) by unfold time; ring,
    exp_sub, exp_sub, exp_log hc, exp_log hu]
  constructor
  · rw [div_mul_eq_mul_div, div_eq_iff hu.ne']
    unfold m
    linarith only [V_sq hA c, V_sq hA u]
  · exact div_mul_cancel₀ (m A u) hc.ne'

theorem time_moments (hA : 0 ≤ A) (c u : ℝ) :
    let a := cosh (time A c u)
    let b := sinh (time A c u)
    (a^2 + b^2) * V A c + 2*a*b*c = V A u ∧
    (a^2 + b^2) * c + 2*a*b*V A c = u := by
  obtain ⟨hp,hm⟩ := time_scales hA c u
  dsimp only
  constructor <;> linarith only [hp,hm]

end JointEntropy.Path
