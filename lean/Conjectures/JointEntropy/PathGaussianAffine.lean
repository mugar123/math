import Conjectures.JointEntropy.PathGaussian
import Conjectures.JointEntropy.PathUnitary

/-! Gaussian amplitudes are closed under real affine transformations
of the canonical pair. The imaginary part of the logarithmic slope
transforms by the determinant divided by a positive squared norm. -/

open Real MeasureTheory
open Complex (I)
open scoped SchwartzMap
noncomputable section
namespace JointEntropy.Path
open Quantum High

variable {a b c d : ℝ} {f : S}

/-- Nonsingularity of the real matrix rules out a pole and preserves a
nonreal slope, for both signs of the determinant. -/
theorem affine_slope {z : ℂ} (hz : z.im ≠ 0) (hd : a*d - b*c ≠ 0) :
    (a:ℂ) + b*z ≠ 0 ∧ (((c:ℂ) + d*z)/(a + b*z)).im ≠ 0 := by
  have hn : ((c:ℂ) + d*z).im * ((a:ℂ) + b*z).re -
      ((c:ℂ) + d*z).re * ((a:ℂ) + b*z).im ≠ 0 := by
    convert mul_ne_zero hd hz using 1
    simp only [Complex.add_im, Complex.add_re, Complex.ofReal_im, Complex.ofReal_re,
      Complex.mul_im, Complex.mul_re]
    ring
  have ha : (a:ℂ) + b*z ≠ 0 := by
    intro he
    apply hn
    simp [he]
  refine ⟨ha, ?_⟩
  rw [Complex.div_im, ← sub_div]
  exact div_ne_zero hn (Complex.normSq_pos.mpr ha).ne'

/-- The transformation laws need only hold on the particular input vector. -/
theorem IsGaussian.affine (hf : IsGaussian f) {U : S ≃L[ℂ] S}
    {q p : ℂ} (hd : a*d - b*c ≠ 0)
    (hx : X (U f) = U ((a:ℂ) • X f + (b:ℂ) • P f + q • f))
    (hp : P (U f) = U ((c:ℂ) • X f + (d:ℂ) • P f + p • f)) :
    IsGaussian (U f) := by
  obtain ⟨hne, z, w, hz, h⟩ := hf
  obtain ⟨ha, hr⟩ := affine_slope hz hd
  let r := ((c:ℂ) + d*z)/(a + b*z)
  refine ⟨(map_ne_zero_iff U U.injective).mpr hne, r, (p+d*w)-r*(q+b*w), hr, ?_⟩
  have hx' : X (U f) = ((a:ℂ) + b*z) • U (X f) + (q + b*w) • U f := by
    rw [hx, h]
    simp only [map_add, map_smul]
    module
  have hp' : P (U f) = ((c:ℂ) + d*z) • U (X f) + (p + d*w) • U f := by
    rw [hp, h]
    simp only [map_add, map_smul]
    module
  have hr' : r * (a + b*z) = c + d*z := div_mul_cancel₀ _ ha
  rw [hx', hp', smul_add, smul_smul, hr']
  module

theorem IsGaussian.linear (hf : IsGaussian f) {U : S ≃L[ℂ] S}
    (hd : a*d - b*c ≠ 0)
    (hx : X (U f) = U ((a:ℂ) • X f + (b:ℂ) • P f))
    (hp : P (U f) = U ((c:ℂ) • X f + (d:ℂ) • P f)) :
    IsGaussian (U f) :=
  hf.affine (q := 0) (p := 0) hd (by simpa using hx) (by simpa using hp)

theorem IsGaussian.physical (hf : IsGaussian f) : IsGaussian (physical f) := by
  refine hf.linear (by norm_num : (0:ℝ)*0 - 1*(-1) ≠ 0) ?_ ?_
  · simp [X_physical]
  · simp [P_physical]

theorem IsGaussian.tri (hf : IsGaussian f) (ha : 0 < a) (b : ℝ) :
    IsGaussian (tri ha b f) := by
  have hd : a⁻¹*a - 0*b ≠ 0 := by rw [zero_mul, sub_zero, inv_mul_cancel₀ ha.ne']; exact one_ne_zero
  exact hf.linear hd (by simp [X_tri]) (P_tri ha b f)

theorem IsGaussian.evol (hf : IsGaussian f) (r : ℝ) : IsGaussian (evol r f) := by
  have hd : cosh r * cosh r - sinh r * sinh r ≠ 0 := by
    rw [← sq, ← sq, Real.cosh_sq_sub_sinh_sq]
    exact one_ne_zero
  exact hf.linear hd (X_evol r f) (P_evol r f)

/-- Position and momentum densities are strictly positive all along
the hyperbolic evolution of any Gaussian input. -/
theorem IsGaussian.evol_pos (hf : IsGaussian f) (r x : ℝ) :
    0 < ‖Path.evol r f x‖^2 ∧ 0 < ‖Path.physical (Path.evol r f) x‖^2 :=
  ⟨(hf.evol r).density_pos x, (hf.evol r).physical.density_pos x⟩








end JointEntropy.Path
