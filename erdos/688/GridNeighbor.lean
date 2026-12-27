import GridCycle

/-!
# Colores y etiquetas de los vecinos

Al recorrer dos aristas consecutivas entre tres filas distintas se usan
seis primos distintos. La posición que representa una arista determina
su color en las dos orientaciones. Los colores de las aristas que salen
de una misma fila son diferentes.
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

variable {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {R : Pair → ℕ} {I : Family} {σ : Switchboard}

theorem tags_in_hits (hn : 1 < n) (hi : Network n a E Z A B R I)
    {x : ℕ} {d : Pair} (hd : d ∈ col (pool n a) I x) :
    tags d ⊆ (hits (primes n) a x).toFinset := by
  obtain ⟨hl,hr,_⟩ := mem_offDiag.mp (col_hit hn hi x hd)
  intro p hp
  rcases (show p = d.1 ∨ p = d.2 by simpa [tags] using hp) with rfl | rfl
  · exact hl
  · exact hr

theorem Contact.separate {x y : ℕ} {e d r : Pair}
    (h : Contact (pool n a) I σ x e d) (h' : Contact (pool n a) I σ y e r)
    (hn : 1 < n) (hi : Network n a E Z A B R I) (hc : Coherent (pool n a) I σ)
    (hdr : d ≠ r) : Disjoint (tags d) (tags r) := by
  apply disjoint_left.mpr
  intro p hp hq
  have hd := tags_in_hits hn hi (h.symm hc).1 hp
  have hr := tags_in_hits hn hi (h'.symm hc).1 hq
  have he := mem_inter.mpr ⟨hd,hr⟩
  rw [common hn hi (mem_col.mp h.1).2 (mem_col.mp h'.1).2 (h.diff h' hdr)] at he
  exact disjoint_left.mp (h.compatible hc).1 he hp

/-- La condición de disjunción en toda vecindad cerrada. -/
def LocalLabels {V : Type} (G : SimpleGraph V) (L : V → Finset ℕ) : Prop :=
  ∀ e d r, (d = e ∨ G.Adj e d) → (r = e ∨ G.Adj e r) →
    d ≠ r → Disjoint (L d) (L r)

theorem local_labels (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) :
    LocalLabels (contactGraph hc) (fun d => tags d.val) := by
  rintro e d r (rfl | ⟨x,hx⟩) (rfl | ⟨y,hy⟩) hne
  · exact (hne rfl).elim
  · exact (hy.compatible hc).1
  · exact (hx.compatible hc).1.symm
  · exact hx.separate hy hn hi hc (fun h => hne (Subtype.ext h))

/-- Para cada par adyacente puede elegirse un color de forma coherente. -/
def EdgeColors {V : Type} (G : SimpleGraph V) (c : V → V → ℕ) : Prop :=
  (∀ e d, G.Adj e d → c e d = c d e) ∧
  ∀ e d r, G.Adj e d → G.Adj e r → c e d = c e r → d = r

theorem contact_colors (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) :
    ∃ c : ↥(pool n a) → ↥(pool n a) → ℕ, EdgeColors (contactGraph hc) c ∧
      ∀ e d, (contactGraph hc).Adj e d → Contact (pool n a) I σ (c e d) e.val d.val := by
  classical
  let G := contactGraph hc
  have hex : ∀ e d, ∃ x, G.Adj e d → Contact (pool n a) I σ x e.val d.val := by
    intro e d
    by_cases h : G.Adj e d
    · obtain ⟨x,hx⟩ := h
      exact ⟨x, fun _ => hx⟩
    · exact ⟨0,fun h' => (h h').elim⟩
  choose c h using hex
  refine ⟨c,⟨?_,?_⟩,h⟩
  · intro e d hed
    exact (h e d hed).unique ((h d e hed.symm).symm hc) hn hi hc
  · intro e d r hd hr heq
    by_contra hne
    exact (h e d hd).diff (h e r hr) (fun h' => hne (Subtype.ext h')) heq

#print axioms tags_in_hits
#print axioms Contact.separate
#print axioms local_labels
#print axioms contact_colors
end Erdos688.Grid
