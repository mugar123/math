import RecoverTransfer

/-!
# El coste de la primera opción en cada primo

Se cuentan incidencias, incluso si varias clases superiores tocan un mismo
entero de la unión inferior. Se usa el exceso añadido por el segundo grupo.
-/

namespace Erdos688.First
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def occupied (A : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) : ℝ :=
  if 0 < degree A a x then 1 else 0

noncomputable def fee (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  pay n T (occupied A a) a

noncomputable def extra (A T : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) : ℝ :=
  charge (A ∪ T) a x - charge A a x

theorem degree_disjoint {A T : Finset ℕ} (a : ℕ → ℕ) (x : ℕ) (h : Disjoint A T) :
    degree (A ∪ T) a x = degree A a x + degree T a x := by
  have he := degree_add A T a x
  rw [disjoint_iff_inter_eq_empty.mp h] at he
  simpa only [Energy.degree, filter_empty, card_empty, Nat.add_zero] using he

theorem extra_sum (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) :
    ∑ x ∈ interval n, extra A T a x =
      (lost n (A ∪ T) a:ℝ) - lost n A a := by
  simp only [extra, sum_sub_distrib, charge_sum]

theorem fee_nonneg (n : ℕ) (A T : Finset ℕ) (a : ℕ → ℕ) :
    0 ≤ fee n A T a := by
  unfold fee pay
  apply sum_nonneg
  intro x _
  unfold occupied
  split <;> positivity

theorem touch_le_extra {A T : Finset ℕ} (a : ℕ → ℕ) (x : ℕ) (h : Disjoint A T) :
    occupied A a x * degree T a x ≤ extra A T a x := by
  unfold occupied extra charge
  rw [degree_disjoint a x h]
  cases degree A a x with
  | zero => simp
  | succ d =>
    have he : d.succ + degree T a x - 1 = d + degree T a x := by omega
    simp [he]

theorem fee_le {A T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ) (h : Disjoint A T) :
    fee n A T a + lost n A a ≤ (lost n (A ∪ T) a:ℝ) := by
  rw [← le_sub_iff_add_le, ← extra_sum]
  unfold fee pay
  exact sum_le_sum fun x _ => touch_le_extra a x h

theorem extra_nonneg (A T : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) :
    0 ≤ extra A T a x :=
  sub_nonneg.mpr (charge_mono subset_union_left a x)

#print axioms degree_disjoint
#print axioms extra_sum
#print axioms fee_nonneg
#print axioms touch_le_extra
#print axioms fee_le
#print axioms extra_nonneg
end Erdos688.First
