import Conjectures.JointEntropy.QuantumWave
import Conjectures.JointEntropy.GaussSeed

/-! The zeroth and third normalized Hermite functions. -/

open Real MeasureTheory
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

def v0 (x : ℝ) : ℝ := exp (-x^2/2) / √(√π)
def h3 (x : ℝ) : ℝ := (2*x^3 - 3*x) / √3
def v3 (x : ℝ) : ℝ := h3 x * v0 x

@[fun_prop] theorem continuous_v0 : Continuous v0 := by unfold v0; fun_prop
@[fun_prop] theorem continuous_h3 : Continuous h3 := by unfold h3; fun_prop
@[fun_prop] theorem continuous_v3 : Continuous v3 := by unfold v3; fun_prop

theorem v0_pos (x : ℝ) : 0 < v0 x := by unfold v0; positivity

theorem v0_sq (x : ℝ) : v0 x ^ 2 = g1 x := by
  unfold v0 g1
  rw [div_pow, Real.sq_sqrt (by positivity), sq, ← exp_add, show -x^2/2 + -x^2/2 = -x^2 by ring]

theorem v0_product (x y : ℝ) : v0 (x+y) * v0 (x-y) = g1 x * exp (-y^2) := by
  unfold v0 g1
  rw [div_mul_div_comm, Real.mul_self_sqrt (by positivity),
    div_mul_eq_mul_div, ← exp_add, ← exp_add]
  ring_nf

theorem v3_sq (x : ℝ) : v3 x ^ 2 =
    ((g1 x * x^6) * 4 - (g1 x * x^4) * 12 + (g1 x * x^2) * 9) / 3 := by
  unfold v3 h3
  rw [mul_pow, v0_sq, div_pow, Real.sq_sqrt (by positivity)]
  ring

theorem v0_v3 (x : ℝ) : v0 x * v3 x =
    ((g1 x * x^3) * 2 - (g1 x * x^1) * 3) / √3 := by
  unfold v3 h3
  rw [← v0_sq]
  ring

theorem v3_sq_integral : (∫ x, v3 x ^ 2) = 1 := by
  simp_rw [v3_sq]
  have h₆ := (g1_monomial_integrable 6).mul_const 4
  have h₄ := (g1_monomial_integrable 4).mul_const 12
  have h₂ := (g1_monomial_integrable 2).mul_const 9
  erw [integral_div, integral_add (h₆.sub h₄) h₂, integral_sub h₆ h₄]
  simp only [integral_mul_const, g1_monomial_integral]
  norm_num [gm]

theorem v0_v3_integral : (∫ x, v0 x * v3 x) = 0 := by
  simp_rw [v0_v3]
  rw [integral_div, integral_sub ((g1_monomial_integrable 3).mul_const 2)
    ((g1_monomial_integrable 1).mul_const 3)]
  simp only [integral_mul_const, g1_monomial_integral]
  norm_num [gm]

/-- Make an L² vector from the normalization integral. -/
def normalized (f : ℝ → ℝ) (hc : Continuous f) (hn : (∫ x, f x ^ 2) = 1) : Wave where
  ψ x := (f x : ℂ)
  continuous := by fun_prop
  mem := by
    apply (memLp_two_iff_integrable_sq_norm (by fun_prop)).mpr
    simp only [Complex.norm_real, Real.norm_eq_abs, sq_abs]
    by_contra h
    exact zero_ne_one ((integral_undef h).symm.trans hn)

def vacuum := normalized v0 continuous_v0 (by simp_rw [v0_sq]; exact g1_integral)
def third := normalized v3 continuous_v3 v3_sq_integral

theorem normalized_inner (f : ℝ → ℝ) (hc : Continuous f) (hn : (∫ x, f x ^ 2) = 1) :
    ⟪(normalized f hc hn).ket, (normalized f hc hn).ket⟫_ℂ = 1 := by
  rw [Wave.ket_inner]
  simp only [normalized, Complex.conj_ofReal, ← Complex.ofReal_pow, ← sq,
    integral_complex_ofReal, hn, Complex.ofReal_one]

@[simp] theorem vacuum_norm : ⟪vacuum.ket, vacuum.ket⟫_ℂ = 1 :=
  normalized_inner _ _ _

@[simp] theorem third_norm : ⟪third.ket, third.ket⟫_ℂ = 1 :=
  normalized_inner _ _ _

@[simp] theorem third_vacuum_orthogonal : ⟪third.ket, vacuum.ket⟫_ℂ = 0 := by
  rw [Wave.ket_inner]
  simp only [vacuum, third, normalized, Complex.conj_ofReal, ← Complex.ofReal_mul,
    integral_complex_ofReal, v0_v3_integral, Complex.ofReal_zero]

@[simp] theorem vacuum_third_orthogonal : ⟪vacuum.ket, third.ket⟫_ℂ = 0 := by
  rw [← inner_conj_symm, third_vacuum_orthogonal, map_zero]

