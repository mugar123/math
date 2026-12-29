import Conjectures.JointEntropy.PathBalanceForm

/-! Exact transformation of the two measured laws. The physical Fourier
normalization gives reflection when applied twice. Displacement and dilation
give translations and reciprocal changes of scale, respectively. -/

open Real MeasureTheory FourierTransform
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path.Balance
open Quantum Cov

variable {a : ℝ}

theorem tri_zero (ha : 0 < a) (f : S) (x : ℝ) :
    tri ha 0 f x = (√a:ℂ) * f (a*x) := by
  simp [tri_apply, triangularAction, phase]

theorem physical_displace (q p : ℝ) (f : S) (x : ℝ) :
    physical (displace q p f) x = Complex.exp (-I * (x-p) * q) * physical f (x-p) := by
  have he : (Fock.asWave (displace q p f)).modulated x =
      fun t => Complex.exp (-I * (x-p) * q) * (Fock.asWave f).modulated (x-p) (t-q) := by
    funext t
    rw [displace_wave]
    simp only [Wave.modulated, Wave.shift, ← mul_assoc, ← Complex.exp_add]
    push_cast
    ring_nf
  rw [physical_asWave, physical_asWave, Wave.momentum, Wave.momentum, he, integral_const_mul,
    integral_sub_right_eq_self, mul_div_assoc]

theorem physical_tri (ha : 0 < a) (f : S) :
    physical (tri ha 0 f) = tri (inv_pos.mpr ha) 0 (physical f) := by
  ext x
  have he : (Fock.asWave (tri ha 0 f)).modulated x =
      fun t => (√a:ℂ) * (Fock.asWave f).modulated (a⁻¹*x) (a*t) := by
    funext t
    simp only [Wave.modulated, Fock.asWave, tri_zero]
    rw [mul_left_comm]
    have ha' := Complex.ofReal_ne_zero.mpr ha.ne'
    push_cast
    rw [show -I * ((a:ℂ)⁻¹ * x) * ((a:ℂ) * t) = -I * x * t by field_simp]
  rw [tri_zero, physical_asWave, physical_asWave, Wave.momentum, Wave.momentum, he,
    integral_const_mul, Measure.integral_comp_mul_left ((Fock.asWave f).modulated (a⁻¹*x)),
    abs_of_pos (inv_pos.mpr ha), Complex.real_smul, ← mul_assoc, Real.sqrt_inv,
    ← mul_div_assoc]
  have h : (√a:ℂ) * (↑(a⁻¹) : ℂ) = (↑((√a)⁻¹) : ℂ) := by
    rw [← Complex.ofReal_mul]
    congr 1
    rw [← div_eq_mul_inv, div_eq_iff ha.ne', ← div_eq_inv_mul,
      eq_div_iff (sqrt_pos_of_pos ha).ne', Real.mul_self_sqrt ha.le]
  rw [h]

theorem physical_twice (f : S) (x : ℝ) : physical (physical f) x = f (-x) := by
  let ha : 0 < (2*π)⁻¹ := by positivity
  have hp (g : S) : physical g = tri ha 0 (𝓕 g) := rfl
  rw [hp f, physical_tri, hp (𝓕 f)]
  have he : tri (inv_pos.mpr ha) 0 (tri ha 0 (𝓕 (𝓕 f))) = 𝓕 (𝓕 f) := by
    ext y
    have ht (g : S) : ⇑(tri ha 0 g) = triangularAction _ 0 g := funext (tri_apply ha 0 g)
    rw [tri_apply, ht]
    simpa only [neg_zero] using triangularAction_left ha 0 (𝓕 (𝓕 f) : S) y
  rw [he]
  have h := congrArg (fun g : S => g (-x)) (fourierInv_fourier_eq (F := S) f)
  change (𝓕 (𝓕 f)) (- -x) = f (-x) at h
  rwa [neg_neg] at h

variable {n : ℕ}

def law (f : Fin n → S) (x : ℝ) := ∑ i, ‖f i x‖^2

theorem bornX_eq (f : Fin n → S) : (waves f).bornX = law f := rfl

theorem bornP_eq (f : Fin n → S) : (waves f).bornP = law (physical ∘ f) := by
  funext x
  exact Finset.sum_congr rfl fun _ _ => by rw [Function.comp_apply, physical_asWave]; rfl

theorem displace_X (f : Fin n → S) (q p : ℝ) :
    law (displace q p ∘ f) = fun x => law f (x-q) := by
  funext x
  simp [law, displace_apply, Complex.norm_exp]

theorem displace_P (f : Fin n → S) (q p : ℝ) :
    law (physical ∘ (displace q p ∘ f)) = fun x => law (physical ∘ f) (x-p) := by
  funext x
  simp [law, physical_displace, Complex.norm_exp]

theorem tri_X (ha : 0 < a) (f : Fin n → S) :
    law (tri ha 0 ∘ f) = fun x => a * law f (a*x) := by
  funext x
  simp only [law, Function.comp_apply, tri_zero, norm_mul, mul_pow, Complex.norm_real,
    Real.norm_eq_abs, sq_abs, Real.sq_sqrt ha.le, Finset.mul_sum]

theorem tri_P (ha : 0 < a) (f : Fin n → S) :
    law (physical ∘ (tri ha 0 ∘ f)) = fun x => a⁻¹ * law (physical ∘ f) (a⁻¹*x) := by
  have he : physical ∘ (tri ha 0 ∘ f) = tri (inv_pos.mpr ha) 0 ∘ (physical ∘ f) :=
    funext fun _ => physical_tri ha _
  rw [he, tri_X]

theorem physical_P (f : Fin n → S) :
    law (physical ∘ (physical ∘ f)) = fun x => law f (-x) := by
  funext x
  simp only [law, Function.comp_apply, physical_twice]








end JointEntropy.Path.Balance
