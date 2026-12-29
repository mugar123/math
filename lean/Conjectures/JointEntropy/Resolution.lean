import Conjectures.JointEntropy.QuantumRank
import Conjectures.JointEntropy.Violation

/-! A trace-one positive operator with both violations, with no free hypotheses.
    Position and momentum laws and symmetrized moments are expressed via the
    Wigner density, as in the statement of the problem. -/

namespace JointEntropy
open Real MeasureTheory Quantum
noncomputable section

def exampleState : Ensemble 3 := witness T P shift0 shift0 shift1 shift1

theorem example_density : IsDensity exampleState.op :=
  witness_isDensity (by norm_num [T]) le_rfl (by norm_num [P]) (by norm_num [P]) _ _ _ _

theorem example_rank :
    Module.finrank ℂ (LinearMap.range exampleState.op.toLinearMap) = 3 := by
  have hp : 0 < sep := by unfold sep P; norm_num
  have h : shift0 ≠ shift1 := by unfold shift0 shift1; intro he; linarith
  exact witness_rank (show 0 < T by norm_num [T]) le_rfl (show 0 < P by norm_num [P])
    (by norm_num [P]) shift0 shift1 h

theorem example_wigner (x p : ℝ) :
    exampleState.wigner x p = (mixW (x,p) : ℂ) :=
  witness_wigner (show 0 < T by norm_num [T]) le_rfl
    (show 0 < P by norm_num [P]) (by norm_num [P]) shift0 shift0 shift1 shift1 x p

/-- A positive, normalized Wigner density of a finite ensemble on complex L².
    Integrability is part of every HasMoment and of each entropy assertion. -/
theorem simultaneous_violation :
    ∃ (ρ : Ensemble 3) (W : ℝ × ℝ → ℝ),
      IsDensity ρ.op ∧ Module.finrank ℂ (LinearMap.range ρ.op.toLinearMap) = 3 ∧
      (∀ x p : ℝ, ρ.wigner x p = (W (x,p) : ℂ)) ∧
      (∀ z, 0 < W z) ∧ HasMoment W 1 ∧
      HasMoment (fun z => W z * z.1) 0 ∧ HasMoment (fun z => W z * z.2) 0 ∧
      HasMoment (fun z => W z * z.1^2) (b+1) ∧
      HasMoment (fun z => W z * z.2^2) (b+1) ∧
      HasMoment (fun z => W z * (z.1*z.2)) 1 ∧
      HasMoment (fun z => W z * ((z.1^2+z.2^2-1)/2)) (1+3*(1-P)*T) ∧
      EntropyIntegrable W ∧ EntropyIntegrable (posLaw W) ∧ EntropyIntegrable (momLaw W) ∧
      9996593 / 10000000000000 < log (π * exp 1) - entropy W ∧
      2938857323 / 10000000000 < log (π * exp 1) + correction W - entropy (posLaw W) - entropy (momLaw W) := by
  refine ⟨exampleState, mixW, example_density, example_rank, example_wigner, mixW_pos, mixW_mass,
    mixW_x, mixW_p, mixW_xx, mixW_pp, mixW_xp, mixW_energy, ?_⟩
  rw [Real.log_mul Real.pi_pos.ne' (Real.exp_pos _).ne', Real.log_exp]
  exact phase_space_violation

end
end JointEntropy
