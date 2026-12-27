import FirstInteger

/-!
# Cómo pagar los choques en los puntos ocupados

Si un punto pertenece a alguna clase de A, el coste local de cruce
coincide con todo el incremento allí. Si está libre, el cuadrado de
ese incremento entero acota al propio incremento.
-/
namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

def Rule (r b c : ℝ) : Prop :=
  c ≤ 2 ∧ ∀ f g : ℕ, c * ((f:ℝ) + g) ≤
    ((f:ℝ)-r*g)^2 + f + r^2*g + b*f

theorem rule_site {A T : Finset ℕ} (a : ℕ → ℕ) (x : ℕ) {r b c : ℝ}
    (h : Disjoint A T) (hk : Rule r b c) :
    c * charge (A ∪ T) a x ≤ (extra A T a x - r * charge A a x)^2 +
      extra A T a x + r^2*charge A a x + b*(occupied A a x * degree T a x) := by
  unfold extra occupied charge
  rw [degree_disjoint a x h]
  cases degree A a x with
  | zero =>
    simp only [Nat.zero_add, lt_self_iff_false, ite_false, zero_mul, mul_zero, Nat.zero_sub,
      Nat.cast_zero, sub_zero, add_zero]
    let hn := degree T a x - 1
    change c*(hn:ℝ) ≤ (hn:ℝ)^2 + hn
    have hs : hn ≤ hn^2 := by cases hn with
      | zero => simp
      | succ k => nlinarith
    have hh : (hn:ℝ) ≤ (hn:ℝ)^2 := by exact_mod_cast hs
    linarith only [hh, mul_le_mul_of_nonneg_right hk.1 (Nat.cast_nonneg (α:=ℝ) hn)]
  | succ g =>
    have he : g.succ + degree T a x - 1 = g + degree T a x := by omega
    simp only [he, Nat.cast_add, Nat.succ_sub_one, Nat.succ_pos, ite_true, one_mul,
      add_sub_cancel_left]
    linarith only [hk.2 (degree T a x) g]

theorem rule_sum {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r b c : ℝ}
    (h : Disjoint A T) (hk : Rule r b c) :
    c * lost n (A ∪ T) a ≤ distSq n (extra A T a) (fun x => r*charge A a x) +
      ((lost n (A ∪ T) a:ℝ) - lost n A a) + r^2*lost n A a + b*fee n A T a := by
  have hh := sum_le_sum (s:=interval n) (fun x _ => rule_site a x h hk)
  rw [← mul_sum, charge_sum, sum_add_distrib, sum_add_distrib, sum_add_distrib,
    ← mul_sum, ← mul_sum, charge_sum, extra_sum] at hh
  exact hh

theorem rule_loss {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) {r b c : ℝ}
    (h : Disjoint A T) (ha : ∀ p ∈ A, p.Prime) (ht : ∀ q ∈ T, q.Prime)
    (hr : 0 ≤ r) (hk : Rule r b c) :
    c * lost n (A ∪ T) a ≤ (2*(r+1)+b)*fee n A T a + toll n A T r := by
  linarith only [balance_le n a h ha ht hr, rule_sum n a h hk]

#print axioms rule_site
#print axioms rule_sum
#print axioms rule_loss
end Erdos688.First
