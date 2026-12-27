import TenLocal

/-!
# Erdős 688 · Ternas con el menor acierto de cada posición

En B-171, §3 se conserva una terna por cada pareja de aciertos
distintos del primero. Cada terna se representa por sus tres primos,
sin marcar la posición. Se usa el grado de Energy y la incidencia de Ten.
-/

namespace Erdos688.Anchor
open Finset PrimeBridge Energy Ten

/-- Pares no ordenados menos la pérdida, con resta en los naturales. -/
def B (d : ℕ) := d.choose 2 - (d - 1)

theorem B_eq (d : ℕ) : B d = (d - 1).choose 2 := by
  cases d with
  | zero => rfl
  | succ d => rw [B, Nat.choose_succ_succ d 1, Nat.choose_one_right, Nat.succ_sub_one,
      Nat.add_sub_cancel_left]

theorem B_add (d : ℕ) : B d + (d - 1) = d.choose 2 := by
  rw [B_eq]
  cases d with
  | zero => rfl
  | succ d => rw [Nat.succ_sub_one, Nat.choose_succ_succ d 1, Nat.choose_one_right, add_comm]

theorem B_mono : Monotone B := by
  intro d e h
  rw [B_eq, B_eq]
  exact Nat.choose_le_choose 2 (Nat.sub_le_sub_right h 1)

/-- El mínimo exigido es el de S entero, antes de elegir los otros dos. -/
def triples (S : Finset ℕ) : Finset (Finset ℕ) :=
  (S.powersetCard 3).filter fun T => ∃ p ∈ T, ∀ q ∈ S, p ≤ q

theorem mem_triples {S T : Finset ℕ} :
    T ∈ triples S ↔ T ⊆ S ∧ T.card = 3 ∧ ∃ p ∈ T, ∀ q ∈ S, p ≤ q := by
  simp only [triples, mem_filter, mem_powersetCard, and_assoc]

