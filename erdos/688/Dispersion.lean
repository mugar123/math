import Peak

/-! # Erdős 688 · Medir los huecos sin suponer cobertura -/
namespace Erdos688.Dispersion
open PrimeBridge Peak

private theorem local_with_hole (d t : ℕ) (h : d ≤ t) :
    pairs d + 4 ≤ 4 * t + excess 4 d + 4 * (if t == 0 then 1 else 0) := by
  by_cases ht : t = 0
  · have hd : d = 0 := by omega
    simp [hd, ht, pairs, excess]
  · exact (Erdos688.local_bound 4 d t h (by omega)).trans (Nat.le_add_right _ _)

private theorem sum_bound (n : ℕ) (a : ℕ → ℕ) (xs : List ℕ) :
    (xs.map (fun m => pairs (smallHits n a m).length)).sum + 4 * xs.length ≤
      4 * (xs.map (total (primes n) a)).sum +
      (xs.map (fun m => excess 4 (smallHits n a m).length)).sum +
      4 * (xs.filter fun m => total (primes n) a m == 0).length := by
  induction xs with
  | nil => simp
  | cons m xs ih =>
    have hh := local_with_hole (smallHits n a m).length (total (primes n) a m)
      (List.length_filter_le _ _)
    by_cases h : total (primes n) a m == 0 <;>
      simp only [List.map_cons, List.sum_cons, List.length_cons, List.filter_cons, h,
        ite_true, Bool.false_eq_true, ite_false, Nat.mul_succ, Nat.mul_add] at hh ⊢ <;> omega

theorem holes_bound (n : ℕ) (a : ℕ → ℕ) :
    pairCount n a + 4 * n ≤ 4 * capacity n + excessCount n 4 a + 4 * (holes n a).length := by
  have hh := sum_bound n a (List.range' 1 n)
  rw [List.length_range'] at hh
  exact hh.trans (Nat.add_le_add_right
    (Nat.add_le_add_right (Nat.mul_le_mul_left 4 (incidences_le_capacity n a)) _) _)

private theorem sum_exceptions (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ) (xs : List ℕ)
    (h : ∀ m ∈ xs, m ∉ Z → (smallHits n a m).length ≤ 4) :
    (xs.map (fun m => excess 4 (smallHits n a m).length)).sum ≤
      (xs.filter fun m => decide (m ∈ Z)).length * pairs (smallPrimes n).length := by
  induction xs with
  | nil => simp
  | cons m xs ih =>
    have hs := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    by_cases hm : m ∈ Z
    · have hle : (smallHits n a m).length ≤ (smallPrimes n).length := by
        rw [smallHits_eq]
        exact List.length_filter_le _ _
      have hx : excess 4 (smallHits n a m).length ≤ pairs (smallPrimes n).length :=
        Nat.mul_le_mul (by omega) (by omega)
      simp only [List.map_cons, List.sum_cons, List.filter_cons, hm, decide_true, ite_true,
        List.length_cons, Nat.succ_mul]
      omega
    · have hx : excess 4 (smallHits n a m).length = 0 := by
        rw [excess, Nat.sub_eq_zero_of_le (h m (by simp) hm), Nat.zero_mul]
      simp only [List.map_cons, List.sum_cons, hx, Nat.zero_add, List.filter_cons, hm,
        decide_false, Bool.false_eq_true, ite_false]
      exact hs

theorem few_exceptions (n : ℕ) (a : ℕ → ℕ) (Z : Finset ℕ)
    (h : ∀ m ≤ n, m ∉ Z → (smallHits n a m).length ≤ 4) :
    excessCount n 4 a ≤ Z.card * pairs (smallPrimes n).length := by
  have he := sum_exceptions n a Z (List.range' 1 n) fun m hm =>
    h m (by have := List.mem_range'_1.mp hm; omega)
  apply he.trans
  apply Nat.mul_le_mul_right
  rw [← List.toFinset_card_of_nodup ((List.nodup_range' 1).filter _)]
  exact Finset.card_le_card fun m hm =>
    of_decide_eq_true (List.mem_filter.mp (List.mem_toFinset.mp hm)).2

/-- Una desigualdad uniforme para todos los residuos, con huecos y sin ellos. -/
theorem stability (n : ℕ) (a : ℕ → ℕ)
    (hp : 1079 * n ≤ 10000 * pairCount n a) (hc : 100000 * capacity n ≤ 102166 * n) :
    1063 * n ≤ 50000 * excessCount n 4 a + 200000 * (holes n a).length := by
  have := holes_bound n a
  omega

#print axioms stability
#print axioms few_exceptions
end Erdos688.Dispersion
