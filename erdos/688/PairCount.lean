import PrimeBridge

/-!
# Erdős 688 · A-02. Doble cuenta finita de pares de primos

Se admite cualquier lista de pares ordenados de primos distintos. Puede
restringirse por el producto de los primos o por cualquier otro criterio.
La cota inferior de cada par se obtiene por el teorema chino del resto.
-/

namespace Erdos688.PrimeBridge

open Blueprint

private theorem dvd_sub_of_mod_eq {x y k : Nat} (h : x % k = y % k) : k ∣ x - y := by
  have he : x - y = k * (x / k) - k * (y / k) := by
    have := Nat.mod_add_div x k
    have := Nat.mod_add_div y k
    omega
  rw [he]
  exact Nat.dvd_sub (Nat.dvd_mul_right _ _) (Nat.dvd_mul_right _ _)

theorem coprime_of_distinct_primes {p q : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hne : p ≠ q) : Nat.Coprime p q := by
  have h₁ := hp.2 _ (Nat.gcd_dvd_left p q)
  have h₂ := hq.2 _ (Nat.gcd_dvd_right p q)
  rw [Nat.coprime_iff_gcd_eq_one]
  omega

/-- Al recorrer r+p·i, con 0 ≤ i < q, aparecen todos los residuos módulo q. -/
theorem crt_exists {p q : Nat} (hpq : Nat.Coprime p q) (hq : 0 < q) (r s : Nat) :
    ∃ b : Nat, b % p = r % p ∧ b % q = s % q := by
  let f := fun i : Nat => (r + p * i) % q
  have mono : ∀ i j, i < q → f i = f j → i ≤ j := by
    intro i j hi he
    have hd := dvd_sub_of_mod_eq he
    rw [Nat.add_sub_add_left, ← Nat.mul_sub] at hd
    have hd' := hpq.symm.dvd_of_dvd_mul_left hd
    by_cases h : 0 < i - j
    · have := Nat.le_of_dvd h hd'
      omega
    · omega
  have hnd : ((List.range q).map f).Nodup := by
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ List.nodup_range
    intro i j hi hj hne he
    exact hne (Nat.le_antisymm (mono i j (List.mem_range.mp hi) he)
      (mono j i (List.mem_range.mp hj) he.symm))
  have hs : s % q ∈ (List.range q).map f := by
    apply Classical.byContradiction
    intro hnone
    have hnd' := List.nodup_cons.mpr ⟨hnone, hnd⟩
    have hsub : s % q :: (List.range q).map f ⊆ List.range q := by
      intro i hi
      rcases List.mem_cons.mp hi with rfl | hi
      · exact List.mem_range.mpr (Nat.mod_lt _ hq)
      · obtain ⟨j, _, rfl⟩ := List.mem_map.mp hi
        exact List.mem_range.mpr (Nat.mod_lt _ hq)
    have hbad := hnd'.length_le_of_subset hsub
    simp at hbad
    omega
  obtain ⟨i, _, he⟩ := List.mem_map.mp hs
  exact ⟨r + p * i, Nat.add_mul_mod_self_left _ _ _, he⟩

def pairHit (a : Nat → Nat) (m : Nat) (t : Nat × Nat) : Bool :=
  (a t.1 % t.1 == m % t.1) && (a t.2 % t.2 == m % t.2)

