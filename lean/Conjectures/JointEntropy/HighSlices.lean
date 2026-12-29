import Conjectures.JointEntropy.HighFamily
import Conjectures.JointEntropy.MetaPlancherel

/-! Every horizontal and vertical slice is integrable. This turns the
Wigner marginal identities into pointwise equalities of both Born laws. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov

theorem RadPoly.slice {f : ℝ → ℝ} (hf : RadPoly f) (x : ℝ) (j : ℕ) :
    Integrable fun p => g1 p * p^j * f (x^2+p^2) := by
  induction hf generalizing j with
  | const a => exact (g1_monomial_integrable j).mul_const a
  | add _ _ h h' =>
    refine ((h j).add (h' j)).congr (ae_of_all _ fun p => ?_)
    simp only [Pi.add_apply, mul_add]
  | scale a _ h =>
    refine ((h j).const_mul a).congr (ae_of_all _ fun p => ?_)
    ring
  | shift _ h =>
    refine (((h j).const_mul (x^2)).add (h (j+2))).congr (ae_of_all _ fun p => ?_)
    simp only [Pi.add_apply]
    ring

private theorem interference_slice (n : ℕ) (x : ℝ) :
    Integrable fun p => g1 p * interference n (x,p) := by
  let f (n j : ℕ) (p : ℝ) := ↑(g1 p * p^j) * B x p ^ n
  have hi (n j : ℕ) : Integrable (f n j) := by
    induction n generalizing j with
    | zero =>
      simpa only [f,pow_zero,mul_one] using! (g1_monomial_integrable j).ofReal (𝕜 := ℂ)
    | succ n ih =>
      refine (((ih j).const_mul (2*(x:ℂ))).add ((ih (j+1)).const_mul (2*I))).congr
        (ae_of_all _ fun p => ?_)
      simp only [f,pow_succ,Pi.add_apply]
      push_cast
      unfold B
      ring
  refine ((hi n 0).re.div_const (√(weight n))).congr (ae_of_all _ fun p => ?_)
  simp only [f,pow_zero,mul_one,RCLike.re_to_complex,Complex.re_ofReal_mul,interference]
  ring

theorem high_slice_x (n : ℕ) (t x : ℝ) : Integrable fun p => highW n t (x,p) := by
  have hr := ((diag_poly n).sub (RadPoly.const 1)).slice x 0
  have hi := g1_integrable.add ((hr.const_mul t).add
    ((interference_slice n x).const_mul (2*√(7*t/8))))
  refine (hi.const_mul (g1 x)).congr (ae_of_all _ fun p => ?_)
  simp only [highW,highZ,gauss_eq_g1_mul_g1,radial,Pi.add_apply,pow_zero]
  ring

theorem portion_slice_x (n : ℕ) {a : ℝ} (ha : 0 < a) (b t x : ℝ) :
    Integrable (fun p => portion n a b t (x,p)) :=
  ((high_slice_x n t (a*x)).comp_sub_right (b*x)).comp_mul_left' (inv_ne_zero ha.ne')

theorem portion_slice_p (n : ℕ) {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T) (b p : ℝ) :
    Integrable (fun x => portion n a b t (x,p)) := by
  let u := lift ha b (highState n t)
  have hw (x y : ℝ) : u.wigner x y = ↑(portion n a b t (x,y)) := by
    rw [show u = lift ha b (highState n t) from rfl, lift_wigner,
      high_wigner n ht (sub_nonneg.mp (admissible h).le)]
    rfl
  have hu (i : Fin 2) : Integrable (u i).ψ := domain_L1 (lift_domain ha b (high_domain n t i))
  have hi : Integrable (fun x => u.wigner x p) := by
    simp_rw [u.wigner_sum]
    exact (integrable_finsetSum _ (fun i _ => Wave.int_pair_outer (hu i) p)).div_const _
  refine hi.re.congr (ae_of_all _ fun x => ?_)
  simp only [hw]
  rfl

theorem blend_slice_x (n : ℕ) {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) (x : ℝ) :
    Integrable (fun p => blend n a b t d e (x,p)) :=
  (((portion_slice_x n ha b t (x-d.1)).comp_sub_right d.2).const_mul (1-t^2)).add
    (((component_slice_x ha b 0 (x-e.1)).comp_sub_right e.2).const_mul (t^2))

private lemma blend_line {f g : ℝ → ℝ} (hf : Integrable f) (hg : Integrable g) (p d e : ℝ) :
    (∫ x, ((1-p)*f (x-d) + p*g (x-e))) = (1-p)*(∫ x, f x) + p*(∫ x, g x) := by
  rw [integral_add ((integrable_shift hf d).const_mul _) ((integrable_shift hg e).const_mul _),
    integral_const_mul, integral_const_mul, integral_sub_right_eq_self, integral_sub_right_eq_self]

theorem blend_x (n : ℕ) {a : ℝ} (ha : 0 < a) (b t : ℝ) (d e : ℝ × ℝ) :
    posLaw (blend n a b t d e) = fun x =>
      (1-t^2)*posLaw (portion n a b t) (x-d.1) + t^2*posLaw (component a b 0) (x-e.1) := by
  funext x
  exact blend_line (portion_slice_x n ha b t (x-d.1)) (component_slice_x ha b 0 (x-e.1))
    (t^2) d.2 e.2

theorem blend_p (n : ℕ) {a t : ℝ} (ha : 0 < a) (ht : 0 < t) (h : t ≤ T) (b : ℝ) (d e : ℝ × ℝ) :
    momLaw (blend n a b t d e) = fun p =>
      (1-t^2)*momLaw (portion n a b t) (p-d.2) + t^2*momLaw (component a b 0) (p-e.2) := by
  funext p
  exact blend_line (portion_slice_p n ha ht h b (p-d.2))
    (component_slice_p ha le_rfl (by norm_num [T]) b (p-e.2)) (t^2) d.1 e.1

end JointEntropy.High
