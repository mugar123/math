import Conjectures.JointEntropy.HighAngular
import Conjectures.JointEntropy.HighPositive

/-! Polynomials in the squared radius have integrable Cartesian moments
of all orders. Their odd moments vanish, and the coordinate swap preserves
the moment table. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

inductive RadPoly : (ℝ → ℝ) → Prop
  | const (a : ℝ) : RadPoly (fun _ => a)
  | add {f g : ℝ → ℝ} : RadPoly f → RadPoly g → RadPoly (fun r => f r + g r)
  | scale {f : ℝ → ℝ} (a : ℝ) : RadPoly f → RadPoly (fun r => a * f r)
  | shift {f : ℝ → ℝ} : RadPoly f → RadPoly (fun r => r * f r)

namespace RadPoly

variable {f g : ℝ → ℝ}

theorem sub (hf : RadPoly f) (hg : RadPoly g) : RadPoly (fun r => f r - g r) := by
  simpa only [neg_one_mul, sub_eq_add_neg] using hf.add (hg.scale (-1))

theorem mul (hf : RadPoly f) (hg : RadPoly g) : RadPoly (fun r => f r * g r) := by
  induction hf with
  | const a => exact hg.scale a
  | add _ _ h h' => simpa only [add_mul] using h.add h'
  | scale a _ h => simpa only [mul_assoc] using h.scale a
  | shift _ h => simpa only [mul_assoc] using h.shift

lemma gm_odd (k : ℕ) : gm (2*k+1) = 0 := by
  induction k with
  | zero => simp [gm]
  | succ k ih => rw [show 2*(k+1)+1 = (2*k+1)+2 by omega, gm, ih, mul_zero]

theorem table (hf : RadPoly f) :
    ∃ U : ℕ → ℕ → ℝ,
      (∀ i j, HasMoment (fun z => gauss z * f (R z) * (z.1^i*z.2^j)) (U i j)) ∧
      (∀ i j, U i j = U j i) ∧ (∀ i j, U (2*i+1) j = 0) := by
  induction hf with
  | const a =>
    refine ⟨fun i j => a*(gm i * gm j),?_,fun i j => by ring,fun i j => by simp [gm_odd]⟩
    intro i j
    have hh : HasMoment (fun z => gauss z * (z.1^i*z.2^j)) (gm i * gm j) :=
      ⟨gauss_monomial_integrable i j,gauss_monomial_integral i j⟩
    exact (hh.const_mul _).congr fun z => by ring
  | add _ _ h h' =>
    obtain ⟨u,hu,hs,hz⟩ := h
    obtain ⟨v,hv,ht,hy⟩ := h'
    refine ⟨fun i j => u i j + v i j,?_,fun i j => by dsimp only; rw [hs i j,ht i j],
      fun i j => by dsimp only; rw [hz,hy,zero_add]⟩
    exact fun i j => ((hu i j).add (hv i j)).congr fun z => by ring
  | scale a _ h =>
    obtain ⟨u,hu,hs,hz⟩ := h
    refine ⟨fun i j => a*u i j,?_,fun i j => by dsimp only; rw [hs i j],fun i j => by dsimp only; rw [hz,mul_zero]⟩
    exact fun i j => ((hu i j).const_mul a).congr fun z => by ring
  | shift _ h =>
    obtain ⟨u,hu,hs,hz⟩ := h
    refine ⟨fun i j => u (i+2) j + u i (j+2),?_,?_,?_⟩
    · exact fun i j => ((hu (i+2) j).add (hu i (j+2))).congr fun z => by unfold R; ring
    · intro i j
      dsimp only
      rw [hs (i+2) j, hs i (j+2),add_comm]
    · intro i j
      dsimp only
      rw [show 2*i+1+2 = 2*(i+1)+1 by omega,hz,hz,zero_add]

theorem integral (hf : RadPoly f) :
    Integrable (fun z => gauss z * f (R z)) := by
  obtain ⟨u,hu,_,_⟩ := hf.table
  simpa using (hu 0 0).1

theorem integral_sq (hf : RadPoly f) :
    Integrable (fun z => gauss z * f (R z)^2) := by
  simpa only [sq] using (hf.mul hf).integral

theorem cartesian (hf : RadPoly f) {b : ℝ}
    (hr : HasMoment (fun z => gauss z * f (R z) * R z) b) :
    HasMoment (fun z => gauss z * f (R z) * z.1) 0 ∧
    HasMoment (fun z => gauss z * f (R z) * z.2) 0 ∧
    HasMoment (fun z => gauss z * f (R z) * z.1^2) (b/2) ∧
    HasMoment (fun z => gauss z * f (R z) * z.2^2) (b/2) ∧
    HasMoment (fun z => gauss z * f (R z) * (z.1*z.2)) 0 := by
  obtain ⟨u,hu,hs,hz⟩ := hf.table
  have he : u 2 0 + u 0 2 = b := by
    have hh := ((hu 2 0).add (hu 0 2)).congr
      (g := fun z => gauss z * f (R z) * R z) (fun z => by unfold R; ring)
    exact hh.2.symm.trans hr.2
  have h₂ : u 2 0 = b/2 := by linarith only [he,hs 0 2]
  have h₀ (j : ℕ) : u 1 j = 0 := hz 0 j
  refine ⟨?_,?_,?_,?_,?_⟩
  · simpa only [pow_one,pow_zero,mul_one,h₀] using hu 1 0
  · simpa only [pow_one,pow_zero,one_mul,hs 0 1,h₀] using hu 0 1
  · simpa only [pow_zero,mul_one,h₂] using hu 2 0
  · simpa only [pow_zero,one_mul,hs 0 2,h₂] using hu 0 2
  · simpa only [pow_one,h₀] using hu 1 1

end RadPoly

theorem diag_poly (n : ℕ) : RadPoly (fun r => diag n (2*r)) := by
  induction n using Nat.twoStepInduction with
  | zero => simpa only [diag_zero] using RadPoly.const 1
  | one =>
    simpa only [diag_one,mul_one] using (((RadPoly.const 1).shift).scale 2).sub (RadPoly.const 1)
  | more n h h' =>
    have hc : 0 < (n:ℝ)+2 := by positivity
    have he : (fun r => diag (n+2) (2*r)) = fun r =>
        ((n:ℝ)+2)⁻¹*((2*(r*diag (n+1) (2*r)) - (2*n+3:ℝ)*diag (n+1) (2*r)) -
        (n+1:ℝ)*diag n (2*r)) := by
      funext r
      apply mul_left_cancel₀ hc.ne'
      rw [mul_inv_cancel_left₀ hc.ne',diag_succ]
      ring
    rw [he]
    exact (((h'.shift.scale 2).sub (h'.scale _)).sub (h.scale _)).scale _

theorem radial_sq_integrable (n : ℕ) :
    Integrable fun z => gauss z * radial n z ^ 2 :=
  ((diag_poly n).sub (RadPoly.const 1)).integral_sq

end JointEntropy.High
