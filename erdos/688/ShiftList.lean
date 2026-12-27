import ShiftProduct

/-!
# Lista adicional de productos

Cada entrada se compone de un signo, la parte con factores desplazados
y la parte lisa. Una tabla puede seleccionar cualquier subfamilia que
cumpla los predicados. El signo falso corresponde al lado izquierdo.
-/
namespace Erdos688.Center.Shift
open Finset Side

abbrev Entry := Bool × ℕ × ℕ

def position (b : ℕ) (u : Entry) : ℕ :=
  if u.1 then b+u.2.1*u.2.2 else b-u.2.1*u.2.2

structure Active (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) (u : Entry) : Prop where
  large : Large n b z y a u.2.1
  smooth : Smooth y u.2.2
  odd : (u.2.1*u.2.2)%2 = 1
  inside : position b u ∈ Icc 1 n
  survives : ¬rescued n b z y a (position b u)

variable {n b z : ℕ} {y : ℝ} {a : ℕ → ℕ} {u u' : Entry}

theorem position_spec (h : Active n b z y a u) :
    distance b (position b u) = u.2.1*u.2.2 ∧
    position b u % 2 = (b+1)%2 ∧ (u.1 = true ↔ b < position b u) := by
  have hh := h.odd
  have hi := (mem_Icc.mp h.inside).1
  unfold position at hi ⊢
  unfold distance
  generalize u.2.1 * u.2.2 = t at hh hi ⊢
  cases hsign : u.1 <;> simp [hsign] at hi ⊢ <;> omega

theorem position_injective (h : Active n b z y a u) (h' : Active n b z y a u')
    (he : position b u = position b u') : u = u' := by
  obtain ⟨hl,_,hs⟩ := position_spec h
  obtain ⟨hl',_,hs'⟩ := position_spec h'
  rw [he] at hl hs
  obtain ⟨hd,hm⟩ := product_unique h.large h.smooth h'.large h'.smooth (hl.symm.trans hl')
  have hb : u.1 = u'.1 := by
    have := hs.trans hs'.symm
    cases hu : u.1 <;> cases hv : u'.1 <;> simp_all
  exact Prod.ext hb (Prod.ext hd hm)

noncomputable def entries (n b z : ℕ) (y : ℝ) (a : ℕ → ℕ) (D : ℕ) := by
  classical
  exact (univ ×ˢ (Icc 2 D ×ˢ Icc 1 n) : Finset Entry).filter (Active n b z y a)

theorem entries_spec {D : ℕ} (h : u ∈ entries n b z y a D) : Active n b z y a u := by
  classical
  exact (mem_filter.mp h).2

theorem image_card (F : Finset Entry) (hf : ∀ u ∈ F, Active n b z y a u) :
    (F.image (position b)).card = F.card := by
  exact card_image_of_injOn fun _ hu _ hv he => position_injective (hf _ hu) (hf _ hv) he

theorem separate (hn : 8 ≤ n) (hb : b ≤ n) (F : Finset Entry)
    (hf : ∀ u ∈ F, Active n b z y a u) :
    Disjoint (F.image (position b)) (exposed n b y) := by
  refine disjoint_left.mpr fun x hx => ?_
  obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
  exact product_disjoint hn hb (hf u hu).large (position_spec (hf u hu)).1

#print axioms position_spec
#print axioms position_injective
#print axioms image_card
#print axioms separate
end Erdos688.Center.Shift
