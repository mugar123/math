import Rows

/-!
# Erdős 688 · Una pregunta local sobre uniones de clases de primos

El intervalo se renumera de 1 a L. Se usan todos los primos q con p < q ≤ L.
Las clases son arbitrarias y la masa se mide en incidencias mínimas.
-/

namespace Erdos688.Local
open Finset Filter

def mods (L p : ℕ) := (Finset.Ioc p L).filter Nat.Prime

def floorSum (L p : ℕ) := ∑ q ∈ mods L p, L/q

def covered (L p : ℕ) (b : ℕ → ℕ) :=
  (Finset.Icc 1 L).filter fun i => ∃ q ∈ mods L p, b q % q = i % q

def rowActive (n : ℕ) (a : ℕ → ℕ) (p : ℕ) :=
  ((List.range' 1 n).toFinset.filter fun m =>
    a p % p = m % p ∧ ∃ q ∈ mods (n/p) p, a q % q = m % q).card

/-- Hipótesis abierta. El término L equivale a una tolerancia de una parte
    por millón de la longitud del intervalo, independiente de p y las clases. -/
def LocalUnion : Prop :=
  ∀ᶠ L : ℕ in atTop, ∀ (p : ℕ) (b : ℕ → ℕ), p.Prime → p ≤ L → L^9 < p^16 →
    221000 * floorSum L p ≤ 1000000 * (covered L p b).card + L

end Erdos688.Local
