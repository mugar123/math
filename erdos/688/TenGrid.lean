import CrossCut

/-!
# Diez primos con productos cruzados admisibles

Una esquina es un par de rangos (i,h) con i,h ≥ 4 e i+h ≥ 10.
Las demás casillas ocupan a lo sumo tres filas, tres columnas
y las tres casillas (4,4), (4,5), (5,4).
-/

namespace Erdos688.Ten
open Finset

def rank (A : Finset ℕ) (p : ℕ) := (A.filter fun q => q ≤ p).card

theorem rank_mem {A : Finset ℕ} {p : ℕ} (hp : p ∈ A) :
    rank A p ∈ Icc 1 A.card :=
  mem_Icc.mpr ⟨card_pos.mpr ⟨p, mem_filter.mpr ⟨hp, le_rfl⟩⟩, card_filter_le _ _⟩

theorem rank_lt {A : Finset ℕ} {p q : ℕ} (hq : q ∈ A) (h : p < q) :
    rank A p < rank A q := by
  apply card_lt_card
  refine ⟨fun x hx => ?_, fun hsub => ?_⟩
  · obtain ⟨h₁,h₂⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨h₁,h₂.trans h.le⟩
  · exact h.not_ge (mem_filter.mp (hsub (mem_filter.mpr ⟨hq,le_rfl⟩))).2

theorem rank_inj (A : Finset ℕ) : Set.InjOn (rank A) (A : Set ℕ) := by
  intro p hp q hq he
  rcases lt_trichotomy p q with h|h|h
  · exact ((rank_lt hq h).ne he).elim
  · exact h
  · exact ((rank_lt hp h).ne he.symm).elim

def good (i h : ℕ) : Prop := 4 ≤ i ∧ 4 ≤ h ∧ 10 ≤ i+h

instance (i h : ℕ) : Decidable (good i h) := by unfold good; infer_instance

def corners (n : ℕ) (A B : Finset ℕ) := (A ×ˢ B).filter fun e =>
  good (rank A e.1) (rank B e.2) ∧ e.1*e.2 ≤ n

def box (j k : ℕ) :=
  (Icc 1 3 ×ˢ Icc 1 k) ∪ (Icc 4 j ×ˢ Icc 1 3) ∪ {(4,4),(4,5),(5,4)}

theorem box_card {j : ℕ} (hj : 3 ≤ j) (k : ℕ) :
    (box j k).card + 6 ≤ 3*(j+k) := by
  have hc : ({(4,4),(4,5),(5,4)} : Finset (ℕ × ℕ)).card = 3 := by decide
  unfold box
  have h := (card_union_le _ ({(4,4),(4,5),(5,4)} : Finset (ℕ × ℕ))).trans
    (Nat.add_le_add_right (card_union_le (Icc 1 3 ×ˢ Icc 1 k) (Icc 4 j ×ˢ Icc 1 3)) _)
  rw [card_product,card_product,hc,Nat.card_Icc,Nat.card_Icc,Nat.card_Icc] at h
  omega

theorem box_mem {j k i h : ℕ}
    (hi : i ∈ Icc 1 j) (hh : h ∈ Icc 1 k) (hbad : ¬good i h) :
    (i,h) ∈ box j k := by
  rw [mem_Icc] at hi hh
  simp only [box,mem_union,mem_product,mem_Icc,mem_insert,mem_singleton,Prod.mk.injEq]
  unfold good at hbad
  omega