theorem Wave.scale_ket (f : Wave) (a : ℝ) :
    (f.scale a).ket = (a : ℂ) • f.ket := by
  apply Lp.ext
  filter_upwards [(f.scale a).ae_ket, Lp.coeFn_smul (a:ℂ) f.ket,
    f.ae_ket] with y h h₁ h₂
  rw [h, h₁, Pi.smul_apply, h₂]
  rfl

theorem Wave.plus_ket (f g : Wave) : (f.plus g).ket = f.ket + g.ket := by
  apply Lp.ext
  filter_upwards [(f.plus g).ae_ket, Lp.coeFn_add f.ket g.ket,
    f.ae_ket, g.ae_ket] with y h h₁ h₂ h₃
  rw [h, h₁, Pi.add_apply, h₂, h₃]
  rfl

/-- Cholesky decomposition of the seed in the basis (vacuum, third). -/
def seed (t : ℝ) : Ensemble 2 := ![
  vacuum.scale (√(1/8-t)),
  (vacuum.scale (√(7/8))).plus (third.scale (√t))]

lemma c_sqrt_sq {x : ℝ} (hx : 0 ≤ x) : (↑(√x):ℂ)^2 = ↑x := by
  rw [← Complex.ofReal_pow, Real.sq_sqrt hx]

lemma admissible {t : ℝ} (h : t ≤ T) : 0 < 1/8 - t := by
  unfold T at h
  linarith

theorem seed_trace {t : ℝ} (ht : 0 < t) (h : t ≤ T) : (seed t).tr = 1 := by
  simp only [Ensemble.tr, seed, Matrix.cons_val_zero, Matrix.cons_val_one, Fin.sum_univ_two, Wave.plus_ket, Wave.scale_ket,
    inner_add_left, inner_add_right, inner_smul_left, inner_smul_right, vacuum_norm, third_norm, vacuum_third_orthogonal,
    third_vacuum_orthogonal, Complex.conj_ofReal]
  simp only [mul_zero, mul_one, add_zero, zero_add, ← sq]
  rw [c_sqrt_sq ht.le, c_sqrt_sq (admissible h).le, c_sqrt_sq (by norm_num : (0:ℝ) ≤ 7/8)]
  push_cast
  ring

theorem seed_isDensity {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    IsDensity (seed t).op := (seed t).isDensity (seed_trace ht h)

lemma coherence (t : ℝ) : √(7*t/8) = √(7/8) * √t := by
  rw [← Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 7/8)]
  ring_nf

lemma seed_coeff {t : ℝ} (ht : 0 < t) (h : t ≤ T) (a b c d : ℂ) :
    (↑(√(1/8-t)) * a) * (↑(√(1/8-t)) * c) +
     (↑(√(7/8 : ℝ)) * a + ↑(√t) * b) * (↑(√(7/8 : ℝ)) * c + ↑(√t) * d) =
     (1 - (t:ℂ)) * a * c + ↑(√(7*t/8)) * (a*d + b*c) + t * b * d := by
  rw [coherence t, Complex.ofReal_mul]
  have h₀ := c_sqrt_sq (admissible h).le
  have h₁ := c_sqrt_sq (by norm_num : (0:ℝ) ≤ 7/8)
  have h₂ := c_sqrt_sq ht.le
  simp only [Complex.ofReal_sub, Complex.ofReal_div, Complex.ofReal_one,
    Complex.ofReal_ofNat] at h₀ h₁
  linear_combination a*c*h₀ + a*c*h₁ + b*d*h₂

/-- All matrix elements, including the zero extension off the two levels. -/
theorem seed_matrix {t : ℝ} (ht : 0 < t) (h : t ≤ T) (f g : H) :
    ⟪f, (seed t).op g⟫_ℂ =
    (1-(t:ℂ)) * ⟪vacuum.ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ +
    ↑(√(7*t/8)) * (⟪vacuum.ket,g⟫_ℂ * ⟪f,third.ket⟫_ℂ +
                   ⟪third.ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ) +
    t * ⟪third.ket,g⟫_ℂ * ⟪f,third.ket⟫_ℂ := by
  simp only [Ensemble.op_apply, Fin.sum_univ_two, seed, Matrix.cons_val_zero,
    Matrix.cons_val_one, Wave.plus_ket, Wave.scale_ket, inner_add_left,
    inner_add_right, inner_smul_left, inner_smul_right, Complex.conj_ofReal]
  exact seed_coeff ht h _ _ _ _

theorem seed_kernel {t : ℝ} (ht : 0 < t) (h : t ≤ T) (s r : ℝ) :
    (seed t).kernel s r = ↑(v0 s * v0 r *
      (1-t + √(7*t/8) * (h3 s + h3 r) + t * h3 s * h3 r)) := by
  simp only [Ensemble.kernel, Fin.sum_univ_two, seed, Matrix.cons_val_zero,
    Matrix.cons_val_one, Wave.plus, Wave.scale, vacuum, third, normalized,
    map_add, map_mul, Complex.conj_ofReal]
  rw [seed_coeff ht h]
  unfold v3
  push_cast
  ring

end JointEntropy.Quantum
