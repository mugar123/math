import Conjectures.JointEntropy.HighPolar
import Conjectures.JointEntropy.GaussMoments

/-! Cartesian integration of powers of B = 2(x+ip). Gaussian integration
by parts implies that a harmonic mode of order n is orthogonal to every
Cartesian monomial of total degree less than n. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def mode (n i j : ℕ) (z : ℝ × ℝ) : ℂ :=
  ↑(gauss z * (z.1^i*z.2^j)) * (B z.1 z.2)^n

def M (n i j : ℕ) := ∫ z, mode n i j z

theorem mode_succ (n i j : ℕ) :
    mode (n+1) i j = fun z => 2 * mode n (i+1) j z + 2 * I * mode n i (j+1) z := by
  funext z
  simp only [mode, pow_succ]
  push_cast
  unfold B
  ring

theorem mode_integrable (n i j : ℕ) : Integrable (mode n i j) := by
  induction n generalizing i j with
  | zero =>
    unfold mode
    simp only [pow_zero,mul_one]
    exact (gauss_monomial_integrable i j).ofReal
  | succ n ih =>
    rw [mode_succ]
    exact ((ih (i+1) j).const_mul _).add ((ih i (j+1)).const_mul _)

theorem M_zero (i j : ℕ) : M 0 i j = ↑(gm i * gm j) := by
  simp only [M,mode,pow_zero,mul_one,integral_complex_ofReal,gauss_monomial_integral]

theorem M_succ (n i j : ℕ) :
    M (n+1) i j = 2*M n (i+1) j + 2*I*M n i (j+1) := by
  unfold M
  rw [mode_succ, integral_add ((mode_integrable n (i+1) j).const_mul 2)
    ((mode_integrable n i (j+1)).const_mul (2*I)), integral_const_mul, integral_const_mul]

private lemma gm_succ (n : ℕ) : gm (n+1) = n/2 * gm (n-1) := by
  simpa only [g1_monomial_integral] using g1_monomial_succ n

private lemma M_x (n i j : ℕ) :
    (i:ℂ) * M (n+1) (i-1) j =
    2*i * M n i j + 2*I*i * M n (i-1) (j+1) := by
  cases i with
  | zero => simp
  | succ i => rw [M_succ,Nat.add_sub_cancel]; ring

private lemma M_p (n i j : ℕ) :
    I*j * M (n+1) i (j-1) =
    2*I*j * M n (i+1) (j-1) + 2*I^2*j * M n i j := by
  cases j with
  | zero => simp
  | succ j => rw [M_succ,Nat.add_sub_cancel]; ring

theorem M_lower (n i j : ℕ) :
    M (n+1) i j = i * M n (i-1) j + I*j * M n i (j-1) := by
  induction n generalizing i j with
  | zero =>
    rw [M_succ]
    simp only [M_zero,gm_succ]
    push_cast
    ring
  | succ n ih =>
    rw [M_succ (n+1),ih (i+1) j,ih i (j+1),Nat.add_sub_cancel,Nat.add_sub_cancel,
      M_x n i j,M_p n i j]
    push_cast
    ring_nf
    rw [Complex.I_sq]
    ring

theorem M_vanish {n i j : ℕ} (h : i+j < n) : M n i j = 0 := by
  induction n generalizing i j with
  | zero => omega
  | succ n ih =>
    rw [M_lower]
    have hx : (i:ℂ)*M n (i-1) j = 0 := by
      by_cases hi : i = 0
      · simp [hi]
      · rw [ih (by omega),mul_zero]
    rw [hx,zero_add]
    by_cases hj : j = 0
    · simp [hj]
    · rw [ih (by omega),mul_zero]

theorem interference_moment {n i j : ℕ} (h : i+j < n) :
    HasMoment (fun z => gauss z * interference n z * (z.1^i*z.2^j)) 0 := by
  have he : (fun z => gauss z * interference n z * (z.1^i*z.2^j)) =
      fun z => (mode n i j z).re / √(weight n) := by
    funext z
    simp only [mode, interference, Complex.re_ofReal_mul]
    ring
  rw [he]
  refine ⟨(mode_integrable n i j).re.div_const _, ?_⟩
  erw [integral_div,integral_re (mode_integrable n i j),← M,M_vanish h,map_zero,zero_div]


lemma B_norm_sq (z : ℝ × ℝ) : ‖B z.1 z.2‖^2 = 4*R z := by
  rw [Complex.sq_norm,Complex.normSq_apply]
  simp [B,R]
  ring

lemma interference_sq (n : ℕ) (z : ℝ × ℝ) :
    interference n z ^ 2 = ((B z.1 z.2 ^ (n+n)).re + 4^n * R z ^ n) / (2 * weight n) := by
  have he (v : ℂ) : (v*v).re + ‖v‖^2 = 2*v.re^2 := by
    rw [Complex.mul_re,Complex.sq_norm,Complex.normSq_apply]
    ring
  have hn : ‖B z.1 z.2 ^ n‖^2 = 4^n * R z ^ n := by
    rw [norm_pow,← pow_mul,Nat.mul_comm, pow_mul,B_norm_sq,mul_pow]
  rw [interference,div_pow,Real.sq_sqrt (weight_pos n).le,pow_add,← hn,he]
  have hw := weight_pos n
  field_simp

theorem interference_var {n : ℕ} (hn : 0 < n) :
    HasMoment (fun z => gauss z * interference n z ^ 2) (2^n/2) := by
  have h₀ : HasMoment (fun z => (mode (n+n) 0 0 z).re) 0 := by
    refine ⟨(mode_integrable _ _ _).re,?_⟩
    erw [integral_re (mode_integrable _ _ _),← M,M_vanish (by omega),map_zero]
  have he := (h₀.add ((gauss_radius_pow n).const_mul (4^n))).const_mul (2*weight n)⁻¹
  have hf := fact_pos n
  have hw : (2*weight n)⁻¹ * (0 + 4^n * (n.factorial:ℝ)) = 2^n/2 := by
    unfold weight
    rw [zero_add,show (4:ℝ) = 2*2 by norm_num,mul_pow]
    field_simp
  rw [hw] at he
  refine he.congr ?_
  intro z
  rw [interference_sq]
  simp only [mode,Complex.re_ofReal_mul,pow_zero,R]
  ring

theorem harmonic_variance {n : ℕ} (hn : 0 < n) :
    HasMoment (fun z => gauss z * (2*interference n z)^2) (2^(n+1)) := by
  have he := (interference_var hn).const_mul 4
  rw [show 4*(2^n/2:ℝ) = 2^(n+1) by ring] at he
  exact he.congr fun z => by ring

end JointEntropy.High
