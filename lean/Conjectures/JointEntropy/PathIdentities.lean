import Conjectures.JointEntropy.PathRevised
import Mathlib.Analysis.SpecialFunctions.Arsinh

/-! Evenness and the first moment of the momentum distribution for
a real amplitude. The second-moment Fisher bound hence computes
the variance as well. -/
open MeasureTheory Real
open scoped ComplexConjugate
noncomputable section
namespace JointEntropy.Barrier
open Quantum

theorem momentum_real_even (f : Wave) (h : ∀ x, conj (f.ψ x) = f.ψ x) (p : ℝ) :
    f.momentum (-p) = conj (f.momentum p) := by
  rw [Wave.momentum, Wave.momentum, map_div₀, Complex.conj_ofReal, ← integral_conj]
  congr 1
  apply integral_congr_ae
  filter_upwards with x
  simp [Wave.modulated, ← Complex.exp_conj, h]

theorem momentum_real_mean {f : Wave} (hd : f.InDomain)
    (h : ∀ x, conj (f.ψ x) = f.ψ x) :
    HasRaw (fun p => ‖f.momentum p‖^2) 1 0 := by
  simp only [HasRaw, raw, pow_one]
  let g := fun p => ‖f.momentum p‖^2 * p
  constructor
  · have hi := (momentum_mass hd).1.add (momentum_second hd).1
    refine hi.mono' ((momentum_mass hd).1.aestronglyMeasurable.mul
      aestronglyMeasurable_id) ?_
    filter_upwards with p
    simp only [Pi.add_apply, Cov.kineticDensity, norm_mul, Real.norm_eq_abs, abs_of_nonneg
      (sq_nonneg ‖f.momentum p‖)]
    have hp : |p| ≤ 1+p^2 := by nlinarith [sq_abs p, sq_nonneg (|p|-1)]
    simpa only [mul_add, mul_one] using mul_le_mul_of_nonneg_left hp (sq_nonneg ‖f.momentum p‖)
  · have hk := integral_neg_eq_self g volume
    have ho : (fun x => g (-x)) = (fun x => -(g x)) := by
      funext x
      simp only [g, momentum_real_even f h, Complex.norm_conj, mul_neg]
    rw [ho, integral_neg] at hk
    change (∫ x, g x) = 0
    linarith

end JointEntropy.Barrier

namespace JointEntropy.Path
open Barrier

lemma log_m {A : ℝ} (hA : 0 ≤ A) (u : ℝ) :
    log (m A u) = log (√(A+1/4)) - arsinh (u / √(A+1/4)) := by
  let d := A+1/4
  have hd : 0 < d := by unfold d; positivity
  have hs : 0 < √d := sqrt_pos_of_pos hd
  have hv := V_pos hA u
  have hh : √(1+(u/√d)^2) = V A u/√d := by
    rw [← sq_eq_sq₀ (by positivity) (by positivity), sq_sqrt (by positivity),
      div_pow, div_pow, sq_sqrt hd.le, V_sq hA]
    change 1+u^2/d = (d+u^2)/d
    field_simp
  have hm : exp (-arsinh (u/√d)) = m A u/√d := by
    rw [← cosh_sub_sinh, cosh_arsinh, sinh_arsinh, hh, ← sub_div, m]
  have ht := congrArg log hm
  rw [log_exp, log_div (m_pos hA u).ne' hs.ne'] at ht
  change log (m A u) = log (√d) - arsinh (u/√d)
  linarith

theorem time_arsinh {A : ℝ} (hA : 0 ≤ A) (c u : ℝ) :
    time A c u = (arsinh (u / √(A+1/4)) - arsinh (c / √(A+1/4)))/2 := by
  rw [time, log_m hA, log_m hA]
  ring

end JointEntropy.Path
