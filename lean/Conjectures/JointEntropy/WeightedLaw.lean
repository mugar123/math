import Conjectures.JointEntropy.Weighted
import Conjectures.JointEntropy.SymplecticBalance
import Conjectures.JointEntropy.BarrierFisher

/-!
The third quadrature in the weighted comparison is the actual measurement
of (X−P)/√2 on a density operator. The rotation works on the full joint
quadrature domain. Its moments, finiteness of entropy and Gaussian ceiling
do not assume any weighted entropy inequality.
-/

open Real MeasureTheory
noncomputable section
namespace JointEntropy.Weighted
open Quantum Quantum.Mixed Symplectic
open Fock (X)

private theorem third_det :
    (1/√2)*(1/√2) - (-1/√2)*(1/√2) = 1 := by
  have hh : √2 ^ 2 = (2:ℝ) := sq_sqrt (by norm_num)
  field_simp
  linarith

/-- A fixed unitary rotation with first row (1,−1)/√2. -/
def thirdRep : UnitaryMap := Classical.choose (implementation third_det)

theorem third_implements :
    Implements (1/√2) (-1/√2) (1/√2) (1/√2) thirdRep :=
  Classical.choose_spec (implementation third_det)

/-- U on the common finite-energy domain. -/
def third (f : H) := ((↑(1/√2 : ℝ)):ℂ) • (X f - Fock.P f)

theorem third_diagonal : Diagonalizes thirdRep third := by
  intro f hf
  have he : third f = row (1/√2) (-1/√2) (X f) (Fock.P f) := by
    rw [third, row, smul_sub, neg_div, Complex.ofReal_neg, neg_smul, sub_eq_add_neg]
  rw [he]
  exact (third_implements.graph hf.graph).position

def thirdLaw (ρ : Operator) := born ρ thirdRep

variable {ρ : Operator} {E v c : ℝ}

theorem third_law (h : IsDensity ρ) :
    thirdLaw ρ =ᵐ[volume] born (transport thirdRep ρ) positionRep :=
  ((transport_expansion thirdRep h.columns_expansion).born_eq positionRep).symm

theorem third_probability (h : IsDensity ρ) :
    (∀ x, 0 ≤ thirdLaw ρ x) ∧ Integrable (thirdLaw ρ) ∧ (∫ x, thirdLaw ρ x) = 1 :=
  ⟨IsDensity.born_nonneg ρ _, h.born_integrable _, h.born_mass _⟩

theorem third_entropy_integrable (h : IsDensity ρ) (he : HasEnergy ρ E) :
    EntropyIntegrable (thirdLaw ρ) := by
  have hi := ((transport_density thirdRep h).finite_entropies
    (Affine.energy third_implements.affine h he)).1
  apply hi.congr
  filter_upwards [third_law h] with x hx
  rw [hx]

private theorem raw_transfer {f g : ℝ → ℝ} (h : f =ᵐ[volume] g) {n : ℕ} {a : ℝ}
    (hg : HasRaw g n a) : HasRaw f n a :=
  ⟨hg.1.congr (h.symm.mul Filter.EventuallyEq.rfl),
    (integral_congr_ae (h.mul Filter.EventuallyEq.rfl)).trans hg.2⟩

theorem third_moments (h : IsDensity ρ) (he : HasEnergy ρ E) :
    HasRaw (thirdLaw ρ) 1 (mean (transport thirdRep ρ) X) ∧
    HasRaw (thirdLaw ρ) 2 (moment (transport thirdRep ρ) X X).re := by
  obtain ⟨hx,hxx⟩ := (transport_density thirdRep h).position_moments
    (Affine.energy third_implements.affine h he)
  exact ⟨raw_transfer (third_law h) hx, raw_transfer (third_law h) hxx⟩

theorem third_centered (h : IsDensity ρ) (he : HasEnergy ρ E) (hb : Balanced ρ v c) :
    HasRaw (thirdLaw ρ) 1 0 := by
  have hx := (Affine.means third_implements.affine h he).1
  simpa only [hx, first, hb.mx, hb.mp, mul_zero, add_zero] using (third_moments h he).1

theorem third_covariance (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hx : covEntry ρ X X = v) (hp : covEntry ρ Fock.P Fock.P = v)
    (hc : covEntry ρ X Fock.P = c) :
    covEntry (transport thirdRep ρ) X X = v-c := by
  rw [(Affine.entries third_implements.affine h he).1, entry, hx, hp, hc]
  linarith only [third_variance v c]

theorem third_law_variance (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hx : covEntry ρ X X = v) (hp : covEntry ρ Fock.P Fock.P = v)
    (hc : covEntry ρ X Fock.P = c) :
    raw (thirdLaw ρ) 2 - (raw (thirdLaw ρ) 1)^2 = v-c := by
  obtain ⟨h₁,h₂⟩ := third_moments h he
  rw [h₂.2, h₁.2, sq, ← covEntry]
  exact third_covariance h he hx hp hc

theorem balanced_third (h : IsDensity ρ) (he : HasEnergy ρ E) (hb : Balanced ρ v c) :
    HasRaw (thirdLaw ρ) 1 0 ∧ HasRaw (thirdLaw ρ) 2 (v-c) := by
  have hz := third_centered h he hb
  have hv := third_law_variance h he hb.xx hb.pp hb.xp
  rw [hz.2, zero_pow (by decide : 2 ≠ 0), sub_zero] at hv
  exact ⟨hz, (third_moments h he).2.1, hv⟩

/-- The measured Gaussian ceiling with variance in place of raw second
moment. Centering is a unitary displacement and preserves entropy. -/
theorem position_ceiling (h : IsDensity ρ) (he : HasEnergy ρ E) :
    entropy (born ρ positionRep) ≤ gaussianEntropy (covEntry ρ X X) := by
  let D := displacement (-mean ρ X) (-mean ρ Fock.P)
  have hd := transport_density D h
  have he' : HasEnergy (transport D ρ) _ :=
    Affine.energy (displacement_affine (-mean ρ X) (-mean ρ Fock.P)) h he
  have hz : mean (transport D ρ) X = 0 := (center h he).1
  have hc : covEntry (transport D ρ) X X = covEntry ρ X X :=
    congrArg (fun A : Mat => A 0 0) (displacement_gamma h he (-mean ρ X) (-mean ρ Fock.P))
  rw [covEntry, hz, zero_mul, sub_zero] at hc
  have hr := (hd.position_moments he').2
  have hh : entropy (born (transport D ρ) positionRep) = entropy (born ρ positionRep) := by
    unfold D
    rw [entropy_congr (displacement_laws h _ _).1, entropy_shift]
  rw [← hh]
  have hv := (h.variance_pos he).1
  refine Barrier.gaussian_ceiling (s := 2*covEntry ρ X X) (by positivity)
    (ae_of_all _ (IsDensity.born_nonneg _ _)) (hd.born_integrable _) (hd.born_mass _)
    hr.1 ?_ (hd.finite_entropies he').1
  change raw _ 2 ≤ _
  rw [hr.2, hc]
  linarith

theorem third_ceiling (h : IsDensity ρ) (he : HasEnergy ρ E)
    (hx : covEntry ρ X X = v) (hp : covEntry ρ Fock.P Fock.P = v)
    (hc : covEntry ρ X Fock.P = c) :
    entropy (thirdLaw ρ) ≤ gaussianEntropy (v-c) := by
  rw [entropy_congr (third_law h), ← third_covariance h he hx hp hc]
  exact position_ceiling (transport_density _ h) (Affine.energy third_implements.affine h he)


















end JointEntropy.Weighted
