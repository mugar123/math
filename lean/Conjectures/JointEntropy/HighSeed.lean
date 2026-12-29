import Conjectures.JointEntropy.HighLaguerre

/-! Vacuum/high-level coherence and the exact Wigner density. The index
may be any positive integer, and the parameter ranges over (0,1/8]. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def highState (n : ℕ) (t : ℝ) : Ensemble 2 := ![
  (level 0).scale (√(1/8-t)),
  ((level 0).scale (√(7/8))).plus ((level n).scale (√t))]

theorem high_domain (n : ℕ) (t : ℝ) (i : Fin 2) : (highState n t i).InDomain := by
  fin_cases i
  · exact (level_domain 0).scale _
  · exact ((level_domain 0).scale _).plus ((level_domain n).scale _)

variable {n : ℕ} {t : ℝ}

theorem high_trace (hn : 0 < n) (ht : 0 < t) (h : t ≤ 1/8) : (highState n t).tr = 1 := by
  simp only [Ensemble.tr, highState, Matrix.cons_val_zero, Matrix.cons_val_one,
    Fin.sum_univ_two, Wave.plus_ket, Wave.scale_ket, inner_add_left, inner_add_right,
    inner_smul_left, inner_smul_right, level_norm, level_orthogonal hn.ne',
    level_orthogonal hn.ne,Complex.conj_ofReal, mul_zero, mul_one, add_zero, zero_add, ← sq]
  rw [c_sqrt_sq ht.le, c_sqrt_sq (sub_nonneg.mpr h), c_sqrt_sq (by norm_num : (0:ℝ) ≤ 7/8)]
  push_cast
  ring

theorem high_density (hn : 0 < n) (ht : 0 < t) (h : t ≤ 1/8) :
    IsDensity (highState n t).op := (highState n t).isDensity (high_trace hn ht h)

private lemma high_coeff (ht : 0 < t) (h : t ≤ 1/8) (a b c d : ℂ) :
    (↑(√(1/8-t)) * a) * (↑(√(1/8-t)) * c) +
     (↑(√(7/8 : ℝ)) * a + ↑(√t) * b) * (↑(√(7/8 : ℝ)) * c + ↑(√t) * d) =
     (1 - (t:ℂ)) * (a * c) + ↑(√(7*t/8)) * (a*d + b*c) + t * (b*d) := by
  rw [coherence t, Complex.ofReal_mul]
  have h₀ := c_sqrt_sq (sub_nonneg.mpr h)
  have h₁ := c_sqrt_sq (by norm_num : (0:ℝ) ≤ 7/8)
  have h₂ := c_sqrt_sq ht.le
  simp only [Complex.ofReal_sub, Complex.ofReal_div, Complex.ofReal_one,
    Complex.ofReal_ofNat] at h₀ h₁
  linear_combination a*c*h₀ + a*c*h₁ + b*d*h₂

theorem high_matrix (n : ℕ) (ht : 0 < t) (h : t ≤ 1/8) (f g : H) :
    ⟪f, (highState n t).op g⟫_ℂ =
    (1-(t:ℂ)) * (⟪vacuum.ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ) +
    ↑(√(7*t/8)) * (⟪vacuum.ket,g⟫_ℂ * ⟪f,(level n).ket⟫_ℂ +
                   ⟪(level n).ket,g⟫_ℂ * ⟪f,vacuum.ket⟫_ℂ) +
    t * (⟪(level n).ket,g⟫_ℂ * ⟪f,(level n).ket⟫_ℂ) := by
  simp only [Ensemble.op_apply, Fin.sum_univ_two, highState, Matrix.cons_val_zero,
    Matrix.cons_val_one, Wave.plus_ket, Wave.scale_ket, inner_add_left,
    inner_add_right, inner_smul_left, inner_smul_right, Complex.conj_ofReal,level_zero]
  exact high_coeff ht h _ _ _ _

def integrand (m n : ℕ) (x p y : ℝ) := Complex.exp (I * (-2 * p) * y) *
    ((level m).ψ (x+y) * conj ((level n).ψ (x-y)))

theorem integrand_int (m n : ℕ) (x p : ℝ) : Integrable (integrand m n x p) := by
  refine ((kernel_integrable m n x p).div_const
    (↑(√(weight m)*√(weight n)):ℂ)).congr (ae_of_all _ fun y => ?_)
  simp only [kernel,integrand,level,Complex.conj_ofReal]
  push_cast
  ring

theorem high_integrand (n : ℕ) (ht : 0 < t) (h : t ≤ 1/8) (x p y : ℝ) :
    Complex.exp (I * (-2 * p) * y) * (highState n t).kernel (x+y) (x-y) =
    (1-(t:ℂ))*integrand 0 0 x p y + ↑(√(7*t/8))*(integrand 0 n x p y + integrand n 0 x p y)
      + t*integrand n n x p y := by
  simp only [Ensemble.kernel, Fin.sum_univ_two,highState,Matrix.cons_val_zero,
    Matrix.cons_val_one, Wave.plus, Wave.scale,map_add,map_mul,Complex.conj_ofReal]
  rw [high_coeff ht h]
  unfold integrand
  ring

theorem high_dyads (n : ℕ) (ht : 0 < t) (h : t ≤ 1/8) (x p : ℝ) :
    (highState n t).wigner x p =
    (1-(t:ℂ))*dyad 0 0 x p + ↑(√(7*t/8))*(dyad 0 n x p + dyad n 0 x p)
      + t*dyad n n x p := by
  have i₀ := (integrand_int 0 0 x p).const_mul (1-(t:ℂ))
  have i₁ := ((integrand_int 0 n x p).add (integrand_int n 0 x p)).const_mul (↑(√(7*t/8)):ℂ)
  have i₂ := (integrand_int n n x p).const_mul (t:ℂ)
  unfold Ensemble.wigner
  simp_rw [high_integrand n ht h]
  erw [integral_add (i₀.add i₁) i₂, integral_add i₀ i₁]
  simp only [integral_const_mul]
  erw [integral_add (integrand_int 0 n x p) (integrand_int n 0 x p)]
  unfold integrand dyad
  ring

def radial (n : ℕ) (z : ℝ × ℝ) := diag n (2*(z.1^2+z.2^2))-1
def interference (n : ℕ) (z : ℝ × ℝ) := (B z.1 z.2 ^ n).re / √(weight n)
def highZ (n : ℕ) (t : ℝ) (z : ℝ × ℝ) :=
  t*radial n z + 2*√(7*t/8)*interference n z
def highW (n : ℕ) (t : ℝ) (z : ℝ × ℝ) := gauss z * (1 + highZ n t z)

lemma BA_conj (x p : ℝ) : conj (B x p) = A x p := by
  simp [B,A,sub_eq_add_neg,map_ofNat]

theorem high_wigner (n : ℕ) (ht : 0 < t) (h : t ≤ 1/8) (x p : ℝ) :
    (highState n t).wigner x p = ↑(highW n t (x,p)) := by
  rw [high_dyads n ht h,dyad_diag,diag_zero,mul_one,dyad_vacL,dyad_vacR,dyad_diag]
  simp only [highW,highZ,radial,interference]
  push_cast
  have hr (v : ℂ) : (↑v.re:ℂ) = (v + conj v)/2 := by apply Complex.ext <;> simp
  rw [← BA_conj, ← map_pow, hr]
  ring

end JointEntropy.High
