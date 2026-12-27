import GridGraph

/-!
# Ciclos resistentes al borrado de contactos

Para n suficientemente grande se puede prohibir un conjunto arbitrario
de hasta n/250000 aristas del grafo y todavía queda un ciclo simple.
Los contactos consecutivos en el mismo vértice son diferentes.
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

def Resilient {V : Type} (n : ℕ) (G : SimpleGraph V) : Prop :=
  ∀ F : Set (Sym2 V), 250000*F.ncard ≤ n →
    ∃ (e : V) (w : (G.deleteEdges F).Walk e e), w.IsCycle

theorem resilient_of_mass {n : ℕ} {V : Type} [Finite V] {G : SimpleGraph V}
    (hn : 0 < n) (hv : 4000000*Nat.card V ≤ n) (hg : 9*n ≤ 2000000*G.edgeSet.ncard) :
    Resilient n G := by
  intro F hf
  rw [← SimpleGraph.not_isAcyclic_iff_exists_isCycle]
  intro hc
  have he := hc.ncard_edgeSet_add_card_connectedComponent
  rw [SimpleGraph.edgeSet_deleteEdges] at he
  have hs := Set.ncard_le_ncard_sdiff_add_ncard G.edgeSet F
  omega

def Cyclic (n : ℕ) (a : ℕ → ℕ) (I : Family) : Prop :=
  ∃ (σ : Switchboard) (hc : Coherent (pool n a) I σ),
    9*n ≤ 2000000*(contactGraph hc).edgeSet.ncard ∧
    (∀ e d : ↥(pool n a), (contactGraph hc).Adj e d →
      Compatible e.val d.val ∧ ∃! x, Contact (pool n a) I σ x e.val d.val) ∧
    (∀ (e d r : ↥(pool n a)) (x y : ℕ), d ≠ r →
      Contact (pool n a) I σ x e.val d.val → Contact (pool n a) I σ y e.val r.val → x ≠ y) ∧
    Resilient n (contactGraph hc)

theorem cyclic_of_network {n A B : ℕ} {a : ℕ → ℕ} {I : Family}
    {E Z : Finset ℕ} {R : Pair → ℕ} (hn : 1 < n) (hp : 4000000*(pool n a).card ≤ n)
    (hi : Network n a E Z A B R I) : Cyclic n a I := by
  obtain ⟨σ,hc⟩ := coherent_exists (pool n a) I
  have hm := contacts_mass hn hi hc
  refine ⟨σ,hc,hm,?_,?_,resilient_of_mass (by omega) ?_ hm⟩
  · rintro e d ⟨x,hx⟩
    exact ⟨hx.compatible hc,x,hx,fun _ hy => hy.unique hx hn hi hc⟩
  · exact fun _ _ _ _ _ h hd hr => hd.diff hr (fun h' => h (Subtype.ext h'))
  · simpa only [Nat.card_eq_fintype_card, Fintype.card_coe] using hp

theorem robust_network (K : ℕ) : ∃ A B D : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∃ I : Family, Rich n A B D T a E Z I ∧ Cyclic n a I := by
  obtain ⟨A,B,D,ha,hb,h⟩ := rich_network K
  refine ⟨A,B,D,ha,hb,fun T => ?_⟩
  filter_upwards [h T,few_pairs 4000000,eventually_gt_atTop (1:ℕ)] with n hh hp hn a E Z hu he hz hs
  obtain ⟨I,hi⟩ := hh a E Z hu he hz hs
  exact ⟨I,hi,cyclic_of_network hn (hp a) hi.1⟩

theorem robust_cover : ∃ A B D : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      ∃ I : Family, Rich n A B D T a ∅ ∅ I ∧ Cyclic n a I := by
  obtain ⟨A,B,D,ha,hb,h⟩ := robust_network 0
  refine ⟨A,B,D,ha,hb,fun T => ?_⟩
  filter_upwards [h T] with n hh a hu
  exact hh a ∅ ∅ (by rw [zero_holes hu]; simp) (by norm_num [weight]) (empty_subset _) (by simp)

#print axioms resilient_of_mass
#print axioms cyclic_of_network
#print axioms robust_network
#print axioms robust_cover
end Erdos688.Grid
