import Blueprint

/-! Recuento de pares ordenados dentro del triángulo p*q ≤ n, con lista de
    módulos arbitrarios. Los usos aritméticos toman listas de primos sin repetir. -/
namespace Erdos688.Triangle

def eligible (n p q : Nat) : Bool := p != q && p * q ≤ n

/-- El número de pares elegibles en una lista de módulos. -/
def edges (n : Nat) (ps : List Nat) : Nat :=
  (ps.map (fun p => (ps.filter (eligible n p)).length)).sum

def triangleTotal (n : Nat) (ps : List Nat) (a : Nat → Nat) : Nat :=
  ((List.range' 1 n).map (fun m => edges n (hits ps a m))).sum

def peaks (n K : Nat) (ps : List Nat) (a : Nat → Nat) : List Nat :=
  (List.range' 1 n).filter (fun m => K < total ps a m)

private theorem sum_bound (xs : List Nat) (f : Nat → Nat) (k : Nat)
    (h : ∀ i ∈ xs, f i ≤ k) :
    (xs.map f).sum ≤ xs.length * k := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at h
    specialize ih h.2
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

/-- La diagonal p=q se excluye, incluso en las filas de longitud 1. -/
theorem edges_le_pairs (n : Nat) (ps : List Nat) : edges n ps ≤ pairs ps.length := by
  apply sum_bound
  intro p hp
  have hh : (ps.filter (eligible n p)).length < ps.length :=
    List.length_filter_lt_length_iff_exists.mpr ⟨p,hp,by simp [eligible]⟩
  omega

private theorem sum_mono_filter (xs : List Nat) (b : Nat → Bool) (f g : Nat → Nat)
    (h : ∀ i, f i ≤ g i) :
    ((xs.filter b).map f).sum ≤ (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x
    cases hb : b x <;> simp only [List.filter_cons,hb,Bool.false_eq_true,ite_false,ite_true,
      List.map_cons,List.sum_cons] <;> omega

/-- Una única posición aporta como mucho todos los pares con producto ≤ n. -/
theorem edges_hits_le (n : Nat) (ps : List Nat) (a : Nat → Nat) (m : Nat) :
    edges n (hits ps a m) ≤ edges n ps := by
  unfold edges hits
  apply sum_mono_filter
  intro p
  exact (List.filter_sublist.filter (eligible n p)).length_le

private theorem sum_with_peaks (xs : List Nat) (K M : Nat) (d t u : Nat → Nat)
    (h : ∀ m ∈ xs, 1 ≤ t m ∧ d m ≤ t m ∧ u m ≤ pairs (d m) ∧ u m ≤ M) :
    (xs.map u).sum + K * xs.length ≤
      K * (xs.map t).sum + M * (xs.filter (fun m => K < d m)).length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at h
    obtain ⟨⟨hc, hd, hu, hm⟩, ht⟩ := h
    specialize ih ht
    have hh := Nat.mul_le_mul_left K hc
    rw [Nat.mul_one] at hh
    by_cases hlarge : K < d x
    · simp only [List.map_cons, List.sum_cons, List.filter_cons, hlarge, decide_true, ite_true,
        List.length_cons, Nat.mul_succ, Nat.mul_add]
      omega
    · have hsmall := local_bound K (d x) (t x) hd hc
      rw [excess, Nat.sub_eq_zero_of_le (Nat.le_of_not_gt hlarge), Nat.zero_mul, Nat.add_zero] at hsmall
      simp only [List.map_cons, List.sum_cons, List.filter_cons, hlarge, decide_false, Bool.false_eq_true,
        ite_false, List.length_cons, Nat.mul_succ, Nat.mul_add]
      omega

/-- t puede contar clases adicionales. La multiplicidad d cuenta las de ps. -/
theorem cover_forces_peaks (n K : Nat) (ps : List Nat) (a t : Nat → Nat)
    (h : ∀ m ∈ List.range' 1 n, 1 ≤ t m ∧ total ps a m ≤ t m) :
    triangleTotal n ps a + K*n ≤
      K * ((List.range' 1 n).map t).sum + edges n ps * (peaks n K ps a).length := by
  have hh := sum_with_peaks (List.range' 1 n) K (edges n ps) (total ps a) t
    (fun m => edges n (hits ps a m))
    (fun m hm => ⟨(h m hm).1,(h m hm).2,edges_le_pairs n (hits ps a m),edges_hits_le n ps a m⟩)
  simpa only [List.length_range', triangleTotal, peaks] using hh

/-- Si la holgura cubre B posiciones arbitrarias, hay más de B puntos con
    multiplicidad al menos diez. -/
theorem many_tenfold (n B : Nat) (ps : List Nat) (a t : Nat → Nat)
    (h : ∀ m ∈ List.range' 1 n, 1 ≤ t m ∧ total ps a m ≤ t m)
    (hgap : 9 * ((List.range' 1 n).map t).sum + edges n ps * B <
      triangleTotal n ps a + 9*n) :
    B < (peaks n 9 ps a).length := by
  apply Nat.lt_of_not_ge
  intro he
  have hu := Nat.mul_le_mul_left (edges n ps) he
  have ht := cover_forces_peaks n 9 ps a t h
  omega

#print axioms many_tenfold

/-- Lista de pares ordenados p ≠ q con p*q ≤ n. -/
def edgeList (n : Nat) (ps : List Nat) : List (Nat × Nat) :=
  ps.flatMap fun p => (ps.filter (eligible n p)).map fun q => (p,q)

theorem edgeList_length (n : Nat) (ps : List Nat) :
    (edgeList n ps).length = edges n ps := by
  simp only [edgeList, edges, List.length_flatMap, List.length_map]

theorem edgeList_primes (n : Nat) (ps : List Nat)
    (hp : ∀ p ∈ ps, Blueprint.IsPrime p) :
    ∀ t ∈ edgeList n ps, Blueprint.IsPrime t.1 ∧ Blueprint.IsPrime t.2 ∧ t.1 ≠ t.2 := by
  intro t ht
  obtain ⟨p,hp',ht'⟩ := List.mem_flatMap.mp ht
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp ht'
  obtain ⟨hq',he⟩ := List.mem_filter.mp hq
  simp only [eligible, Bool.and_eq_true, bne_iff_ne, decide_eq_true_eq] at he
  exact ⟨hp p hp', hp q hq', he.1⟩

private theorem filter_pairs (n : Nat) (xs ps : List Nat) (b : Nat → Bool) :
    ((xs.flatMap fun p => (ps.filter (eligible n p)).map fun q => (p,q)).filter
        (fun t => b t.1 && b t.2)) =
      (xs.filter b).flatMap fun p => ((ps.filter b).filter (eligible n p)).map fun q => (p,q) := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    rw [List.flatMap_cons, List.filter_append, ih, List.filter_map, List.filter_cons]
    cases hb : b p
    · simp [Function.comp_def,hb]
    · simp [Function.comp_def,hb,Bool.and_comm]

theorem edgeList_count (n : Nat) (ps : List Nat) (a : Nat → Nat) :
    ((List.range' 1 n).map (fun m => ((edgeList n ps).filter (fun t =>
      (a t.1 % t.1 == m % t.1) && (a t.2 % t.2 == m % t.2))).length)).sum =
      triangleTotal n ps a := by
  unfold triangleTotal
  apply congrArg List.sum
  apply List.map_congr_left
  intro m _
  rw [← edgeList_length]
  exact congrArg List.length (filter_pairs n ps ps (fun p => a p % p == m % p))

#print axioms edgeList_count

/-- La longitud del intervalo y el corte para los productos pueden separarse. -/
theorem truncated_bound (n z K : Nat) (ps : List Nat) (a t : Nat → Nat)
    (h : ∀ m ∈ List.range' 1 n, 1 ≤ t m ∧ total ps a m ≤ t m) :
    ((List.range' 1 n).map (fun m => edges z (hits ps a m))).sum + K*n ≤
      K * ((List.range' 1 n).map t).sum + edges z ps * (peaks n K ps a).length := by
  have hh := sum_with_peaks (List.range' 1 n) K (edges z ps) (total ps a) t
    (fun m => edges z (hits ps a m))
    (fun m hm => ⟨(h m hm).1,(h m hm).2,edges_le_pairs z (hits ps a m),edges_hits_le z ps a m⟩)
  simpa only [List.length_range', peaks] using hh

theorem truncated_edgeList_count (n z : Nat) (ps : List Nat) (a : Nat → Nat) :
    ((List.range' 1 n).map (fun m => ((edgeList z ps).filter (fun t =>
      (a t.1 % t.1 == m % t.1) && (a t.2 % t.2 == m % t.2))).length)).sum =
      ((List.range' 1 n).map (fun m => edges z (hits ps a m))).sum := by
  apply congrArg List.sum
  apply List.map_congr_left
  intro m _
  rw [← edgeList_length]
  exact congrArg List.length (filter_pairs z ps ps (fun p => a p % p == m % p))

end Erdos688.Triangle
