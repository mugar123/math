import Conjectures.JointEntropy.MixedWignerEntropy
import Conjectures.JointEntropy.MixedWignerShear
import Conjectures.JointEntropy.CovMoments

/-!
# Mixed Wigner moments

The shear sends the momentum coordinate to the sum of the two original
coordinates. Its raw second moment supplies the mixed term by polarization.
No differentiation of an infinite series of kernels is needed.
-/

open MeasureTheory InnerProductSpace Filter Topology Real
noncomputable section
namespace JointEntropy.Quantum

open Mixed

variable {ρ : H →L[ℂ] H} {E : ℝ}

/-- The momentum second moment after shearing, pulled back to the
original phase-space coordinates. -/
theorem IsExpansion.wigner_sum_square {ι : Type} {u : ι → H} (h : IsExpansion ρ u)
    (he : HasEnergy ρ E) (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * (z.1 + z.2)^2) (shearSecond ρ) := by
  have ht (z) : 0 ≤ wigner (chirped u) z := (h.chirp_wigner he z).symm ▸ hw _
  have hp := (h.chirp_expansion.isDensity.wigner_momentum_moments (h.chirp_energy he) ht).2
  rw [h.chirp_moment he] at hp
  refine (Cov.body_moment zero_lt_one (-1) hp).congr fun z => ?_
  rw [h.chirp_wigner he]
  simp only [Cov.body, inv_one, one_mul, neg_mul, sub_neg_eq_add, add_sub_cancel_right]
  rw [Prod.mk.eta, add_comm]

namespace IsDensity

theorem wigner_cross (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    HasMoment (fun z => wigner ρ z * (z.1*z.2)) (moment ρ Fock.X Fock.P).re := by
  have hh := h.columns_expansion.wigner_sum_square he hw
  have hx := (h.wigner_position_moments he hw).2
  have hp := (h.wigner_momentum_moments he hw).2
  have hs := ((hh.sub hx).sub hp).const_mul (1/2)
  rw [show 1/2 * (shearSecond ρ - (moment ρ Fock.X Fock.X).re -
    (moment ρ Fock.P Fock.P).re) = (moment ρ Fock.X Fock.P).re by unfold shearSecond; ring] at hs
  exact hs.congr fun z => by ring

/-- All six raw moments, with absolute integrability. -/
theorem wigner_moments (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    Cov.Moments (wigner ρ) (mean ρ Fock.X) (mean ρ Fock.P)
      (moment ρ Fock.X Fock.X).re (moment ρ Fock.P Fock.P).re (moment ρ Fock.X Fock.P).re := by
  obtain ⟨hx,hxx⟩ := h.wigner_position_moments he hw
  obtain ⟨hp,hpp⟩ := h.wigner_momentum_moments he hw
  exact ⟨h.wigner_mass he hw, hx, hp, hxx, hpp, h.wigner_cross he hw⟩

/-- The phase-space covariance is the centered symmetrized operator
covariance, with no centering assumption on the state. -/
theorem wigner_covariance (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    varianceX (wigner ρ) = covEntry ρ Fock.X Fock.X ∧
    varianceP (wigner ρ) = covEntry ρ Fock.P Fock.P ∧
    covariance (wigner ρ) = covEntry ρ Fock.X Fock.P := by
  have hm := h.wigner_moments he hw
  rw [varianceX, varianceP, covariance, hm.xx.2, hm.pp.2, hm.xp.2, hm.pos.2, hm.mom.2]
  simp only [covEntry, sq, and_self]

theorem wigner_correction (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hw : ∀ z, 0 ≤ wigner ρ z) :
    correction (wigner ρ) =
      Cov.information (covEntry ρ Fock.X Fock.X) (covEntry ρ Fock.P Fock.P)
        (covEntry ρ Fock.X Fock.P) := by
  obtain ⟨hx,hp,hc⟩ := h.wigner_covariance he hw
  rw [correction, hx, hp, hc, Cov.information]

end IsDensity







end JointEntropy.Quantum
