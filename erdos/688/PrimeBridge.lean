import Blueprint
import Overlap

/-!
# Erdős 688 · A-01. Umbral 9/25

Las potencias enteras conservan el corte inferior estricto. La reducción final
es condicional y finita. Las estimaciones asintóticas se estudian por separado.
-/

namespace Erdos688.PrimeBridge

open Blueprint

/-- El test de división de ensayo de Overlap.lean decide la primalidad elemental. -/
theorem testPrime_iff (p : Nat) : testPrime p = true ↔ IsPrime p := by
  simp only [testPrime, Bool.and_eq_true, decide_eq_true_iff, List.all_eq_true,
    List.mem_range'_1, bne_iff_ne, IsPrime]
  constructor
  · rintro ⟨hp, ht⟩
    refine ⟨hp, ?_⟩
    intro d hd
    have hlo := Nat.pos_of_dvd_of_pos hd (by omega)
    have hhi := Nat.le_of_dvd (by omega) hd
    by_cases h : 2 ≤ d ∧ d < 2 + (p - 2)
    · exact False.elim (ht d h (Nat.dvd_iff_mod_eq_zero.mp hd))
    · omega
  · rintro ⟨hp, hprime⟩
    refine ⟨hp, ?_⟩
    intro d hd hz
    have := hprime d (Nat.dvd_iff_mod_eq_zero.mpr hz)
    omega

def Admissible (n p : Nat) : Prop :=
  IsPrime p ∧ n ^ 9 < p ^ 25 ∧ p ≤ n

def primes (n : Nat) : List Nat :=
  (List.range (n + 1)).filter (fun p => testPrime p && decide (n ^ 9 < p ^ 25))

theorem mem_primes (n p : Nat) : p ∈ primes n ↔ Admissible n p := by
  simp only [primes, List.mem_filter, List.mem_range, Bool.and_eq_true, testPrime_iff,
    decide_eq_true_iff, Nat.lt_succ_iff, Admissible]
  exact ⟨fun ⟨hb, hp, hc⟩ => ⟨hp, hc, hb⟩, fun ⟨hp, hc, hb⟩ => ⟨hb, hp, hc⟩⟩

theorem primes_nodup (n : Nat) : (primes n).Nodup :=
  List.Nodup.sublist List.filter_sublist List.nodup_range

def smallHits (n : Nat) (a : Nat → Nat) (m : Nat) : List Nat :=
  (hits (primes n) a m).filter (fun p => p * p ≤ n)

theorem mem_hits (n : Nat) (a : Nat → Nat) (m p : Nat) :
    p ∈ hits (primes n) a m ↔ Admissible n p ∧ a p % p = m % p := by
  simp only [hits, List.mem_filter, mem_primes, beq_iff_eq]

theorem mem_smallHits (n : Nat) (a : Nat → Nat) (m p : Nat) :
    p ∈ smallHits n a m ↔ (Admissible n p ∧ a p % p = m % p) ∧ p * p ≤ n := by
  simp only [smallHits, List.mem_filter, mem_hits, decide_eq_true_iff]

theorem hits_nodup (n : Nat) (a : Nat → Nat) (m : Nat) :
    (hits (primes n) a m).Nodup :=
  List.Nodup.sublist List.filter_sublist (primes_nodup n)

theorem smallHits_nodup (n : Nat) (a : Nat → Nat) (m : Nat) :
    (smallHits n a m).Nodup :=
  List.Nodup.sublist List.filter_sublist (hits_nodup n a m)

/-- Una clase elegida por cada primo admisible. -/
def Covers (n : Nat) (a : Nat → Nat) : Prop :=
  ∀ m : Nat, 1 ≤ m → m ≤ n → ∃ p, Admissible n p ∧ a p % p = m % p

theorem covers_iff_list (n : Nat) (a : Nat → Nat) :
    Covers n a ↔ ∀ m : Nat, 1 ≤ m → m ≤ n → ∃ p ∈ primes n, a p % p = m % p := by
  simp only [Covers, mem_primes]

theorem covers_iff_total (n : Nat) (a : Nat → Nat) :
    Covers n a ↔ ∀ m : Nat, 1 ≤ m → m ≤ n → 0 < total (primes n) a m := by
  simp only [Covers, total, List.length_pos_iff_exists_mem, mem_hits]

def incidences (n : Nat) (a : Nat → Nat) : Nat :=
  ((List.range' 1 n).map (total (primes n) a)).sum

def pairCount (n : Nat) (a : Nat → Nat) : Nat :=
  ((List.range' 1 n).map (fun m => pairs (smallHits n a m).length)).sum

def excessCount (n K : Nat) (a : Nat → Nat) : Nat :=
  ((List.range' 1 n).map (fun m => excess K (smallHits n a m).length)).sum

theorem prime_interval_bound (n K : Nat) (a : Nat → Nat) (hc : Covers n a) :
    pairCount n a + K * n ≤ K * incidences n a + excessCount n K a :=
  interval_bound n K (primes n) a ((covers_iff_list n a).mp hc)

/-- Representantes de una clase en el intervalo cerrado de 1 a n. -/
def classMembers (n p r : Nat) : List Nat :=
  (List.range' 1 n).filter (fun m => r % p == m % p)

theorem mem_classMembers (n p r m : Nat) :
    m ∈ classMembers n p r ↔ (1 ≤ m ∧ m ≤ n) ∧ r % p = m % p := by
  simp only [classMembers, List.mem_filter, List.mem_range'_1, beq_iff_eq]
  omega

/-- El cociente de m−1 por p distingue los miembros de una clase. -/
theorem class_upper (n p r : Nat) (hp : 0 < p) :
    (classMembers n p r).length ≤ (n + p - 1) / p := by
  let q := fun m : Nat => (m - 1) / p
  have shift : ∀ m ∈ classMembers n p r, (m - 1) % p = (r % p + (p - 1)) % p := by
    intro m hm
    obtain ⟨⟨hlo, _⟩, he⟩ := (mem_classMembers n p r m).mp hm
    rw [he, Nat.mod_add_mod, show m + (p - 1) = m - 1 + p by omega, Nat.add_mod_right]
  have hnd : ((classMembers n p r).map q).Nodup := by
    have hbase : (classMembers n p r).Nodup :=
      List.Nodup.sublist List.filter_sublist (List.nodup_range' 1)
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ hbase
    intro x y hx hy hne hq
    have lx := ((mem_classMembers n p r x).mp hx).1.1
    have ly := ((mem_classMembers n p r y).mp hy).1.1
    have hdx := Nat.mod_add_div (x - 1) p
    have hdy := Nat.mod_add_div (y - 1) p
    change (x - 1) / p = (y - 1) / p at hq
    rw [shift x hx, hq] at hdx
    rw [shift y hy] at hdy
    omega
  have hsub : (classMembers n p r).map q ⊆ List.range ((n + p - 1) / p) := by
    intro i hi
    obtain ⟨m, hm, rfl⟩ := List.mem_map.mp hi
    obtain ⟨⟨hlo, hhi⟩, _⟩ := (mem_classMembers n p r m).mp hm
    rw [List.mem_range, show n + p - 1 = n - 1 + p by omega, Nat.add_div_right _ hp]
    exact Nat.lt_succ_of_le (Nat.div_le_div_right (by omega))
  simpa only [List.length_map, List.length_range] using hnd.length_le_of_subset hsub

/-- En cada bloque completo de p enteros hay un representante. -/
theorem class_lower (n p r : Nat) (hp : 0 < p) :
    n / p ≤ (classMembers n p r).length := by
  let u := (r + (p - 1)) % p
  have hu : u < p := Nat.mod_lt _ hp
  have he : (u + 1) % p = r % p := by
    unfold u
    rw [Nat.mod_add_mod, show r + (p - 1) + 1 = r + p by omega, Nat.add_mod_right]
  let f := fun j : Nat => u + 1 + p * j
  have hnd : ((List.range (n / p)).map f).Nodup := by
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp ?_ List.nodup_range
    intro i j hne h
    exact hne (Nat.eq_of_mul_eq_mul_left hp (Nat.add_left_cancel h))
  have hsub : (List.range (n / p)).map f ⊆ classMembers n p r := by
    intro m hm
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hm
    have hjp := Nat.mul_le_mul_left p (Nat.succ_le_of_lt (List.mem_range.mp hj))
    rw [Nat.mul_succ] at hjp
    have hnp := Nat.mul_div_le n p
    rw [mem_classMembers]
    unfold f
    rw [Nat.add_mul_mod_self_left, he]
    omega
  simpa only [List.length_map, List.length_range] using hnd.length_le_of_subset hsub

/-- Doble cuenta de cualquier relación booleana entre dos listas. -/
theorem double_count {α β : Type} (xs : List α) (ys : List β) (f : α → β → Bool) :
    (xs.map (fun x => (ys.filter (f x)).length)).sum =
      (ys.map (fun y => (xs.filter (fun x => f x y)).length)).sum := by
  induction ys with
  | nil =>
    induction xs with
    | nil => rfl
    | cons x xs ih => simpa using ih
  | cons y ys ih =>
    rw [List.map_cons, List.sum_cons, ← ih]
    clear ih
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, List.filter_cons] at ih ⊢
      cases he : f x y <;> simp only [Bool.false_eq_true, ite_false, ite_true, List.length_cons] <;> omega

theorem incidences_eq (n : Nat) (a : Nat → Nat) :
    incidences n a =
      ((primes n).map (fun p => (classMembers n p (a p)).length)).sum :=
  double_count (List.range' 1 n) (primes n) (fun m p => a p % p == m % p)

def capacity (n : Nat) : Nat :=
  ((primes n).map (fun p => (n + p - 1) / p)).sum

theorem incidences_le_capacity (n : Nat) (a : Nat → Nat) :
    incidences n a ≤ capacity n := by
  rw [incidences_eq, capacity]
  suffices h : ∀ ps : List Nat, (∀ p ∈ ps, 0 < p) →
      (ps.map (fun p => (classMembers n p (a p)).length)).sum ≤
        (ps.map (fun p => (n + p - 1) / p)).sum by
    exact h (primes n) fun p hp => Nat.lt_of_lt_of_le (by decide : 0 < 2)
      (((mem_primes n p).mp hp).1.1)
  intro ps
  induction ps with
  | nil => simp
  | cons p ps ih =>
    intro hpos
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (class_upper n p _ (hpos p (by simp)))
      (ih fun q hq => hpos q (List.mem_cons_of_mem _ hq))

/-- Bajo las dos estimaciones de recuento indicadas, toda cobertura exige
    E₄ ≥ 211 n / 10000. No se suponen estimaciones para otros exponentes. -/
theorem excess_required (n : Nat) (a : Nat → Nat) (hc : Covers n a)
    (hp : 1079 * n ≤ 10000 * pairCount n a)
    (hi : 10000 * incidences n a ≤ 10217 * n) :
    211 * n ≤ 10000 * excessCount n 4 a := by
  have := prime_interval_bound n 4 a hc
  omega

/-- Criterio suficiente para excluir toda cobertura a un tamaño n dado. -/
theorem no_cover_of_estimates (n : Nat) (hn : 0 < n)
    (hp : ∀ a, 1079 * n ≤ 10000 * pairCount n a)
    (hi : ∀ a, 10000 * incidences n a ≤ 10217 * n)
    (he : ∀ a, 50 * excessCount n 4 a ≤ n) :
    ¬ ∃ a, Covers n a := by
  rintro ⟨a, hc⟩
  have := excess_required n a hc (hp a) (hi a)
  have := he a
  omega

theorem no_cover_of_capacity_estimates (n : Nat) (hn : 0 < n)
    (hp : ∀ a, 1079 * n ≤ 10000 * pairCount n a)
    (hi : 10000 * capacity n ≤ 10217 * n)
    (he : ∀ a, 50 * excessCount n 4 a ≤ n) :
    ¬ ∃ a, Covers n a :=
  no_cover_of_estimates n hn hp
    (fun a => Nat.le_trans (Nat.mul_le_mul_left 10000 (incidences_le_capacity n a)) hi) he

#print axioms class_lower
#print axioms incidences_le_capacity
#print axioms no_cover_of_capacity_estimates
#print axioms testPrime_iff
#print axioms mem_smallHits
#print axioms smallHits_nodup
#print axioms covers_iff_total
#print axioms prime_interval_bound
#print axioms no_cover_of_estimates

end Erdos688.PrimeBridge
