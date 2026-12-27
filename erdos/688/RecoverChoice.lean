import RecoverScore

/-!
# Maximizar una clase por primo

Los valores de g se fijan antes de maximizar. La puntuación depende de la
asignación solo a través de una suma de términos por primo.
-/

namespace Erdos688.Recover
open Finset Window Sync Redundancy
open Energy (degree)

noncomputable def gain (n : ℕ) (g : ℕ → ℝ) (p z : ℕ) : ℝ :=
  ∑ x ∈ interval n, g x * (if z%p = x%p then 1 else 0)

def Best (n : ℕ) (P : Finset ℕ) (g : ℕ → ℝ) (a : ℕ → ℕ) : Prop :=
  ∀ p ∈ P, a p < p ∧ ∀ z < p, gain n g p z ≤ gain n g p (a p)

theorem gain_reduce (n : ℕ) (g : ℕ → ℝ) (p z : ℕ) :
    gain n g p (z % p) = gain n g p z := by
  simp only [gain, Nat.mod_mod]

theorem pay_split (n : ℕ) (P : Finset ℕ) (g : ℕ → ℝ) (a : ℕ → ℕ) :
    pay n P g a = ∑ p ∈ P, gain n g p (a p) := by
  unfold pay
  simp only [← hit_sum, mul_sum]
  rw [sum_comm]
  rfl

theorem best_exists (n : ℕ) {P : Finset ℕ} (g : ℕ → ℝ)
    (hp : ∀ p ∈ P, 0 < p) : ∃ a : ℕ → ℕ, Best n P g a := by
  have one (p : ℕ) : ∃ y : ℕ, p ∈ P → y < p ∧
      ∀ z < p, gain n g p z ≤ gain n g p y := by
    by_cases h : p ∈ P
    · obtain ⟨y,hy,hu⟩ := exists_max_image (range p) (gain n g p)
        (nonempty_range_iff.mpr (hp p h).ne')
      exact ⟨y, fun _ => ⟨mem_range.mp hy, fun z hz => hu z (mem_range.mpr hz)⟩⟩
    · exact ⟨0,fun h' => (h h').elim⟩
  choose a ha using one
  exact ⟨a,ha⟩

theorem best_score {n : ℕ} {P : Finset ℕ} {g : ℕ → ℝ} {a : ℕ → ℕ}
    (ha : Best n P g a) (b : ℕ → ℕ) : score n P g a ≤ score n P g b := by
  have h : pay n P g b ≤ pay n P g a := by
    rw [pay_split, pay_split]
    apply sum_le_sum
    intro p hp
    have hh := ha p hp
    have he := hh.2 (b p % p) (Nat.mod_lt _ (Nat.zero_le _ |>.trans_lt hh.1))
    rwa [gain_reduce] at he
  unfold score
  linarith only [h]

/-- La clase maximizadora de cada primo da a la vez un certificado para
la pérdida de la salida y el mínimo de la puntuación completa. -/
theorem best_certificate {n : ℕ} {P : Finset ℕ} {g : ℕ → ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hg : ∀ x ∈ interval n, 0 ≤ g x) :
    ∃ a : ℕ → ℕ, Best n P g a ∧
      (lost n P a : ℝ) + distSq n g (charge P a) ≤ score n P g a ∧
      ∀ b : ℕ → ℕ, score n P g a ≤ score n P g b := by
  obtain ⟨a,ha⟩ := best_exists n g (fun p h => (hp p h).pos)
  exact ⟨a,ha,(score_bounds g a hp hg).1,best_score ha⟩

#print axioms pay_split
#print axioms best_exists
#print axioms best_score
#print axioms best_certificate
end Erdos688.Recover
