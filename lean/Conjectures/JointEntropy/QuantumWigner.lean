import Conjectures.JointEntropy.QuantumHermite

/-! Exact evaluation of the Wigner integral of the vacuum and the coherent seed. -/

open Real MeasureTheory
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

/-- Coefficients in the integration variable of the even polynomial left
after removing the Gaussian from the seed kernel. -/
private def a0 (t x : ℝ) :=
  1-t + √(14/3*t) * (x^3 - 3/2*x) + t * (4/3*x^6 - 4*x^4 + 3*x^2)
private def a2 (t x : ℝ) := √(14/3*t) * (3*x) + t * (-4*x^4 - 3)
private def a4 (t x : ℝ) := t * (4*x^2 + 4)
private def a6 (t : ℝ) := -(4/3)*t

private lemma interference (t x y : ℝ) :
    √(7*t/8) * (h3 (x+y) + h3 (x-y)) = √(14/3*t) * (x^3 - 3/2*x + 3*x*y^2) := by
  have he : √(14/3*t) = 4 * √(7*t/8) / √3 := by
    rw [show (14:ℝ)/3*t = 16 * (7*t/8) / 3 by ring,
      Real.sqrt_div' _ (by norm_num), Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 16)]
    rw [show √(16:ℝ) = 4 by rw [Real.sqrt_eq_iff_eq_sq] <;> norm_num]
  rw [he]
  unfold h3
  ring

private lemma diag3 (x y : ℝ) :
    h3 (x+y) * h3 (x-y) =
      (4/3*x^6 - 4*x^4 + 3*x^2) + (-4*x^4 - 3)*y^2 +
      (4*x^2 + 4)*y^4 - 4/3*y^6 := by
  unfold h3
  rw [div_mul_div_comm, Real.mul_self_sqrt (by norm_num)]
  ring

private lemma kernel_even {t : ℝ} (ht : 0 < t) (h : t ≤ T) (x y : ℝ) :
    (seed t).kernel (x+y) (x-y) =
      ↑(g1 x * exp (-y^2) * (a0 t x + a2 t x*y^2 + a4 t x*y^4 + a6 t*y^6)) := by
  rw [seed_kernel ht h, v0_product, interference, mul_assoc t, diag3]
  unfold a0 a2 a4 a6
  congr 1
  ring

private lemma kernel_integrand {t : ℝ} (ht : 0 < t) (h : t ≤ T) (x p y : ℝ) :
    Complex.exp (I * (-2 * p) * y) * (seed t).kernel (x+y) (x-y) =
    ↑(g1 x) * (↑(a0 t x) * mode p 0 y + ↑(a2 t x) * mode p 2 y +
      ↑(a4 t x) * mode p 4 y + ↑(a6 t) * mode p 6 y) := by
  rw [kernel_even ht h]
  unfold mode
  simp only [Complex.ofReal_mul, Complex.ofReal_add, Complex.ofReal_pow,
    Complex.ofReal_exp, Complex.ofReal_neg, neg_one_mul]
  ring

private lemma wigner_sum {t : ℝ} (ht : 0 < t) (h : t ≤ T) (x p : ℝ) :
    (seed t).wigner x p =
    ↑(g1 x) * (↑(a0 t x) * fm p 0 + ↑(a2 t x) * fm p 2 +
      ↑(a4 t x) * fm p 4 + ↑(a6 t) * fm p 6) / π := by
  have i₀ := (mode_integrable p 0).const_mul (↑(a0 t x) : ℂ)
  have i₂ := (mode_integrable p 2).const_mul (↑(a2 t x) : ℂ)
  have i₄ := (mode_integrable p 4).const_mul (↑(a4 t x) : ℂ)
  have i₆ := (mode_integrable p 6).const_mul (↑(a6 t) : ℂ)
  unfold Ensemble.wigner
  simp_rw [kernel_integrand ht h, integral_const_mul]
  erw [integral_add ((i₀.add i₂).add i₄) i₆, integral_add (i₀.add i₂) i₄,
    integral_add i₀ i₂]
  simp only [integral_const_mul, fm]

lemma vacuum_gaussian (x p : ℝ) :
    g1 x * (√π * exp (-p^2)) / π = gauss (x,p) := by
  simp only [gauss, g1, neg_add, exp_add]
  have h : √π ≠ 0 := by positivity
  field_simp

private lemma polynomial (t x p : ℝ) :
    a0 t x + a2 t x * (1/2 - p^2) + a4 t x * (p^4 - 3*p^2 + 3/4) +
      a6 t * (-p^6 + 15/2*p^4 - 45/4*p^2 + 15/8) = 1 + seedZ t (x,p) := by
  simp only [a0, a2, a4, a6, seedZ, A]
  ring

/-- The undisplaced Wigner identity, including phase, sign and normalization. -/
theorem seed_wigner {t : ℝ} (ht : 0 < t) (h : t ≤ T) (x p : ℝ) :
    (seed t).wigner x p = ↑(seedW t (x,p)) := by
  rw [wigner_sum ht h, fm_two, fm_four, fm_six, fm_zero, seedW,
    ← polynomial, ← vacuum_gaussian]
  push_cast
  ring

def ground : Ensemble 1 := fun _ => vacuum

theorem ground_trace : ground.tr = 1 := by
  simp only [ground, Ensemble.tr, vacuum_norm, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, one_smul]

theorem ground_isDensity : IsDensity ground.op := ground.isDensity ground_trace

private lemma ground_integrand (x p y : ℝ) :
    Complex.exp (I * (-2 * p) * y) * ground.kernel (x+y) (x-y) =
      ↑(g1 x) * mode p 0 y := by
  simp only [ground, Ensemble.kernel, vacuum, normalized, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, one_smul, Complex.conj_ofReal,
    ← Complex.ofReal_mul, v0_product]
  simp only [mode, Complex.ofReal_mul, Complex.ofReal_exp, Complex.ofReal_neg,
    Complex.ofReal_pow, neg_one_mul]
  ring

theorem ground_wigner (x p : ℝ) : ground.wigner x p = ↑(gauss (x,p)) := by
  unfold Ensemble.wigner
  simp_rw [ground_integrand, integral_const_mul]
  rw [← fm, fm_zero, ← vacuum_gaussian]
  push_cast
  rfl

end JointEntropy.Quantum
