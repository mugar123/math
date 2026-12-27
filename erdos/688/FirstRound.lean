import FirstIdentity

/-!
# Error por pares de clases

La parte principal del resto es un cuadrado de masas. Los términos de
la diagonal tienen el signo favorable, aun sin pedir conjuntos disjuntos.
-/
namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def toll (n : ℕ) (A T : Finset ℕ) (r : ℝ) : ℝ :=
  (n:ℝ)*(weight T - r*weight A)^2 + ((T.card:ℝ) + r*A.card)^2

theorem toll_nonneg (n : ℕ) (A T : Finset ℕ) (r : ℝ) :
    0 ≤ toll n A T r := by
  unfold toll
  positivity

theorem remainder_le {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ}
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 0 ≤ r) :
    remainder n A T a r ≤ toll n A T r := by
  have ha' := (abs_le.mp (center_error (n := n) a ha)).2
  have ht' := (abs_le.mp (center_error (n := n) a ht)).2
  have hat := (abs_le.mp (together_round n A T a ha ht)).1
  have hd := mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (diag_cost A T 1 r)
  unfold center at ha' ht'
  unfold remainder toll
  linarith only [ht', mul_le_mul_of_nonneg_left ha' (sq_nonneg r),
    mul_le_mul_of_nonneg_left hat (show 0 ≤ 2*r by positivity), hd]

theorem balance_le {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ} (h : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 0 ≤ r) :
    distSq n (extra A T a) (fun x => r*charge A a x) +
      ((lost n (A ∪ T) a:ℝ) - lost n A a) + r^2 * lost n A a ≤
      2*(r+1)*fee n A T a + toll n A T r := by
  rw [balance n a h r]
  exact add_le_add le_rfl (remainder_le n a ha ht hr)

theorem lost_le_partial {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (h : A ⊆ T) :
    (lost n A a:ℝ) ≤ lost n T a := by
  rw [← charge_sum, ← charge_sum]
  exact sum_le_sum fun x _ => charge_mono h a x

#print axioms toll_nonneg
#print axioms remainder_le
#print axioms balance_le
#print axioms lost_le_partial
end Erdos688.First
