import Conjectures.JointEntropy.PathUnitaryFourier
import Mathlib.Tactic.Module

/-!
The hyperbolic evolution on Schwartz space is a rotation through π/4,
a real dilation in the rotated coordinate, and the inverse rotation.
This module constructs its extension to the whole Hilbert space and
computes its exact action on the two quadratures.
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open Complex (I)
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum Quantum.Mixed Cov

/-- Fixed change of coordinates to Q = (X+P)/√2, K = (P-X)/√2. -/
def turn : S ≃L[ℂ] S :=
  (tri one_pos 1).trans (physical.trans (tri (by positivity : 0 < √2) (√2)⁻¹))

def turnH : H ≃ₗᵢ[ℂ] H :=
  (triangularUnitary one_pos 1).trans
    (momentumRep.trans (triangularUnitary (by positivity : 0 < √2) (√2)⁻¹))

theorem turn_toLp (f : S) : (turn f).toLp 2 = turnH (f.toLp 2) := by
  simp only [turn, turnH, ContinuousLinearEquiv.trans_apply, LinearIsometryEquiv.trans_apply,
    tri_toLp, physical_toLp]

theorem turn_symm_toLp (f : S) : (turn.symm f).toLp 2 = turnH.symm (f.toLp 2) := by
  apply turnH.injective
  rw [← turn_toLp, ContinuousLinearEquiv.apply_symm_apply, LinearIsometryEquiv.apply_symm_apply]

private lemma sqrt_two_split : (↑(√2) : ℂ) = ↑((√2)⁻¹) + (↑((√2)⁻¹) : ℂ) := by
  rw [← Complex.ofReal_add]
  congr 1
  field_simp
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

theorem X_turn (f : S) : X (turn f) = turn ((↑((√2)⁻¹) : ℂ) • (X f + P f)) := by
  simp only [turn, ContinuousLinearEquiv.trans_apply, X_tri, X_physical, P_tri,
    Complex.ofReal_one, one_smul, map_smul, map_add]

theorem P_turn (f : S) : P (turn f) = turn ((↑((√2)⁻¹) : ℂ) • (P f - X f)) := by
  simp only [turn, ContinuousLinearEquiv.trans_apply, P_tri, X_physical, P_physical, X_tri, inv_one,
    Complex.ofReal_one, one_smul, map_smul, map_add, map_sub, map_neg]
  rw [sqrt_two_split]
  module

/-- Dilation of Q by exp r and K by exp (−r). -/
def dilation (r : ℝ) : S ≃L[ℂ] S := tri (exp_pos (-r)) 0

theorem dilation_apply (r : ℝ) (f : S) (x : ℝ) :
    dilation r f x = (↑(√(exp (-r))) : ℂ) * f (exp (-r)*x) := by
  simp [dilation, tri_apply, triangularAction, phase]

theorem dilation_add (r s : ℝ) (f : S) :
    dilation (r+s) f = dilation r (dilation s f) := by
  ext x
  rw [dilation_apply, dilation_apply, dilation_apply, neg_add, Real.exp_add,
    Real.sqrt_mul (exp_pos _).le, Complex.ofReal_mul, mul_assoc, mul_assoc,
    mul_left_comm (exp (-r))]

theorem dilation_zero (f : S) : dilation 0 f = f := by
  ext x
  simp [dilation_apply]

theorem X_dilation (r : ℝ) (f : S) :
    X (dilation r f) = dilation r ((exp r : ℂ) • X f) := by
  rw [dilation, X_tri, show (exp (-r))⁻¹ = exp r by rw [Real.exp_neg, inv_inv]]

theorem P_dilation (r : ℝ) (f : S) :
    P (dilation r f) = dilation r ((exp (-r) : ℂ) • P f) := by
  rw [dilation, P_tri, Complex.ofReal_zero, zero_smul, zero_add]

/-- Evolution for time r under the inverted harmonic oscillator. -/
def evol (r : ℝ) : S ≃L[ℂ] S := turn.trans ((dilation r).trans turn.symm)

