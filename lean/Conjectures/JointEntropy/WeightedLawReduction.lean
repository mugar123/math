import Conjectures.JointEntropy.WeightedLaw
import Conjectures.JointEntropy.MixedReduction
import Conjectures.JointEntropy.BBMSplitMixture

/-!
The cited weighted inequality is an explicit hypothesis only in this
alternative deduction. It is used only when 0 < m < 1/2. For m ≥ 1/2
the independently verified mixed-state BBM inequality suffices.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Weighted
open Quantum Quantum.Mixed Symplectic
open Fock (X)

variable {ρ : Operator} {E v c : ℝ}

/-- The specialization of Lian's comparison to three actual measurement
laws on the same state, with the displayed Gaussian reference values. -/
def Comparison (ρ : Operator) (m : ℝ) : Prop :=
  2 * gaussianEntropy (vx (weight m)) + weight m * gaussianEntropy (vu (weight m))
    ≤ entropy (born ρ positionRep) + entropy (born ρ momentumRep) +
      weight m * entropy (thirdLaw ρ)

/-- Only centered, balanced inputs in the active range are required. -/
def SpecializedComparison : Prop :=
  ∀ (ρ : Operator) (E v c : ℝ), IsDensity ρ → HasEnergy ρ E → Balanced ρ v c →
    0 ≤ c → 0 < v-c → v-c < 1/2 → Comparison ρ (v-c)

theorem weighted_reduction (h : IsDensity ρ) (he : HasEnergy ρ E) (hb : Balanced ρ v c)
    (hu : v-c < 1/2) (hc : Comparison ρ (v-c)) :
    vacEntropy + Cov.G (v-c) ≤ entropy (born ρ positionRep) + entropy (born ρ momentumRep) := by
  have hm := ((transport_density thirdRep h).variance_pos
    (Affine.energy third_implements.affine h he)).1
  rw [third_covariance h he hb.xx hb.pp hb.xp] at hm
  exact reduction hm hu _ _ _ hc (third_ceiling h he hb.xx hb.pp hb.xp)

/-- Application to every finite-energy state. Centering, squeezing and
the optional quarter turn are implemented on the given density operator.
No Wigner-positivity assumption enters the implication. -/
theorem revised_of_weighted (comparison : SpecializedComparison)
    (h : IsDensity ρ) (he : HasEnergy ρ E) : Revised ρ := by
  let v := balancedVariance ρ
  let c := |covEntry ρ X Fock.P|
  change vacEntropy + Cov.G (v-c) ≤ sumEntropy ρ
  by_cases hu : v-c < 1/2
  · obtain ⟨U,hd,hb,he'⟩ := balance h he
    have hc : Comparison (transport U ρ) (v-c) :=
      comparison _ _ v c hd.density he' hb (abs_nonneg _) (h.small_pos he) hu
    rw [← hd.sum]
    exact weighted_reduction hd.density he' hb hu hc
  · rw [Cov.G, ite_eq_right hu, add_zero]
    exact BBM.mixed_BBM h he

theorem upper_of_weighted (comparison : SpecializedComparison)
    (h : IsDensity ρ) (he : HasEnergy ρ E) :
    measuredDeficit ρ ≤ Cov.optimum (covEntry ρ X X) (covEntry ρ Fock.P Fock.P)
      (covEntry ρ X Fock.P) :=
  (revised_of_weighted comparison h he).upper





end JointEntropy.Weighted
