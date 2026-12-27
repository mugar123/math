import FanFiber

/-!
# Aporte mínimo de las incidencias con suficientes pasos

En cada origen m tomamos pares ordenados de primos distintos de T m.
El primero señala una progresión y el segundo separa los pasos por residuos.
-/

namespace Erdos688.AP
open Finset

private theorem fan_total_one (A S : Finset ℕ) (a : ℕ → ℕ) (M r : ℕ) (hr : 0 < r) :
    (∑ b ∈ range r, fanCount A S a M r b) =
      ∑ m ∈ A, if a r % r = m % r then
        ∑ p ∈ S.erase r with a p % p = m % p, (fanSteps A m p M).card
      else 0 := by
  unfold fanCount
  rw [sum_comm, ← sum_filter]
  refine sum_congr rfl fun m _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun p _ => ?_
  rw [sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
  exact fun d _ => mem_range.mpr (Nat.mod_lt d hr)

theorem fan_lower (A S : Finset ℕ) (a : ℕ → ℕ) (M K : ℕ) (T : ℕ → Finset ℕ)
    (hp : ∀ r ∈ S, 0 < r)
    (ht : ∀ m ∈ A, ∀ p ∈ T m, p ∈ S ∧ a p % p = m % p ∧ K ≤ (fanSteps A m p M).card) :
    K*(∑ m ∈ A, (T m).card * ((T m).card-1)) ≤
      ∑ r ∈ S, ∑ b ∈ range r, fanCount A S a M r b := by
  rw [mul_sum, sum_congr (s₁ := S) rfl (fun r hr => fan_total_one A S a M r (hp r hr))]
  conv_rhs => rw [sum_comm]
  refine sum_le_sum fun m hm => ?_
  have hs : T m ⊆ S := fun p h => (ht _ hm p h).1
  refine le_trans ?_ (sum_le_sum_of_subset hs)
  rw [Nat.mul_left_comm, ← smul_eq_mul, ← sum_const]
  refine sum_le_sum fun r hr => ?_
  rw [ite_eq_left (ht m hm r hr).2.1]
  have hb : (T m).erase r ⊆ (S.erase r).filter (fun p => a p % p = m % p) := by
    intro p h
    obtain ⟨hne,hp⟩ := mem_erase.mp h
    exact mem_filter.mpr ⟨mem_erase.mpr ⟨hne,hs hp⟩, (ht m hm p hp).2.1⟩
  refine le_trans ?_ (sum_le_sum_of_subset hb)
  rw [← card_erase_of_mem hr, Nat.mul_comm, ← smul_eq_mul, ← sum_const]
  exact sum_le_sum fun p h => (ht m hm p (mem_erase.mp h).2).2.2

#print axioms fan_lower
end Erdos688.AP
