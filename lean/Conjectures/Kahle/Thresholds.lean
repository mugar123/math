import Conjectures.Kahle.Deletion
import Mathlib.Algebra.Order.Ring.Pow

/-! Discrete coefficient estimates for the variable-size deletion argument
in the appendix. Bernoulli's inequality suffices at integer arguments. -/
noncomputable section
namespace Kahle.Printed

def p (n : ℕ) : ℝ := ((n : ℝ) / (n - 2 : ℝ)) ^ n

theorem p_step {n : ℕ} (hn : 3 ≤ n) : p (n + 1) < p n := by
  let w : ℝ := ((n : ℝ) + 1) / ((n : ℝ) - 1)
  let x : ℝ := 2 / (((n : ℝ) - 2) * ((n : ℝ) + 1))
  have h : (3 : ℝ) ≤ n := by exact_mod_cast hn
  have h₁ : 0 < (n : ℝ) - 1 := by linarith
  have h₂ : 0 < (n : ℝ) - 2 := by linarith
  have hw : 0 < w := by unfold w; positivity
  have hx : 0 < x := by unfold x; positivity
  have he : (n : ℝ) / (n - 2 : ℝ) = (1 + x) * w := by
    unfold w x
    field_simp
    ring
  have hl : w < 1 + n * x := by
    unfold w x
    field_simp
    nlinarith
  have ha := hl.trans_le (one_add_mul_le_pow (by linarith : -2 ≤ x) n)
  rw [p, p, Nat.cast_add, Nat.cast_one, show (n : ℝ) + 1 - 2 = n - 1 by ring,
    pow_succ, he, mul_pow]
  exact (mul_comm (w ^ n) w).trans_lt (mul_lt_mul_of_pos_right ha (pow_pos hw n))

theorem p_bound {n j : ℕ} (hj : 3 ≤ j) (hn : j ≤ n) : p n ≤ p j := by
  induction n, hn using Nat.le_induction with
  | base => exact le_rfl
  | succ n h ih => exact (p_step (hj.trans h)).le.trans ih

/-- The bound for the pair coefficient, using the same decreasing sequence. -/
theorem pair_power {n : ℕ} (hn : 5 ≤ n) :
    (((n : ℝ) + 2) / n) ^ n < 13 := by
  have h : (5 : ℝ) ≤ n := by exact_mod_cast hn
  have h₀ : 0 < (n : ℝ) := by linarith
  have h₂ : 0 < (n : ℝ) - 2 := by linarith
  calc
    _ ≤ p n := by
      refine pow_le_pow_left₀ (by positivity) ?_ _
      rw [div_le_div_iff₀ h₀ h₂]
      nlinarith
    _ ≤ p 5 := p_bound (by decide) hn
    _ < 13 := by norm_num [p]

/-- Squaring p gives the threshold for the empty-index coefficient. -/
theorem first_power {j n : ℕ} (hj : 3 ≤ j) (hn : j ≤ n) :
    (((n : ℝ) / (n - 2 : ℝ)) ^ 2) ^ n ≤ (p j) ^ 2 := by
  have h : (3 : ℝ) ≤ n := by exact_mod_cast hj.trans hn
  have hd : 0 < (n : ℝ) - 2 := by linarith
  rw [← pow_mul, mul_comm, pow_mul]
  exact pow_le_pow_left₀ (by unfold p; positivity) (p_bound hj hn) 2

theorem normalized_power {n : ℕ} (hn : 6 ≤ n) :
    (((n : ℝ) / (n - 2 : ℝ)) ^ 2) ^ n ≤ 211 := by
  apply le_trans (first_power (by decide : 3 ≤ 6) hn)
  norm_num [p]

theorem literal_power {n : ℕ} (hn : 7 ≤ n) :
    (((n : ℝ) / (n - 2 : ℝ)) ^ 2) ^ n ≤ 225 := by
  apply le_trans (first_power (by decide : 3 ≤ 7) hn)
  norm_num [p]

theorem size_mono {j n : ℕ} (hj : 3 ≤ j) (hn : j ≤ n) {r : ℝ} (hr : 0 ≤ r) :
    a j ^ 2 + r * b j ^ 2 * j + r * q j ≤
    a n ^ 2 + r * b n ^ 2 * n + r * q n := by
  have h : (3 : ℝ) ≤ j := by exact_mod_cast hj
  have h₁ : 0 ≤ (j : ℝ) - 1 := by linarith
  have h₂ : 0 ≤ (j : ℝ) - 2 := by linarith
  unfold a b q
  gcongr
  have h' : (j : ℝ) ≤ n := by exact_mod_cast hn
  linarith

theorem empty_power {m : ℕ} (hm : 7 ≤ m) :
    ((((m : ℝ) - 1) / ((m : ℝ) - 3)) ^ 2) ^ (m - 1) =
      ((((m-1 : ℕ) : ℝ) / (((m-1 : ℕ) : ℝ) - 2)) ^ 2) ^ (m - 1) := by
  rw [Nat.cast_sub (show 1 ≤ m by omega), Nat.cast_one, show (m : ℝ) - 1 - 2 = m - 3 by ring]

theorem second_power {m : ℕ} (hm : 7 ≤ m) :
    ((m : ℝ) / ((m : ℝ) - 2)) ^ (m - 2) < 13 := by
  have he := pair_power (n := m-2) (by omega)
  rwa [Nat.cast_sub (by omega), Nat.cast_ofNat, sub_add_cancel] at he

end Kahle.Printed
