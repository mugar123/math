import GridMatch

/-!
# Un cambio de una arista por dos

Si ambos extremos de una pareja de un emparejamiento máximo tienen
vecinos sin usar, esos vecinos coinciden. En particular cuentan como
máximo dos incidencias exteriores por esa pareja en tal caso.
-/
namespace Erdos688.Grid
open Finset

def near (P : Finset Pair) (L : Finset ℕ) (u : ℕ) :=
  L.filter fun v => (u,v) ∈ P ∨ (v,u) ∈ P

theorem mem_near {P : Finset Pair} {L : Finset ℕ} {u v : ℕ} :
    v ∈ near P L u ↔ v ∈ L ∧ ((u,v) ∈ P ∨ (v,u) ∈ P) := mem_filter

theorem near_tags {P : Finset Pair} {L : Finset ℕ} {u v : ℕ} (h : v ∈ near P L u) :
    ∃ f ∈ P, tags f = {u,v} := by
  rcases (mem_near.mp h).2 with hm | hm
  · exact ⟨_,hm,rfl⟩
  · exact ⟨_,hm,by simp [tags,pair_comm]⟩

theorem augment {P M : Finset Pair} {e f g : Pair} (h : Best P M)
    (he : e ∈ M) (hf : f ∈ P) (hg : g ∈ P)
    (hu : Disjoint (tags f) (used (M.erase e)))
    (hv : Disjoint (tags g) (used (M.erase e))) (hd : Disjoint (tags g) (tags f)) :
    False := by
  have hm : Matching (M.erase e) := fun _ ha _ hb hab =>
    h.2.1 (mem_erase.mp ha).2 (mem_erase.mp hb).2 hab
  obtain ⟨h₁,hf'⟩ := fresh_insert hm hu
  have hh : Disjoint (tags g) (used (insert f (M.erase e))) := by
    rw [used,disjoint_biUnion_right]
    intro i hi
    rcases mem_insert.mp hi with rfl | hi'
    · exact hd
    · exact hv.mono_right (tags_in hi')
  obtain ⟨h₂,hg'⟩ := fresh_insert h₁ hh
  have hc := h.2.2 _ (insert_subset hg (insert_subset hf ((erase_subset _ _).trans h.1))) h₂
  rw [card_insert_of_notMem hg',card_insert_of_notMem hf',card_erase_of_mem he] at hc
  omega

theorem same_neighbor {P M : Finset Pair} {e : Pair} {L : Finset ℕ}
    (h : Best P M) (he : e ∈ M) (hne : e.1 ≠ e.2) (hl : Disjoint L (used M))
    {u v : ℕ} (hu : u ∈ near P L e.1) (hv : v ∈ near P L e.2) : u = v := by
  by_contra hn
  obtain ⟨f,hf,ht⟩ := near_tags hu
  obtain ⟨g,hg,hs⟩ := near_tags hv
  have hu' := disjoint_left.mp hl (mem_near.mp hu).1
  have hv' := disjoint_left.mp hl (mem_near.mp hv).1
  have h₁ : e.1 ∈ used M := tags_in he (by simp [tags])
  have h₂ : e.2 ∈ used M := tags_in he (by simp [tags])
  have hx : u ≠ e.2 := fun hh => hu' (hh.symm ▸ h₂)
  have hy : v ≠ e.1 := fun hh => hv' (hh.symm ▸ h₁)
  have ho := erased_disjoint h.2.1 he
  have hu₀ : u ∉ used (M.erase e) := fun hu => hu' (used_mono (erase_subset _ _) hu)
  have hv₀ : v ∉ used (M.erase e) := fun hv => hv' (used_mono (erase_subset _ _) hv)
  have ha : e.1 ∉ used (M.erase e) := disjoint_left.mp ho (by simp [tags])
  have hb : e.2 ∉ used (M.erase e) := disjoint_left.mp ho (by simp [tags])
  apply augment h he hf hg
  · simp [ht,ha,hu₀]
  · simp [hs,hb,hv₀]
  · simp [ht,hs,hne,hx,hy.symm,hn]

theorem near_bound {P M : Finset Pair} {e : Pair} {L : Finset ℕ}
    (h : Best P M) (he : e ∈ M) (hne : e.1 ≠ e.2) (hl : Disjoint L (used M))
    (hc : 2 ≤ L.card) :
    (near P L e.1).card + (near P L e.2).card ≤ L.card := by
  have hx (x : ℕ) : (near P L x).card ≤ L.card := card_le_card (filter_subset _ _)
  rcases (near P L e.1).eq_empty_or_nonempty with h₁ | ⟨u,hu⟩
  · rw [h₁,card_empty,zero_add]; exact hx _
  rcases (near P L e.2).eq_empty_or_nonempty with h₂ | ⟨v,hv⟩
  · rw [h₂,card_empty,add_zero]; exact hx _
  have ha : (near P L e.1).card ≤ 1 := card_le_one.mpr fun _ hi _ hj =>
    (same_neighbor h he hne hl hi hv).trans (same_neighbor h he hne hl hj hv).symm
  have hb : (near P L e.2).card ≤ 1 := card_le_one.mpr fun _ hi _ hj =>
    (same_neighbor h he hne hl hu hi).symm.trans (same_neighbor h he hne hl hu hj)
  omega

#print axioms mem_near
#print axioms near_tags
#print axioms augment
#print axioms same_neighbor
#print axioms near_bound
end Erdos688.Grid
