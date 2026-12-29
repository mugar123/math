import Conjectures.JointEntropy.SymplecticForms

/-!
The centered covariance transforms as SγSᵀ. This formula applies to
arbitrary finite-energy states, including states with a signed Wigner
function. Reciprocal scalings, quarter turns, and displacements preserve
both the product of the diagonal entries and the squared cross entry.
-/

open Real MeasureTheory
open scoped Matrix
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed Cov
open Fock (X)

variable {a b c d q k : ℝ} {U : UnitaryMap} {ρ : Operator} {E : ℝ}

def gamma (ρ : Operator) : Mat :=
  !![covEntry ρ X X, covEntry ρ X Fock.P; covEntry ρ X Fock.P, covEntry ρ Fock.P Fock.P]

theorem gamma_det (ρ : Operator) :
    (gamma ρ).det = covEntry ρ X X * covEntry ρ Fock.P Fock.P - (covEntry ρ X Fock.P)^2 := by
  rw [gamma, Matrix.det_fin_two_of, sq]

theorem Affine.gamma_eq {A : Mat} (hu : Affine (A 0 0) (A 0 1) (A 1 0) (A 1 1) q k U)
    (h : IsDensity ρ) (he : HasEnergy ρ E) :
    gamma (transport U ρ) = A * gamma ρ * Aᵀ := by
  obtain ⟨hx,hp,hc⟩ := hu.entries h he
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [gamma, Matrix.mul_apply, Fin.sum_univ_two, hx, hp, hc, entry] <;> ring

theorem Implements.gamma_det_eq (hu : Implements a b c d U)
    (h : IsDensity ρ) (he : HasEnergy ρ E) :
    (gamma (transport U ρ)).det = (gamma ρ).det := by
  rw [Affine.gamma_eq (A := !![a,b;c,d]) hu.affine h he, Matrix.det_mul, Matrix.det_mul,
    Matrix.det_transpose, Matrix.det_fin_two_of, hu.det, one_mul, mul_one]

theorem displacement_gamma (h : IsDensity ρ) (he : HasEnergy ρ E) (q k : ℝ) :
    gamma (transport (displacement q k) ρ) = gamma ρ := by
  rw [Affine.gamma_eq (A := 1) (displacement_affine q k) h he, Matrix.transpose_one, one_mul, mul_one]

theorem center (h : IsDensity ρ) (he : HasEnergy ρ E) :
    let σ := transport (displacement (-mean ρ X) (-mean ρ Fock.P)) ρ
    mean σ X = 0 ∧ mean σ Fock.P = 0 ∧ gamma σ = gamma ρ := by
  dsimp only
  obtain ⟨hx,hp⟩ := Affine.means (displacement_affine (-mean ρ X) (-mean ρ Fock.P)) h he
  simp [hx, hp, first, displacement_gamma h he]

/-- The state-space unitary for X ↦ aX, P ↦ P/a, with a positive. -/
def reciprocal (ha : 0 < a) : UnitaryMap := triangularUnitary (inv_pos.mpr ha) 0

theorem squeeze (ha : 0 < a) : Implements a 0 0 a⁻¹ (reciprocal ha) := by
  simpa only [inv_inv, reciprocal] using triangular (inv_pos.mpr ha) 0

theorem squeeze_entries (ha : 0 < a) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    let σ := transport (reciprocal ha) ρ
    covEntry σ X X = a^2*covEntry ρ X X ∧
    covEntry σ Fock.P Fock.P = (a⁻¹)^2*covEntry ρ Fock.P Fock.P ∧
    covEntry σ X Fock.P = covEntry ρ X Fock.P := by
  simpa [entry, sq, ha.ne'] using Affine.entries (squeeze ha).affine h he

theorem quarter_entries (h : IsDensity ρ) (he : HasEnergy ρ E) :
    let σ := transport momentumRep ρ
    covEntry σ X X = covEntry ρ Fock.P Fock.P ∧
    covEntry σ Fock.P Fock.P = covEntry ρ X X ∧
    covEntry σ X Fock.P = -covEntry ρ X Fock.P := by
  simpa [entry] using Affine.entries quarter.affine h he

def correctionTerm (ρ : Operator) :=
  information (covEntry ρ X X) (covEntry ρ Fock.P Fock.P) (covEntry ρ X Fock.P)

theorem displacement_correction (h : IsDensity ρ) (he : HasEnergy ρ E) (q k : ℝ) :
    correctionTerm (transport (displacement q k) ρ) = correctionTerm ρ := by
  obtain ⟨hx,hp,hc⟩ := Affine.entries (displacement_affine q k) h he
  simp [correctionTerm, hx, hp, hc, entry]

theorem squeeze_correction (ha : 0 < a) (h : IsDensity ρ) (he : HasEnergy ρ E) :
    correctionTerm (transport (reciprocal ha) ρ) = correctionTerm ρ := by
  obtain ⟨hx,hp,hc⟩ := squeeze_entries ha h he
  unfold correctionTerm information
  rw [hx, hp, hc, mul_mul_mul_comm, ← mul_pow, mul_inv_cancel₀ ha.ne', one_pow, one_mul]

theorem quarter_correction (h : IsDensity ρ) (he : HasEnergy ρ E) :
    correctionTerm (transport momentumRep ρ) = correctionTerm ρ := by
  obtain ⟨hx,hp,hc⟩ := quarter_entries h he
  unfold correctionTerm information
  rw [hx, hp, hc, neg_sq, mul_comm (covEntry ρ Fock.P Fock.P)]













end JointEntropy.Symplectic
