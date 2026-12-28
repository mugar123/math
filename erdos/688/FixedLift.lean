import FixedDivisor
import Mathlib.Algebra.BigOperators.Ring.Finset

/-!
# Erdős 688 · Una evaluación que alcanza el mínimo para cada primo

Entre las p elevaciones de la clase mínima a módulo p² existe una que
evita todas las raíces. El argumento de evaluación depende del primo.
-/

namespace Erdos688.Fixed
open Finset

theorem count_bound (T : Finset ℕ) (p : ℕ) : p * least T p ≤ T.card := by
  calc
    p * least T p = ∑ _r ∈ range p, least T p := by simp
    _ ≤ ∑ r ∈ range p, (T.filter fun x => x % p = r).card := by
      refine sum_le_sum fun r hr => ?_
      simpa only [fiber, Nat.mod_eq_of_lt (mem_range.mp hr)] using least_le T p r
    _ ≤ T.card := by
      rw [sum_card_fiberwise_eq_card_filter T (range p) (fun x => x % p)]
      exact card_filter_le _ _

/-- Elección de un resto con el mínimo de raíces que evite las raíces
    de T en una ventana de longitud p². -/
theorem lift_missing (T : Finset ℕ) {p : ℕ} (ht : T.card < p ^ 2) :
    ∃ z : ℕ, z < p ^ 2 ∧ z ∉ T ∧ (fiber T p z).card = least T p := by
  have hp : 0 < p := Nat.pos_of_ne_zero (by rintro rfl; simp at ht)
  obtain ⟨c,hc⟩ := least_attained T p
  let B := (fiber T p c).image fun t => t / p
  have hsize : B.card < (range p).card := by
    refine lt_of_le_of_lt card_image_le ?_
    rw [card_range,hc]
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le p)
    exact (count_bound T p).trans_lt (by simpa only [pow_two] using ht)
  obtain ⟨i,hi,hb⟩ := exists_mem_notMem_of_card_lt_card hsize
  let z := c % p + p * i
  have hr := Nat.mod_lt c hp
  have hm : z % p = c % p := by
    unfold z
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]
  have hz : z < p ^ 2 := by
    have hu := Nat.mul_le_mul_left p (show i + 1 ≤ p from mem_range.mp hi)
    rw [Nat.mul_add, Nat.mul_one] at hu
    rw [pow_two]
    unfold z
    omega
  refine ⟨z,hz,?_,?_⟩
  · intro h
    have hdiv : z / p = i := by
      dsimp [z]
      rw [Nat.add_mul_div_left _ _ hp, Nat.div_eq_of_lt hr, Nat.zero_add]
    exact hb (mem_image.mpr ⟨z,mem_filter.mpr ⟨h,hm⟩,hdiv⟩)
  · simpa only [fiber,hm] using hc

/-- En un par de puntos distintos de una ventana de longitud p²
    el primo interviene una sola vez si los residuos son iguales. -/
theorem pair_order {p x z : ℕ} (hp : p.Prime) (hx : x < p ^ 2) (hz : z < p ^ 2)
    (hne : z ≠ x) :
    (Int.natAbs ((z : ℤ) - x)).factorization p = if x % p = z % p then 1 else 0 := by
  let v := Int.natAbs ((z : ℤ) - x)
  have hv : 0 < v := by unfold v; omega
  have hm : p ∣ v ↔ x % p = z % p := by
    unfold v
    rw [← Int.natCast_dvd_natCast, Int.dvd_natAbs, ← Nat.modEq_iff_dvd]
    rfl
  split
  next h =>
    have hu : v < p ^ 2 := by unfold v; omega
    refine le_antisymm ?_ (hp.factorization_pos_of_dvd hv.ne' (hm.mpr h))
    by_contra! hbig
    exact hu.not_ge (Nat.le_of_dvd hv ((hp.pow_dvd_iff_le_factorization hv.ne').mpr hbig))
  next h =>
    exact Nat.factorization_eq_zero_of_not_dvd (mt hm.mp h)

theorem value_order {T : Finset ℕ} {p z : ℕ} (hp : p.Prime)
    (ht : ∀ x ∈ T, x < p ^ 2) (hz : z < p ^ 2) (hmiss : z ∉ T) :
    (value T z).factorization p = (fiber T p z).card := by
  have hne (x : ℕ) (hx : x ∈ T) : z ≠ x := fun e => hmiss (e.symm ▸ hx)
  have hpos (x : ℕ) (hx : x ∈ T) : Int.natAbs ((z : ℤ) - x) ≠ 0 := by
    have := hne x hx
    omega
  rw [value, Int.natAbs_prod, Nat.factorization_prod_apply hpos]
  calc
    _ = ∑ x ∈ T, if x % p = z % p then 1 else 0 :=
      sum_congr rfl fun x hx => pair_order hp (ht x hx) hz (hne x hx)
    _ = (fiber T p z).card := by simp [fiber]

/-- Fórmula exacta del exponente en el divisor fijo. -/
theorem order_eq {T : Finset ℕ} {M p : ℕ} (hp : p.Prime) (hM : M < p ^ 2)
    (ht : T ⊆ Icc 1 M) :
    (divisor T).factorization p = least T p := by
  have hc : T.card < p ^ 2 := (card_le_card ht).trans_lt (by
    rw [Nat.card_Icc]
    omega)
  obtain ⟨z,hz,hmiss,he⟩ := lift_missing T hc
  have hu : ∀ x ∈ T, x < p ^ 2 :=
    fun x hx => ((mem_Icc.mp (ht hx)).2).trans_lt hM
  have hpos : value T z ≠ 0 := by
    rw [value, Int.natAbs_prod]
    refine prod_ne_zero_iff.mpr fun x hx => ?_
    have : z ≠ x := fun e => hmiss (e.symm ▸ hx)
    omega
  refine le_antisymm ?_ (least_le_order T hp)
  have hl := (Nat.factorization_le_iff_dvd (divisor_ne_zero T) hpos).mpr (divisor_dvd T z) p
  exact hl.trans_eq ((value_order hp hu hz hmiss).trans he)

#print axioms count_bound
#print axioms lift_missing
#print axioms pair_order
#print axioms value_order
#print axioms order_eq
end Erdos688.Fixed
