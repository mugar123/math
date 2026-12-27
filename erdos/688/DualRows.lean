import DualLevels

/-!
# Maximizar cada precio de clase a la vez

Los máximos se alcanzan con una elección entera aun cuando la
factibilidad a la que se aplica la prueba es fraccionaria.
-/

namespace Erdos688.Fractional
open Finset Weighted

theorem maximizing {P : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    (X : Finset ℕ) (w : ℕ → ℝ) :
    ∃ c : ℕ → ℕ, ∀ p ∈ P, c p ∈ range p ∧
        ∀ a ∈ range p, row X w p a ≤ row X w p (c p) := by
  have H (p : ℕ) : ∃ b, p ∈ P →
      b ∈ range p ∧ ∀ a ∈ range p, row X w p a ≤ row X w p b := by
    by_cases hp : p ∈ P
    · obtain ⟨b,hb,hmax⟩ := exists_max_image (range p) (row X w p)
        ⟨0,mem_range.mpr (pos p hp)⟩
      exact ⟨b,fun _ => ⟨hb,hmax⟩⟩
    · exact ⟨0,fun h => False.elim (hp h)⟩
  choose c hc using H
  exact ⟨c,hc⟩

theorem chosen_price (X : Finset ℕ) (w : ℕ → ℝ) {P : Finset ℕ}
    (c : ℕ → ℕ) (hc : ∀ p ∈ P, c p ∈ range p) :
    (∑ x ∈ X, w x * load P (single c) x) = ∑ p ∈ P, row X w p (c p) := by
  simp only [load, Finset.mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun p hp => ?_
  have hcp := mem_range.mp (hc p hp)
  simp [single, row, Nat.mod_eq_of_lt hcp, mul_ite]

theorem maximum_price {X P : Finset ℕ} (pos : ∀ p ∈ P, 0 < p)
    (w : ℕ → ℝ) :
    ∃ (M : ℕ → ℝ) (c : ℕ → ℕ),
      (∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p) ∧
      (∀ p ∈ P, ∃ a ∈ range p, row X w p a = M p) ∧
      (∑ x ∈ X, w x * load P (single c) x) = ∑ p ∈ P, M p := by
  obtain ⟨c,hc⟩ := maximizing pos X w
  exact ⟨fun p => row X w p (c p), c, fun p hp => (hc p hp).2,
    fun p hp => ⟨_,(hc p hp).1,rfl⟩,
    chosen_price X w c (fun p hp => (hc p hp).1)⟩

#print axioms maximizing
#print axioms chosen_price
#print axioms maximum_price

end Erdos688.Fractional
