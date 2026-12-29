import Conjectures.JointEntropy.MixedWignerKernel
import Conjectures.JointEntropy.MixedWitness

/-! The physical domains of the two simultaneous problems. Photon number
is the spectral expectation. The original correction uses the two Born
laws and the real part of the mixed form. No regularity or truncation
condition is imposed on the input state. -/
open Real MeasureTheory Set Filter Topology
noncomputable section
namespace JointEntropy.Physical
open Quantum Quantum.Mixed

abbrev StateOp := H →L[ℂ] H

def entries (ρ : StateOp) (X Y C : ℝ) : Prop :=
  covEntry ρ Fock.X Fock.X = X ∧ covEntry ρ Fock.P Fock.P = Y ∧
  covEntry ρ Fock.X Fock.P = C

def positive (ρ : StateOp) : Prop := ∀ z, 0 ≤ Mixed.wigner ρ z

def three (ρ : StateOp) : Prop :=
  mean ρ Fock.X = 0 ∧ mean ρ Fock.P = 0 ∧
  Module.finrank ℂ (LinearMap.range ρ.toLinearMap) = 3 ∧ ∀ z, 0 < Mixed.wigner ρ z

def simultaneous (ρ : StateOp) : Prop :=
  positive ρ ∧ 0 < wignerDeficit (Mixed.wigner ρ) ∧ 0 < measuredDeficit ρ

def smaller (ρ : StateOp) : ℝ := min (wignerDeficit (Mixed.wigner ρ)) (measuredDeficit ρ)

/-- The cap in the paper, with no restriction on rank, displacement
or the signs of the two deficits. -/
def capped (E : ℝ) : Set ℝ :=
  {r | ∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ HasEnergy ρ e ∧ e ≤ E ∧ positive ρ ∧
    smaller ρ = r}

def exactThree (E : ℝ) : Set ℝ :=
  {r | ∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ E ∧ three ρ ∧ smaller ρ = r}

def B (E : ℝ) := sSup (capped E)
def B₃ (E : ℝ) := sSup (exactThree E)

def marginalAt (X Y C : ℝ) (restriction : StateOp → Prop) : Set ℝ :=
  {r | ∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ HasEnergy ρ e ∧
    entries ρ X Y C ∧ restriction ρ ∧ measuredDeficit ρ = r}

def marginalEnergy (E : ℝ) (constraint : ℝ → ℝ → Prop)
    (restriction : StateOp → Prop) : Set ℝ :=
  {r | ∃ (ρ : StateOp) (e : ℝ), IsDensity ρ ∧ HasEnergy ρ e ∧
    constraint e E ∧ restriction ρ ∧ measuredDeficit ρ = r}

variable {X Y C E r : ℝ} {u : Ensemble 3} {w : ℝ × ℝ → ℝ}

lemma three.positive {ρ : StateOp} (h : three ρ) : positive ρ :=
  fun z => (h.2.2.2 z).le

theorem of_measured (g : Cov.Measured u w X Y C) (hs : Cov.Strict u w X Y C) :
    three u.op ∧ simultaneous u.op ∧ entries u.op X Y C ∧
    EntropyIntegrable (Mixed.wigner u.op) ∧
    smaller u.op = min (wignerDeficit w) (marginalDeficit w) := by
  have hw := u.wigner_eq_real g.density g.wigner
  have hm := g.mixed_deficit hs.moments
  have h3 : three u.op := ⟨g.centered.1,g.centered.2,g.rank,hw.symm ▸ hs.positive⟩
  refine ⟨h3,⟨h3.positive,?_,?_⟩,g.entries,?_,?_⟩
  · rw [hw]
    exact hs.joint
  · rw [hm]
    exact hs.marginal
  · rw [hw]
    exact hs.jointInt
  · rw [smaller,hw,hm]

theorem exact_subset (E : ℝ) : exactThree E ⊆ capped E := by
  rintro r ⟨ρ,hd,he,h3,h⟩
  exact ⟨ρ,E,hd,he,le_rfl,h3.positive,h⟩

theorem constructed_subset (E : ℝ) : Low.constructed E ⊆ exactThree E := by
  rintro r ⟨u,w,X,Y,C,⟨g⟩,hs,hE,hr⟩
  obtain ⟨h3,_,_,_,hm⟩ := of_measured g hs
  have hEq : (X+Y-1)/2 = E := hs.moments.energy.2.symm.trans hE.2
  exact ⟨u.op,g.density,hEq ▸ g.energy,h3,hm.trans hr⟩

/-- Coexistence at every admissible covariance under the spectral energy
definition, arbitrarily close from below to the candidate supremum. -/
theorem joint_witness (hx : 0 < X) (hc : C ≠ 0) (hd : 1/4 < X*Y-C^2)
    (hr : r < Cov.optimum X Y C) :
    ∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ ((X+Y-1)/2) ∧
      three ρ ∧ simultaneous ρ ∧ entries ρ X Y C ∧ EntropyIntegrable (Mixed.wigner ρ) ∧
      r < measuredDeficit ρ := by
  obtain ⟨v,f,g,hs,he,_,_,_,_,_,hh⟩ := Cov.spectral_witness hx hc hd hr
  obtain ⟨h3,hj,hm,hi,_⟩ := of_measured g hs
  exact ⟨v.op,g.density,he,h3,hj,hm,hi,(max_lt_iff.mp hh).2⟩

theorem energy_witness (hE : 0 < E) (hr : r < Energy.best E) :
    ∃ ρ : StateOp, IsDensity ρ ∧ HasEnergy ρ E ∧ three ρ ∧ simultaneous ρ ∧
      EntropyIntegrable (Mixed.wigner ρ) ∧ r < measuredDeficit ρ := by
  obtain ⟨v,f,g,hs,_,_,_,_,_,hh⟩ := Energy.marginal_witness hE hr
  obtain ⟨h3,hj,_,hi,_⟩ := of_measured g hs
  have he := g.energy
  rw [show (1/2+E+(1/2+E)-1)/2 = E by ring] at he
  rw [← g.mixed_deficit hs.moments] at hh
  exact ⟨v.op,g.density,he,h3,hj,hi,(max_lt_iff.mp hh).2⟩

theorem exact_positive (hE : 0 < E) : ∃ r ∈ exactThree E, 0 < r := by
  obtain ⟨ρ,hd,he,h3,hj,_,_⟩ := energy_witness hE (Energy.best_positive hE)
  exact ⟨_, ⟨ρ,hd,he,h3,rfl⟩,lt_min hj.2.1 hj.2.2⟩

theorem joint_lower (hr : r < 8/(3*√3)) :
    ∀ᶠ E : ℝ in 𝓝[>] 0, ∃ z ∈ exactThree E, r * (E * √E) < z := by
  filter_upwards [Low.sharp_witness hr] with E h
  obtain ⟨u,w,g,hs,he,_,_,hw,hp,_⟩ := h
  exact ⟨_,constructed_subset E ⟨u,w,_,_,_,⟨g⟩,hs,he,rfl⟩,lt_min hw hp⟩

end JointEntropy.Physical
