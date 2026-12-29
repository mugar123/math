import Conjectures.JointEntropy.Joint
import Conjectures.JointEntropy.EntropyMarginal

/-! Complete phase-space and marginal inequalities for the specified mixture. -/

namespace JointEntropy
open Real MeasureTheory
noncomputable section

theorem mix_posLaw : posLaw mixW = mixOnLine (posLaw (seedW T)) := by
  funext x
  exact (slice_shift (seedW_slice_x T (x-shift0)) (gauss_slice_x (x-shift1))).trans
    (by rw [gauss_marginal_x]; rfl)

theorem mix_momLaw : momLaw mixW = mixOnLine (momLaw (seedW T)) := by
  funext p
  exact (slice_shift (seedW_slice_p T (p-shift0)) (gauss_slice_p (p-shift1))).trans
    (by rw [gauss_marginal_p]; rfl)

theorem mix_line_bound {f : ℝ → ℝ} (hf : MarginalBound f (1+6*T)) :
    EntropyIntegrable (mixOnLine f) ∧
    entropy (mixOnLine f) ≤ (vacEntropy + (1-P)*log (1+6*T))/2 + binary P := by
  have mix := entropy_mix_shift (show 0 < P by norm_num [P]) (show P < 1 by norm_num [P])
    hf.pos g1_pos hf.integrable g1_integrable hf.mass g1_integral
    hf.entropyInt entropy_g1.1 shift0 shift1
  refine ⟨mix.1, mix.2.trans ?_⟩
  rw [entropy_g1.2]
  unfold vacEntropy
  linarith only [mul_le_mul_of_nonneg_left hf.entropy_le (show 0 ≤ 1 - P by norm_num [P])]

def wignerDeficit (w : ℝ × ℝ → ℝ) : ℝ := vacEntropy - entropy w
def marginalDeficit (w : ℝ × ℝ → ℝ) : ℝ :=
  vacEntropy + correction w - entropy (posLaw w) - entropy (momLaw w)

theorem phase_space_violation :
    EntropyIntegrable mixW ∧ EntropyIntegrable (posLaw mixW) ∧
    EntropyIntegrable (momLaw mixW) ∧
    9996593/10000000000000 < wignerDeficit mixW ∧ 2938857323/10000000000 < marginalDeficit mixW := by
  have ht : 0 < T := by norm_num [T]
  have hx : MarginalBound (posLaw (seedW T)) (1+6*T) := seed_marginal_x ht le_rfl
  have hp : MarginalBound (momLaw (seedW T)) (1+6*T) := seed_marginal_p ht le_rfl
  have tx := mix_line_bound hx
  have tp := mix_line_bound hp
  refine ⟨joint_bound.1, mix_posLaw.symm ▸ tx.1, mix_momLaw.symm ▸ tp.1, ?_⟩
  apply witness_margins joint_bound.2
  unfold marginalDeficit
  rw [mix_correction, mix_posLaw, mix_momLaw]
  linarith only [tx.2, tp.2]

end
end JointEntropy
