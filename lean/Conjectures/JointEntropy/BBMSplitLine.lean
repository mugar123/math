import Conjectures.JointEntropy.BBMSplit

/-! The Hermite transform at finite cutoff, viewed both as an L² vector
and as a pointwise sum. The rows after splitting obey the lowering
equation, and orthogonality integrates their squared norms. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

def vector (N : ℕ) (c : ℕ → ℂ) : H := ∑ j ∈ range (N+1), c j • (level j).ket

def synth (N : ℕ) (c : ℕ → ℂ) (x : ℝ) : ℂ :=
  ∑ j ∈ range (N+1), c j * (level j).ψ x

def row (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (k : ℕ) : ℝ → ℂ :=
  synth N (fun j => entry c t j k)

/-- Marginal density as a sum over the unobserved oscillator index. -/
def law (N : ℕ) (c : ℕ → ℂ) (t x : ℝ) : ℝ :=
  ∑ k ∈ range (N+1), ‖row N c t k x‖ ^ 2

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ}

theorem vector_ae (N : ℕ) (c : ℕ → ℂ) : ⇑(vector N c) =ᵐ[volume] synth N c := by
  refine (Lp.coeFn_fun_finsetSum (range (N+1)) (fun j => c j • (level j).ket)).trans ?_
  filter_upwards [ae_all_iff.mpr (fun j => (level j).ae_ket),
    ae_all_iff.mpr (fun j => Lp.coeFn_smul (c j) (level j).ket)] with x he hg
  refine sum_congr rfl fun j _ => ?_
  rw [hg j, Pi.smul_apply, he j, smul_eq_mul]

theorem vector_norm (N : ℕ) (c : ℕ → ℂ) : ‖vector N c‖ ^ 2 = mass N c := by
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ), vector, Fock.orthonormal.inner_sum,
    RCLike.re_to_complex, Complex.re_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re, Complex.normSq_eq_norm_sq]

theorem synth_mem (N : ℕ) (c : ℕ → ℂ) : MemLp (synth N c) 2 volume :=
  (Lp.memLp _).ae_eq (vector_ae N c)

theorem synth_integral (N : ℕ) (c : ℕ → ℂ) :
    (∫ x, ‖synth N c x‖ ^ 2) = mass N c :=
  (Cov.ket_norm_integral (vector_ae N c)).symm.trans (vector_norm N c)

@[fun_prop] theorem synth_continuous (N : ℕ) (c : ℕ → ℂ) : Continuous (synth N c) := by
  unfold synth
  fun_prop

theorem level_lower (n : ℕ) (x : ℝ) :
    HasDerivAt (level n).ψ
      (↑(√(2*(n:ℝ))) * (level (n-1)).ψ x - (x:ℂ) * (level n).ψ x) x := by
  refine ((phi_deriv n x).div_const (√(weight n))).ofReal_comp.congr_deriv ?_
  simp only [level, ← Complex.ofReal_mul, ← Complex.ofReal_sub]
  apply congrArg Complex.ofReal
  cases n with
  | zero => simp [neg_div, mul_div_assoc]
  | succ n =>
    rw [Nat.add_sub_cancel, weight_succ, Nat.cast_succ, Real.sqrt_mul (by positivity)]
    have hn : 0 < 2*(n+1:ℝ) := by positivity
    have hw := weight_pos n
    field_simp
    rw [Real.sq_sqrt hn.le]
    ring

/-- Differentiating a synthesis lowers its coefficients and subtracts
the multiplication operator. The top boundary vanishes by the cutoff. -/
theorem synth_deriv (h : Cut N c) (x : ℝ) :
    HasDerivAt (synth N c) (synth N (lower c) x - (x:ℂ)*synth N c x) x := by
  refine (HasDerivAt.fun_sum (u := range (N+1))
    (fun j _ => (level_lower j x).const_mul (c j))).congr_deriv ?_
  simp only [mul_sub, sum_sub_distrib, synth, mul_sum]
  congr 1
  · rw [sum_range_succ', sum_range_succ (fun j => lower c j * (level j).ψ x)]
    simp only [Nat.cast_zero, mul_zero, Real.sqrt_zero, Complex.ofReal_zero,
      zero_mul, add_zero, lower, h (N+1) (by omega), Nat.add_sub_cancel, Nat.cast_succ]
    exact sum_congr rfl fun j _ => by ring
  · exact sum_congr rfl fun j _ => by ring

lemma row_cut (h : Cut N c) (t : ℝ) (k : ℕ) : Cut N (fun j => entry c t j k) := by
  intro j hj
  simp [entry, h (j+k) (by omega)]

theorem row_deriv (h : Cut N c) (t : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (row N c t k) (↑(√t) * row N (lower c) t k x - (x:ℂ)*row N c t k x) x := by
  refine (synth_deriv (row_cut h t k) x).congr_deriv ?_
  simp only [row, synth, mul_sum]
  congr 1
  refine sum_congr rfl fun j _ => ?_
  change (↑(√(2*(j+1:ℝ))) * entry c t (j+1) k) * _ = _
  rw [entry_lower, mul_assoc]

theorem row_mem (N : ℕ) (c : ℕ → ℂ) (t : ℝ) (k : ℕ) :
    MemLp (row N c t k) 2 volume := synth_mem _ _

theorem law_integrable (N : ℕ) (c : ℕ → ℂ) (t : ℝ) : Integrable (law N c t) :=
  integrable_finsetSum _ fun k _ => (row_mem N c t k).norm.integrable_sq

theorem law_mass (h : Cut N c) (ht : t ∈ Icc (0:ℝ) 1) :
    (∫ x, law N c t x) = mass N c := by
  unfold law
  rw [integral_finsetSum _ fun k _ => (row_mem N c t k).norm.integrable_sq]
  simp_rw [row, synth_integral]
  exact entry_mass h ht






end JointEntropy.BBM.Split
