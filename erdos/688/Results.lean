import Dispersion
import Perturbation
import CutBridge
import MassLower
import concentracion.Centers

/-! # Erdős 688 · Conclusiones de la primera ronda

La condición sobre el exceso solo se utiliza en el último teorema.
-/

open Filter
namespace Erdos688
open PrimeBridge Peak Dispersion

/-- El umbral es uniforme en todos los residuos, incluso sin cobertura. -/
theorem eventual_stability :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      1063 * n ≤ 50000 * excessCount n 4 a + 200000 * (holes n a).length := by
  filter_upwards [eventually_pairCount_lower, eventually_capacity_le] with n hp hc a
  exact stability n a (hp a) hc

theorem eventual_excess :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a → 1063 * n ≤ 50000 * excessCount n 4 a := by
  filter_upwards [eventually_pairCount_lower, eventually_capacity_le] with n hp hc a ha
  have hh := prime_interval_bound n 4 a ha
  have hi := incidences_le_capacity n a
  have := hp a
  omega

/-- Si a lo sumo dos puntos tienen más de cuatro incidencias pequeñas,
    al menos el 0,5314 % de las posiciones quedan sin cubrir. -/
theorem eventual_holes_of_two_exceptions :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (b c : ℕ),
      (∀ m ≤ n, m ≠ b → m ≠ c → (smallHits n a m).length ≤ 4) →
      2657 * n ≤ 500000 * (holes n a).length := by
  filter_upwards [eventual_stability, eventually_smallPrimes_length_sq] with n hs hl a b c h
  have hh := hs a
  have hp := pairs_error_strong n hl
  have he := few_exceptions n a {b,c} (by
    intro m hm hm'
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hm'
    exact h m hm hm'.1 hm'.2)
  have hc : ({b,c} : Finset ℕ).card ≤ 2 := by
    exact (Finset.card_insert_le _ _).trans (by simp)
  have he' := he.trans (Nat.mul_le_mul_right _ hc)
  omega

/-- Los primos mayores que √n pueden elegir residuos arbitrarios. -/
theorem eventual_holes_two_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (b c : ℕ), b ≤ n → c ≤ n →
      (∀ p : ℕ, Admissible n p → p*p ≤ n → a p % p = b % p ∨ a p % p = c % p) →
      2657 * n ≤ 500000 * (holes n a).length := by
  filter_upwards [eventual_holes_of_two_exceptions] with n h a b c hb hc hr
  exact h a b c fun _ hm => Centers.two_centers hb hc hr hm

/-- Para cada par de centros, los primos pequeños que se apartan de ambos
    deben tener capacidad total de al menos el 0,5314 % del intervalo. -/
theorem eventual_cost_away_from_centers :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (b c : ℕ) (ps : List ℕ), b ≤ n → c ≤ n →
      Covers n a → (∀ p : ℕ, Admissible n p → p*p ≤ n →
        a p % p ≠ b % p → a p % p ≠ c % p → p ∈ ps) →
      2657 * n ≤ 500000 * exceptionCost n ps := by
  filter_upwards [eventual_holes_two_centers] with n hh a b c ps hb hc ha hex
  obtain ⟨a', hr, hcost⟩ := perturb_two_centers ha hex
  exact (hh a' b c hb hc hr).trans (Nat.mul_le_mul_left _ hcost)

#print axioms eventual_cost_away_from_centers

/-- Mejora de 1/e a 9/25, condicionada únicamente a la cota del exceso. -/
theorem limsup_le_of_excess
    (he : ∀ᶠ n : ℕ in atTop, ∀ a, Covers n a → 50 * excessCount n 4 a ≤ n) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  exact limsup_le_of_cover_estimates
    (eventually_pairCount_lower.mono fun _ h a _ => h a)
    (eventually_capacity_le.mono fun _ h => by omega) he

#print axioms eventual_stability
#print axioms eventual_excess
#print axioms eventual_holes_two_centers
#print axioms limsup_le_of_excess
end Erdos688
