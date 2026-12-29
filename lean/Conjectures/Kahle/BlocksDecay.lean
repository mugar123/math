import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Tactic.Linarith

/-! Estimates in the disjoint-block argument that depend only on sizes. -/

namespace Kahle
open Filter

/-- All indices of cardinality `j` together contribute at most `m^(2d)`
to the sum of weights. The power of `m` saved by increasing `j` in the
squared binomial absorbs the number of such indices. -/
theorem layer_weight_le {m d j : ℕ} (hm : d < m) (hj : j ≤ d) :
    (m.choose j : ℝ) * ((m - j - 1).choose (d - j) : ℝ) ^ 2 ≤ (m : ℝ) ^ (2 * d) := by
  have hw : (m - j - 1).choose (d - j) ≤ m ^ (d - j) :=
    (Nat.choose_le_pow _ _).trans (Nat.pow_le_pow_left (by omega) _)
  have hn : m.choose j * ((m - j - 1).choose (d - j)) ^ 2 ≤ m ^ (2 * d) := by
    calc
      _ ≤ m ^ j * (m ^ (d - j)) ^ 2 :=
        Nat.mul_le_mul (Nat.choose_le_pow _ _) (Nat.pow_le_pow_left hw _)
      _ = m ^ (j + (d - j) * 2) := by rw [pow_add, pow_mul]
      _ ≤ m ^ (2 * d) := Nat.pow_le_pow_right (by omega) (by omega)
  exact_mod_cast hn

/-- An elementary upper bound on the size of the test set in terms of
the number `n` of whole blocks available outside the chosen index. -/
private theorem size_le_blocks {d m n : ℕ}
    (hn : 1 ≤ n) (he : n = (m - d) / (d + 2)) : m ≤ 3 * (d + 2) * n := by
  have h : m - d < (n + 1) * (d + 2) :=
    (Nat.div_lt_iff_lt_mul (by omega : 0 < d + 2)).mp (by omega)
  have h' : m < (n + 1) * (d + 2) + d := by omega
  nlinarith [Nat.mul_le_mul_right d hn]

/-- The uniform estimate eventually falls below one. We first choose a
threshold on the number of blocks and then convert it to a cutoff on `m`. -/
theorem blocks_decay (d : ℕ) :
    ∃ c : ℕ, d + 2 ≤ c ∧ ∀ m : ℕ, c < m →
      ((d : ℝ) + 1) * (m : ℝ) ^ (2 * d) * (1 / 4 : ℝ) ^ ((m - d) / (d + 2)) ≤ 1 := by
  let L : ℝ := ((d : ℝ) + 1) * (3 * ((d : ℝ) + 2)) ^ (2 * d)
  have hd := (tendsto_pow_const_mul_const_pow_of_lt_one (2 * d)
    (by norm_num : (0 : ℝ) ≤ 1 / 4) (by norm_num)).const_mul L
  obtain ⟨N, hN⟩ := eventually_atTop.mp (hd.eventually
    (gt_mem_nhds (by simp : L * 0 < (1 : ℝ))))
  refine ⟨(N + 1) * (d + 2) + d, ?_, ?_⟩
  · rw [Nat.add_mul, one_mul]
    omega
  intro m hm
  let n := (m - d) / (d + 2)
  have hn : N + 1 ≤ n := (Nat.le_div_iff_mul_le (by omega : 0 < d + 2)).mpr (by omega)
  have hs : (m : ℝ) ≤ 3 * ((d : ℝ) + 2) * n := by
    exact_mod_cast size_le_blocks (d := d) (n := n) (m := m) (by omega) rfl
  calc
    _ ≤ ((d : ℝ) + 1) * (3 * ((d : ℝ) + 2) * n) ^ (2 * d) * (1 / 4 : ℝ) ^ n := by
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hs _) (by positivity))
        (by positivity)
    _ = L * ((n : ℝ) ^ (2 * d) * (1 / 4 : ℝ) ^ n) := by
      simp only [L, mul_pow, mul_assoc]
    _ ≤ 1 := (hN n (by omega)).le

end Kahle
