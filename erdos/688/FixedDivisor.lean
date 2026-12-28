import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.NumberTheory.Divisors
import Mathlib.Order.Lattice.Nat
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

/-!
# Erdős 688 · Divisor fijo de un producto de diferencias

El divisor fijo es el máximo común divisor positivo de todos los valores
enteros. Lo construimos tomando el mínimo común múltiplo de los divisores
comunes. Basta buscar divisores del valor en -1 porque las raíces son
naturales. El término en una raíz se trata antes de usar la factorización.
-/

namespace Erdos688.Fixed
open Finset

/-- Valor absoluto del producto con raíces en T, también para z negativo. -/
def value (T : Finset ℕ) (z : ℤ) : ℕ :=
  (∏ x ∈ T, (z - (x : ℤ))).natAbs

theorem at_neg_one (T : Finset ℕ) : value T (-1) ≠ 0 := by
  rw [value, Int.natAbs_prod]
  refine prod_ne_zero_iff.mpr fun x _ => ?_
  omega

/-- Máximo común divisor de todos los valores enteros. -/
noncomputable def divisor (T : Finset ℕ) : ℕ := by
  classical
  exact ((value T (-1)).divisors.filter fun d => ∀ z : ℤ, d ∣ value T z).lcm id

theorem divisor_dvd (T : Finset ℕ) (z : ℤ) : divisor T ∣ value T z := by
  classical
  unfold divisor
  exact lcm_dvd fun _ hd => (mem_filter.mp hd).2 z

theorem dvd_divisor {d : ℕ} {T : Finset ℕ} (h : ∀ z : ℤ, d ∣ value T z) :
    d ∣ divisor T := by
  classical
  unfold divisor
  exact dvd_lcm (f := id) (b := d)
    (mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨h (-1), at_neg_one T⟩, h⟩)

theorem divisor_ne_zero (T : Finset ℕ) : divisor T ≠ 0 := by
  intro h
  have hd := divisor_dvd T (-1)
  rw [h, zero_dvd_iff] at hd
  exact at_neg_one T hd

theorem divisor_spec (T : Finset ℕ) (d : ℕ) :
    d ∣ divisor T ↔ ∀ z : ℤ, (d : ℤ) ∣ ∏ x ∈ T, (z - (x : ℤ)) := by
  constructor
  · intro h z
    exact Int.dvd_natAbs.mp (Int.natCast_dvd_natCast.mpr (h.trans (divisor_dvd T z)))
  · intro h
    exact dvd_divisor fun z => Int.natCast_dvd_natCast.mp (Int.dvd_natAbs.mpr (h z))

/-- Sitios de T en una clase. Se admiten representantes no reducidos. -/
def fiber (T : Finset ℕ) (p c : ℕ) : Finset ℕ :=
  T.filter fun x => x % p = c % p

noncomputable def least (T : Finset ℕ) (p : ℕ) : ℕ :=
  sInf (Set.range fun c => (fiber T p c).card)

theorem least_le (T : Finset ℕ) (p c : ℕ) :
    least T p ≤ (fiber T p c).card :=
  Nat.sInf_le (Set.mem_range_self c)

theorem least_attained (T : Finset ℕ) (p : ℕ) :
    ∃ c, (fiber T p c).card = least T p :=
  Nat.sInf_mem (Set.range_nonempty _)

/-- El número mínimo de raíces en un resto da una potencia común,
    incluso cuando p² es pequeño. -/
theorem least_pow_dvd (T : Finset ℕ) {p : ℕ} (hp : 0 < p) :
    p ^ least T p ∣ divisor T := by
  apply dvd_divisor
  intro z
  let c := (z % (p : ℤ)).toNat
  have hc : (c : ℤ) = z % (p : ℤ) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  let g (x : ℕ) := (z - (x : ℤ)).natAbs
  have hg (x : ℕ) (hx : x ∈ fiber T p c) : p ∣ g x := by
    have hm : (x : ℤ) ≡ (c : ℤ) [ZMOD (p : ℤ)] :=
      Int.natCast_modEq_iff.mpr (mem_filter.mp hx).2
    have hz : (x : ℤ) ≡ z [ZMOD (p : ℤ)] := by
      unfold Int.ModEq at hm ⊢
      rw [hc, Int.emod_emod] at hm
      exact hm
    exact Int.natCast_dvd_natCast.mp (Int.dvd_natAbs.mpr (Int.modEq_iff_dvd.mp hz))
  rw [value, Int.natAbs_prod]
  calc
    p ^ least T p ∣ p ^ (fiber T p c).card := pow_dvd_pow _ (least_le T p c)
    _ = ∏ _x ∈ fiber T p c, p := by rw [prod_const]
    _ ∣ ∏ x ∈ fiber T p c, g x := prod_dvd_prod_of_dvd _ _ hg
    _ ∣ ∏ x ∈ T, g x := prod_dvd_prod_of_subset _ _ _ (filter_subset _ _)

theorem least_le_order (T : Finset ℕ) {p : ℕ} (hp : p.Prime) :
    least T p ≤ (divisor T).factorization p :=
  (hp.pow_dvd_iff_le_factorization (divisor_ne_zero T)).mp (least_pow_dvd T hp.pos)

#print axioms at_neg_one
#print axioms divisor_dvd
#print axioms dvd_divisor
#print axioms divisor_ne_zero
#print axioms divisor_spec
#print axioms least_le
#print axioms least_attained
#print axioms least_pow_dvd
#print axioms least_le_order
end Erdos688.Fixed
