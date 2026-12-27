import DualPrice

/-!
# Alternativa finita para niveles de cobertura fraccionaria

Las filas de la prueba universal admiten precios superiores arbitrarios.
El certificado que descarta un nivel emplea todas las filas óptimas.
-/

namespace Erdos688.Fractional
open Finset Weighted

theorem failure_iff {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) (t : ℝ) :
    ¬ Feasible P X t ↔ ∃ w M : ℕ → ℝ, Certificate P X t w M := by
  refine ⟨certificate_of_failure pos, ?_⟩
  rintro ⟨w,M,h⟩
  exact excludes h

theorem feasible_iff {P X : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) (t : ℝ) :
    Feasible P X t ↔
      ∀ w M : ℕ → ℝ, (∀ x ∈ X, 0 ≤ w x) → (∑ x ∈ X, w x = 1) →
        (∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p) →
          t ≤ ∑ p ∈ P, M p := by
  refine ⟨fun h _ _ => upper_price h, ?_⟩
  intro hall
  by_contra h
  obtain ⟨w,M,hc⟩ := certificate_of_failure pos h
  exact hc.strict.not_ge (hall w M hc.nonneg hc.mass hc.cap)

theorem one_position :
    Feasible {2} {1} 1 ∧ ¬ ∃ w M : ℕ → ℝ, Certificate {2} {1} 1 w M := by
  have h : Feasible {2} {1} 1 := by
    refine ⟨single (fun _ => 1), single_valid _ (by simp), ?_⟩
    simp [load, single]
  exact ⟨h, fun ⟨_,_,hc⟩ => excludes hc h⟩

#print axioms failure_iff
#print axioms feasible_iff
#print axioms one_position

end Erdos688.Fractional
