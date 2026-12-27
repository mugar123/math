import WeightedBalance

/-!
# Fracciones por clase y certificados de imposibilidad

El nivel es real. Se permiten un conjunto vacío de posiciones y un conjunto
vacío de módulos. La positividad de los módulos forma parte de Mixture.
-/

namespace Erdos688.Fractional
open Finset Weighted

def Feasible (P X : Finset ℕ) (t : ℝ) : Prop :=
  ∃ μ, Mixture P μ ∧ ∀ x ∈ X, t ≤ load P μ x

structure Certificate (P X : Finset ℕ) (t : ℝ) (w M : ℕ → ℝ) : Prop where
  nonneg : ∀ x ∈ X, 0 ≤ w x
  mass : ∑ x ∈ X, w x = 1
  cap : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p
  tight : ∀ p ∈ P, ∃ a ∈ range p, row X w p a = M p
  strict : ∑ p ∈ P, M p < t

theorem upper_price {P X : Finset ℕ} {t : ℝ} {w M : ℕ → ℝ}
    (h : Feasible P X t) (hn : ∀ x ∈ X, 0 ≤ w x)
    (hu : ∑ x ∈ X, w x = 1)
    (hc : ∀ p ∈ P, ∀ a ∈ range p, row X w p a ≤ M p) :
    t ≤ ∑ p ∈ P, M p := by
  obtain ⟨μ, hμ, ht⟩ := h
  calc
    t = ∑ x ∈ X, w x * t := by rw [← sum_mul, hu, one_mul]
    _ ≤ ∑ x ∈ X, w x * load P μ x :=
      sum_le_sum fun x hx => mul_le_mul_of_nonneg_left (ht x hx) (hn x hx)
    _ ≤ ∑ p ∈ P, M p := sum_price hμ hc

theorem excludes {P X : Finset ℕ} {t : ℝ} {w M : ℕ → ℝ}
    (h : Certificate P X t w M) : ¬ Feasible P X t :=
  fun hc => h.strict.not_ge (upper_price hc h.nonneg h.mass h.cap)

theorem load_nonneg {P : Finset ℕ} {μ : ℕ → ℕ → ℝ} (h : Mixture P μ)
    (x : ℕ) : 0 ≤ load P μ x :=
  sum_nonneg fun p hp => h.prob p hp _ (mem_range.mpr (Nat.mod_lt x (h.pos p hp)))

theorem enlarge {P Q X : Finset ℕ} {t : ℝ} (sub : P ⊆ Q)
    (pos : ∀ p ∈ Q, 0 < p) (h : Feasible P X t) : Feasible Q X t := by
  classical
  obtain ⟨μ, hμ, ht⟩ := h
  let c : ℕ → ℕ := fun _ => 0
  let ν := fun p => if p ∈ P then μ p else single c p
  have hs := single_valid c pos
  have hν : Mixture Q ν := by
    refine ⟨pos, ?_, ?_⟩
    · intro p hp a ha
      dsimp only [ν]
      split
      · exact hμ.prob p ‹_› a ha
      · exact hs.prob p hp a ha
    · intro p hp
      dsimp only [ν]
      split
      · exact hμ.total p ‹_›
      · exact hs.total p hp
  refine ⟨ν, hν, fun x hx => (ht x hx).trans ?_⟩
  calc
    load P μ x = load P ν x := by
      exact sum_congr rfl fun p hp => by simp [ν, hp]
    _ ≤ load Q ν x := sum_le_sum_of_subset_of_nonneg sub fun p hp _ =>
      hν.prob p hp _ (mem_range.mpr (Nat.mod_lt x (pos p hp)))

theorem no_positions {P : Finset ℕ} (pos : ∀ p ∈ P, 0 < p) (t : ℝ) :
    Feasible P ∅ t := by
  exact ⟨single (fun _ => 0), single_valid _ pos, by simp⟩

theorem no_modules {X : Finset ℕ} (hX : X.Nonempty) {t : ℝ} (ht : 0 < t) :
    ¬ Feasible ∅ X t := by
  obtain ⟨x, hx⟩ := hX
  rintro ⟨μ, _, hμ⟩
  have h := hμ x hx
  simp only [load, sum_empty] at h
  exact ht.not_ge h

#print axioms upper_price
#print axioms excludes
#print axioms load_nonneg
#print axioms enlarge
#print axioms no_positions
#print axioms no_modules

end Erdos688.Fractional