theorem outside_le {A B : Finset ℕ} {L : Finset (ℕ × ℕ)}
    (hL : L ⊆ A ×ˢ B) (hbad : ∀ e ∈ L, ¬good (rank A e.1) (rank B e.2))
    (ht : 3 ≤ A.card + B.card) : L.card + 6 ≤ 3*(A.card+B.card) := by
  by_cases hj : 3 ≤ A.card
  · refine (Nat.add_le_add_right ?_ 6).trans (box_card hj B.card)
    apply card_le_card_of_injOn (fun e => (rank A e.1,rank B e.2))
    · intro e he
      obtain ⟨ha,hb⟩ := mem_product.mp (hL he)
      exact box_mem (rank_mem ha) (rank_mem hb) (hbad _ he)
    · intro e he f hf heq
      obtain ⟨ha,hb⟩ := mem_product.mp (hL he)
      obtain ⟨ha',hb'⟩ := mem_product.mp (hL hf)
      exact Prod.ext (rank_inj A ha ha' (Prod.mk.inj heq).1)
        (rank_inj B hb hb' (Prod.mk.inj heq).2)
  have hc := card_le_card hL
  rw [card_product] at hc
  have ha : A.card ≤ 2 := by omega
  interval_cases h : A.card <;> omega

theorem edge_le {n : ℕ} {A B C : Finset ℕ} {L : Finset (ℕ × ℕ)}
    (hC : C ⊆ B) (hL : L ⊆ A ×ˢ C) (hprod : ∀ e ∈ L, e.1*e.2 ≤ n)
    (ht : 3 ≤ A.card+C.card) :
    L.card + 6 ≤ 3*(A.card+C.card) + (corners n A B).card := by
  let Z := corners n A B
  have hbad : ∀ e ∈ L \ Z, ¬good (rank A e.1) (rank C e.2) := by
    intro e he hg
    obtain ⟨hl,hn⟩ := mem_sdiff.mp he
    obtain ⟨hp,hq⟩ := mem_product.mp (hL hl)
    have h : rank C e.2 ≤ rank B e.2 := card_le_card (filter_subset_filter _ hC)
    exact hn (mem_filter.mpr ⟨mem_product.mpr ⟨hp,hC hq⟩,⟨hg.1,hg.2.1.trans h,
      hg.2.2.trans (Nat.add_le_add_left h _)⟩,hprod _ hl⟩)
  have ho := outside_le (sdiff_subset.trans hL) hbad ht
  have hc : L.card ≤ (L \ Z).card + Z.card := by
    have hu : L ⊆ (L \ Z) ∪ Z := by
      intro e he
      by_cases hh : e ∈ Z
      · exact mem_union_right _ hh
      · exact mem_union_left _ (mem_sdiff.mpr ⟨he,hh⟩)
    exact (card_le_card hu).trans (card_union_le _ _)
  change _ ≤ _ + Z.card
  omega

theorem corner_exists {n : ℕ} {A B C : Finset ℕ}
    (hC : C ⊆ B) (hprod : ∀ e ∈ A ×ˢ C, e.1*e.2 ≤ n)
    (hg : good A.card C.card) : 1 ≤ (corners n A B).card := by
  have ha := card_pos.mp (show 0 < A.card by exact lt_of_lt_of_le (by decide) hg.1)
  have hc := card_pos.mp (show 0 < C.card by exact lt_of_lt_of_le (by decide) hg.2.1)
  let p := A.max' ha
  let q := C.max' hc
  have hp : p ∈ A := A.max'_mem ha
  have hq : q ∈ C := C.max'_mem hc
  have h₁ : A.card ≤ rank A p :=
    card_le_card fun _ h => mem_filter.mpr ⟨h,le_max' _ _ h⟩
  have h₂ : C.card ≤ rank B q :=
    card_le_card fun _ h => mem_filter.mpr ⟨hC h,le_max' _ _ h⟩
  apply card_pos.mpr
  refine ⟨(p,q),mem_filter.mpr ⟨mem_product.mpr ⟨hp,hC hq⟩,?_,?_⟩⟩
  · exact ⟨hg.1.trans h₁,hg.2.1.trans h₂,hg.2.2.trans (Nat.add_le_add h₁ h₂)⟩
  · exact hprod (p,q) (mem_product.mpr ⟨hp,hq⟩)

#print axioms rank_mem
#print axioms rank_lt
#print axioms rank_inj
#print axioms box_card
#print axioms box_mem
#print axioms outside_le
#print axioms edge_le
#print axioms corner_exists
end Erdos688.Ten