theorem mem_triples_min {S T : Finset ℕ} {p : ℕ} (hp : p ∈ S) (hl : ∀ q ∈ S, p ≤ q) :
    T ∈ triples S ↔ T ⊆ S ∧ T.card = 3 ∧ p ∈ T := by
  rw [mem_triples]
  constructor
  · rintro ⟨hs,hc,q,hq,hq'⟩
    have e := le_antisymm (hl q (hs hq)) (hq' p hp)
    exact ⟨hs,hc,e.symm ▸ hq⟩
  · rintro ⟨hs,hc,ht⟩
    exact ⟨hs,hc,p,ht,hl⟩

theorem triples_eq_image {S : Finset ℕ} {p : ℕ} (hp : p ∈ S) (hl : ∀ q ∈ S, p ≤ q) :
    triples S = ((S.erase p).powersetCard 2).image (insert p) := by
  ext T
  rw [mem_triples_min hp hl, mem_image]
  constructor
  · rintro ⟨hs,hc,ht⟩
    refine ⟨T.erase p,mem_powersetCard.mpr ⟨erase_subset_erase p hs,?_⟩,insert_erase ht⟩
    rw [card_erase_of_mem ht, hc]
  · rintro ⟨U,hu,rfl⟩
    obtain ⟨hs,hc⟩ := mem_powersetCard.mp hu
    obtain ⟨hs',hn⟩ := subset_erase.mp hs
    exact ⟨insert_subset hp hs',by rw [card_insert_of_notMem hn, hc],mem_insert_self _ _⟩

/-- También se incluyen los grados 0, 1 y 2, que dan cero. -/
theorem card_triples (S : Finset ℕ) : (triples S).card = B S.card := by
  rcases S.eq_empty_or_nonempty with rfl | hs
  · decide
  let p := S.min' hs
  have hp : p ∈ S := S.min'_mem hs
  have hn (U : Finset ℕ) (hu : U ∈ (S.erase p).powersetCard 2) : p ∉ U :=
    (subset_erase.mp (mem_powersetCard.mp hu).1).2
  rw [triples_eq_image hp (S.min'_le), card_image_of_injOn, card_powersetCard,
    card_erase_of_mem hp, B_eq]
  intro U hu V hv he
  simpa only [erase_insert (hn U hu), erase_insert (hn V hv)] using
    congrArg (fun T : Finset ℕ => T.erase p) he

/-- Si se pierde el mínimo original, ninguna de sus ternas sobrevive. -/
theorem triples_filter {S : Finset ℕ} {p : ℕ} (hp : p ∈ S) (hl : ∀ q ∈ S, p ≤ q)
    (A : Finset ℕ) :
    ((triples S).filter fun T => T ⊆ A) = if p ∈ A then triples (S ∩ A) else ∅ := by
  ext T
  rw [mem_filter, mem_triples_min hp hl]
  by_cases ha : p ∈ A
  · have hl' : ∀ q ∈ S ∩ A, p ≤ q := fun q hq => hl q (mem_inter.mp hq).1
    rw [ite_eq_left ha, mem_triples_min (mem_inter.mpr ⟨hp,ha⟩) hl', subset_inter_iff]
    exact ⟨fun ⟨⟨hs,hc,ht⟩,ha'⟩ => ⟨⟨hs,ha'⟩,hc,ht⟩,
      fun ⟨⟨hs,ha'⟩,hc,ht⟩ => ⟨⟨hs,hc,ht⟩,ha'⟩⟩
  · rw [ite_eq_right ha]
    simp only [notMem_empty, iff_false]
    rintro ⟨⟨_,_,ht⟩,hT⟩
    exact ha (hT ht)

/-- Una terna común obligaría a tres primos admisibles a dividir la diferencia. -/
theorem position_unique {n x y : ℕ} {P T : Finset ℕ} {a : ℕ → ℕ}
    (hP : ∀ p ∈ P, Admissible n p) (hx : x ≤ n) (hy : y ≤ n)
    (hc : 3 ≤ T.card) (hs : T ⊆ incident P a x) (ht : T ⊆ incident P a y) :
    x = y := by
  by_contra hne
  have h : T.card ≤ 2 := by
    apply Centers.one_center hy hx hne
    intro p hp
    obtain ⟨hp',he⟩ := mem_filter.mp (hs hp)
    exact ⟨hP p hp',(mem_filter.mp (ht hp)).2.symm.trans he⟩
  omega

/-- Las ternas extraídas hasta L inclusive, sin etiquetas de posición. -/
def edges (L : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :=
  (Icc 1 L).biUnion fun x => triples (incident P a x)

/-- Incluso en todo [1,n] la terna tiene una única posición de acierto común. -/
theorem edge_source {n L : ℕ} {P T : Finset ℕ} {a : ℕ → ℕ}
    (hP : ∀ p ∈ P, Admissible n p) (hL : L ≤ n) (ht : T ∈ edges L P a) :
    T.card = 3 ∧ T ⊆ P ∧ ∃! x, x ∈ Icc 1 n ∧ T ⊆ incident P a x := by
  obtain ⟨x,hx,hu⟩ := mem_biUnion.mp ht
  obtain ⟨hs,hc,_⟩ := mem_triples.mp hu
  have hx' := (mem_Icc.mp hx).2.trans hL
  refine ⟨hc,hs.trans (filter_subset _ _),x,⟨mem_Icc.mpr ⟨(mem_Icc.mp hx).1,hx'⟩,hs⟩,?_⟩
  intro y hy
  exact position_unique hP (mem_Icc.mp hy.1).2 hx' hc.ge hy.2 hs

theorem edges_card_le (L : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    (edges L P a).card ≤ ∑ x ∈ Icc 1 L, B (degree P a x) := by
  unfold edges
  refine card_biUnion_le.trans_eq ?_
  exact sum_congr rfl fun x _ => card_triples (incident P a x)

/-- Se conservan las hipótesis de admisibilidad para n aunque L sea menor. -/
theorem edges_card {n L : ℕ} {P : Finset ℕ} (hP : ∀ p ∈ P, Admissible n p)
    (hL : L ≤ n) (a : ℕ → ℕ) :
    (edges L P a).card = ∑ x ∈ Icc 1 L, B (degree P a x) := by
  rw [edges, card_biUnion]
  · exact sum_congr rfl fun x _ => card_triples (incident P a x)
  intro x hx y hy hne
  refine disjoint_left.mpr fun T hu hv => hne ?_
  obtain ⟨hs,hc,_⟩ := mem_triples.mp hu
  exact position_unique hP ((mem_Icc.mp hx).2.trans hL) ((mem_Icc.mp hy).2.trans hL)
    hc.ge hs (mem_triples.mp hv).1

/-- El coste exacto de excluir la cola depende solo del grado allí. -/
theorem edges_cut {n : ℕ} {P : Finset ℕ} (hP : ∀ p ∈ P, Admissible n p)
    (a : ℕ → ℕ) (H : ℕ) :
    (edges (n-H) P a).card + (∑ x ∈ Ioc (n-H) n, B (degree P a x)) =
      (edges n P a).card := by
  have hd : Disjoint (Icc 1 (n-H)) (Ioc (n-H) n) :=
    disjoint_left.mpr fun _ hx hy => (mem_Ioc.mp hy).1.not_ge (mem_Icc.mp hx).2
  have he : Icc 1 (n-H) ∪ Ioc (n-H) n = Icc 1 n := by
    ext x
    simp only [mem_union, mem_Icc, mem_Ioc]
    omega
  rw [edges_card hP (Nat.sub_le n H), edges_card hP le_rfl, ← sum_union hd, he]

#print axioms B_eq
#print axioms B_add
#print axioms B_mono
#print axioms mem_triples
#print axioms mem_triples_min
#print axioms triples_eq_image
#print axioms card_triples
#print axioms triples_filter
#print axioms position_unique
#print axioms edge_source
#print axioms edges_card_le
#print axioms edges_card
#print axioms edges_cut

end Erdos688.Anchor
