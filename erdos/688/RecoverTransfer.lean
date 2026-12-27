import RecoverBound
import OverlapSync

/-!
# Comparación a escala libre

Se conservan ambas pérdidas y la corrección por la diagonal. El error por
redondeo en la norma es a lo sumo (|P|+r|A|)². El conjunto A no tiene por
qué ser un prefijo. La escala r se puede elegir después.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

theorem dist_expand (n : ℕ) (P A : Finset ℕ) (a : ℕ → ℕ) (r : ℝ) :
    distSq n (charge P a) (fun x => r * charge A a x) =
      (∑ x ∈ interval n, (charge P a x)^2) + r^2*(∑ x ∈ interval n, (charge A a x)^2) -
      2*r*cross n P A a := by
  unfold distSq cross
  simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun _ _ => by ring

/-- La diagonal de la forma cuadrática es favorable, incluso si A y P
tienen intersección arbitraria dentro del conjunto total S. -/
theorem dist_scale {S P A : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ}
    (hS : ∀ p ∈ S, p.Prime) (hp : P ⊆ S) (ha : A ⊆ S) (hr : 0 ≤ r) :
    distSq n (charge P a) (fun x => r * charge A a x) + lost n P a + r^2*lost n A a ≤
      2*r*lost n S a + (n : ℝ)*(weight P - r*weight A)^2 +
      ((P.card : ℝ) + r*A.card)^2 := by
  have hh := (abs_le.mp (center_error (n := n) a (fun p h => hS p (hp h)))).2
  have hk := (abs_le.mp (center_error (n := n) a (fun p h => hS p (ha h)))).2
  rw [← charge_sq, center] at hh hk
  have hm := mul_le_mul_of_nonneg_left (cross_lower n a hS hp ha)
    (show 0 ≤ 2*r by positivity)
  have hd := mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (diag_cost P A r 1)
  rw [dist_expand]
  linarith only [hh, mul_le_mul_of_nonneg_left hk (sq_nonneg r), hm, hd]

theorem dist_ratio {P A : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (ha : A ⊆ P) (hr : 0 ≤ r) (hw : r*weight A = weight P) :
    distSq n (charge P a) (fun x => r * charge A a x) + r^2*lost n A a ≤
      (2*r-1)*lost n P a + ((P.card : ℝ) + r*A.card)^2 := by
  have h := dist_scale n a hp (Subset.refl P) ha hr
  rw [hw, sub_self, zero_pow (by decide : 2 ≠ 0), mul_zero] at h
  linarith only [h]

theorem dist_chain (n : ℕ) (f g h : ℕ → ℝ) (r : ℝ) :
    distSq n (fun x => r*h x) f ≤
      6 * distSq n f (fun x => r*g x) + 6/5 * r^2 * distSq n g h := by
  unfold distSq
  simp only [mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  linarith only [sq_nonneg (5*(f x - r*g x) - r*(g x - h x))]

#print axioms dist_scale
#print axioms dist_ratio
#print axioms dist_chain
end Erdos688.Recover
