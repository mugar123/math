import UpperExample
import WeightedHalves

/-!
# Brecha estricta para los primos de la mitad superior

Cada módulo emplea una unidad exacta de presupuesto y cada posición
requerida acumula al menos una unidad. Ningún test de pesos de posición
puede certificar la imposibilidad entera de este ejemplo.
-/
namespace Erdos688.Center
open Finset Weighted

def left81 (p : ℕ) : ℕ := match p with
  | 41 => 23
  | 43 => 20
  | 47 => 24
  | 53 => 25
  | 59 => 26
  | 61 => 20
  | 67 => 7
  | 71 => 30
  | 73 => 7
  | _ => 2

def right81 (p : ℕ) : ℕ := match p with
  | 41 => 23
  | 43 => 24
  | 47 => 25
  | 53 => 26
  | 59 => 29
  | 61 => 2
  | 67 => 29
  | 71 => 30
  | _ => 1

set_option maxRecDepth 8192 in
theorem halves81 :
    ∀ x ∈ holes81, 2 ≤ ∑ p ∈ freePrimes 81, (bit left81 p x + bit right81 p x) := by
  decide +kernel

theorem gap81 :
    ¬ Assignable 81 holes81 ∧
    ∃ μ, Mixture (freePrimes 81) μ ∧ ∀ x ∈ holes81, 1 ≤ load (freePrimes 81) μ x := by
  refine ⟨impossible81, halves left81 right81,
    halves_valid _ _ (fun p hp => (mem_filter.mp hp).2.pos), ?_⟩
  exact fun x hx => halves_load (halves81 x hx)

theorem no_price81 {w M : ℕ → ℝ} (pos : ∀ x ∈ holes81, 0 ≤ w x)
    (cap : ∀ p ∈ freePrimes 81, ∀ a ∈ range p, Weighted.row holes81 w p a ≤ M p) :
    ∑ x ∈ holes81, w x ≤ ∑ p ∈ freePrimes 81, M p := by
  obtain ⟨μ,hm,hc⟩ := gap81.2
  exact price_cover hm cap pos hc

end Erdos688.Center

