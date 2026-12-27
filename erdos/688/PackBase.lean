import CoreThreshold

/-!
# Caminos que pasan por dos primos comunes

Los pares están ordenados y las posiciones también, con x < y. Así se
puede usar un índice de paso natural en todo el argumento.
-/
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge

def through (S : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) : Finset ℕ :=
  S.filter fun p => a p % p = x % p

def edges (X : Finset ℕ) : Finset (ℕ × ℕ) :=
  (X ×ˢ X).filter fun e => e.1 ≠ e.2

def neighbors (S E : Finset ℕ) (a : ℕ → ℕ) (x r : ℕ) : Finset (ℕ × ℕ) :=
  (edges (through S a x)).filter fun e =>
    a r % r ≠ x % r ∧ ∃ y ∈ E, x < y ∧ a r % r = y % r ∧ e ∈ edges (through S a y)

def pairMass (S E : Finset ℕ) (a : ℕ → ℕ) : ℕ :=
  ∑ x ∈ E, degree S a x * (degree S a x - 1)

def walks (S E : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) : ℕ :=
  ∑ r ∈ S, (neighbors S E a x r).card

theorem mem_through {S : Finset ℕ} {a : ℕ → ℕ} {x p : ℕ} :
    p ∈ through S a x ↔ p ∈ S ∧ a p % p = x % p := mem_filter

theorem mem_edges {X : Finset ℕ} {e : ℕ × ℕ} :
    e ∈ edges X ↔ (e.1 ∈ X ∧ e.2 ∈ X) ∧ e.1 ≠ e.2 := by
  simp only [edges,mem_filter,mem_product]

theorem card_through (S : Finset ℕ) (a : ℕ → ℕ) (x : ℕ) :
    (through S a x).card = degree S a x := rfl

theorem neighbors_subset (S E : Finset ℕ) (a : ℕ → ℕ) (x r : ℕ) :
    neighbors S E a x r ⊆ edges (through S a x) := filter_subset _ _

end Erdos688.Pack
