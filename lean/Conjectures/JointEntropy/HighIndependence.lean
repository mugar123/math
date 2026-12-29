import Conjectures.JointEntropy.HighSeed
import Conjectures.JointEntropy.QuantumRank

/-! A displaced vacuum with a distinct position shift lies outside the
two-level span. Differentiating a putative dependence lowers level n,
giving a dependence among the three distinct levels 0, n, n-1. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def shifted (n : ℕ) (d : ℝ × ℝ) (x : ℝ) :=
  Complex.exp (I*d.2*x) * (↑(phi n (x-d.1)) : ℂ)

def center (d : ℝ × ℝ) := (d.1:ℂ)+I*d.2

lemma center_ne {d e : ℝ × ℝ} (h : d.1 ≠ e.1) : center d ≠ center e := by
  intro he
  apply h
  simpa [center] using congrArg Complex.re he

lemma shifted_deriv (n : ℕ) (d : ℝ × ℝ) (x : ℝ) :
    HasDerivAt (shifted n d) ((center d-x)*shifted n d x + 2*n*shifted (n-1) d x) x := by
  have hd : HasDerivAt (fun x : ℝ => (x : ℂ)) 1 x := by
    simpa using (hasDerivAt_id' x).ofReal_comp
  have he := (hd.const_mul (I*d.2)).cexp
  have hf := ((phi_deriv n (x-d.1)).comp x ((hasDerivAt_id' x).sub_const d.1)).ofReal_comp
  refine (he.fun_mul hf).congr_deriv ?_
  simp only [shifted,center,Function.comp_apply]
  push_cast
  ring

lemma shifted_zero_ne (d : ℝ × ℝ) (x : ℝ) : shifted 0 d x ≠ 0 :=
  mul_ne_zero (Complex.exp_ne_zero _) (Complex.ofReal_ne_zero.mpr (v0_pos _).ne')

private lemma three_levels {n : ℕ} (hn : 2 ≤ n) (a b c : ℂ)
    (h : ∀ x, a * ↑(phi 0 x) + b * ↑(phi n x) + c * ↑(phi (n-1) x) = 0) :
    a = 0 ∧ b = 0 := by
  have aux (m : ℕ) :
      a * ↑(pairing 0 m) + b * ↑(pairing n m) + c * ↑(pairing (n-1) m) = 0 := by
    let f (k : ℕ) (x : ℝ) := (↑(phi k x * phi m x) : ℂ)
    have hi (k : ℕ) : Integrable (f k) :=
      ((phi_mem k).integrable_mul (phi_mem m)).ofReal
    have hz : (fun x => a * f 0 x + b * f n x + c * f (n-1) x) = 0 := by
      funext x
      simp only [f, Complex.ofReal_mul, Pi.zero_apply]
      linear_combination ↑(phi m x) * h x
    have he := congrArg (fun g : ℝ → ℂ => ∫ x, g x) hz
    erw [integral_add (((hi 0).const_mul a).add ((hi n).const_mul b))
      ((hi (n-1)).const_mul c),integral_add ((hi 0).const_mul a) ((hi n).const_mul b)] at he
    simpa only [integral_const_mul,f,integral_complex_ofReal,Pi.zero_apply,integral_zero,pairing]
      using he
  have ha := aux 0
  have hb := aux n
  rw [pairing_diag,pairing_zero (show n ≠ 0 by omega),pairing_zero (show n-1 ≠ 0 by omega)] at ha
  rw [pairing_diag,pairing_zero (show 0 ≠ n by omega),pairing_zero (show n-1 ≠ n by omega)] at hb
  simp only [Complex.ofReal_zero,mul_zero,add_zero,zero_add] at ha hb
  exact ⟨(mul_eq_zero.mp ha).resolve_right (Complex.ofReal_ne_zero.mpr (weight_pos 0).ne'),
    (mul_eq_zero.mp hb).resolve_right (Complex.ofReal_ne_zero.mpr (weight_pos n).ne')⟩

theorem shifted_independent {n : ℕ} (hn : 2 ≤ n) {d e : ℝ × ℝ}
    (hne : d.1 ≠ e.1) (a b c : ℂ)
    (h : ∀ x, a * shifted 0 d x + b * shifted n d x + c * shifted 0 e x = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have hh (x : ℝ) : (center d-center e)*a*shifted 0 d x +
      (center d-center e)*b*shifted n d x + 2*n*b*shifted (n-1) d x = 0 := by
    have hd := (((shifted_deriv 0 d x).const_mul a).fun_add
      ((shifted_deriv n d x).const_mul b)).fun_add ((shifted_deriv 0 e x).const_mul c)
    have hz := hd.unique ((hasDerivAt_const x (0:ℂ)).congr_of_eventuallyEq
      (Filter.Eventually.of_forall h))
    simp only [Nat.cast_zero] at hz
    linear_combination hz - (center e-x)*h x
  have hi := three_levels hn ((center d-center e)*a) ((center d-center e)*b) (2*n*b) (by
    intro x
    specialize hh (x+d.1)
    simp only [shifted,add_sub_cancel_right] at hh
    apply mul_left_cancel₀ (Complex.exp_ne_zero (I*d.2*(↑(x+d.1):ℂ)))
    linear_combination hh)
  have hc := sub_ne_zero.mpr (center_ne hne)
  have ha := (mul_eq_zero.mp hi.1).resolve_left hc
  have hb := (mul_eq_zero.mp hi.2).resolve_left hc
  specialize h 0
  rw [ha,hb,zero_mul,zero_mul,zero_add,zero_add] at h
  exact ⟨ha,hb,(mul_eq_zero.mp h).resolve_right (shifted_zero_ne _ _)⟩

end JointEntropy.High
