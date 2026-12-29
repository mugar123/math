import Conjectures.JointEntropy.SymplecticLaws
import Conjectures.JointEntropy.MixedWignerMoments

/-!
Preservation of both deficits under the transformations used to balance
the two variances. The marginal deficit uses the two Born laws, even when
the Wigner distribution changes sign. Its phase-space expression agrees
whenever that distribution is nonnegative.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed
open Fock (X)

variable {a : ℝ} {ρ σ τ : Operator} {E : ℝ}

abbrev bornDeficit (ρ : Operator) : ℝ :=
  vacEntropy + correctionTerm ρ - entropy (born ρ positionRep) - entropy (born ρ momentumRep)

theorem bornDeficit_eq (ρ : Operator) :
    bornDeficit ρ = vacEntropy + correctionTerm ρ - sumEntropy ρ := by
  rw [bornDeficit, sumEntropy, sub_add_eq_sub_sub]

theorem marginal_born (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) : marginalDeficit (wigner ρ) = bornDeficit ρ := by
  rw [marginalDeficit, h.wigner_correction he hw, entropy_congr (h.wigner_position he hw),
    entropy_congr (h.wigner_momentum he)]
  rfl

/-- All conclusions needed when applying a balancing transformation. -/
structure PreservesDeficits (ρ σ : Operator) : Prop where
  density : IsDensity σ
  finite : ∃ E', HasEnergy σ E'
  nonnegative : (∀ z, 0 ≤ wigner ρ z) → ∀ z, 0 ≤ wigner σ z
  positive : (∀ z, 0 < wigner ρ z) → ∀ z, 0 < wigner σ z
  joint : wignerDeficit (wigner σ) = wignerDeficit (wigner ρ)
  sum : sumEntropy σ = sumEntropy ρ
  correction : correctionTerm σ = correctionTerm ρ

namespace PreservesDeficits

theorem trans (h : PreservesDeficits ρ σ) (g : PreservesDeficits σ τ) :
    PreservesDeficits ρ τ where
  density := g.density
  finite := g.finite
  nonnegative := g.nonnegative ∘ h.nonnegative
  positive := g.positive ∘ h.positive
  joint := g.joint.trans h.joint
  sum := g.sum.trans h.sum
  correction := g.correction.trans h.correction

theorem measured (hu : PreservesDeficits ρ σ) : bornDeficit σ = bornDeficit ρ := by
  rw [bornDeficit_eq, bornDeficit_eq, hu.sum, hu.correction]

theorem both (hu : PreservesDeficits ρ σ) :
    wignerDeficit (wigner σ) = wignerDeficit (wigner ρ) ∧ bornDeficit σ = bornDeficit ρ :=
  ⟨hu.joint, hu.measured⟩

theorem phase_space (hu : PreservesDeficits ρ σ) (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    wignerDeficit (wigner σ) = wignerDeficit (wigner ρ) ∧
    marginalDeficit (wigner σ) = marginalDeficit (wigner ρ) := by
  obtain ⟨_,hs⟩ := hu.finite
  rw [marginal_born h he hw, marginal_born hu.density hs (hu.nonnegative hw)]
  exact hu.both

end PreservesDeficits

theorem displacement_deficits (h : IsDensity ρ) (he : HasEnergy ρ E) (q k : ℝ) :
    PreservesDeficits ρ (transport (displacement q k) ρ) := by
  refine ⟨transport_density _ h, ⟨_, Affine.energy (displacement_affine q k) h he⟩,
    ?_, ?_, ?_, displacement_sum h q k, displacement_correction h he q k⟩
  · rw [displacement_wigner h]
    exact fun hw _ => hw _
  · rw [displacement_wigner h]
    exact fun hw _ => hw _
  · rw [wignerDeficit, wignerDeficit, displacement_entropy h]

theorem quarter_deficits (h : IsDensity ρ) (he : HasEnergy ρ E) :
    PreservesDeficits ρ (transport momentumRep ρ) := by
  refine ⟨transport_density _ h, ⟨_, Affine.energy quarter.affine h he⟩, ?_, ?_,
    quarter.deficit_eq h, quarter_sum h, quarter_correction h he⟩
  · rw [quarter.pullback h]
    exact fun hw _ => hw _
  · rw [quarter.pullback h]
    exact fun hw _ => hw _

theorem squeeze_deficits (ha : 0 < a) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    PreservesDeficits ρ (transport (reciprocal ha) ρ) := by
  refine ⟨transport_density _ h, ⟨_, Affine.energy (squeeze ha).affine h he⟩, ?_, ?_,
    (squeeze ha).deficit_eq h, squeeze_sum ha h he, squeeze_correction ha h he⟩
  · rw [(squeeze ha).pullback h]
    exact fun hw _ => hw _
  · rw [(squeeze ha).pullback h]
    exact fun hw _ => hw _

theorem reciprocal_deficits (ha : a ≠ 0) :
    ∃ U, Implements a 0 0 a⁻¹ U ∧ ∀ {ρ E}, IsDensity ρ → HasEnergy ρ E →
      PreservesDeficits ρ (transport U ρ) := by
  rcases ha.lt_or_gt with hn|hp
  · have hs := squeeze (neg_pos.mpr hn)
    refine ⟨(reciprocal (neg_pos.mpr hn)).trans (momentumRep.trans momentumRep),
      by simpa using hs.neg, ?_⟩
    intro ρ E h he
    have hu := squeeze_deficits (neg_pos.mpr hn) h he
    obtain ⟨_, he'⟩ := hu.finite
    have hv := quarter_deficits hu.density he'
    obtain ⟨_, he''⟩ := hv.finite
    rw [← transport_comp, ← transport_comp]
    exact (hu.trans hv).trans (quarter_deficits hv.density he'')
  · exact ⟨_, squeeze hp, fun h he => squeeze_deficits hp h he⟩











end JointEntropy.Symplectic
