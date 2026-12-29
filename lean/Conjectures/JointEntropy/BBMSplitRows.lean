import Conjectures.JointEntropy.BBMSplitEndpoints
import Conjectures.JointEntropy.BBMPairFlow

/-! Space and transmission derivatives of one row. The time derivative
counts the two output occupation numbers with opposite signs. The
space derivative lowers the measured number. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

def counted (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (k : ℕ) (x : ℝ) : ℂ :=
  ∑ j ∈ range (N+1), (j:ℂ) * entry c t j k * (level j).ψ x

def residual (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (k : ℕ) (x : ℝ) : ℂ :=
  ↑(√t) * row N (lower c) t k x

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ}

private lemma sqrt_power {f : ℝ → ℝ} {a : ℝ} (hd : HasDerivAt f a t)
    (hp : 0 < f t) (n : ℕ) :
    HasDerivAt (fun s => (√(f s))^n) (n*a/(2*f t) * (√(f t))^n) t := by
  refine ((hd.sqrt hp.ne').pow n).congr_deriv ?_
  cases n with
  | zero => simp
  | succ n =>
    rw [Nat.add_sub_cancel, pow_succ]
    field_simp
    rw [Real.sq_sqrt hp.le]

lemma entry_dt (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) (j k : ℕ) :
    HasDerivAt (fun s => entry c s j k)
      ((↑((j:ℝ)/(2*t)):ℂ) * entry c t j k -
        (↑((k:ℝ)/(2*(1-t))):ℂ) * entry c t j k) t := by
  have hd := (sqrt_power (hasDerivAt_id' t) ht.1 j).ofReal_comp
  have he := (sqrt_power ((hasDerivAt_id' t).const_sub 1) (sub_pos.mpr ht.2) k).ofReal_comp
  simp only [Complex.ofReal_pow] at hd he
  refine ((((hd.const_mul (↑(√((j+k).choose j:ℝ)):ℂ)).fun_mul he).mul_const
    (c (j+k)))).congr_deriv ?_
  unfold entry
  push_cast
  ring

theorem row_dt (N : ℕ) (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) (k : ℕ) (x : ℝ) :
    HasDerivAt (fun s => row N c s k x)
      ((1/(2*t)) • counted N c t k x - ((k:ℝ)/(2*(1-t))) • row N c t k x) t := by
  refine (HasDerivAt.fun_sum (u := range (N+1))
    (fun j _ => (entry_dt c ht j k).mul_const ((level j).ψ x))).congr_deriv ?_
  simp only [counted, row, synth, Complex.real_smul, mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun j _ => ?_
  push_cast
  ring

lemma level_raise (j : ℕ) (x : ℝ) : HasDerivAt (level j).ψ
    ((x:ℂ) * (level j).ψ x - ↑(√(2*(j+1:ℝ))) * (level (j+1)).ψ x) x := by
  refine (level_deriv j x).congr_deriv ?_
  simp only [level, ← Complex.ofReal_mul, ← Complex.ofReal_sub]
  apply congrArg Complex.ofReal
  rw [weight_succ, Real.sqrt_mul (by positivity : 0 ≤ 2*(j+1:ℝ))]
  have hw := weight_pos j
  field_simp

private lemma residual_raise (h : Cut N c) (t : ℝ) (k : ℕ) (x : ℝ) :
    (∑ j ∈ range (N+1), (↑(√t):ℂ) * (entry (lower c) t j k *
      (↑(√(2*(j+1:ℝ))) * (level (j+1)).ψ x))) = 2 * counted N c t k x := by
  have hz : entry (lower c) t N k = 0 := by
    simp [entry, lower, h (N+k+1) (by omega)]
  rw [counted, mul_sum, sum_range_succ, sum_range_succ'
    (fun j => (2:ℂ)*((j:ℂ)*entry c t j k*(level j).ψ x))]
  simp only [hz, Nat.cast_zero, zero_mul, mul_zero, add_zero]
  refine sum_congr rfl fun j _ => ?_
  rw [← mul_assoc, ← entry_lower, mul_mul_mul_comm, ← sq, c_sqrt_sq (by positivity)]
  push_cast
  ring

theorem residual_dx (h : Cut N c) (t : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (residual N c t k)
      (x • residual N c t k x - (2:ℝ) • counted N c t k x) x := by
  refine ((HasDerivAt.fun_sum (u := range (N+1))
    (fun j _ => (level_raise j x).const_mul (entry (lower c) t j k))).const_mul
      (↑(√t):ℂ)).congr_deriv ?_
  simp only [mul_sub, sum_sub_distrib, mul_sum, Complex.real_smul, Complex.ofReal_ofNat]
  rw [residual_raise h]
  congr 1
  simp only [residual, row, synth, mul_sum]
  exact sum_congr rfl fun j _ => by ring

/-- After lowering the measured output, one can equally well lower
the other output with the appropriate rescaling. -/
lemma residual_relation (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (k : ℕ) (x : ℝ) :
    (↑(√(1-t)):ℂ) * residual N c t k x =
      (↑(√t):ℂ) * (↑(√(2*(k+1:ℝ))) * row N c t (k+1) x) := by
  simp only [residual, row, synth, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [mul_left_comm, ← mul_assoc (↑(√(1-t)):ℂ), ← entry_lower_right, mul_assoc]

lemma residual_sq (N : ℕ) (c : ℕ → ℂ) (ht : t ∈ Ioo (0:ℝ) 1) (k : ℕ) (x : ℝ) :
    ‖residual N c t k x‖ ^ 2 / (2*t) =
      ((k+1:ℝ)/(1-t)) * ‖row N c t (k+1) x‖ ^ 2 := by
  have he := congrArg (fun z : ℂ => ‖z‖^2) (residual_relation N c t k x)
  have ht' := sub_pos.mpr ht.2
  have hp := ht.1
  simp only [norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs,
    Real.sq_sqrt ht'.le, Real.sq_sqrt hp.le, Real.sq_sqrt (by positivity : 0 ≤ 2*(k+1:ℝ))] at he
  field_simp
  linarith only [he]

lemma residual_sum (h : Cut N c) (ht : t ∈ Ioo (0:ℝ) 1) (x : ℝ) :
    (∑ k ∈ range (N+1), ‖residual N c t k x‖ ^ 2 / (2*t)) =
    ∑ k ∈ range (N+1), ((k:ℝ)/(1-t)) * ‖row N c t k x‖ ^ 2 := by
  have hz : row N c t (N+1) x = 0 := by
    unfold row synth
    exact sum_eq_zero fun j _ => by simp [entry, h (j+(N+1)) (by omega)]
  simp_rw [residual_sq N c ht]
  rw [sum_range_succ, sum_range_succ'
    (fun k => ((k:ℝ)/(1-t)) * ‖row N c t k x‖ ^ 2)]
  simp [hz]





end JointEntropy.BBM.Split
