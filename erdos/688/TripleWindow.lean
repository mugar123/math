import TripleScale

/-!
# Condiciones aritméticas en la franja diádica

Un par de puntos distintos de [1,L] no comparte dos módulos de la
franja. Cada primo deja espacio para los pasos que exige el recuento.
-/

namespace Erdos688.Local
open Finset

theorem dyadic_steps {L p : ℕ} (hL : 0 < L) (hp : p ∈ dyadic L) :
    0 < p ∧ 4 * tripleLength L * p < L := by
  obtain ⟨hl,hu⟩ := mem_Ioc.mp (mem_filter.mp hp).1
  refine ⟨(mem_filter.mp hp).2.pos,?_⟩
  have hh : tripleLength L * (10*scale L) ≤ L := Nat.div_mul_le_self L _
  calc
    _ ≤ 4 * tripleLength L * (2*scale L) := Nat.mul_le_mul_left _ hu
    _ = 8 * (tripleLength L*scale L) := by ring
    _ < L := by
      rw [mul_left_comm] at hh
      omega

theorem dyadic_prime_sq {L p : ℕ} (hL : 1 ≤ L) (hp : p ∈ dyadic L) :
    L < p*p := by
  have hl := (mem_Ioc.mp (mem_filter.mp hp).1).1
  have hL' : 1 ≤ (L:ℝ) := by exact_mod_cast hL
  have hh : (L:ℝ)^((3:ℝ)/4) < p :=
    (Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg L) _)).mp hl
  have hsq : (L:ℝ) < (p:ℝ)*p := by
    calc
      _ = (L:ℝ)^((1:ℝ)) := (Real.rpow_one _).symm
      _ ≤ (L:ℝ)^((3:ℝ)/4+3/4) := Real.rpow_le_rpow_of_exponent_le hL' (by norm_num)
      _ = _ := Real.rpow_add (zero_lt_one.trans_le hL') _ _
      _ < _ := mul_self_lt_mul_self (by positivity) hh
  exact_mod_cast hsq

theorem dyadic_odd {L p : ℕ} (hL : 4 ≤ L) (hp : p ∈ dyadic L) :
    Nat.Coprime 2 p := by
  refine (Nat.coprime_primes Nat.prime_two (mem_filter.mp hp).2).mpr ?_
  intro he
  subst p
  have := dyadic_prime_sq (by omega : 1 ≤ L) hp
  omega

theorem dyadic_unique {L x y : ℕ} (hx : x ∈ Icc 1 L) (hy : y ∈ Icc 1 L) (hne : x ≠ y) :
    ((dyadic L).filter fun p => x % p = y % p).card ≤ 1 := by
  obtain ⟨hx₁,hx₂⟩ := mem_Icc.mp hx
  obtain ⟨hy₁,hy₂⟩ := mem_Icc.mp hy
  refine card_le_one.mpr ?_
  intro p hp q hq
  by_contra h
  obtain ⟨hp,he⟩ := mem_filter.mp hp
  obtain ⟨hq,he'⟩ := mem_filter.mp hq
  have hc := (Nat.coprime_primes (mem_filter.mp hp).2 (mem_filter.mp hq).2).mpr h
  have hdiff : ∀ s : ℕ, x % s = y % s → s ∣ (y-x)+(x-y) := by
    intro s heq
    rcases Nat.le_total x y with hxy | hxy
    · rw [Nat.sub_eq_zero_of_le hxy, Nat.add_zero]
      exact (Nat.modEq_iff_dvd' hxy).mp heq
    · rw [Nat.sub_eq_zero_of_le hxy, Nat.zero_add]
      exact (Nat.modEq_iff_dvd' hxy).mp heq.symm
  have hd := hc.mul_dvd_of_dvd_of_dvd (hdiff p he) (hdiff q he')
  have hlo := Nat.le_of_dvd (by omega : 0 < (y-x)+(x-y)) hd
  have hhi : L < p*q := by
    rcases Nat.le_total p q with ht | ht
    · exact (dyadic_prime_sq (hx₁.trans hx₂) hp).trans_le (Nat.mul_le_mul_left p ht)
    · exact (dyadic_prime_sq (hx₁.trans hx₂) hq).trans_le (Nat.mul_le_mul_right q ht)
  omega

#print axioms dyadic_steps
#print axioms dyadic_prime_sq
#print axioms dyadic_odd
#print axioms dyadic_unique
end Erdos688.Local
