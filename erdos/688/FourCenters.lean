import FourFinite
import BandProducts

/-!
# Erdős 688 · Cuatro centros para todas las clases pequeñas

Se admite un conjunto excepcional de tamaño acotado arbitrariamente.
La condición de cuatro colores es más general que la de cuatro centros.
-/

open Filter
namespace Erdos688.Color

open PrimeBridge Peak Bands

theorem eventual_weighted_pairs :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4),
      35289 * n ≤ 100000 * (pairCount n a + 7 * same n a χ + 2 * jointCount n a (crosses n)) := by
  filter_upwards [eventually_pairCount_lower, eventually_same, eventually_cross]
    with n hp hs hr a χ
  have h₁ := hp a
  have h₂ := hs a χ
  have h₃ := hr a
  omega

/-- El límite es uniforme para todo conjunto excepcional de a lo sumo K puntos. -/
theorem eventual_small_error (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ Z : Finset ℕ, Z.card ≤ K →
      100000 * ((8 * pairs (smallPrimes n).length + 2 * (crosses n).length) * Z.card) ≤ n := by
  filter_upwards [eventually_small_product (1200000*K), eventually_rect_product (1200000*K),
    eventually_extra_rect_product (1200000*K)] with n hs hr he Z hz
  apply (Nat.mul_le_mul_left 100000 (Nat.mul_le_mul_left _ hz)).trans
  rw [crosses_length, Nat.add_mul, Nat.mul_assoc 8, Nat.mul_assoc 2, Nat.add_mul]
  have hp : pairs (smallPrimes n).length ≤ (smallPrimes n).length * (smallPrimes n).length :=
    Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have hsp := Nat.mul_le_mul_left (1200000*K) hp
  rw [Nat.mul_assoc (1200000*K)] at hs hr he
  have h := hsp.trans hs
  rw [Nat.mul_assoc 1200000, Nat.mul_comm K] at h hr he
  omega

/-- Toda partición en cuatro colores con multiplicidad por color a lo sumo
    dos salvo en K posiciones deja al menos el 0,0395 % del intervalo sin cubrir. -/
theorem eventual_holes_four_colors (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4) (Z : Finset ℕ), Z.card ≤ K →
      (∀ m ≤ n, m ∉ Z → ∀ i, (colorHits n a χ m i).length ≤ 2) →
      395 * n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_weighted_pairs, eventually_capacity_le, eventual_small_error K]
    with n hw hc he a χ Z hz h
  have h₁ := hw a χ
  have h₂ := he Z hz
  have h₃ := weighted_bound n a χ Z h
  omega

/-- No se impone ninguna condición a las clases de los primos mayores que √n. -/
theorem eventual_holes_four_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 4 →
      (∀ b ∈ B, b ≤ n) → Located n a B → 395 * n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_holes_four_colors 4] with n h a B hc hb ha
  obtain ⟨χ,hχ⟩ := color_centers hc hb ha
  exact h a χ B hc hχ

theorem eventual_cost_four_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ) (ps : List ℕ), B.Nonempty →
      B.card ≤ 4 → (∀ b ∈ B, b ≤ n) → Covers n a →
      (∀ p : ℕ, Admissible n p → p*p ≤ n → (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) →
      395 * n ≤ 1000000 * exceptionCost n ps := by
  filter_upwards [eventual_holes_four_centers] with n h a B ps hne hz hb ha hex
  obtain ⟨a',hr,hc⟩ := move_to_centers hne ha hex
  exact (h a' B hz hb hr).trans (Nat.mul_le_mul_left _ hc)

#print axioms eventual_weighted_pairs
#print axioms eventual_holes_four_colors
#print axioms eventual_holes_four_centers
#print axioms eventual_cost_four_centers
end Erdos688.Color
