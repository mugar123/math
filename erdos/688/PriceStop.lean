import PriceMean

/-!
# Certificado de parada de B-197

Solo se exige la comparación direccional finita. No se suponen
concavidad del objetivo, una pérdida pequeña ni estimaciones del
resultado de la reconstrucción.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def direction (n : ℕ) (P : Finset ℕ) (T : Batch) (B : Blend) (y : ℕ → ℕ) : ℝ :=
  Recover.total n T (fun j x => (rest P T j y x - mixed P T B j x) * curve (mixed P T B j x))

def Stopped (n : ℕ) (P : Finset ℕ) (T : Batch) (B : Blend) (e : ℝ) : Prop :=
  ∀ y : ℕ → ℕ, direction n P T B y + correction n P y B ≤ e

theorem direction_bound {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch} {e : ℝ}
    (ht : Sample n P a T e) (B : Blend) :
    Recover.total n T (fun _ x => slope (degree P a x)*((degree P a x : ℝ)-2)) -
    Recover.total n T (fun j x => slope (degree P a x)*mixed P T B j x) ≤ direction n P T B a := by
  unfold direction Recover.total
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro j hj
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro x hx
  obtain ⟨hm,hc⟩ := ht.1 j hj x hx
  rcases hm.eq_or_lt with he|hu
  · rw [← he, zero_mul, zero_mul, zero_mul, sub_zero]
  · obtain ⟨hd,hr⟩ := hc hu
    dsimp only
    rw [hr, ← mul_sub, ← mul_sub]
    apply mul_le_mul_of_nonneg_left _ hm
    rw [mul_comm (slope _)]
    exact tangent hd (mixed_nonneg _ _ _ _ _)

theorem true_test {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sample n P a T e) (B : Blend) :
    target n P a - mean B (fun i => bill n P a (B.pick i)) ≤
      direction n P T B a + 3*e := by
  unfold target
  linarith only [ht.2.1, direction_bound ht B, query_mean hp hs he ht.2.2 B]

theorem stopped_mean {n : ℕ} {P : Finset ℕ} {a : ℕ → ℕ} {T : Batch} {B : Blend} {e : ℝ}
    (hp : ∀ p ∈ P, p.Prime) (hs : weight P ≤ 1) (he : 0 ≤ e)
    (ht : Sample n P a T e) (hb : Stopped n P T B e) :
    cost n P B ≤ 39/25*lost n P a + 4*e + (P.card : ℝ)*(P.card-1) := by
  linarith only [average_bound n a B hp, true_test hp hs he ht B, hb a]

#print axioms direction_bound
#print axioms true_test
#print axioms stopped_mean
end Erdos688.Price
