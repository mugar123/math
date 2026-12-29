import Conjectures.JointEntropy.MixedSaturation
import Conjectures.JointEntropy.PhysicalTheorems
import Conjectures.JointEntropy.Resolution

/-! The explicit three-column example in the operator conventions of
the general theorems. Also the direct necessity argument via saturation. -/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed

theorem necessary_by_saturation {ρ : StateOp} {E : ℝ}
    (hd : IsDensity ρ) (he : HasEnergy ρ E) (h : simultaneous ρ) :
    covEntry ρ Fock.X Fock.P ≠ 0 ∧
    1/4 < covEntry ρ Fock.X Fock.X * covEntry ρ Fock.P Fock.P -
      covEntry ρ Fock.X Fock.P ^ 2 :=
  ⟨correlation_ne_zero hd he h.2.2, hd.determinant_strict_of_wignerDeficit_pos he h.2.1⟩

theorem example_operator :
    IsDensity exampleState.op ∧ HasEnergy exampleState.op (1+3*(1-P)*T) ∧
    strictThree exampleState.op ∧ entries exampleState.op (b+1) (b+1) 1 ∧
    Mixed.wigner exampleState.op = mixW ∧
    9996593/10000000000000 < wignerDeficit (Mixed.wigner exampleState.op) ∧
    2938857323/10000000000 < measuredDeficit exampleState.op := by
  have he := exampleState.hasEnergy example_density paper_domain
  have hw := exampleState.wigner_eq_real example_density (W := mixW) example_wigner
  have hp : ∀ z, 0 < Mixed.wigner exampleState.op z := hw.symm ▸ mixW_pos
  have h : positive exampleState.op := fun z => (hp z).le
  have hm := example_density.wigner_moments he h
  have hn := example_density.wigner_energy he h
  have hc := example_density.wigner_covariance he h
  have hd := marginal_agrees example_density he h
  rw [hw] at hm hn hc hd
  obtain ⟨_,_,_,h₁,h₂⟩ := phase_space_violation
  have hE := hn.2.symm.trans mixW_energy.2
  refine ⟨example_density, hE ▸ he, ⟨⟨hm.pos.2.symm.trans mixW_x.2,
    hm.mom.2.symm.trans mixW_p.2, example_rank, hp⟩, h, ?_, ?_⟩, ?_, hw, ?_, ?_⟩
  · rw [hw]
    exact lt_trans (by norm_num) h₁
  · rw [hd]
    exact lt_trans (by norm_num) h₂
  · exact ⟨hc.1.symm.trans mix_covariance.1, hc.2.1.symm.trans mix_covariance.2.1,
      hc.2.2.symm.trans mix_covariance.2.2⟩
  · rwa [hw]
  · rwa [hd]

end JointEntropy.Physical
