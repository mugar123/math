import FirstSite

/-!
# Identidad del exceso añadido

En la unión inferior se añade todo el grado superior. Fuera de ella se
añade solo el exceso de la parte superior. La identidad es exacta antes
de estimar ninguno de los tres recuentos por parejas.
-/

namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

theorem point_balance (d t : ℕ) (r : ℝ) :
    let g : ℝ := ↑(d-1)
    let f : ℝ := (↑(d+t-1) : ℝ) - g
    (f-r*g)^2 + f + r^2*g =
      2*(r+1)*((if 0 < d then 1 else 0 : ℝ)*t) +
      ((t:ℝ)*t-t) + r^2*((d:ℝ)*d-d) - 2*r*(d*t) := by
  dsimp only
  cases d with
  | zero =>
    cases t with
    | zero => norm_num
    | succ t =>
      simp only [Nat.zero_add, Nat.succ_sub_one, Nat.zero_sub, Nat.cast_zero, Nat.cast_succ,
        lt_self_iff_false, ite_false]
      ring
  | succ d =>
    have he : d.succ + t - 1 = d + t := by omega
    simp only [he, Nat.succ_sub_one, Nat.cast_add, Nat.cast_succ, Nat.succ_pos, ite_true]
    ring

noncomputable def remainder (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) (r : ℝ) : ℝ :=
  together n T T a + r^2 * together n A A a - 2*r * together n A T a

theorem balance {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (h : Disjoint A T) (r : ℝ) :
    distSq n (extra A T a) (fun x => r*charge A a x) +
      ((lost n (A ∪ T) a:ℝ) - lost n A a) + r^2 * lost n A a =
      2*(r+1)*fee n A T a + remainder n A T a r := by
  rw [← extra_sum, ← charge_sum]
  unfold distSq fee pay remainder together
  simp only [inter_self, disjoint_iff_inter_eq_empty.mp h, mul_sum,
    ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro x _
  have he : degree ∅ a x = 0 := by simp [Energy.degree]
  simp only [he, Nat.cast_zero, sub_zero]
  unfold extra charge occupied
  rw [degree_disjoint a x h]
  linarith only [point_balance (degree A a x) (degree T a x) r]

#print axioms point_balance
#print axioms balance
end Erdos688.First
