import Conjectures.JointEntropy.Entropy
import Conjectures.JointEntropy.GaussSeed

/-! Quadrature entropy of the vacuum and cross entropy against its Wigner function. -/

open Real MeasureTheory

namespace JointEntropy
noncomputable section

/-- The entropy of one vacuum marginal, with its normalization constant. -/
theorem entropy_g1 : EntropyIntegrable g1 ∧ entropy g1 = (log π + 1) / 2 := by
  have he : (fun x => -(g1 x * log (g1 x))) =
      fun x => g1 x * x^2 + g1 x * (log π / 2) := by
    funext x
    rw [show log (g1 x) = -(x^2) - log π / 2 by
      unfold g1
      rw [log_div (exp_pos _).ne' (sqrt_pos_of_pos pi_pos).ne', log_exp, log_sqrt pi_pos.le]]
    ring
  unfold EntropyIntegrable entropy
  rw [he]
  refine ⟨(g1_monomial_integrable 2).add (g1_integrable.mul_const _), ?_⟩
  rw [integral_add (g1_monomial_integrable 2) (g1_integrable.mul_const _),
    integral_mul_const, g1_integral, g1_monomial_integral]
  norm_num [gm]
  ring

/-- Against the vacuum Wigner function only the radial second moment enters. -/
theorem cross_gauss {f : ℝ × ℝ → ℝ} {r : ℝ} (hf : HasMoment f 1)
    (hr : HasMoment (fun z => f z * (z.1^2 + z.2^2)) r) :
    HasMoment (fun z => -(f z * log (gauss z))) (log π + r) := by
  have he : (fun z => -(f z * log (gauss z))) =
      fun z => f z * log π + f z * (z.1^2 + z.2^2) := by
    funext z
    unfold gauss
    rw [log_div (exp_pos _).ne' pi_pos.ne', log_exp]
    ring
  rw [he]
  refine ⟨(hf.1.mul_const _).add hr.1, ?_⟩
  rw [integral_add (hf.1.mul_const _) hr.1, integral_mul_const, hf.2, hr.2, one_mul]

end
end JointEntropy
