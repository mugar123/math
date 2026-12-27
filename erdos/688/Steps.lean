import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# Erdős 688 · Pasos de las progresiones de longitud tres

Cada diferencia se cuenta una sola vez, sin preferencias sobre el origen.
-/
namespace Erdos688.AP
open Finset

def steps (A : Finset ℕ) : Finset ℕ :=
  ((A ×ˢ A).image (fun t => t.2 - t.1)).filter fun d =>
    0 < d ∧ ∃ x ∈ A, x+d ∈ A ∧ x+2*d ∈ A

theorem mem_steps (A : Finset ℕ) (d : ℕ) :
    d ∈ steps A ↔ 0 < d ∧ ∃ x ∈ A, x+d ∈ A ∧ x+2*d ∈ A := by
  refine ⟨fun h => (mem_filter.mp h).2, ?_⟩
  intro h
  obtain ⟨x,hx,hx',_⟩ := h.2
  exact mem_filter.mpr ⟨mem_image.mpr
    ⟨(x,x+d),mem_product.mpr ⟨hx,hx'⟩, Nat.add_sub_cancel_left x d⟩, h⟩

#print axioms mem_steps
end Erdos688.AP
