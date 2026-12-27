import PriceBound

/-!
# Coincidencias por etiqueta

Una misma etiqueta solo contribuye a c si su clase en cada uno de los
dos perfiles contiene el punto consultado. El recuento en los perfiles
de grado d y b excluye la diagonal de etiquetas, que tiene tamaño c.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

def shared (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) : ℕ :=
  (P.filter fun p => a p % p = x % p ∧ b p % p = x % p).card

theorem shared_left (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    shared P a b x ≤ degree P a x := by
  apply card_le_card
  intro p h
  obtain ⟨hp,hp₁,_⟩ := mem_filter.mp h
  exact mem_filter.mpr ⟨hp,hp₁⟩

theorem shared_right (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    shared P a b x ≤ degree P b x := by
  apply card_le_card
  intro p h
  obtain ⟨hp,_,hp₂⟩ := mem_filter.mp h
  exact mem_filter.mpr ⟨hp,hp₂⟩

theorem shared_hits (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    (∑ p ∈ P, hit a x p * hit b x p) = (shared P a b x : ℝ) := by
  have he (p : ℕ) : hit a x p * hit b x p =
      (if a p % p = x % p ∧ b p % p = x % p then (1:ℝ) else 0) := by
    by_cases h : a p % p = x % p <;> by_cases k : b p % p = x % p <;> simp [hit,h,k]
  simp only [he, ← sum_filter, sum_const, nsmul_eq_mul, mul_one, shared]

noncomputable def offBoth (a b : ℕ → ℕ) (x p q : ℕ) : ℝ :=
  if p=q then 0 else hit a x p * hit b x q

theorem off_both_sum (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    (∑ p ∈ P, ∑ q ∈ P, offBoth a b x p q) =
      (degree P a x : ℝ)*degree P b x - shared P a b x := by
  have he (p q : ℕ) : offBoth a b x p q =
      hit a x p * hit b x q - (if p=q then hit a x p * hit b x p else 0) := by
    by_cases h : p=q
    · subst q; simp [offBoth]
    · simp [offBoth,h]
  simp only [he, sum_sub_distrib, ← mul_sum, ← sum_mul, sum_ite_eq, hit_sum]
  have hu : (∑ p ∈ P, if p ∈ P then hit a x p * hit b x p else 0) =
      ∑ p ∈ P, hit a x p * hit b x p :=
    sum_congr rfl fun _ hp => ite_eq_left hp
  rw [hu, shared_hits]

theorem pair_diff_sum (P : Finset ℕ) (a b : ℕ → ℕ) (x : ℕ) :
    (∑ p ∈ P, ∑ q ∈ P, (offBoth a b x p q - off (hit a x) p q)) =
      pairDiff (degree P a x) (degree P b x) (shared P a b x) := by
  simp only [sum_sub_distrib, off_both_sum, off_hit, inter_self, pairDiff]

#print axioms shared_hits
#print axioms off_both_sum
#print axioms pair_diff_sum
end Erdos688.Price
