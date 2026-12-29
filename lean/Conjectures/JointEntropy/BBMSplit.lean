import Conjectures.JointEntropy.BBMPairWave
import Conjectures.JointEntropy.FockSchwartz

/-! Beam splitter on a finite Hermite expansion with a vacuum ancilla.
Input coefficients are extended by zero beyond the inclusive cutoff.
The binomial transform acts isometrically, and lowering either output
gives the image of the same lowered input with the corresponding
transmission amplitude. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

def Cut (N : ℕ) (c : ℕ → ℂ) : Prop := ∀ n, N < n → c n = 0

def mass (N : ℕ) (c : ℕ → ℂ) : ℝ := ∑ j ∈ range (N+1), ‖c j‖ ^ 2

def cost (N : ℕ) (c : ℕ → ℂ) : ℝ := ∑ j ∈ range (N+1), 2*j*‖c j‖ ^ 2

/-- Fourier rotation, with the convention exp(−ipx). -/
def turn (c : ℕ → ℂ) (j : ℕ) : ℂ := (-I)^j * c j

/-- Action of ∂ + x, including its factor √2. -/
def lower (c : ℕ → ℂ) (j : ℕ) : ℂ := ↑(√(2*(j+1:ℝ))) * c (j+1)

def entry (c : ℕ → ℂ) (t : ℝ) (j k : ℕ) : ℂ :=
  ↑(√((j+k).choose j : ℝ)) * ↑(√t)^j * ↑(√(1-t))^k * c (j+k)

variable {N : ℕ} {c : ℕ → ℂ} {t : ℝ}

lemma Cut.turn (h : Cut N c) : Cut N (turn c) := by
  intro n hn
  simp [Split.turn, h n hn]

lemma Cut.lower (h : Cut N c) : Cut N (lower c) := by
  intro n hn
  simp [Split.lower, h (n+1) (by omega)]

lemma mass_turn (N : ℕ) (c : ℕ → ℂ) : mass N (turn c) = mass N c := by
  simp [mass, turn]

lemma lower_turn (c : ℕ → ℂ) (j : ℕ) : lower (turn c) j = -I * turn (lower c) j := by
  unfold lower turn
  rw [pow_succ]
  ring

lemma lower_mass (h : Cut N c) : mass N (lower c) = cost N c := by
  unfold mass cost
  rw [sum_range_succ, sum_range_succ']
  simp only [lower, h (N+1) (by omega), mul_zero, norm_zero, ne_eq, OfNat.ofNat_ne_zero,
    not_false_eq_true, zero_pow, Nat.cast_zero, add_zero, zero_mul, norm_mul, mul_pow,
    Complex.norm_real, Real.norm_eq_abs, sq_abs, Real.sq_sqrt (by positivity : 0 ≤ 2*((_:ℕ)+1:ℝ)),
    Nat.cast_add, Nat.cast_one]

lemma entry_swap (c : ℕ → ℂ) (t : ℝ) (j k : ℕ) :
    entry c (1-t) k j = entry c t j k := by
  unfold entry
  rw [sub_sub_cancel, Nat.add_comm k j, Nat.choose_symm_add (a := j) (b := k)]
  ring

lemma entry_turn (c : ℕ → ℂ) (t : ℝ) (j k : ℕ) :
    I^j * entry (turn c) (1-t) k j = (-I)^k * entry c t j k := by
  rw [entry_swap]
  have hi : I^j * (-I)^j = 1 := by rw [← mul_pow, mul_neg, Complex.I_mul_I, neg_neg, one_pow]
  unfold entry turn
  rw [pow_add]
  linear_combination (-I)^k * ↑(√((j+k).choose j : ℝ)) * ↑(√t)^j * ↑(√(1-t))^k * c (j+k) * hi

private lemma root_choose (j k : ℕ) :
    √(2*(j+1:ℝ)) * √((j+1+k).choose (j+1) : ℝ) =
    √((j+k).choose j : ℝ) * √(2*((j+k:ℕ)+1:ℝ)) := by
  rw [← Real.sqrt_mul (by positivity), ← Real.sqrt_mul (by positivity)]
  congr 1
  have he := congrArg (Nat.cast : ℕ → ℝ) (Nat.add_one_mul_choose_eq (j+k) j)
  rw [show j+1+k = j+k+1 by omega]
  push_cast at he ⊢
  linear_combination -2 * he

theorem entry_lower (c : ℕ → ℂ) (t : ℝ) (j k : ℕ) :
    ↑(√(2*(j+1:ℝ))) * entry c t (j+1) k = ↑(√t) * entry (lower c) t j k := by
  have he := congrArg Complex.ofReal (root_choose j k)
  simp only [Complex.ofReal_mul] at he
  unfold entry lower
  rw [pow_succ, show j+1+k = j+k+1 by omega]
  rw [show j+1+k = j+k+1 by omega] at he
  linear_combination ↑(√t)^j * ↑(√t) * ↑(√(1-t))^k * c (j+k+1) * he

lemma entry_lower_right (c : ℕ → ℂ) (t : ℝ) (j k : ℕ) :
    ↑(√(2*(k+1:ℝ))) * entry c t j (k+1) = ↑(√(1-t)) * entry (lower c) t j k := by
  simpa only [entry_swap] using entry_lower c (1-t) k j

lemma entry_sq (c : ℕ → ℂ) (ht : t ∈ Icc (0:ℝ) 1) (j k : ℕ) :
    ‖entry c t j k‖ ^ 2 =
      t ^ j * (1-t) ^ k * ((j+k).choose j:ℝ) * ‖c (j+k)‖ ^ 2 := by
  simp only [entry, norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, mul_pow,
    pow_right_comm _ j 2, pow_right_comm _ k 2, sq_abs, Real.sq_sqrt ht.1,
    Real.sq_sqrt (sub_nonneg.mpr ht.2), Real.sq_sqrt (Nat.cast_nonneg _)]
  ring

/-- Each fixed-number sector splits according to a binomial law. -/
lemma sector (c : ℕ → ℂ) (ht : t ∈ Icc (0:ℝ) 1) (n : ℕ) :
    (∑ j ∈ range (n+1), ‖entry c t j (n-j)‖ ^ 2) = ‖c n‖ ^ 2 := by
  have h : (∑ j ∈ range (n+1), t^j * (1-t)^(n-j) * n.choose j) = 1 := by
    rw [← add_pow, add_sub_cancel, one_pow]
  conv_rhs => rw [← one_mul (‖c n‖^2), ← h, sum_mul]
  refine sum_congr rfl fun j hj => ?_
  rw [entry_sq c ht, Nat.add_sub_of_le (Nat.le_of_lt_succ (mem_range.mp hj))]

theorem entry_mass (h : Cut N c) (ht : t ∈ Icc (0:ℝ) 1) :
    (∑ k ∈ range (N+1), ∑ j ∈ range (N+1), ‖entry c t j k‖ ^ 2) = mass N c := by
  rw [sum_comm]
  calc
    _ = ∑ j ∈ range (N+1), ∑ k ∈ range (N+1-j), ‖entry c t j k‖ ^ 2 := by
      refine sum_congr rfl fun j _ => (sum_subset (range_mono (Nat.sub_le _ _)) ?_).symm
      intro k _ hkj
      simp only [Finset.mem_range] at hkj
      simp [entry, h (j+k) (by omega)]
    _ = _ := by
      rw [← sum_range_diag_flip (N+1) (fun j k => ‖entry c t j k‖ ^ 2)]
      exact sum_congr rfl fun n _ => sector c ht n






end JointEntropy.BBM.Split
