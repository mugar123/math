import Conjectures.JointEntropy.HighRates
import Conjectures.JointEntropy.CovQuantum

/-! The covariance split for the high-level family and its joint entropy. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

def portion (n : ℕ) (a b t : ℝ) (z : ℝ × ℝ) := highW n t (body a b z)
def blend (n : ℕ) (a b t : ℝ) (d e z : ℝ × ℝ) :=
  (1-t^2)*portion n a b t (z-d) + t^2*component a b 0 (z-e)
def family (n : ℕ) (a b t x y : ℝ) :=
  blend n a b t (along (leftShift (t^2)) x y) (along (rightShift (t^2)) x y)

theorem portion_moments {n : ℕ} (hn : 3 ≤ n) {a : ℝ} (ha : 0 < a) (b t : ℝ) :
    Moments (portion n a b t) 0 0
      ((1/2+n*t)*sx a) ((1/2+n*t)*sy a b) ((1/2+n*t)*sc a b) :=
  (high_moments hn t).transform ha b

theorem family_moments {n : ℕ} (hn : 3 ≤ n) {t X Y C m a b x y : ℝ} (ht : 0 < t) (h : t ≤ T)
    (s : Split X Y C m (internal n t) a b x y) : Moments (family n a b t x y) 0 0 X Y C := by
  obtain ⟨h₁,h₂⟩ := shift_weights (sq_pos_of_pos ht) (weight_lt ht h)
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hm := ((portion_moments hn s.scale b t).translate d).mix
    ((component_moments s.scale b 0).translate e) (t^2)
  dsimp only [d,e,along] at hm
  have mean (u : ℝ) : (1-t^2)*(leftShift (t^2)*u) + t^2*(rightShift (t^2)*u) = 0 := by
    linear_combination u*h₁
  have var (u v : ℝ) :
      (1-t^2)*((1/2+n*t)*v + (leftShift (t^2)*u)^2) +
      t^2*((1/2+3*0)*v + (rightShift (t^2)*u)^2) = internal n t*v + u^2 := by
    unfold internal
    linear_combination u^2*h₂
  have cross :
      (1-t^2)*((1/2+n*t)*sc a b + leftShift (t^2)*x*(leftShift (t^2)*y)) +
      t^2*((1/2+3*0)*sc a b + rightShift (t^2)*x*(rightShift (t^2)*y)) =
      internal n t*sc a b + x*y := by
    unfold internal
    linear_combination x*y*h₂
  rw [mean, mean, var, var, cross, s.xx, s.pp, s.xp] at hm
  exact hm

theorem family_pos {n : ℕ} {t : ℝ} (ht : 0 < t) (h : t ≤ T) (hp : ∀ z, 0 < highW n t z)
    (a b x y : ℝ) (z : ℝ × ℝ) : 0 < family n a b t x y z :=
  add_pos (mul_pos (sub_pos.mpr (weight_lt ht h)) (hp _))
    (mul_pos (sq_pos_of_pos ht) (component_pos le_rfl (by norm_num [T]) _ _ _))

theorem blend_joint {n : ℕ} (hn : 3 ≤ n) {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T)
    (hp : ∀ z, 0 < highW n t z) (hi : EntropyIntegrable (highW n t)) (b : ℝ) (d e : ℝ × ℝ) :
    EntropyIntegrable (blend n a b t d e) ∧ jointLower n t ≤ wignerDeficit (blend n a b t d e) := by
  have hs : EntropyIntegrable (portion n a b t) ∧
      entropy (portion n a b t) = entropy (highW n t) := body_entropy ha b hi
  have hg : EntropyIntegrable (component a b 0) ∧
      entropy (component a b 0) = vacEntropy := by
    unfold component
    rw [seed_zero]
    obtain ⟨hi',he⟩ := body_entropy ha b entropy_gauss.1
    exact ⟨hi', he.trans entropy_gauss.2⟩
  have ms := (portion_moments hn ha b t).mass
  have mg := (component_moments ha b 0).mass
  have he := entropy_mix_shift (sq_pos_of_pos ht) (weight_lt ht h)
    (f := portion n a b t) (fun _ => hp _) (component_pos le_rfl (by norm_num [T]) a b)
    ms.1 mg.1 ms.2 mg.2 hs.1 hg.1 d e
  refine ⟨he.1, ?_⟩
  rw [hs.2,hg.2] at he
  unfold jointLower wignerDeficit blend
  linarith only [he.2]

end JointEntropy.High
