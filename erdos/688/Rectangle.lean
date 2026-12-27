import PairCount

/-!
# Erdős 688 · B-03. Pares entre dos bandas de primos

Los factores pertenecen a bandas disjuntas, por debajo y por encima de √n.
Se pueden sumar las contribuciones de cada par mediante el teorema chino del resto.
-/

namespace Erdos688.Bands

open PrimeBridge

def leftPrimes (n : Nat) := (smallPrimes n).filter (fun p => decide (p^100 ≤ n^43))

def rightPrimes (n : Nat) := (primes n).filter (fun p => decide (n < p*p ∧ p^100 ≤ n^57))

def rect (n : Nat) := (leftPrimes n).flatMap (fun p =>
  (rightPrimes n).map (fun q => (p,q)))

theorem cross_length (xs ys : List Nat) :
    (xs.flatMap (fun p => ys.map (fun q => (p,q)))).length = xs.length * ys.length := by
  rw [List.length_flatMap, ← List.sum_replicate_nat, ← List.map_const (α := Nat)]
  apply congrArg List.sum
  apply List.map_congr_left
  intro p _
  exact List.length_map _

theorem cross_hits (xs ys : List Nat) (a : Nat → Nat) (m : Nat) :
    ((xs.flatMap (fun p => ys.map (fun q => (p,q)))).filter (pairHit a m)).length =
      (hits xs a m).length * (hits ys a m).length := by
  unfold hits
  induction xs with
  | nil => simp
  | cons p ps ih =>
    rw [List.flatMap_cons, List.filter_append, List.length_append, ih, List.filter_cons]
    cases he : (a p % p == m % p) <;>
      simp [List.filter_map, pairHit, Function.comp_def, he, Nat.add_mul, Nat.add_comm]

theorem rect_length (n : Nat) :
    (rect n).length = (leftPrimes n).length * (rightPrimes n).length :=
  cross_length (leftPrimes n) (rightPrimes n)

theorem rect_hits (n : Nat) (a : Nat → Nat) (m : Nat) :
    ((rect n).filter (pairHit a m)).length =
      (hits (leftPrimes n) a m).length * (hits (rightPrimes n) a m).length :=
  cross_hits (leftPrimes n) (rightPrimes n) a m

theorem primePair_rect (n : Nat) : ∀ t ∈ rect n, primePair t := by
  intro t ht
  obtain ⟨p, hp, hmap⟩ := List.mem_flatMap.mp ht
  obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hmap
  obtain ⟨hpm,hps⟩ := List.mem_filter.mp (List.mem_filter.mp hp).1
  obtain ⟨hqm,hqs⟩ := List.mem_filter.mp hq
  refine ⟨((mem_primes n p).mp hpm).1, ((mem_primes n q).mp hqm).1, ?_⟩
  change p ≠ q
  rintro rfl
  exact Nat.not_lt_of_le (of_decide_eq_true hps) (of_decide_eq_true hqs).1

private theorem floor_row (n p : Nat) (ys : List Nat) (hpos : ∀ q ∈ ys, 0 < q) :
    (n / p) * (ys.map (fun q => n / q)).sum ≤
    n * ((ys.map (fun q => n / (p * q))).sum + ys.length) := by
  induction ys with
  | nil => simp
  | cons q qs ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hpos
    have hu : n / p * (n / q) ≤ n * (n / (p * q)) + n := by
      have he := (Nat.div_lt_iff_lt_mul hpos.1).mp (Nat.lt_succ_self (n / p / q))
      rw [← Nat.div_div_eq_div_mul, ← Nat.mul_succ, Nat.mul_comm n]
      refine Nat.le_trans (Nat.mul_le_mul_right (n / q) (Nat.le_of_lt he)) ?_
      rw [Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ (Nat.mul_div_le n q)
    have hv := ih hpos.2
    rw [Nat.mul_add] at hv
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_succ]
    omega

theorem floor_rect (n : Nat) (xs ys : List Nat) (hpos : ∀ q ∈ ys, 0 < q) :
    let rs := xs.flatMap (fun p => ys.map (fun q => (p,q)))
    (xs.map (fun p => n / p)).sum * (ys.map (fun q => n / q)).sum ≤
      n * ((rs.map (fun t => n / (t.1 * t.2))).sum + rs.length) := by
  dsimp only
  induction xs with
  | nil => simp
  | cons p ps ih =>
    have hrow := floor_row n p ys hpos
    rw [Nat.mul_add] at ih hrow
    simp only [List.flatMap_cons, List.map_append, List.map_map, Function.comp_def,
      List.sum_append, List.length_append, List.length_map, List.map_cons, List.sum_cons,
      Nat.add_mul, Nat.mul_add]
    omega

/-- El margen entre 0,177 · 0,130 y 0,023 cubre la pérdida de un punto por par. -/
theorem rectangle_lower (n : Nat) (a : Nat → Nat) (hn : 0 < n)
    (hl : 177 * n ≤ 1000 * ((leftPrimes n).map (fun p => n/p)).sum)
    (hr : 130 * n ≤ 1000 * ((rightPrimes n).map (fun p => n/p)).sum)
    (hs : 100000 * (leftPrimes n).length * (rightPrimes n).length ≤ n) :
    23 * n ≤ 1000 * jointCount n a (rect n) := by
  have hpos : ∀ q ∈ rightPrimes n, 0 < q := by
    intro q hq
    have := ((mem_primes n q).mp (List.mem_filter.mp hq).1).1.1
    omega
  have hf := floor_rect n (leftPrimes n) (rightPrimes n) hpos
  have hj := (joint_bounds n a (rect n) (primePair_rect n)).1
  have hb := Nat.le_trans hf (Nat.mul_le_mul_left n (Nat.add_le_add_right hj (rect n).length))
  rw [Nat.mul_add] at hb
  rw [Nat.mul_assoc, ← rect_length] at hs
  have he := Nat.mul_le_mul_left n hs
  rw [Nat.mul_left_comm n 100000] at he
  have hprod := Nat.mul_le_mul hl hr
  rw [Nat.mul_mul_mul_comm 177, Nat.mul_mul_mul_comm 1000] at hprod
  apply Nat.le_of_mul_le_mul_left _ hn
  rw [Nat.mul_left_comm n 23, Nat.mul_left_comm n 1000]
  omega

#print axioms rect_length
#print axioms rect_hits
#print axioms primePair_rect
#print axioms rectangle_lower

end Erdos688.Bands
