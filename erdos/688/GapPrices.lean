import DualCut
import OverlapLimit
import RepairGreedy

/-!
# Qué puede valer el peso de una posición concreta

Cualquier clase admisible tiene un precio máximo certificado. Como una
posición se puede tocar con cada módulo, su peso es pequeño si hay muchos.
-/

namespace Erdos688.Gap
open Finset Energy Sync Fractional Weighted

theorem single_site {X : Finset ℕ} {w : ℕ → ℝ} (hw : ∀ i ∈ X, 0 ≤ w i)
    {i : ℕ} (hi : i ∈ X) (p : ℕ) :
    w i ≤ row X w p (i % p) := by
  unfold row
  have he := single_le_sum (s := X) (f := fun x => if x % p = i % p then w x else 0)
    (fun j hj => by split; exact hw j hj; exact le_rfl) hi
  simpa using he

theorem cap_by_size {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    {w M : ℕ → ℝ} (hc : Certificate P X 1 w M)
    {i : ℕ} (hi : i ∈ X) :
    (P.card : ℝ) * w i < 1 := by
  have he : ∑ _p ∈ P, w i ≤ ∑ p ∈ P, M p :=
    sum_le_sum fun p hp => (single_site hc.nonneg hi p).trans
      (hc.cap p hp _ (mem_range.mpr (Nat.mod_lt i (pos p hp))))
  rw [sum_const, nsmul_eq_mul] at he
  exact he.trans_lt hc.strict

theorem charge_bounded {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    {w M : ℕ → ℝ} (hc : Certificate P X 1 w M)
    (a : ℕ → ℕ) :
    ∑ i ∈ X, w i * (degree P a i : ℝ) < 1 := by
  have hh := (sum_price (single_valid a pos) hc.cap).trans_lt hc.strict
  refine lt_of_eq_of_lt (sum_congr rfl fun i _ => ?_) hh
  rw [← hit_sum]
  simp only [load, single, hit, eq_comm]

#print axioms single_site
#print axioms cap_by_size
#print axioms charge_bounded

end Erdos688.Gap