/-- Unitary on the whole Hilbert space extending the Schwartz evolution. -/
def evolH (r : ℝ) : H ≃ₗᵢ[ℂ] H :=
  turnH.trans ((triangularUnitary (exp_pos (-r)) 0).trans turnH.symm)

theorem evol_toLp (r : ℝ) (f : S) : (evol r f).toLp 2 = evolH r (f.toLp 2) := by
  simp only [evol, evolH, dilation, ContinuousLinearEquiv.trans_apply,
    LinearIsometryEquiv.trans_apply, turn_symm_toLp, tri_toLp, turn_toLp]

theorem evol_inner (r : ℝ) (f g : S) :
    ⟪(evol r f).toLp 2,(evol r g).toLp 2⟫_ℂ = ⟪f.toLp 2,g.toLp 2⟫_ℂ := by
  rw [evol_toLp, evol_toLp, LinearIsometryEquiv.inner_map_map]

theorem turn_evol (r : ℝ) (f : S) : turn (evol r f) = dilation r (turn f) := by
  simp only [evol, ContinuousLinearEquiv.trans_apply, ContinuousLinearEquiv.apply_symm_apply]

theorem evol_zero (f : S) : evol 0 f = f := by
  apply turn.injective
  rw [turn_evol, dilation_zero]

theorem evol_add (r s : ℝ) (f : S) : evol (r+s) f = evol r (evol s f) := by
  apply turn.injective
  rw [turn_evol, turn_evol, turn_evol, dilation_add]

theorem evol_symm (r : ℝ) (f : S) : (evol r).symm f = evol (-r) f := by
  apply (evol r).injective
  rw [ContinuousLinearEquiv.apply_symm_apply, ← evol_add, add_neg_cancel, evol_zero]

theorem add_evol (r : ℝ) (f : S) :
    X (evol r f) + P (evol r f) = evol r ((exp r : ℂ) • (X f + P f)) := by
  apply smul_right_injective S (Complex.ofReal_ne_zero.mpr (by positivity : ((√2)⁻¹ : ℝ) ≠ 0))
  apply turn.injective
  rw [← X_turn, turn_evol, X_dilation, X_turn, map_smul turn _ (evol r _), turn_evol]
  simp only [map_smul]
  module

theorem sub_evol (r : ℝ) (f : S) :
    P (evol r f) - X (evol r f) = evol r ((exp (-r) : ℂ) • (P f - X f)) := by
  apply smul_right_injective S (Complex.ofReal_ne_zero.mpr (by positivity : ((√2)⁻¹ : ℝ) ≠ 0))
  apply turn.injective
  rw [← P_turn, turn_evol, P_dilation, P_turn, map_smul turn _ (evol r _), turn_evol]
  simp only [map_smul]
  module

theorem X_evol (r : ℝ) (f : S) :
    X (evol r f) = evol r ((cosh r : ℂ) • X f + (sinh r : ℂ) • P f) := by
  calc
    _ = (1/2:ℂ) • ((X (evol r f) + P (evol r f)) - (P (evol r f) - X (evol r f))) := by
      module
    _ = _ := by
      rw [add_evol, sub_evol, Real.cosh_eq, Real.sinh_eq]
      simp only [map_add, map_sub, map_smul, Complex.ofReal_add, Complex.ofReal_div,
        Complex.ofReal_sub, Complex.ofReal_ofNat]
      module

theorem P_evol (r : ℝ) (f : S) :
    P (evol r f) = evol r ((sinh r : ℂ) • X f + (cosh r : ℂ) • P f) := by
  calc
    _ = (1/2:ℂ) • ((X (evol r f) + P (evol r f)) + (P (evol r f) - X (evol r f))) := by
      module
    _ = _ := by
      rw [add_evol, sub_evol, Real.cosh_eq, Real.sinh_eq]
      simp only [map_add, map_sub, map_smul, Complex.ofReal_add, Complex.ofReal_div,
        Complex.ofReal_sub, Complex.ofReal_ofNat]
      module











end JointEntropy.Path
