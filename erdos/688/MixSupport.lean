import MixCubic

/-!
# Segundo momento en la franja de apoyo

Al haber pagado ya la diagonal con el exceso solo se cuentan pares
de primos distintos. Se usa una cota para cada elección de las clases,
que vale también para el traslado elegido por el producto de grados.
-/

namespace Erdos688.Mix
open Finset Energy Sync

theorem positions (n : ℕ) : Window.interval n = Icc 1 n := by
  ext i
  simp only [Window.interval, List.mem_toFinset, List.mem_range'_1, mem_Icc]
  omega

private theorem pair_real (d : ℕ) : (d : ℝ) * d - d = (pairs d : ℝ) := by
  cases d with
  | zero => simp [pairs]
  | succ d => simp [pairs, Nat.cast_add]; ring

theorem support_pairs {T : Finset ℕ} {n : ℕ} (a : ℕ → ℕ)
    (ht : ∀ p ∈ T, p.Prime) {w : ℕ → ℝ} {b : ℝ}
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * (pairs (degree T a i):ℝ)) ≤
      b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) := by
  have he := (abs_le.mp (together_round n T T a ht ht)).2
  simp only [together, inter_self, positions, pair_real] at he
  have hd : 0 ≤ Sync.diag T := sum_nonneg fun _ _ => sq_nonneg _
  calc
    _ ≤ b * (∑ i ∈ Icc 1 n, (pairs (degree T a i):ℝ)) := by
      rw [mul_sum]
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hu i hi) (Nat.cast_nonneg _)
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ hb
      linarith only [he,mul_nonneg (Nat.cast_nonneg (α := ℝ) n) hd]

theorem of_moments {S T : Finset ℕ} {n : ℕ}
    (hd : Disjoint S T) (a : ℕ → ℕ) (ht : ∀ p ∈ T, p.Prime)
    {w : ℕ → ℝ} {b κ X C : ℝ} (hw : ∀ i ∈ Icc 1 n, 0 ≤ w i)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b)
    {x : ℕ → ℕ} (hx : ∀ i ∈ Icc 1 n, x i ≤ degree S a i)
    (hk : 0 ≤ κ) (hp : κ ≤ ∑ i ∈ Icc 1 n, w i * ((x i:ℝ) * degree T a i))
    (hX : (∑ i ∈ Icc 1 n, w i * (x i:ℝ)^3) ≤ X)
    (hC : (∑ i ∈ Icc 1 n, w i * charge (S ∪ T) a i) ≤ C) :
    κ^3 ≤ X * (b * ((n:ℝ) * weight T ^ 2 + (T.card:ℝ)^2) + C) * C := by
  have hx0 : 0 ≤ X := le_trans
    (sum_nonneg fun i hi => mul_nonneg (hw i hi) (pow_nonneg (Nat.cast_nonneg _) _)) hX
  have hc : 0 ≤ ∑ i ∈ Icc 1 n, w i * charge (S ∪ T) a i :=
    sum_nonneg fun i hi => mul_nonneg (hw i hi) (Nat.cast_nonneg _)
  have hc0 := hc.trans hC
  have hy : 0 ≤ ∑ i ∈ Icc 1 n, w i * (pairs (degree T a i):ℝ) :=
    sum_nonneg fun i hi => mul_nonneg (hw i hi) (Nat.cast_nonneg _)
  exact (pow_le_pow_left₀ hk hp 3).trans ((mixed hd a hw hx).trans
    (mul_le_mul (mul_le_mul hX (add_le_add (support_pairs a ht hu hb) hC)
      (add_nonneg hy hc) hx0) hC hc (by positivity)))

#print axioms positions
#print axioms support_pairs
#print axioms of_moments

end Erdos688.Mix
