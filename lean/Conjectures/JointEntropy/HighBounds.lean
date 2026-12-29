import Conjectures.JointEntropy.HighMarginal
import Conjectures.JointEntropy.CovConditional

/-! Marginal lower estimate for the high-level family, matching the
covariance split and the entropy cost of the rare displacement. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

variable {n : ℕ} (hn : 3 ≤ n) {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T)
  (hp : ∀ z, 0 < highW n t z)

include hn ha ht h hp in
theorem portion_bound_x (b : ℝ) :
    MarginalBound (posLaw (portion n a b t)) ((1+2*n*t)*sx a) := by
  have hm := portion_moments hn ha b t
  have hs := sx_pos ha
  refine marginal_bound (by positivity) (fun _ => hp _) (fun _ => high_ceiling hn ht h _)
    (portion_slice_x n ha b t) hm.mass ?_ hm.pp.1
  rw [show (1+2*n*t)*sx a / 2 = (1/2+n*t)*sx a by ring]
  exact hm.xx

include hn ha ht h hp in
theorem portion_bound_p (b : ℝ) :
    MarginalBound (momLaw (portion n a b t)) ((1+2*n*t)*sy a b) := by
  have hm := (portion_moments hn ha b t).swap
  have hs := sy_pos ha b
  refine marginal_bound (w := fun z => portion n a b t z.swap) (by positivity)
    (fun _ => hp _) (fun _ => high_ceiling hn ht h _) (portion_slice_p n ha ht h b)
    hm.mass ?_ hm.pp.1
  rw [show (1+2*n*t)*sy a b / 2 = (1/2+n*t)*sy a b by ring]
  exact hm.xx

include ht h in
private theorem average_line {f g : ℝ → ℝ} {s : ℝ} (hs : 0 < s)
    (hf : MarginalBound f ((1+2*n*t)*s)) (hg : MarginalBound g ((1+6*0)*s)) (d e : ℝ) :
    let l := fun x => (1-t^2)*f (x-d) + t^2*g (x-e)
    EntropyIntegrable l ∧
    entropy l ≤ (vacEntropy + log (2*(internal n t*s)))/2 + binary (t^2) := by
  have hh := line_bound (by positivity) (by positivity) (sq_pos_of_pos ht) (weight_lt ht h) hf hg d e
  rw [show (1-t^2)*((1+2*n*t)*s)+t^2*((1+6*0)*s) = 2*(internal n t*s) by
    unfold internal; ring] at hh
  exact hh

include hn ht h hp in
theorem blend_marginal {X Y C m a b x y : ℝ}
    (s : Split X Y C m (internal n t) a b x y) (d e : ℝ × ℝ) :
    let w := blend n a b t d e
    EntropyIntegrable (posLaw w) ∧ EntropyIntegrable (momLaw w) ∧
    entropy (posLaw w) + entropy (momLaw w) - vacEntropy ≤ expense n m t := by
  have h₀ : 0 ≤ T := by norm_num [T]
  have hx := average_line ht h (sx_pos s.scale)
    (portion_bound_x hn s.scale ht h hp b) (component_bound_x s.scale le_rfl h₀ b) d.1 e.1
  have hy := average_line ht h (sy_pos s.scale b)
    (portion_bound_p hn s.scale ht h hp b) (component_bound_p s.scale le_rfl h₀ b) d.2 e.2
  dsimp only
  rw [blend_x n s.scale,blend_p n s.scale ht h]
  refine ⟨hx.1,hy.1,?_⟩
  unfold expense
  linarith only [hx.2,hy.2,factor_log (internal_pos n ht h) s]

include hn ht h hp in
theorem family_bounds {X Y C a b x y : ℝ} (hi : EntropyIntegrable (highW n t))
    (s : Split X Y C (small X Y C) (internal n t) a b x y) :
    let w := family n a b t x y
    EntropyIntegrable w ∧ EntropyIntegrable (posLaw w) ∧ EntropyIntegrable (momLaw w) ∧
    jointLower n t ≤ wignerDeficit w ∧ marginalLower n X Y C t ≤ marginalDeficit w := by
  let d := along (leftShift (t^2)) x y
  let e := along (rightShift (t^2)) x y
  have hw := blend_joint hn s.scale ht h hp hi b d e
  have hx := blend_marginal hn ht h hp s d e
  refine ⟨hw.1,hx.1,hx.2.1,hw.2,?_⟩
  rw [marginalDeficit, (family_moments hn ht h s).corrected]
  change marginalLower n X Y C t ≤ vacEntropy + information X Y C -
    entropy (posLaw (blend n a b t d e)) - entropy (momLaw (blend n a b t d e))
  unfold marginalLower
  linarith only [hx.2.2]

end JointEntropy.High
