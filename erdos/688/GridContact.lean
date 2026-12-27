import GridSwitch

/-!
# Contactos entre filas de un núcleo

La etiqueta de un contacto es la posición entera que lo genera.
Se distinguen los dos sentidos posibles de cada fila.
-/
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

abbrev Switchboard := ℕ → Pair → Pair

def Coherent (P : Finset Pair) (I : Family) (σ : Switchboard) : Prop :=
  ∀ x, Swaps (col P I x) (σ x)

def Contact (P : Finset Pair) (I : Family) (σ : Switchboard) (x : ℕ) (e d : Pair) : Prop :=
  e ∈ col P I x ∧ σ x e = d ∧ d ≠ e

theorem coherent_exists (P : Finset Pair) (I : Family) : ∃ σ, Coherent P I σ := by
  choose σ h using fun x => swaps_exist (col P I x)
  exact ⟨σ,h⟩

variable {P : Finset Pair} {I : Family} {σ : Switchboard} {e d r : Pair} {x y : ℕ}

theorem Contact.symm (h : Contact P I σ x e d) (hc : Coherent P I σ) :
    Contact P I σ x d e := by
  obtain ⟨he,rfl,hd⟩ := h
  exact ⟨(hc x).mem _ he,(hc x).inv _ he,hd.symm⟩

theorem Contact.compatible (h : Contact P I σ x e d) (hc : Coherent P I σ) :
    Compatible e d := by
  obtain ⟨he,rfl,hd⟩ := h
  exact (hc x).ok _ he hd

theorem Contact.diff (h : Contact P I σ x e d) (h' : Contact P I σ y e r) (hne : d ≠ r) :
    x ≠ y := by
  rintro rfl
  exact hne (h.2.1.symm.trans h'.2.1)

theorem Contact.unique {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {R : Pair → ℕ}
    (h : Contact (pool n a) I σ x e d) (h' : Contact (pool n a) I σ y e d)
    (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) : x = y := by
  by_contra hne
  have he := common hn hi (mem_col.mp h.1).2 (mem_col.mp h'.1).2 hne
  have hd := common hn hi (mem_col.mp (h.symm hc).1).2 (mem_col.mp (h'.symm hc).1).2 hne
  have hh : tags e = tags d := he.symm.trans hd
  have hh' : e.1 ∈ tags e := by simp [tags]
  exact disjoint_left.mp (h.compatible hc).1 hh' (hh ▸ hh')

def switches (X : Finset ℕ) (P : Finset Pair) (I : Family) (σ : Switchboard) :=
  X.sigma fun x => moved (col P I x) (σ x)

theorem switches_count {n A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ} {R : Pair → ℕ}
    (hn : 1 < n) (hi : Network n a E Z A B R I)
    (hc : Coherent (pool n a) I σ) :
    9*n ≤ 1000000*(switches (points n a I) (pool n a) I σ).card := by
  have hm := hi.2.2.2
  rw [col_count (X:=points n a I) (fun e he x hx => mem_biUnion.mpr ⟨e,he,hx⟩)] at hm
  have hl : 3*(∑ x ∈ points n a I, (col (pool n a) I x).card) ≤
      7*(switches (points n a I) (pool n a) I σ).card := by
    rw [switches,card_sigma,mul_sum,mul_sum]
    refine sum_le_sum fun x hx => le_of_lt ?_
    have hs := points_in hi hx
    apply swaps_mass (site_labels hs) (col_hit hn hi x) (hc x)
    rw [List.toFinset_card_of_nodup (hits_nodup n a x)]
    exact hi.2.2.1 x (site_in hs) (mem_points.mp hx)
  omega

#print axioms coherent_exists
#print axioms Contact.symm
#print axioms Contact.compatible
#print axioms Contact.diff
#print axioms Contact.unique
#print axioms switches_count
end Erdos688.Grid
