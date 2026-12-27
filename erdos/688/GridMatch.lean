import GridShape

/-!
# Emparejamientos de pares orientados

Una pareja elegida impide reutilizar cualquiera de sus dos etiquetas.
El orden se conserva al contar, también cuando se admiten las dos
orientaciones de una misma arista.
-/
namespace Erdos688.Grid
open Finset

def tags (e : Pair) : Finset ℕ := {e.1,e.2}
def used (M : Finset Pair) := M.biUnion tags
def Matching (M : Finset Pair) : Prop := (M : Set Pair).PairwiseDisjoint tags

def Best (P M : Finset Pair) : Prop :=
  M ⊆ P ∧ Matching M ∧ ∀ N ⊆ P, Matching N → N.card ≤ M.card

theorem best_exists (P : Finset Pair) : ∃ M, Best P M := by
  classical
  let L := P.powerset.filter Matching
  have he : Matching ∅ := by intro i hi; exact (notMem_empty _ hi).elim
  obtain ⟨M,hm,hmax⟩ := exists_max_image L card
    ⟨∅,mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _),he⟩⟩
  obtain ⟨hp,hd⟩ := mem_filter.mp hm
  exact ⟨M,mem_powerset.mp hp,hd,fun N hn h => hmax N (mem_filter.mpr ⟨mem_powerset.mpr hn,h⟩)⟩

theorem tags_in {e : Pair} {M : Finset Pair} (he : e ∈ M) : tags e ⊆ used M :=
  fun _ hx => mem_biUnion.mpr ⟨e,he,hx⟩

theorem used_mono {M N : Finset Pair} (h : M ⊆ N) : used M ⊆ used N := by
  intro x hx
  obtain ⟨e,he,hu⟩ := mem_biUnion.mp hx
  exact tags_in (h he) hu

theorem used_sub {M : Finset Pair} {U : Finset ℕ} (h : M ⊆ U.offDiag) : used M ⊆ U := by
  intro x hx
  obtain ⟨e,he,ht⟩ := mem_biUnion.mp hx
  obtain ⟨hp,hq,_⟩ := mem_offDiag.mp (h he)
  simp only [tags,mem_insert,mem_singleton] at ht
  rcases ht with rfl | rfl
  · exact hp
  · exact hq

theorem used_card {M : Finset Pair} {U : Finset ℕ} (h : M ⊆ U.offDiag)
    (hm : Matching M) : (used M).card = 2*M.card := by
  rw [used,card_biUnion hm]
  calc
    _ = ∑ _e ∈ M, 2 := sum_congr rfl fun e he => card_pair (mem_offDiag.mp (h he)).2.2
    _ = 2*M.card := by simp [Nat.mul_comm]

theorem fresh_insert {M : Finset Pair} (hm : Matching M) {e : Pair} (h : Disjoint (tags e) (used M)) :
    Matching (insert e M) ∧ e ∉ M := by
  have hn : e ∉ M := fun he => disjoint_left.mp h
    (show e.1 ∈ tags e by simp [tags]) (tags_in he (by simp [tags]))
  refine ⟨?_,hn⟩
  intro a ha b hb hab
  rcases mem_insert.mp ha with ha' | ha'
  · subst a
    rcases mem_insert.mp hb with hb' | hb'
    · exact (hab hb'.symm).elim
    · exact h.mono_right (tags_in hb')
  · rcases mem_insert.mp hb with hb' | hb'
    · subst b
      exact (h.mono_right (tags_in ha')).symm
    · exact hm ha' hb' hab

theorem best_covers {P M : Finset Pair} {e : Pair} (h : Best P M) (he : e ∈ P) :
    e.1 ∈ used M ∨ e.2 ∈ used M := by
  by_contra! hh
  have hd : Disjoint (tags e) (used M) := by simp [tags,hh.1,hh.2]
  obtain ⟨hm,hn⟩ := fresh_insert h.2.1 hd
  have := h.2.2 _ (insert_subset he h.1) hm
  rw [card_insert_of_notMem hn] at this
  omega

theorem erased_disjoint {M : Finset Pair} (hm : Matching M) {e : Pair} (he : e ∈ M) :
    Disjoint (tags e) (used (M.erase e)) := by
  rw [used,disjoint_biUnion_right]
  exact fun f hf => hm he (mem_erase.mp hf).2 (Ne.symm (mem_erase.mp hf).1)

#print axioms best_exists
#print axioms tags_in
#print axioms used_mono
#print axioms used_sub
#print axioms used_card
#print axioms fresh_insert
#print axioms best_covers
#print axioms erased_disjoint
end Erdos688.Grid
