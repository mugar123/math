import Conjectures.JointEntropy.MixedInformationGaussian

/-!
# The original correction equals Gaussian mutual information

A translated Gaussian matches the first and all second moments. When the
Wigner function is nonnegative, the two log-ratio integrals give the
difference between the two deficits.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy

theorem Information.integrand_shift (w : ℝ × ℝ → ℝ) (d : ℝ × ℝ) :
    informationIntegrand (fun z => w (z-d)) = fun z => informationIntegrand w (z-d) := by
  funext z
  have hx : posLaw (fun z => w (z-d)) z.1 = posLaw w (z.1-d.1) :=
    integral_sub_right_eq_self (fun p => w (z.1-d.1,p)) d.2
  have hp : momLaw (fun z => w (z-d)) z.2 = momLaw w (z.2-d.2) :=
    integral_sub_right_eq_self (fun x => w (x,z.2-d.2)) d.1
  rw [informationIntegrand, informationIntegrand, marginalProduct, marginalProduct, hx, hp]
  rfl

theorem Information.mutual_shift (w : ℝ × ℝ → ℝ) (d : ℝ × ℝ) :
    mutualInformation (fun z => w (z-d)) = mutualInformation w := by
  rw [mutualInformation, integrand_shift, integral_sub_right_eq_self, mutualInformation]

namespace Quantum
open Mixed

/-- The matching classical Gaussian in the original coordinates. -/
def Mixed.matchingGaussian (ρ : H →L[ℂ] H) (z : ℝ × ℝ) : ℝ :=
  Cov.pairGaussian (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
    (covEntry ρ Fock.X Fock.P) (z - (mean ρ Fock.X, mean ρ Fock.P))

namespace IsDensity

variable {ρ : H →L[ℂ] H} {E : ℝ}

theorem matchingGaussian_data (h : IsDensity ρ) (he : HasEnergy ρ E) :
    (∀ z, 0 < matchingGaussian ρ z) ∧
    Cov.Moments (matchingGaussian ρ) (mean ρ Fock.X) (mean ρ Fock.P)
      (moment ρ Fock.X Fock.X).re (moment ρ Fock.P Fock.P).re (moment ρ Fock.X Fock.P).re ∧
    EntropyIntegrable (matchingGaussian ρ) ∧
    entropy (matchingGaussian ρ) = vacEntropy + log (2*√(covEntry ρ Fock.X Fock.X *
      covEntry ρ Fock.P Fock.P - covEntry ρ Fock.X Fock.P ^ 2)) ∧
    HasMoment (informationIntegrand (matchingGaussian ρ))
      (Cov.information (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
        (covEntry ρ Fock.X Fock.P)) := by
  obtain ⟨hx,hp⟩ := h.variance_pos he
  have hd := lt_of_lt_of_le (by norm_num : (0:ℝ) < 1/4) (h.determinant_bound he)
  obtain ⟨hm,hi,ha⟩ := Cov.pairGaussian_data hx hd
  obtain ⟨hg,hb⟩ := Cov.pairGaussian_information hx hp hd
  let d := (mean ρ Fock.X, mean ρ Fock.P)
  refine ⟨fun z => Cov.pairGaussian_pos hd _, ?_, integrable_shift hi d,
    (entropy_shift _ d).trans ha, ?_⟩
  · simpa only [covEntry, d, sq, sub_add_cancel] using! hm.translate d
  · unfold matchingGaussian
    rw [Information.integrand_shift]
    exact HasMoment.translate ⟨hg,hb⟩ d

/-- The two densities have the same means and the same centered
covariance entries, including the sign of the off-diagonal entry. -/
theorem wigner_matchingGaussian (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    (∫ z, matchingGaussian ρ z * z.1) = (∫ z, wigner ρ z * z.1) ∧
    (∫ z, matchingGaussian ρ z * z.2) = (∫ z, wigner ρ z * z.2) ∧
    varianceX (matchingGaussian ρ) = varianceX (wigner ρ) ∧
    varianceP (matchingGaussian ρ) = varianceP (wigner ρ) ∧
    covariance (matchingGaussian ρ) = covariance (wigner ρ) := by
  have g := (h.matchingGaussian_data he).2.1
  have w := h.wigner_moments he hw
  simp only [varianceX, varianceP, covariance, g.pos.2, w.pos.2, g.mom.2, w.mom.2,
    g.xx.2, w.xx.2, g.pp.2, w.pp.2, g.xp.2, w.xp.2, and_self]

theorem matchingGaussian_information (h : IsDensity ρ) (he : HasEnergy ρ E) :
    mutualInformation (matchingGaussian ρ) =
      Cov.information (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
        (covEntry ρ Fock.X Fock.P) :=
  (h.matchingGaussian_data he).2.2.2.2.2

theorem wigner_correction_information (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    correction (wigner ρ) = mutualInformation (matchingGaussian ρ) :=
  (h.wigner_correction he hw).trans (h.matchingGaussian_information he).symm

/-- A direct comparison of both deficits through the classical log-ratio
integrals of the actual phase-space law and its matching Gaussian. -/
theorem wigner_information_balance (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    marginalDeficit (wigner ρ) = wignerDeficit (wigner ρ) +
      mutualInformation (matchingGaussian ρ) - mutualInformation (wigner ρ) := by
  rw [h.wigner_deficit_identity he hw, h.wigner_correction_information he hw]

theorem wigner_measured_information_balance (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    entropy (born ρ positionRep) + entropy (born ρ momentumRep) - correction (wigner ρ) =
      entropy (wigner ρ) + mutualInformation (wigner ρ) -
        mutualInformation (matchingGaussian ρ) := by
  rw [(h.wigner_information he hw).2.2, h.wigner_correction_information he hw]

end IsDensity









end Quantum
end JointEntropy
