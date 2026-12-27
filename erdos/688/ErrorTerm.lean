import Capacity
import PairCount

/-!
# Erdős 688 · A-02. Términos de error del segundo momento

El error por redondear los pares se controla con la longitud de Q.
Para la diagonal basta que cada primo admisible supere 10⁶ y que la
suma simple de cocientes enteros no exceda el doble de n.
-/

namespace Erdos688.PrimeBridge

theorem small_quotient_bound (n : Nat) (hn : 1000000 ^ 25 ≤ n ^ 9) :
    ∀ p ∈ smallPrimes n, n / p ≤ n / 1000000 := by
  intro p hp
  have hc := ((mem_primes n p).mp (List.mem_filter.mp hp).1).2.1
  have hlt : 1000000 < p :=
    Nat.lt_of_not_ge fun h => Nat.not_le_of_lt hc (Nat.le_trans (Nat.pow_le_pow_left h 25) hn)
  exact Nat.div_le_div_left (Nat.le_of_lt hlt) (by decide)

theorem simpleSum_le_capacity (n : Nat) : simpleSum n ≤ capacity n := by
  unfold simpleSum smallPrimes capacity
  suffices h : ∀ ps : List Nat, (∀ p ∈ ps, 0 < p) →
      ((ps.filter (fun p => p * p ≤ n)).map (fun p => n / p)).sum ≤
      (ps.map (fun p => (n + p - 1) / p)).sum by
    exact h (primes n) fun p hp => Nat.lt_of_lt_of_le (by decide : 0 < 2)
      (((mem_primes n p).mp hp).1.1)
  intro ps
  induction ps with
  | nil => simp
  | cons p ps ih =>
    intro hpos
    simp only [List.mem_cons, forall_eq_or_imp] at hpos
    have hu : n / p ≤ (n + p - 1) / p := Nat.div_le_div_right (by omega)
    rw [List.filter_cons, List.map_cons, List.sum_cons]
    split
    · exact Nat.add_le_add hu (ih hpos.2)
    · exact Nat.le_trans (ih hpos.2) (Nat.le_add_left _ _)

/-- Hay a lo sumo |Q|² pares ordenados. -/
theorem pairs_error_strong (n : Nat)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n) :
    1000000 * pairs (smallPrimes n).length ≤ n := by
  rw [pairs, ← Nat.mul_assoc]
  exact Nat.le_trans (Nat.mul_le_mul_left _ (Nat.sub_le _ _)) hlen

theorem pairs_error_bound (n : Nat)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n) :
    100000 * pairs (smallPrimes n).length ≤ n := by
  have := pairs_error_strong n hlen
  omega

theorem errorTerm_bound (n : Nat)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hcap : 100000 * capacity n ≤ 102166 * n) :
    100000 * (n * pairs (smallPrimes n).length + n / 1000000 * simpleSum n) ≤ n * n := by
  have hu : simpleSum n ≤ 2 * n := by
    have := simpleSum_le_capacity n
    omega
  have h₁ := Nat.mul_le_mul_left n (pairs_error_strong n hlen)
  rw [Nat.mul_left_comm n 1000000] at h₁
  have h₂ := Nat.mul_le_mul (Nat.mul_div_le n 1000000) hu
  rw [Nat.mul_assoc, Nat.mul_left_comm n 2] at h₂
  rw [Nat.mul_add]
  omega

/-- La diagonal y los redondeos quedan absorbidos por el margen racional. -/
theorem pairFloor_of_length_capacity (n : Nat)
    (hn : 1000000 ^ 25 ≤ n ^ 9)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hcap : 100000 * capacity n ≤ 102166 * n)
    (hs : 3285 * n ≤ 10000 * simpleSum n) :
    1079 * n ≤ 10000 * pairFloor n := by
  have hpos : 0 < n := by
    by_cases hz : n = 0
    · subst n
      simp at hn
    · exact Nat.pos_of_ne_zero hz
  exact pairFloor_of_simpleSum n _ hpos (small_quotient_bound n hn) hs
    (errorTerm_bound n hlen hcap)

#print axioms small_quotient_bound
#print axioms pairs_error_bound
#print axioms errorTerm_bound
#print axioms pairFloor_of_length_capacity
end Erdos688.PrimeBridge
