import Conjectures.JointEntropy.Physical
import Conjectures.JointEntropy.MixedWignerMoments
import Conjectures.JointEntropy.BBMSplitMixture

/-! Comparison with the phase-space definitions, unconditional bounds
on the two physical suprema and the sharp joint lower rates. -/

open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed

variable {ρ : StateOp} {E : ℝ}

/-- On every nonnegative Wigner law in the energy domain, the two
definitions of the marginal deficit agree, including for displaced states. -/
theorem marginal_agrees (hd : IsDensity ρ) (he : HasEnergy ρ E) (hw : positive ρ) :
    measuredDeficit ρ = marginalDeficit (Mixed.wigner ρ) := by
  obtain ⟨_, hx, hp⟩ := hd.wigner_laws he hw
  rw [marginalDeficit, hd.wigner_correction he hw, entropy_of_ae_eq hx,
    entropy_of_ae_eq hp, measuredDeficit]

theorem correlation_ne_zero (hd : IsDensity ρ) (he : HasEnergy ρ E)
    (h : 0 < measuredDeficit ρ) : covEntry ρ Fock.X Fock.P ≠ 0 := by
  intro hc
  obtain ⟨hx,hp⟩ := hd.variance_pos he
  rw [measuredDeficit, Cov.information, hc, zero_pow (by decide : (2 : ℕ) ≠ 0),
    sub_zero, div_self (mul_pos hx hp).ne', log_one] at h
  linarith only [BBM.mixed_BBM hd he,h]

theorem capped_le_one (E : ℝ) : (1 : ℝ) ∈ upperBounds (capped E) := by
  rintro _ ⟨ρ,e,hd,he,_,hw,rfl⟩
  apply le_trans (min_le_left _ _)
  rw [wignerDeficit, vacEntropy]
  linarith only [(hd.wigner_entropy he hw).2.1]

theorem capped_bounded (E : ℝ) : BddAbove (capped E) := ⟨1,capped_le_one E⟩

theorem exact_bounded (E : ℝ) : BddAbove (exactThree E) :=
  (capped_bounded E).mono (exact_subset E)

theorem B₃_pos (hE : 0 < E) : 0 < B₃ E := by
  obtain ⟨r,hr,hp⟩ := exact_positive hE
  exact hp.trans_le (le_csSup (exact_bounded E) hr)

theorem B₃_le_B (hE : 0 < E) : B₃ E ≤ B E := by
  obtain ⟨r,hr,_⟩ := exact_positive hE
  exact csSup_le_csSup (capped_bounded E) ⟨r,hr⟩ (exact_subset E)

theorem B_pos (hE : 0 < E) : 0 < B E := (B₃_pos hE).trans_le (B₃_le_B hE)

theorem B_le_one (hE : 0 < E) : B E ≤ 1 := by
  obtain ⟨r,hr,_⟩ := exact_positive hE
  exact csSup_le ⟨r, exact_subset E hr⟩ (capped_le_one E)

theorem both_lower {r : ℝ} (hr : r < 8/(3*√3)) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, r < B₃ E / (E*√E) ∧ r < B E / (E*√E) := by
  filter_upwards [self_mem_nhdsWithin, joint_lower hr] with E hE h
  change 0 < E at hE
  obtain ⟨z,hz,hrz⟩ := h
  have hd : 0 < E * √E := by positivity
  have hl : r * (E*√E) < B₃ E := hrz.trans_le (le_csSup (exact_bounded E) hz)
  exact ⟨(lt_div_iff₀ hd).mpr hl, (lt_div_iff₀ hd).mpr (hl.trans_le (B₃_le_B hE))⟩

end JointEntropy.Physical