def pairMembers (n : Nat) (a : Nat → Nat) (t : Nat × Nat) : List Nat :=
  (List.range' 1 n).filter (fun m => pairHit a m t)

/-- Un par de clases es una clase módulo el producto. -/
theorem pair_as_class (n : Nat) (a : Nat → Nat) (p q : Nat)
    (hpq : Nat.Coprime p q) (hq : 0 < q) :
    ∃ b, pairMembers n a (p, q) = classMembers n (p * q) b := by
  obtain ⟨b, hb, hb'⟩ := crt_exists hpq hq (a p) (a q)
  refine ⟨b, List.filter_congr ?_⟩
  intro m _
  apply Bool.eq_iff_iff.mpr
  simp only [pairHit, Bool.and_eq_true, beq_iff_eq, ← hb, ← hb']
  constructor
  · intro hm
    have hmod : ∀ x y, x % p = y % p → x % q = y % q → y ≤ x →
        x % (p * q) = y % (p * q) := by
      intro x y he he' hle
      obtain ⟨k, hk⟩ := hpq.mul_dvd_of_dvd_of_dvd
        (dvd_sub_of_mod_eq he) (dvd_sub_of_mod_eq he')
      rw [show x = y + p * q * k by omega, Nat.add_mul_mod_self_left]
    rcases Nat.le_total m b with le | le
    · exact hmod _ _ hm.1 hm.2 le
    · exact (hmod _ _ hm.1.symm hm.2.symm le).symm
  · intro hm
    have sub : ∀ d, d ∣ p * q → b % d = m % d := by
      intro d hd
      rw [← Nat.mod_mod_of_dvd b hd, hm, Nat.mod_mod_of_dvd m hd]
    exact ⟨sub p (Nat.dvd_mul_right _ _), sub q (Nat.dvd_mul_left _ _)⟩

def primePair (t : Nat × Nat) : Prop :=
  IsPrime t.1 ∧ IsPrime t.2 ∧ t.1 ≠ t.2

theorem pair_bounds (n : Nat) (a : Nat → Nat) (t : Nat × Nat) (ht : primePair t) :
    n / (t.1 * t.2) ≤ (pairMembers n a t).length ∧
    (pairMembers n a t).length ≤ (n + t.1 * t.2 - 1) / (t.1 * t.2) := by
  rcases t with ⟨p, q⟩
  rcases ht with ⟨hp, hq, hne⟩
  have hp' : 0 < p := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp.1
  have hq' : 0 < q := Nat.lt_of_lt_of_le (by decide : 0 < 2) hq.1
  obtain ⟨b, hb⟩ := pair_as_class n a p q (coprime_of_distinct_primes hp hq hne) hq'
  rw [hb]
  exact ⟨class_lower n _ b (Nat.mul_pos hp' hq'), class_upper n _ b (Nat.mul_pos hp' hq')⟩

def jointCount (n : Nat) (a : Nat → Nat) (ps : List (Nat × Nat)) : Nat :=
  ((List.range' 1 n).map (fun m => (ps.filter (pairHit a m)).length)).sum

theorem jointCount_eq (n : Nat) (a : Nat → Nat) (ps : List (Nat × Nat)) :
    jointCount n a ps = (ps.map (pairMembers n a · |>.length)).sum :=
  double_count (List.range' 1 n) ps (pairHit a)

theorem joint_bounds (n : Nat) (a : Nat → Nat) (ps : List (Nat × Nat))
    (hp : ∀ t ∈ ps, primePair t) :
    (ps.map (fun t => n / (t.1 * t.2))).sum ≤ jointCount n a ps ∧
    jointCount n a ps ≤ (ps.map (fun t => (n + t.1 * t.2 - 1) / (t.1 * t.2))).sum := by
  rw [jointCount_eq]
  induction ps with
  | nil => simp
  | cons t ts ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hp
    simp only [List.map_cons, List.sum_cons]
    have h := pair_bounds n a t hp.1
    exact ⟨Nat.add_le_add h.1 (ih hp.2).1, Nat.add_le_add h.2 (ih hp.2).2⟩

theorem pairFloor_le (n : Nat) (a : Nat → Nat) (ps : List (Nat × Nat))
    (hp : ∀ t ∈ ps, IsPrime t.1 ∧ IsPrime t.2 ∧ t.1 ≠ t.2) :
    (ps.map (fun t => n / (t.1 * t.2))).sum ≤
      ((List.range' 1 n).map (fun m => (ps.filter (fun t =>
        (a t.1 % t.1 == m % t.1) && (a t.2 % t.2 == m % t.2))).length)).sum :=
  (joint_bounds n a ps hp).1

def offDiag (ps : List Nat) : List (Nat × Nat) :=
  ps.flatMap (fun p => (ps.filter (fun q => q != p)).map (fun q => (p, q)))

private theorem length_remove (ps : List Nat) (p : Nat) :
    (ps.filter (fun q => q != p)).length + ps.count p = ps.length := by
  induction ps with
  | nil => simp
  | cons q qs ih =>
    by_cases h : q = p <;> simp [h] <;> omega

theorem offDiag_length (ps : List Nat) (h : ps.Nodup) : (offDiag ps).length = pairs ps.length := by
  rw [offDiag, List.length_flatMap, pairs, ← List.sum_replicate_nat, ← List.map_const (α := Nat)]
  apply congrArg List.sum
  apply List.map_congr_left
  intro p hp
  simp only [List.length_map, Function.const]
  have hl := length_remove ps p
  simp only [h.count, hp, ite_true] at hl
  omega

theorem filter_offDiag_aux (xs ys : List Nat) (a : Nat → Nat) (m : Nat) :
    (xs.flatMap (fun p => (ys.filter (fun q => q != p)).map (fun q => (p, q)))).filter
      (pairHit a m) =
    (hits xs a m).flatMap (fun p => ((hits ys a m).filter (fun q => q != p)).map
      (fun q => (p, q))) := by
  unfold hits
  induction xs with
  | nil => simp
  | cons p xs ih =>
    rw [List.flatMap_cons, List.filter_append, ih, List.filter_cons]
    cases he : (a p % p == m % p) <;>
      simp [List.filter_map, List.filter_filter, pairHit, Function.comp_def, he, Bool.and_comm]

def smallPrimes (n : Nat) : List Nat :=
  (primes n).filter (fun p => p * p ≤ n)

theorem smallHits_eq (n : Nat) (a : Nat → Nat) (m : Nat) :
    smallHits n a m = hits (smallPrimes n) a m := by
  simp only [smallHits, hits, smallPrimes, List.filter_filter, Bool.and_comm]

theorem square_eq (n : Nat) (a : Nat → Nat) :
    jointCount n a (offDiag (smallPrimes n)) = pairCount n a := by
  unfold jointCount pairCount
  apply congrArg List.sum
  apply List.map_congr_left
  intro m _
  unfold offDiag
  rw [filter_offDiag_aux, ← smallHits_eq]
  exact offDiag_length _ (smallHits_nodup n a m)

theorem primePair_square (n : Nat) :
    ∀ t ∈ offDiag (smallPrimes n), primePair t := by
  intro t ht
  obtain ⟨p, hp, hmap⟩ := List.mem_flatMap.mp ht
  obtain ⟨q, hfilter, rfl⟩ := List.mem_map.mp hmap
  obtain ⟨hq, hne⟩ := List.mem_filter.mp hfilter
  have H : ∀ r ∈ smallPrimes n, IsPrime r :=
    fun r hr => ((mem_primes n r).mp (List.mem_filter.mp hr).1).1
  exact ⟨H p hp, H q hq, (bne_iff_ne.mp hne).symm⟩

def pairFloor (n : Nat) : Nat :=
  ((offDiag (smallPrimes n)).map (fun t => n / (t.1 * t.2))).sum

theorem square_bounds (n : Nat) (a : Nat → Nat) :
    pairFloor n ≤ pairCount n a ∧
    pairCount n a ≤ ((offDiag (smallPrimes n)).map
      (fun t => (n + t.1 * t.2 - 1) / (t.1 * t.2))).sum := by
  rw [← square_eq]
  exact joint_bounds n a _ (primePair_square n)

/-- Las dos sumas sobre primos son independientes de los residuos. -/
theorem no_cover_of_arithmetic_bounds (n : Nat) (hn : 0 < n)
    (hp : 1079 * n ≤ 10000 * pairFloor n)
    (hi : 10000 * capacity n ≤ 10217 * n)
    (he : ∀ a, 50 * excessCount n 4 a ≤ n) :
    ¬ ∃ a, Covers n a :=
  no_cover_of_capacity_estimates n hn
    (fun a => Nat.le_trans hp (Nat.mul_le_mul_left 10000 (square_bounds n a).1)) hi he

/-- La suma simple de cocientes enteros para los primos pequeños. -/
def simpleSum (n : Nat) : Nat := ((smallPrimes n).map (fun p => n / p)).sum

private theorem floor_product_bound (n p q : Nat) (hq : 0 < q) :
    n / p * (n / q) ≤ n * (n / (p * q)) + n := by
  have he := (Nat.div_lt_iff_lt_mul hq).mp (Nat.lt_succ_self (n / p / q))
  rw [← Nat.div_div_eq_div_mul, ← Nat.mul_succ, Nat.mul_comm n]
  refine Nat.le_trans (Nat.mul_le_mul_right (n / q) (Nat.le_of_lt he)) ?_
  rw [Nat.mul_assoc]
  exact Nat.mul_le_mul_left _ (Nat.mul_div_le n q)

private theorem row_bound (n p : Nat) (qs : List Nat) (hpos : ∀ q ∈ qs, 0 < q) :
    (n / p) * (qs.map (fun q => n / q)).sum ≤
    n * ((qs.map (fun q => n / (p * q))).sum + qs.length) := by
  induction qs with
  | nil => simp
  | cons q qs ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hpos
    have hu := floor_product_bound n p q hpos.1
    have hv := ih hpos.2
    rw [Nat.mul_add] at hv
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_succ]
    omega

private theorem split_diagonal (f : Nat → Nat) (p : Nat) (ps : List Nat)
    (hnd : ps.Nodup) (hp : p ∈ ps) :
    (ps.map f).sum = f p + ((ps.filter (fun q => q != p)).map f).sum := by
  induction ps with
  | nil => simp at hp
  | cons q qs ih =>
    obtain ⟨hq, hnd⟩ := List.nodup_cons.mp hnd
    rcases List.mem_cons.mp hp with he | hp
    · subst q
      have hfil : qs.filter (fun q => q != p) = qs :=
        List.filter_eq_self.mpr fun r hr => bne_iff_ne.mpr (by rintro rfl; exact hq hr)
      simp [hfil]
    · have hne : q ≠ p := by rintro rfl; exact hq hp
      rw [List.filter_cons_of_pos (p := fun j => j != p) (bne_iff_ne.mpr hne)]
      simp only [List.map_cons, List.sum_cons]
      have := ih hnd hp
      omega

theorem rows_bound (n L : Nat) (xs ps : List Nat)
    (hnd : ps.Nodup) (hsub : xs ⊆ ps)
    (hpos : ∀ p ∈ ps, 0 < p) (hL : ∀ p ∈ ps, n / p ≤ L) :
    let os := xs.flatMap (fun p => (ps.filter (fun q => q != p)).map (fun q => (p, q)))
    (xs.map (fun p => n / p)).sum * (ps.map (fun p => n / p)).sum ≤
      n * ((os.map (fun t => n / (t.1 * t.2))).sum + os.length) +
        L * (xs.map (fun p => n / p)).sum := by
  dsimp only
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have hp := hsub (List.mem_cons_self (a := p) (l := xs))
    have ht := ih (fun q hq => hsub (List.mem_cons_of_mem _ hq))
    have hd := Nat.mul_le_mul_right (n / p) (hL p hp)
    have hrow := row_bound n p (ps.filter (fun q => q != p))
      (fun q hq => hpos q (List.mem_filter.mp hq).1)
    have hs := congrArg (fun z => n / p * z) (split_diagonal (fun p => n / p) p ps hnd hp)
    simp only [Nat.mul_add] at hs hrow ht
    simp only [List.flatMap_cons, List.map_append, List.map_map, Function.comp_def,
      List.sum_append, List.length_append, List.length_map, List.map_cons, List.sum_cons,
      Nat.add_mul, Nat.mul_add] at ht ⊢
    omega

/-- S² ≤ n(T₀ + |Q|(|Q|−1)) + L·S, donde S = ∑_{p∈Q} ⌊n/p⌋,
    T₀ es la suma de suelos en pares distintos y L domina los sumandos de S. -/
theorem simpleSum_square_bound (n L : Nat) (hL : ∀ p ∈ smallPrimes n, n / p ≤ L) :
    simpleSum n * simpleSum n ≤ n * (pairFloor n + pairs (smallPrimes n).length) +
      L * simpleSum n := by
  have hn : (smallPrimes n).Nodup :=
    List.Nodup.sublist List.filter_sublist (primes_nodup n)
  have hpos : ∀ p ∈ smallPrimes n, 0 < p := by
    intro p hp
    have := ((mem_primes n p).mp (List.mem_filter.mp hp).1).1.1
    omega
  rw [← offDiag_length _ hn]
  exact rows_bound n L _ _ hn (fun _ h => h) hpos hL

#print axioms simpleSum_square_bound

/-- Umbrales racionales suficientes. El margen estricto procede de
    (3285/10000)² − 1/100000 = 0,10790225 > 0,1079. -/
theorem pairFloor_of_simpleSum (n L : Nat) (hn : 0 < n)
    (hL : ∀ p ∈ smallPrimes n, n / p ≤ L)
    (hs : 3285 * n ≤ 10000 * simpleSum n)
    (herr : 100000 * (n * pairs (smallPrimes n).length + L * simpleSum n) ≤ n * n) :
    1079 * n ≤ 10000 * pairFloor n := by
  have hb := simpleSum_square_bound n L hL
  rw [Nat.mul_add] at hb
  have hsq := Nat.mul_le_mul hs hs
  rw [Nat.mul_mul_mul_comm 3285, Nat.mul_mul_mul_comm 10000] at hsq
  apply Nat.le_of_mul_le_mul_left _ hn
  rw [Nat.mul_left_comm n 1079, Nat.mul_left_comm n 10000]
  omega

#print axioms pairFloor_of_simpleSum
#print axioms square_bounds
#print axioms no_cover_of_arithmetic_bounds
#print axioms joint_bounds
#print axioms pairFloor_le
end Erdos688.PrimeBridge
