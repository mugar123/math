import UpperWitnessDeal

/-!
# Geometría de todas las fibras dobles de un reparto fijo

El conjunto de diferencias y los extremos se fijan antes de elegir
subconjuntos de primos o pesos. Una fibra doble que sobrevive a una
restricción conserva ambos extremos.
-/

namespace Erdos688.Witness
open Finset Center

def doubles (D U : Finset ℕ) (f : ℕ → ℕ) :=
  U.filter fun p => (fiber D f p).card = 2

structure Matching (D U : Finset ℕ) (f x : ℕ → ℕ) : Prop where
  shape : ∀ p ∈ doubles D U f, fiber D f p = {x p, x p+p}
  apart : (doubles D U f : Set ℕ).PairwiseDisjoint (fun p => ({x p, x p+p} : Finset ℕ))

variable {n p : ℕ} {D E S T U : Finset ℕ} {a f x : ℕ → ℕ}

/-- Dos elementos de la misma clase distan exactamente p en este tramo. -/
theorem pair_shape (hp : p ∈ freePrimes n) (hs : S ⊆ Icc 1 n)
    (hc : S.card = 2) (he : ∀ i ∈ S, ∀ j ∈ S, i % p = j % p) :
    ∃ i : ℕ, S = {i, i+p} := by
  have hn := (mem_Ioc.mp (mem_filter.mp hp).1).1
  have hne : S.Nonempty := card_pos.mp (by omega)
  let i := S.min' hne
  have hi : i ∈ S := min'_mem S hne
  refine ⟨i,eq_of_subset_of_card_le ?_ (card_le_two.trans hc.ge)⟩
  intro j hj
  have hij : i ≤ j := min'_le S j hj
  rcases hij.eq_or_lt with rfl|hlt
  · exact mem_insert_self _ _
  have hd := (Nat.modEq_iff_dvd' hlt.le).mp (he i hi j hj)
  have hle := (mem_Icc.mp (hs hj)).2
  have := Nat.eq_of_dvd_of_lt_two_mul (by omega) hd (by omega)
  exact mem_insert.mpr (.inr (mem_singleton.mpr (by omega)))

theorem exists_matching (hd : D ⊆ Icc 1 n) (hu : U ⊆ freePrimes n)
    (hf : Dealt D U a f) : ∃ x, Matching D U f x := by
  have hh (p : ℕ) (hp : p ∈ doubles D U f) : ∃ i : ℕ, fiber D f p = {i,i+p} := by
    obtain ⟨ht,hc⟩ := mem_filter.mp hp
    exact pair_shape (hu ht) (Subset.trans fiber_subset hd) hc fun _ hi _ hj =>
      (fiber_congruent hf hi).symm.trans (fiber_congruent hf hj)
  choose! x hx using hh
  refine ⟨x,hx,?_⟩
  intro p hp q hq hne
  apply disjoint_left.mpr
  intro i hi hj
  dsimp only at hi hj
  rw [← hx p hp] at hi
  rw [← hx q hq] at hj
  exact hne ((mem_filter.mp hi).2.symm.trans (mem_filter.mp hj).2)

theorem endpoints (hx : Matching D U f x) (hp : p ∈ doubles D U f) :
    (x p ∈ D ∧ f (x p) = p) ∧ (x p+p ∈ D ∧ f (x p+p) = p) := by
  have hs := hx.shape p hp
  exact ⟨mem_filter.mp (hs.symm ▸ mem_insert_self _ _ : x p ∈ fiber D f p),
    mem_filter.mp (hs.symm ▸ mem_insert_of_mem (mem_singleton_self _) :
      x p+p ∈ fiber D f p)⟩

theorem doubles_restrict (hd : D ⊆ Icc 1 n) (hu : U ⊆ freePrimes n)
    (hf : Dealt D U a f) (he : E ⊆ D) (ht : T ⊆ U) (hp : p ∈ doubles E T f) :
    p ∈ doubles D U f ∧ fiber E f p = fiber D f p := by
  obtain ⟨htp,hc⟩ := mem_filter.mp hp
  have hs : fiber E f p ⊆ fiber D f p := filter_subset_filter _ he
  have heq := eq_of_subset_of_card_le hs ((fiber_card hd hf (hu (ht htp))).trans hc.ge)
  exact ⟨mem_filter.mpr ⟨ht htp,heq ▸ hc⟩,heq⟩

#print axioms pair_shape
#print axioms exists_matching
#print axioms endpoints
#print axioms doubles_restrict
end Erdos688.Witness
