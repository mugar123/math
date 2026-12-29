import Conjectures.JointEntropy.PathRevised
import Conjectures.JointEntropy.PhysicalUpper
import Conjectures.JointEntropy.PhysicalBounds
import Conjectures.JointEntropy.EnergyFormula

/-! The two joint entropy theorems on density operators. The two strict
inequalities use the same state. The energy is the spectral expectation
of the photon number. -/
open Real MeasureTheory Set Filter Topology Asymptotics
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed

variable {X Y C E : ℝ}

def strictThree (ρ : StateOp) : Prop := three ρ ∧ simultaneous ρ

/-- Positive definiteness is included in the conclusion so that the
proposed entries can be arbitrary real numbers. -/
theorem joint_region :
    (∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ HasEnergy ρ e ∧ entries ρ X Y C ∧
      simultaneous ρ) ↔ 0 < X ∧ C ≠ 0 ∧ 1/4 < X*Y-C^2 := by
  constructor
  · intro h
    obtain ⟨ρ, e, hd, he, hg, hj⟩ := h
    have hx : 0 < X := (hd.variance_pos he).1.trans_eq hg.1
    exact ⟨hx, (joint_iff Path.smooth_revised hx).mp ⟨ρ,e,hd,he,hg,hj⟩⟩
  · exact fun h => (joint_iff Path.smooth_revised h.1).mpr h.2

theorem joint_region_three :
    (∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ ((X+Y-1)/2) ∧ entries ρ X Y C ∧
      strictThree ρ) ↔ 0 < X ∧ C ≠ 0 ∧ 1/4 < X*Y-C^2 := by
  constructor
  · rintro ⟨ρ,hd,he,hg,_,hj⟩
    exact joint_region.mp ⟨ρ,_,hd,he,hg,hj⟩
  · rintro ⟨hx,hc,hd⟩
    obtain ⟨ρ,hρ,he,h3,hj,hg,_,_⟩ := joint_witness hx hc hd (Cov.optimum_pos hc hd)
    exact ⟨ρ,hρ,he,hg,h3,hj⟩

theorem sharp_covariance (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2) :
    sSup (marginalAt X Y C simultaneous) = Cov.optimum X Y C ∧
    sSup (marginalAt X Y C strictThree) = Cov.optimum X Y C := by
  obtain ⟨ρ,hρ,he,h3,hj,hg,_,_⟩ := joint_witness hx hc hd (Cov.optimum_pos hc hd)
  exact ⟨covariance_sup Path.smooth_revised hx hc hd,
    (covariance_lub Path.smooth_revised hx hc hd (R := strictThree)
      (fun _ a b => ⟨a,b⟩)).csSup_eq ⟨_,ρ,_,hρ,he,hg,⟨h3,hj⟩,rfl⟩⟩

theorem joint_every_energy (hE : 0 < E) :
    ∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ E ∧ strictThree ρ := by
  obtain ⟨ρ,hρ,he,h3,hj,_,_⟩ := energy_witness hE (Energy.best_positive hE)
  exact ⟨ρ,hρ,he,h3,hj⟩

theorem sharp_energy (hE : 0 < E) :
    sSup (marginalEnergy E Eq simultaneous) = Energy.best E ∧
    sSup (marginalEnergy E (· ≤ ·) simultaneous) = Energy.best E ∧
    sSup (marginalEnergy E Eq strictThree) = Energy.best E ∧
    sSup (marginalEnergy E (· ≤ ·) strictThree) = Energy.best E := by
  obtain ⟨ρ,hρ,he,h3⟩ := joint_every_energy hE
  have h := energy_sup Path.smooth_revised hE
  have hi : IncludesThree strictThree := fun _ a b => ⟨a,b⟩
  exact ⟨h.1, h.2, (energy_lub Path.smooth_revised hE (S := Eq) rfl
      (fun _ e => e.le) hi).csSup_eq ⟨_,ρ,E,hρ,he,rfl,h3,rfl⟩,
    (energy_lub Path.smooth_revised hE (S := (· ≤ ·)) le_rfl
      (fun _ e => e) hi).csSup_eq ⟨_,ρ,E,hρ,he,le_rfl,h3,rfl⟩⟩

/-- Exact leading coefficient for both the unrestricted cap and the
centered rank-three class at the prescribed energy. -/
theorem sharp_joint_rates :
    Tendsto (fun x => B x / (x*√x)) (𝓝[>] 0) (𝓝 (8/(3*√3))) ∧
    Tendsto (fun x => B₃ x / (x*√x)) (𝓝[>] 0) (𝓝 (8/(3*√3))) :=
  both_limits Path.smooth_revised

theorem sharp_joint_low_energy :
    B ~[𝓝[>] 0] (fun E : ℝ => (8/(3*√3))*E^(3/2:ℝ)) ∧
    B₃ ~[𝓝[>] 0] (fun E : ℝ => (8/(3*√3))*E^(3/2:ℝ)) :=
  ⟨Energy.rate_equivalent sharp_joint_rates.1, Energy.rate_equivalent sharp_joint_rates.2⟩

end JointEntropy.Physical
