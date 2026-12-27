import GridFour

/-!
# Posiciones del núcleo y alternativas de paso
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

noncomputable def points (n : ℕ) (a : ℕ → ℕ) (I : Family) :=
  (pool n a).biUnion I

theorem mem_points {n x : ℕ} {a : ℕ → ℕ} {I : Family} :
    x ∈ points n a I ↔ (col (pool n a) I x).Nonempty := by
  simp only [points,mem_biUnion,Finset.Nonempty,mem_col]

theorem points_in {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {I : Family} {R : Pair → ℕ} (h : Network n a E Z A B R I) :
    points n a I ⊆ sites n a E Z := by
  intro x hx
  obtain ⟨e,_,he⟩ := mem_biUnion.mp hx
  exact (mem_filter.mp (h.1 e he)).1

theorem site_labels {n x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} (h : x ∈ sites n a E Z) :
    8 ≤ (hits (primes n) a x).toFinset.card := by
  have hh := (mem_filter.mp (mem_sdiff.mp h).1).2
  exact hh.trans (card_le_card fun _ hp => List.mem_toFinset.mpr
    ((mem_hits ..).mpr (mem_labels.mp (mem_sdiff.mp hp).1).1))

theorem col_hit {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {I : Family} {R : Pair → ℕ} (hn : 1 < n) (h : Network n a E Z A B R I)
    (x : ℕ) : col (pool n a) I x ⊆ (hits (primes n) a x).toFinset.offDiag := by
  intro e he
  obtain ⟨_,_,hp,hq,hne⟩ := fibre_data hn (h.1 e (mem_col.mp he).2)
  exact mem_offDiag.mpr ⟨List.mem_toFinset.mpr ((mem_hits ..).mpr
    (mem_labels.mp (mem_sdiff.mp hp).1).1),List.mem_toFinset.mpr hq,hne⟩

theorem alternatives {n A B x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {I : Family} {R : Pair → ℕ} (hn : 1 < n) (h : Network n a E Z A B R I)
    (hx : x ∈ points n a I) :
    ∃ M ⊆ col (pool n a) I x, Matching M ∧ M.card = 4 := by
  have hm := points_in h hx
  apply four_pairs (col_hit hn h x) (site_labels hm)
  rw [List.toFinset_card_of_nodup (hits_nodup n a x)]
  exact h.2.2.1 x (site_in hm) (mem_points.mp hx)

theorem points_mass {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {I : Family} {R : Pair → ℕ} (h : Network n a E Z A B R I) :
    n ≤ 1000000*(∑ x ∈ points n a I, (links n a x).card) := by
  have hi : points n a I ⊆ interval n := fun _ hx => site_in (points_in h hx)
  rw [← flip_links a hi]
  refine (show n ≤ 21*n by omega).trans (h.2.2.2.trans (Nat.mul_le_mul_left _ ?_))
  refine sum_le_sum fun e he => card_le_card fun x hx => ?_
  exact mem_filter.mpr ⟨mem_biUnion.mpr ⟨e,he,hx⟩,(mem_filter.mp
    (mem_filter.mp (h.1 e hx)).2).1⟩

theorem points_bound : ∃ D : ℕ, ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ)
    (A B : ℕ) (R : Pair → ℕ) (I : Family), Network n a E Z A B R I →
      n ≤ D*(AP.steps (points n a I)).card ∧ n^4 ≤ D*(points n a I).card^7 := by
  obtain ⟨D,hd⟩ := project_mass 1000000
  obtain ⟨C,hc⟩ := mass_six 1000000
  refine ⟨max D C,?_⟩
  filter_upwards [hd,hc] with n hh ht a E Z A B R I h
  have hi : points n a I ⊆ interval n := fun _ hx => site_in (points_in h hx)
  exact ⟨(hh a _ hi (points_mass h)).1.trans (Nat.mul_le_mul_right _ (le_max_left _ _)),
    (ht a _ hi (points_mass h)).trans (Nat.mul_le_mul_right _ (le_max_right _ _))⟩

#print axioms mem_points
#print axioms points_in
#print axioms site_labels
#print axioms col_hit
#print axioms alternatives
#print axioms points_mass
#print axioms points_bound
end Erdos688.Grid
