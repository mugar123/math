import RecoverStop

/-!
# De las consultas en cada clase a la puntuación de la mezcla

Cada primo en una pareja de anclas se omite de la consulta. La condición
en las clases es uniforme antes de elegir los perfiles de la mezcla.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

noncomputable def query (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (p z : ℕ) : ℝ :=
  total n T (fun j x => (if p ∈ unmarked P T j then
    (if z%p = x%p then (1:ℝ) else 0) else 0) / degree P a x)

def RowsBound (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (e : ℝ) : Prop :=
  ∀ p ∈ P, ∀ z < p, query n P a T p z ≤
    gain n (charge P a) p z + 2 * e * (p : ℝ)⁻¹

theorem query_reduce (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (p z : ℕ) :
    query n P a T p (z % p) = query n P a T p z := by
  simp only [query, Nat.mod_mod]

theorem unmarked_sum (P : Finset ℕ) (T : Batch) (j : ℕ)
    (y : ℕ → ℕ) (x : ℕ) :
    (∑ p ∈ P, if p ∈ unmarked P T j then hit y x p else 0) = rest P T j y x := by
  have he : P.filter (fun p => p ∈ unmarked P T j) = unmarked P T j := by
    ext p
    rw [mem_filter]
    exact and_iff_right_of_imp fun h => mem_of_mem_erase (mem_of_mem_erase h)
  rw [← sum_filter, he, hit_sum]
  rfl

theorem query_sum (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ)
    (T : Batch) (y : ℕ → ℕ) :
    (∑ p ∈ P, query n P a T p (y p)) = testPay n P a T y := by
  unfold query testPay total
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  rw [← mul_sum, ← sum_div]
  exact congrArg (fun z : ℝ => T.mass j x * (z / (degree P a x : ℝ)))
    (unmarked_sum P T j y x)

theorem test_upper {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch}
    {e : ℝ} (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (hr : RowsBound n P a T e) (y : ℕ → ℕ) :
    testPay n P a T y ≤ pay n P (charge P a) y + 2*e := by
  have h (p : ℕ) (hmem : p ∈ P) : query n P a T p (y p) ≤
      gain n (charge P a) p (y p) + 2*e*(p : ℝ)⁻¹ := by
    have hu := hr p hmem (y p % p) (Nat.mod_lt _ (hp p hmem).pos)
    rwa [gain_reduce, query_reduce] at hu
  have hsum := sum_le_sum h
  rw [query_sum, sum_add_distrib, ← pay_split, ← mul_sum] at hsum
  exact hsum.trans (add_le_add le_rfl (mul_le_of_le_one_right (by positivity) hs))

theorem mean_pay_lower {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ}
    {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sampled n P a T e) (hr : RowsBound n P a T e) (hb : Stationary n P T B e) :
    together n P P a - 2*lost n P a - 6*e ≤
      mean B (fun i => pay n P (charge P a) (B.pick i)) := by
  have hu : mean B (fun i => testPay n P a T (B.pick i)) ≤
      mean B (fun i => pay n P (charge P a) (B.pick i) + 2*e) :=
    mean_mono B fun i _ => test_upper hp hs he hr (B.pick i)
  rw [mean_add, mean_const] at hu
  linarith only [hu, test_lower ht hb]

#print axioms query_sum
#print axioms test_upper
#print axioms mean_pay_lower
end Erdos688.Recover
