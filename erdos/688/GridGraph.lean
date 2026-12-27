import GridContact
import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum

/-!
# Grafo de cambios de parejas

Una arista procede de un intercambio a lo largo de una posición.
Ambos extremos son filas del mismo sentido, con etiquetas disjuntas.
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

variable {P : Finset Pair} {I : Family} {σ : Switchboard}

def contactGraph (hc : Coherent P I σ) : SimpleGraph ↥P where
  Adj e d := ∃ x, Contact P I σ x e.val d.val
  symm := ⟨fun _ _ ⟨x,h⟩ => ⟨x,h.symm hc⟩⟩
  loopless := ⟨fun _ ⟨_,h⟩ => h.2.2 rfl⟩

theorem mem_switch {X : Finset ℕ} (u : ↥(switches X P I σ)) :
    Contact P I σ u.val.1 u.val.2 (σ u.val.1 u.val.2) := by
  obtain ⟨he,hne⟩ := mem_filter.mp (mem_sigma.mp u.property).2
  exact ⟨he,rfl,hne⟩

def ends {X : Finset ℕ} (hc : Coherent P I σ) (u : ↥(switches X P I σ)) : ↥P × ↥P :=
  (⟨u.val.2,(mem_col.mp (mem_switch u).1).1⟩,
   ⟨σ u.val.1 u.val.2,(mem_col.mp ((mem_switch u).symm hc).1).1⟩)

theorem ends_adj {X : Finset ℕ} (hc : Coherent P I σ) (u : ↥(switches X P I σ)) :
    (contactGraph hc).Adj (ends hc u).1 (ends hc u).2 := ⟨u.val.1,mem_switch u⟩

theorem ends_injective {n A B : ℕ} {a : ℕ → ℕ} {E Z X : Finset ℕ} {R : Pair → ℕ}
    (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) : Function.Injective (ends (X:=X) hc) := by
  rintro ⟨⟨x,e⟩,hu⟩ ⟨⟨y,d⟩,hv⟩ heq
  have he : e = d := congrArg (fun z => z.1.val) heq
  subst d
  have hd : σ x e = σ y e := congrArg (fun z => z.2.val) heq
  have hu' : Contact (pool n a) I σ x e (σ x e) := mem_switch ⟨⟨x,e⟩,hu⟩
  have hv' : Contact (pool n a) I σ y e (σ y e) := mem_switch ⟨⟨y,e⟩,hv⟩
  rw [hd] at hu'
  have := hu'.unique hv' hn hi hc
  subst y
  rfl

theorem contacts_mass {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {R : Pair → ℕ}
    (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) :
    9*n ≤ 2000000*(contactGraph hc).edgeSet.ncard := by
  classical
  let G := contactGraph hc
  let S := switches (points n a I) (pool n a) I σ
  let D := (univ : Finset (↥(pool n a) × ↥(pool n a))).filter fun v => G.Adj v.1 v.2
  let send : ↥S → ↥D := fun u => ⟨ends hc u,mem_filter.mpr ⟨mem_univ _,ends_adj hc u⟩⟩
  have h₁ : S.card ≤ D.card := by
    refine card_le_card_of_injective (f:=send) ?_
    intro u v huv
    exact ends_injective hn hi hc (congrArg Subtype.val huv)
  have he : 2*G.edgeSet.ncard = D.card := by
    rw [← Set.fintypeCard_eq_ncard, G.card_edgeSet]
    exact G.two_mul_card_edgeFinset
  have h₂ : 9*n ≤ 1000000*S.card := switches_count hn hi hc
  change 9*n ≤ 2000000*G.edgeSet.ncard
  omega

#print axioms mem_switch
#print axioms ends_adj
#print axioms ends_injective
#print axioms contacts_mass
end Erdos688.Grid
