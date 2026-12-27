import HarmonySharp

/-!
# Dos desigualdades para todos los anclajes

Se aplica la regla en cada posición con los grados de tres familias.
Por ahora no se exige primalidad. Las dos correcciones conservan su signo.
-/

namespace Erdos688.Harmony
open Finset Window Sync Redundancy Recover First
open Energy (degree)

noncomputable def defect (n : ℕ) (X Y T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  pay n T (fun i => gap (degree X a i) (degree Y a i)) a

theorem fee_le_defect (n : ℕ) {X Y : Finset ℕ} (T : Finset ℕ) (a : ℕ → ℕ)
    (h : Disjoint X Y) : fee n (X ∪ Y) T a ≤ defect n X Y T a := by
  unfold fee defect pay
  apply sum_le_sum
  intro i _
  unfold occupied
  rw [degree_disjoint a i h]
  exact mul_le_mul_of_nonneg_right (gap_low ..) (Nat.cast_nonneg _)

theorem pair_sum (n : ℕ) {X Y : Finset ℕ} (a : ℕ → ℕ) (h : Disjoint X Y) :
    (∑ i ∈ interval n, pair (degree X a i) (degree Y a i)) =
      remainder n X Y a 1 := by
  unfold remainder together
  simp only [inter_self, disjoint_iff_inter_eq_empty.mp h, mul_sum,
    ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  have he : degree ∅ a i = 0 := by simp [Energy.degree]
  rw [he]
  unfold pair
  push_cast
  ring

theorem defect_le (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (h : Disjoint X Y) (ht : Disjoint (X ∪ Y) T) :
    2 * defect n X Y T a ≤ 5 * (lost n ((X ∪ Y) ∪ T) a:ℝ) +
      3 * remainder n X Y a 1 + remainder n (X ∪ Y) T a 1 := by
  rw [← pair_sum n a h, ← pair_sum n a ht, ← charge_sum]
  unfold defect pay
  simp only [mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  unfold charge
  rw [degree_disjoint a i ht, degree_disjoint a i h]
  linarith only [local_bound (degree X a i) (degree Y a i) (degree T a i)]

theorem defect_round (n : ℕ) {X Y T : Finset ℕ} (a : ℕ → ℕ)
    (h : Disjoint X Y) (ht : Disjoint (X ∪ Y) T)
    (hx : ∀ p ∈ X, p.Prime) (hy : ∀ q ∈ Y, q.Prime) (hb : ∀ p ∈ T, p.Prime) :
    2 * defect n X Y T a ≤ 5 * (lost n ((X ∪ Y) ∪ T) a:ℝ) +
      3 * toll n X Y 1 + toll n (X ∪ Y) T 1 := by
  have ha : ∀ p ∈ X ∪ Y, p.Prime := by
    intro p hp
    exact (mem_union.mp hp).elim (hx p) (hy p)
  linarith only [defect_le n a h ht, remainder_le n a hx hy (show (0:ℝ) ≤ 1 by norm_num),
    remainder_le n a ha hb (show (0:ℝ) ≤ 1 by norm_num)]

#print axioms fee_le_defect
#print axioms pair_sum
#print axioms defect_le
#print axioms defect_round
end Erdos688.Harmony
