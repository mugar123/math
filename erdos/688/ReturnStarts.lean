import ReturnProjection

/-!
# Dispersión de orígenes simultáneos

Se exige que todas las escalas funcionen en cada origen para una
misma pareja. Los orígenes a su vez tienen muchas diferencias distintas.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

noncomputable def starts (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (B : ℕ)
    (C : Finset (ℕ × ℕ → ℕ)) :=
  (pool n a).biUnion (returns n a E Z B C)

theorem mem_returns {n B x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {C : Finset (ℕ × ℕ → ℕ)} {e : ℕ × ℕ} (h : x ∈ returns n a E Z B C e) :
    x ∈ sites n a E Z ∧ e ∈ links n a x := by
  obtain ⟨hx,he⟩ := mem_filter.mp (mem_launch.mp h).1
  exact ⟨hx,(mem_filter.mp he).1⟩

theorem starts_subset (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (B : ℕ)
    (C : Finset (ℕ × ℕ → ℕ)) : starts n a E Z B C ⊆ interval n := by
  intro x hx
  obtain ⟨_,_,h⟩ := mem_biUnion.mp hx
  exact site_in (mem_returns h).1

theorem starts_links (n : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (B : ℕ)
    (C : Finset (ℕ × ℕ → ℕ)) :
    ∑ e ∈ pool n a, (returns n a E Z B C e).card ≤
      ∑ x ∈ starts n a E Z B C, (links n a x).card := by
  rw [← flip_links a (starts_subset n a E Z B C)]
  refine sum_le_sum fun e he => card_le_card ?_
  exact fun x hx => mem_filter.mpr ⟨mem_biUnion.mpr ⟨e,he,hx⟩,(mem_returns hx).2⟩

theorem many_starts (J K : ℕ) : ∃ B D : ℕ, 0 < B ∧
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ) (C : Finset (ℕ × ℕ → ℕ)),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      C.card ≤ J → (∀ R ∈ C, Scale n B a R) →
      n ≤ D*(AP.steps (starts n a E Z B C)).card ∧
      n^6 ≤ D^6*(starts n a E Z B C).card^11 := by
  obtain ⟨B,hb,hm⟩ := simultaneous J K
  obtain ⟨D,hd⟩ := project_mass 1000000
  refine ⟨B,D,hb,?_⟩
  filter_upwards [hm,hd] with n hh hp a E Z C hu he hz hs hc hr
  have ht := hh a E Z C hu he hz hs hc hr
  exact hp a _ (starts_subset n a E Z B C) ((show n ≤ 19*n by omega).trans
    (ht.trans (Nat.mul_le_mul_left _ (starts_links n a E Z B C))))

#print axioms mem_returns
#print axioms starts_subset
#print axioms starts_links
#print axioms many_starts
end Erdos688.Return
