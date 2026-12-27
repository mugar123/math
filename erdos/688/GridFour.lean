import GridAugment

/-!
# Cuatro parejas sin reutilizar etiquetas

El recuento incluye las dos orientaciones posibles y no requiere
que la familia sea simétrica.
-/
namespace Erdos688.Grid
open Finset

def crossing (P : Finset Pair) (W L : Finset ℕ) :=
  W.biUnion fun i => (near P L i).image fun j => (i,j)

theorem cross_in {P : Finset Pair} {W L : Finset ℕ} {u v : ℕ}
    (hu : u ∈ W) (hv : v ∈ L) (h : (u,v) ∈ P ∨ (v,u) ∈ P) :
    (u,v) ∈ crossing P W L :=
  mem_biUnion.mpr ⟨u,hu,mem_image.mpr ⟨v,mem_near.mpr ⟨hv,h⟩,rfl⟩⟩

theorem cross_bound {P M : Finset Pair} {U L : Finset ℕ}
    (hp : P ⊆ U.offDiag) (h : Best P M)
    (hl : Disjoint L (used M)) (hc : 2 ≤ L.card) :
    (crossing P (used M) L).card ≤ M.card * L.card := by
  calc
    _ ≤ ∑ i ∈ used M, (near P L i).card :=
      card_biUnion_le.trans (sum_le_sum fun _ _ => card_image_le)
    _ = ∑ e ∈ M, ∑ i ∈ tags e, (near P L i).card := sum_biUnion h.2.1
    _ ≤ ∑ _e ∈ M, L.card := by
      refine sum_le_sum fun e he => ?_
      have hn := (mem_offDiag.mp (hp (h.1 he))).2.2
      rw [tags,sum_pair hn]
      exact near_bound h he hn hl hc
    _ = M.card * L.card := by rw [sum_const,smul_eq_mul]

theorem split_edges {P M : Finset Pair} {U : Finset ℕ} (hp : P ⊆ U.offDiag) (h : Best P M) :
    let W := used M
    let C := crossing P W (U \ W)
    P ⊆ W.offDiag ∪ C ∪ C.image Prod.swap := by
  intro W C e he
  obtain ⟨hu,hv,hn⟩ := mem_offDiag.mp (hp he)
  by_cases hx : e.1 ∈ W
  · apply mem_union_left
    by_cases hy : e.2 ∈ W
    · exact mem_union_left _ (mem_offDiag.mpr ⟨hx,hy,hn⟩)
    · exact mem_union_right _ (cross_in hx (mem_sdiff.mpr ⟨hv,hy⟩) (Or.inl he))
  · have hy := (best_covers h he).resolve_left hx
    exact mem_union_right _ (mem_image.mpr ⟨(e.2,e.1),
      cross_in hy (mem_sdiff.mpr ⟨hu,hx⟩) (Or.inr he),rfl⟩)

theorem few_edges {P M : Finset Pair} {U : Finset ℕ} (hp : P ⊆ U.offDiag)
    (h : Best P M) (hc : 2*M.card+2 ≤ U.card) :
    P.card ≤ 2*M.card*(U.card-1) := by
  let W := used M
  let L := U \ W
  let C := crossing P W L
  have hw : W.card = 2*M.card := used_card (h.1.trans hp) h.2.1
  have hl : L.card = U.card - W.card := card_sdiff_of_subset (used_sub (h.1.trans hp))
  have hs : C.card ≤ M.card*L.card := cross_bound hp h sdiff_disjoint (by omega)
  calc
    _ ≤ (W.offDiag ∪ C ∪ C.image Prod.swap).card := card_le_card (split_edges hp h)
    _ ≤ W.offDiag.card + C.card + C.card := (card_union_le _ _).trans
      (Nat.add_le_add (card_union_le _ _) card_image_le)
    _ ≤ W.offDiag.card + M.card*L.card + M.card*L.card :=
      Nat.add_le_add (Nat.add_le_add_left hs _) hs
    _ = 2*M.card*(U.card-1) := by
      rw [offDiag_card,hl,hw]
      have h₁ : 2*M.card ≤ 2*M.card*(2*M.card) := by
        have := Nat.le_mul_self (2*M.card)
        omega
      have h₂ : 2*M.card ≤ U.card := by omega
      have h₃ : 1 ≤ U.card := by omega
      zify [h₁,h₂,h₃]
      ring

theorem four_pairs {P : Finset Pair} {U : Finset ℕ} (hp : P ⊆ U.offDiag)
    (hu : 8 ≤ U.card) (hc : 7*(U.card-1) < P.card) :
    ∃ M ⊆ P, Matching M ∧ M.card = 4 := by
  obtain ⟨M,hm⟩ := best_exists P
  have hg : 4 ≤ M.card := by
    by_contra! h
    have hl := few_edges hp hm (by omega)
    have := hl.trans (Nat.mul_le_mul_right _ (by omega : 2*M.card ≤ 7))
    omega
  obtain ⟨N,hn,hh⟩ := exists_subset_card_eq hg
  exact ⟨N,hn.trans hm.1,fun _ ha _ hb hab => hm.2.1 (hn ha) (hn hb) hab,hh⟩

#print axioms cross_in
#print axioms cross_bound
#print axioms split_edges
#print axioms few_edges
#print axioms four_pairs
end Erdos688.Grid
