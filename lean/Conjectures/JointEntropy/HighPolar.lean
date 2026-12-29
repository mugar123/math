import Conjectures.JointEntropy.HighSeed

/-! Polar version of the interference term, including R = 0. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def R (z : ℝ × ℝ) : ℝ := z.1^2 + z.2^2
def angle (z : ℝ × ℝ) := Complex.arg ((z.1:ℂ) + I*z.2)
def q (n : ℕ) (r : ℝ) := √((2*r)^n / (n.factorial:ℝ))

theorem R_nonneg (z : ℝ × ℝ) : 0 ≤ R z := by unfold R; positivity

theorem fact_pos (n : ℕ) : 0 < (n.factorial : ℝ) := by exact_mod_cast n.factorial_pos

theorem q_sq (n : ℕ) {r : ℝ} (hr : 0 ≤ r) :
    (q n r)^2 = (2*r)^n / (n.factorial:ℝ) :=
  Real.sq_sqrt (div_nonneg (by positivity) (fact_pos n).le)

theorem q_eq (n : ℕ) {r : ℝ} (hr : 0 ≤ r) :
    q n r = (2*r)^((n:ℝ)/2) / √(n.factorial:ℝ) := by
  rw [q, Real.sqrt_div (by positivity), Real.sqrt_eq_rpow, div_eq_mul_one_div (n:ℝ),
    Real.rpow_natCast_mul (by positivity)]

lemma pow_re (z : ℂ) (n : ℕ) : (z^n).re = ‖z‖^n * Real.cos (n*z.arg) := by
  have he : z^n = (↑(‖z‖^n):ℂ) * Complex.exp (↑((n:ℝ)*z.arg) * I) := by
    push_cast
    rw [mul_assoc,Complex.exp_nat_mul,← mul_pow,Complex.norm_mul_exp_arg_mul_I]
  rw [he,Complex.re_ofReal_mul,Complex.exp_re,Complex.mul_I_re,Complex.mul_I_im,
    Complex.ofReal_im,Complex.ofReal_re,neg_zero,exp_zero,one_mul]

lemma q_norm (n : ℕ) (z : ℝ × ℝ) :
    2^n * ‖(z.1:ℂ)+I*z.2‖^n / √(weight n) = q n (R z) := by
  have hn : ‖(z.1:ℂ)+I*z.2‖^2 = R z := by
    rw [Complex.sq_norm,Complex.normSq_apply]
    simp [R,pow_two]
  have hw := weight_pos n
  apply (sq_eq_sq₀ (by positivity) (show 0 ≤ q n (R z) from Real.sqrt_nonneg _)).mp
  rw [div_pow,mul_pow,Real.sq_sqrt hw.le,q_sq n (R_nonneg _),← pow_mul ‖_‖,
    Nat.mul_comm n 2, pow_mul ‖_‖, hn, weight, mul_pow]
  have hf := fact_pos n
  field_simp

theorem interference_eq (n : ℕ) (z : ℝ × ℝ) :
    interference n z = q n (R z) * Real.cos (n * angle z) := by
  rw [interference,B,mul_pow,show (2:ℂ)^n = ↑((2:ℝ)^n) by push_cast; rfl,
    Complex.re_ofReal_mul,pow_re,← q_norm]
  unfold angle
  ring

theorem interference_sq_le (n : ℕ) (z : ℝ × ℝ) :
    interference n z ^ 2 ≤ (2*R z)^n / (n.factorial:ℝ) := by
  rw [interference_eq,mul_pow,← q_sq n (R_nonneg z)]
  exact mul_le_of_le_one_right (sq_nonneg _) (Real.cos_sq_le_one _)

theorem high_wigner_polar (n : ℕ) {t : ℝ} (ht : 0 < t) (h : t ≤ 1/8) (x p : ℝ) :
    (highState n t).wigner x p =
    ↑(gauss (x,p)*(1 + (t*((-1)^n*laguerre n (2*R (x,p))-1)
      + 2*√(7*t/8)*q n (R (x,p))*Real.cos (n*angle (x,p))))) := by
  rw [high_wigner n ht h,highW,highZ,interference_eq,mul_assoc (2*√(7*t/8))]
  rfl

end JointEntropy.High
