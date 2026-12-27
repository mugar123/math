import OverlapKernel

/-!
# Erdős 688 · De la masa de pares al coste ponderado del exceso

Cada terna de primos admisibles contribuye en un solo sitio como máximo.
El tope de los pesos solo se usa para ese término del segundo momento.
-/

namespace Erdos688.GapMoment
open Finset Energy Sync PrimeBridge

private theorem lower_mass {κ P Y B : ℝ} (hk : 0 < κ) (hp : κ ≤ P)
    (hy : 0 ≤ Y) (hb : 0 ≤ B) (h : P^2 ≤ Y * (B + 2*P)) :
    κ^2 ≤ Y * (B + 2*κ) := by
  have hP := hk.trans_le hp
  apply le_of_mul_le_mul_right _ hP
  calc
    κ^2 * P ≤ P^2 * κ := by
      linarith only [mul_le_mul_of_nonneg_right hp (mul_nonneg hk.le hP.le)]
    _ ≤ Y * (B + 2*P) * κ := mul_le_mul_of_nonneg_right h hk.le
    _ ≤ Y * (B + 2*κ) * P := by
      rw [mul_assoc, mul_assoc Y]
      exact mul_le_mul_of_nonneg_left (by linarith only [mul_le_mul_of_nonneg_left hp hb]) hy

/-- La cota inferior de pares ordenados obliga a pagar exceso en la propia familia S. -/
theorem force_charge {n : ℕ} {S : Finset ℕ} (a : ℕ → ℕ) {w : ℕ → ℝ} {b κ : ℝ}
    (hs : ∀ p ∈ S, Admissible n p) (hw : ∀ m ∈ Icc 1 n, 0 ≤ w m)
    (hu : ∀ m ∈ Icc 1 n, w m ≤ b) (hb : 0 ≤ b) (hk : 0 < κ)
    (hp : κ ≤ ∑ m ∈ Icc 1 n, w m * (pairs (degree S a m) : ℝ)) :
    κ^2 ≤ (∑ m ∈ Icc 1 n, w m * charge S a m) * (b * (S.card : ℝ)^3 + 2*κ) := by
  let j := degree S a
  let t := fun m => pairs (j m) * (j m - 2)
  have ht : (∑ m ∈ Icc 1 n, (t m : ℝ)) ≤ (S.card : ℝ)^3 := by
    have hi : (List.range' 1 n).toFinset = Icc 1 n := by
      ext m
      simp only [List.mem_toFinset, List.mem_range'_1, mem_Icc]
      omega
    have h := Redundancy.triple_moment a hs
    rw [hi] at h
    exact_mod_cast h
  have hy : ∀ m ∈ Icc 1 n, 0 ≤ w m * charge S a m :=
    fun m hm => mul_nonneg (hw m hm) (Nat.cast_nonneg _)
  refine lower_mass hk hp (sum_nonneg hy) (by positivity) ?_
  calc
    _ ≤ (∑ m ∈ Icc 1 n, w m * charge S a m) *
        ∑ m ∈ Icc 1 n, w m * (((j m - 1) * (j m)^2 : ℕ) : ℝ) := by
      refine sum_sq_le_sum_mul_sum_of_sq_le_mul _ hy
        (fun m hm => mul_nonneg (hw m hm) (Nat.cast_nonneg _)) ?_
      intro m _
      simp only [j, Sync.charge, pairs, Nat.cast_mul, Nat.cast_pow]
      exact le_of_eq (by ring)
    _ ≤ _ := by
      refine mul_le_mul_of_nonneg_left ?_ (sum_nonneg hy)
      refine le_trans ?_ (add_le_add (mul_le_mul_of_nonneg_left ht hb) le_rfl)
      rw [mul_sum, mul_sum, ← sum_add_distrib]
      refine sum_le_sum fun m hm => ?_
      rw [Redundancy.second_identity, Nat.cast_add, Nat.cast_mul 2, Nat.cast_ofNat,
        mul_add, mul_left_comm (w m) 2]
      exact add_le_add (mul_le_mul_of_nonneg_right (hu m hm) (Nat.cast_nonneg _)) le_rfl

#print axioms force_charge

end Erdos688.GapMoment
