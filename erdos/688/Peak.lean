import PairCount
import RealBridge

/-!
# Erdős 688 · Pares orientados

El primer primo debe ser pequeño. El segundo solo está sujeto a pq ≤ D.
Contamos cuántos puntos han de estar cubiertos por ocho primos pequeños.
-/

namespace Erdos688.Peak
open PrimeBridge Finset

abbrev Pair := ℕ × ℕ

def good (n D : ℕ) (u : Pair) : Prop :=
  Admissible n u.1 ∧ Admissible n u.2 ∧ u.1 ≠ u.2 ∧ u.1*u.1 ≤ n ∧ u.1*u.2 ≤ D

def high (n : ℕ) (a : ℕ → ℕ) : List ℕ :=
  (List.range' 1 n).filter fun m => 7 < (smallHits n a m).length

noncomputable def mass (n : ℕ) (E : Finset Pair) :=
  (E.toList.map (fun u => n / (u.1 * u.2))).sum

/-- El producto y el orden identifican al par. -/
theorem size_bound {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u) :
    E.card ≤ 2 * D := by
  let code := fun u : Pair => (decide (u.1 < u.2), u.1 * u.2)
  have he : E.card ≤ ((univ : Finset Bool) ×ˢ Icc 1 D).card := by
    apply card_le_card_of_injOn code
    · intro u hu
      obtain ⟨hp,hq,_,_,hle⟩ := hg u hu
      exact mem_product.mpr ⟨mem_univ _, mem_Icc.mpr
        ⟨Nat.mul_pos (by have := hp.1.1; omega) (by have := hq.1.1; omega), hle⟩⟩
    · rintro ⟨p,q⟩ hpq ⟨r,s⟩ hrs heq
      obtain ⟨hp,hq,hne,_,_⟩ := hg _ hpq
      obtain ⟨hr,hs,_,_,_⟩ := hg _ hrs
      have pp := (prime_iff_isPrime p).mpr hp.1
      have pr := (prime_iff_isPrime r).mpr hr.1
      have ps := (prime_iff_isPrime s).mpr hs.1
      simp only [code, Prod.mk.injEq, decide_eq_decide] at heq
      have hdiv : p ∣ r*s := heq.2 ▸ Nat.dvd_mul_right p q
      rcases pp.dvd_mul.mp hdiv with h | h
      · have e := ((Nat.dvd_prime pr).mp h).resolve_left pp.ne_one
        have hprod := heq.2
        rw [← e] at hprod
        exact Prod.ext e (Nat.eq_of_mul_eq_mul_left pp.pos hprod)
      · have e := ((Nat.dvd_prime ps).mp h).resolve_left pp.ne_one
        have hprod := heq.2
        rw [← e, Nat.mul_comm r] at hprod
        have eq := Nat.eq_of_mul_eq_mul_left pp.pos hprod
        have hor := heq.1
        change p ≠ q at hne
        omega
  simpa [Nat.card_Icc] using he

/-- En un punto, no se puede emparejar un primo consigo mismo. -/
theorem local_bound {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    (a : ℕ → ℕ) (m : ℕ) :
    (E.toList.filter (pairHit a m)).length ≤
      (smallHits n a m).length * (total (primes n) a m - 1) := by
  let S := (smallHits n a m).toFinset
  let T := (hits (primes n) a m).toFinset
  let row := fun p : ℕ => (T.erase p).image (fun q => (p,q))
  have sub : (E.toList.filter (pairHit a m)).toFinset ⊆ S.biUnion row := by
    intro u hu
    obtain ⟨hu', hm⟩ := List.mem_filter.mp (List.mem_toFinset.mp hu)
    obtain ⟨hp,hq,hne,hle,_⟩ := hg u (mem_toList.mp hu')
    simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hm
    refine mem_biUnion.mpr ⟨u.1, List.mem_toFinset.mpr
      ((mem_smallHits n a m u.1).mpr ⟨⟨hp,hm.1⟩,hle⟩), ?_⟩
    exact mem_image.mpr ⟨u.2, mem_erase.mpr ⟨Ne.symm hne,
      List.mem_toFinset.mpr ((mem_hits n a m u.2).mpr ⟨hq,hm.2⟩)⟩,rfl⟩
  rw [← List.toFinset_card_of_nodup (E.nodup_toList.filter (pairHit a m))]
  refine (card_le_card sub).trans (card_biUnion_le.trans ?_)
  have step : ∀ p ∈ S, (row p).card ≤ T.card - 1 := by
    intro p hp
    have mem : p ∈ T := List.mem_toFinset.mpr
      (List.mem_filter.mp (List.mem_toFinset.mp hp)).1
    exact card_image_le.trans (card_erase_of_mem mem).le
  have hh := sum_le_sum step
  simpa [S,T,total,List.toFinset_card_of_nodup (smallHits_nodup n a m),
    List.toFinset_card_of_nodup (hits_nodup n a m)] using hh

def holes (n : ℕ) (a : ℕ → ℕ) : List ℕ :=
  (List.range' 1 n).filter fun m => total (primes n) a m == 0

private theorem sum_bound {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    (a : ℕ → ℕ) (xs : List ℕ) :
    (xs.map (fun m => (E.toList.filter (pairHit a m)).length)).sum + 7 * xs.length ≤
      7 * (xs.map (total (primes n) a)).sum +
        (2 * D) * (xs.filter fun m => 7 < (smallHits n a m).length).length +
        7 * (xs.filter fun m => total (primes n) a m == 0).length := by
  induction xs with
  | nil => simp
  | cons m xs ih =>
    have he := (List.length_filter_le (pairHit a m) E.toList).trans
      ((length_toList E).le.trans (size_bound hg))
    have hl := local_bound hg a m
    by_cases h : 7 < (smallHits n a m).length
    · by_cases ht : total (primes n) a m = 0 <;>
        simp only [List.map_cons, List.sum_cons, List.filter_cons, h, decide_true, ite_true,
          List.length_cons, Nat.mul_succ, Nat.mul_add, beq_iff_eq, ht, ite_false] <;> omega
    · have hsmall := hl.trans (Nat.mul_le_mul_right _ (Nat.le_of_not_gt h))
      by_cases ht : total (primes n) a m = 0 <;>
        simp only [List.map_cons, List.sum_cons, List.filter_cons, h, decide_false, Bool.false_eq_true,
          ite_false, List.length_cons, Nat.mul_succ, Nat.mul_add, beq_iff_eq, ht, ite_true] <;> omega

/-- Desigualdad finita incondicional para residuos arbitrarios, incluso sin cobertura. -/
theorem with_holes {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    (a : ℕ → ℕ) :
    mass n E + 7*n ≤ 7 * capacity n + 2 * D * (high n a).length + 7 * (holes n a).length := by
  have hp : ∀ u ∈ E.toList, primePair u := by
    intro u hu
    obtain ⟨hp,hq,hne,_⟩ := hg u (mem_toList.mp hu)
    exact ⟨hp.1,hq.1,hne⟩
  have hlo : mass n E ≤ jointCount n a E.toList := (joint_bounds n a E.toList hp).1
  have hu := sum_bound hg a (List.range' 1 n)
  rw [List.length_range'] at hu
  exact (Nat.add_le_add_right hlo _).trans (hu.trans
    (Nat.add_le_add_right (Nat.add_le_add_right (Nat.mul_le_mul_left 7 (incidences_le_capacity n a)) _) _))

theorem oriented_bound {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    {a : ℕ → ℕ} (hc : Covers n a) :
    mass n E + 7*n ≤ 7 * capacity n + 2 * D * (high n a).length := by
  have hh : holes n a = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro m hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
    have := (covers_iff_total n a).mp hc m hl (by omega)
    simp [Nat.ne_of_gt this]
  simpa only [hh, List.length_nil, Nat.mul_zero, Nat.add_zero] using with_holes hg a

theorem holes_or_peaks {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    (a : ℕ → ℕ)
    (hp : 15167 * n ≤ 100000 * mass n E)
    (hi : 100000 * capacity n ≤ 102166 * n) :
    n ≤ 40000 * (D * (high n a).length) + 140000 * (holes n a).length := by
  have h := with_holes hg a
  rw [Nat.mul_assoc 2] at h
  omega

#print axioms holes_or_peaks

/-- Las dos condiciones se comprueban sin conocer la elección de residuos. -/
theorem many_eightfold {n D : ℕ} {E : Finset Pair} (hg : ∀ u ∈ E, good n D u)
    {a : ℕ → ℕ} (hc : Covers n a)
    (hp : 15167 * n ≤ 100000 * mass n E)
    (hi : 100000 * capacity n ≤ 102166 * n) :
    n ≤ 40000 * (D * (high n a).length) := by
  have h := oriented_bound hg hc
  rw [Nat.mul_assoc 2] at h
  omega

#print axioms size_bound
#print axioms oriented_bound
#print axioms many_eightfold
end Erdos688.Peak
