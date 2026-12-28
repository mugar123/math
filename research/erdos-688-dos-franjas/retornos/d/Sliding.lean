import HalfEnergy
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Sliding dyadic windows for Erdős 688. Positions start at zero. -/

namespace Erdos688.HalfEnergy.Sliding
noncomputable section
open Real Finset

def phi (x : ℝ) : ℝ := x - 1 + exp (-x)

theorem phi_nonneg (x : ℝ) : 0 ≤ phi x := by
  unfold phi
  linarith only [Real.add_one_le_exp (-x)]

def cost (x y : ℝ) : ℝ := exp (-((x+y)/2)) * ((x-y)/2)^2

theorem two (x y : ℝ) :
    cost x y + 2 * phi ((x+y)/2) ≤ phi x + phi y := by
  have b := exp_split ((x+y)/2) ((x-y)/2)
  unfold coef at b
  rw [mul_pow, sq, ← exp_add, show -( (x+y)/2 ) / 2 + -( (x+y)/2 ) / 2 =
        -((x+y)/2) by ring, show (x+y)/2+(x-y)/2=x by ring,
      show (x+y)/2-(x-y)/2=y by ring] at b
  unfold cost phi
  linarith only [b]

def mean (f : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, i => f i
  | k+1, i => (mean f k i + mean f k (i+2^k))/2

def energy (f : ℕ → ℝ) (M k : ℕ) :=
  ∑ i ∈ range (M+1-2^(k+1)), cost (mean f k i) (mean f k (i+2^k))

def pot (f : ℕ → ℝ) (M k : ℕ) :=
  ∑ i ∈ range (M+1-2^k), phi (mean f k i)

theorem crop (u : ℕ → ℝ) (hu : ∀ i, 0 ≤ u i) (a b k : ℕ) (hk : k + a ≤ b) :
    ∑ i ∈ range a, u (k+i) ≤ ∑ i ∈ range b, u i := by
  have h : ∑ i ∈ range (k+a), u i ≤ ∑ i ∈ range b, u i :=
    sum_le_sum_of_subset_of_nonneg (range_mono hk) (by intros i _ _; exact hu i)
  rw [sum_range_add] at h
  exact le_trans (le_add_of_nonneg_left (sum_nonneg (fun i _ => hu i))) h

theorem step (f : ℕ → ℝ) (M k : ℕ) :
    energy f M k + 2 * pot f M (k+1) ≤ 2 * pot f M k := by
  by_cases hk : M+1 ≤ 2^(k+1)
  · have h : 0 ≤ pot f M k := sum_nonneg (fun _ _ => phi_nonneg _)
    simp only [energy, pot, Nat.sub_eq_zero_of_le hk, range_zero,
      sum_empty, mul_zero, add_zero]
    exact mul_nonneg (by norm_num) h
  let a := M+1-2^(k+1)
  let b := M+1-2^k
  let u := fun i => phi (mean f k i)
  have hc : 2^k+a ≤ b := by
    dsimp [a, b]
    rw [pow_succ] at hk ⊢
    omega
  have hl := crop u (fun _ => phi_nonneg _) a b 0 ((Nat.add_le_add_right (Nat.zero_le (2^k)) a).trans hc)
  simp only [zero_add] at hl
  have hr := crop u (fun _ => phi_nonneg _) a b (2^k) hc
  have h := sum_le_sum (s := range a) (fun i _ =>
    two (mean f k i) (mean f k (i+2^k)))
  rw [sum_add_distrib, ← mul_sum, sum_add_distrib] at h
  have hr' : ∑ i ∈ range a, u (i+2^k) ≤ ∑ i ∈ range b, u i := by
    simpa only [Nat.add_comm (2^k)] using hr
  rw [two_mul (pot f M k)]
  exact h.trans (add_le_add hl hr')

theorem all_starts (f : ℕ → ℝ) (M K : ℕ) :
    ∑ k ∈ range K, energy f M k ≤ 2 * ∑ i ∈ range M, phi (f i) := by
  have aux (j : ℕ) :
      ∑ k ∈ range j, energy f M k + 2 * pot f M j ≤ 2 * pot f M 0 := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [sum_range_succ, add_assoc]
      exact (add_le_add le_rfl (step f M j)).trans ih
  have hp : 0 ≤ pot f M K := sum_nonneg (fun _ _ => phi_nonneg _)
  have h := le_trans (le_add_of_nonneg_right (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) hp))
    (aux K)
  simpa only [pot, pow_zero, Nat.add_sub_cancel, mean] using h

theorem quadratic (c : ℝ) (hc : 0 ≤ c) (h1 : c ≤ 1) (j : ℕ) :
    2 * c * j - c^2 * (j:ℝ) * ((j:ℝ)-1) ≤ 2 * (1-(1-c)^j) := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    have h := mul_le_mul_of_nonneg_left
      (one_add_mul_sub_le_pow (by linarith : -1 ≤ 1-c) j) hc
    rw [pow_succ (1-c), Nat.cast_succ]
    linarith only [ih,h]

theorem single (d : ℝ) (j : ℕ) (hj : (j:ℝ) ≤ d) :
    2 * phi d ≤ 2*d - 1.264*j + 0.399424*((j:ℝ)*((j:ℝ)-1)) := by
  have he : exp (-1) ≤ 1 - 0.632 := by
    rw [exp_neg, inv_eq_one_div, div_le_iff₀ (exp_pos 1)]
    linarith only [Real.exp_one_gt_d9]
  have h : exp (-d) ≤ (1-0.632)^j := calc
    _ ≤ exp (j * (-1:ℝ)) := exp_le_exp.mpr (by linarith only [hj])
    _ = exp (-1)^j := exp_nat_mul _ _
    _ ≤ _ := pow_le_pow_left₀ (exp_pos _).le he j
  unfold phi
  linarith only [h, quadratic 0.632 (by norm_num) (by norm_num) j]

theorem criterion (f : ℕ → ℝ) (g : ℕ → ℕ) (M K : ℕ)
    (hg : ∀ i ∈ range M, (g i : ℝ) ≤ f i)
    (mass : 0.9899 * (∑ i ∈ range M, f i) ≤ ∑ i ∈ range M, (g i : ℝ))
    (pairs : ∑ i ∈ range M, (g i : ℝ) * ((g i : ℝ)-1) ≤
      0.003 * (∑ i ∈ range M, f i)) :
    ∑ k ∈ range K, energy f M k ≤ 0.75 * ∑ i ∈ range M, f i := by
  have h := sum_le_sum (s := range M) (fun i hi => single (f i) (g i) (hg i hi))
  rw [← mul_sum, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at h
  have h0 : 0 ≤ ∑ i ∈ range M, f i :=
    sum_nonneg (fun i hi => le_trans (Nat.cast_nonneg _) (hg i hi))
  linarith only [all_starts f M K, mass, pairs, h, h0]

theorem mean_length (f : ℕ → ℝ) (i k : ℕ) :
    (2:ℝ)^k * mean f k i = ∑ j ∈ range (2^k), f (i+j) := by
  induction k generalizing i with
  | zero => simp [mean]
  | succ k ih =>
    rw [mean, pow_succ, pow_succ, Nat.mul_two, sum_range_add]
    simp only [← Nat.add_assoc]
    rw [← ih i, ← ih (i+2^k)]
    ring

theorem subscales (f : ℕ → ℝ) (M K : ℕ) {s : Finset ℕ} (h : s ⊆ range K) :
    ∑ k ∈ s, energy f M k ≤ ∑ k ∈ range K, energy f M k := by
  refine sum_le_sum_of_subset_of_nonneg h (fun k _ _ => ?_)
  exact sum_nonneg (fun _ _ => mul_nonneg (exp_pos _).le (sq_nonneg _))

end
end Erdos688.HalfEnergy.Sliding
