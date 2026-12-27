import FirstRound

/-!
# Mejora por integralidad para una razón al menos dos

El incremento y el exceso inferior son enteros. Separar un incremento
menor o igual que dos veces el exceso del que lo supera en al menos uno
evita perder el factor dos al olvidar el cuadrado de la identidad.
-/
namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

/-- Versión para toda escala no negativa. Cuando 0 < r < 1 se puede
tomar c = r². Para r ≥ 1 se puede tomar c = 1. -/
theorem weighted_loss {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {c r : ℝ} (h : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 0 ≤ r)
    (hc : c ≤ 1) (hcr : c ≤ r^2) :
    c * lost n (A ∪ T) a ≤ 2*(r+1)*fee n A T a + toll n A T r := by
  have hh := lost_le_partial n a (subset_union_left (s₁ := A) (s₂ := T))
  have hd := dist_nonneg n (extra A T a) (fun x => r*charge A a x)
  refine le_trans ?_ (balance_le n a h ha ht hr)
  linarith only [hd, mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hh),
    mul_nonneg (sub_nonneg.mpr hcr) (Nat.cast_nonneg (α := ℝ) (lost n A a))]

theorem integer_gap (f g : ℕ) {r : ℝ} (hr : 2 ≤ r) :
    (f:ℝ) ≤ ((f:ℝ)-r*g)^2+(2*r-2)*g := by
  by_cases h : f ≤ 2*g
  · have hh : (f:ℝ) ≤ 2*(g:ℝ) := by exact_mod_cast h
    linarith only [hh, sq_nonneg ((f:ℝ)-r*g),
      mul_le_mul_of_nonneg_right hr (Nat.cast_nonneg (α := ℝ) g)]
  have hh : 2*(g:ℝ)+1 ≤ f := by exact_mod_cast (show 2*g+1 ≤ f by omega)
  linarith only [hh, sq_nonneg ((f:ℝ)-r*g-1)]

theorem extra_le (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) {r : ℝ} (hr : 2 ≤ r) :
    (lost n (A ∪ T) a:ℝ) - lost n A a ≤
      distSq n (extra A T a) (fun x => r*charge A a x) + (2*r-2)*lost n A a := by
  rw [← extra_sum, ← charge_sum, distSq, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  have hx : degree A a x - 1 ≤ degree (A ∪ T) a x - 1 :=
    Nat.sub_le_sub_right (degree_mono subset_union_left a x) _
  have hi := integer_gap ((degree (A ∪ T) a x - 1) - (degree A a x - 1))
    (degree A a x - 1) hr
  rw [Nat.cast_sub hx] at hi
  exact hi

theorem twice_loss {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ} (h : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 2 ≤ r) :
    2 * lost n (A ∪ T) a + r*(r-2)*lost n A a ≤
      2*(r+1)*fee n A T a + toll n A T r := by
  refine le_trans ?_ (balance_le n a h ha ht (by linarith only [hr] : 0 ≤ r))
  linarith only [extra_le n A T a hr]

theorem sharp_loss {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ} (h : Disjoint A T)
    (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime) (hr : 2 ≤ r) :
    (lost n (A ∪ T) a:ℝ) ≤ (r+1)*fee n A T a + toll n A T r / 2 := by
  have hr' : 0 ≤ r := by linarith
  have hh := mul_nonneg (mul_nonneg hr' (sub_nonneg.mpr hr))
    (Nat.cast_nonneg (α := ℝ) (lost n A a))
  linarith only [twice_loss n a h ha ht hr, hh]

#print axioms weighted_loss
#print axioms integer_gap
#print axioms extra_le
#print axioms twice_loss
#print axioms sharp_loss
end Erdos688.First
