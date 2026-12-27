import HarmonyBands

/-!
# Cotas de la puntuación y clases maximizadoras en las franjas
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology

theorem separate_top {n : ℕ} (hn : 1 ≤ n) {u j z v : ℝ} (h : Balanced u j z v) :
    Disjoint (band n u j ∪ band n j z) (band n z v) := by
  rw [append_bands hn h.lower]
  exact separate ..

theorem lower_estimate {n : ℕ} (hn : 1 ≤ n) {u j z v : ℝ} (h : Balanced u j z v)
    (a : ℕ → ℕ) :
    n * low n u j z v ≤ value n (band n u j) (band n j z) (band n z v) a +
      5/2 * (lost n (band n u v) a:ℝ) := by
  have hp : (n:ℝ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  have he : ∀ p ∈ band n u j ∪ band n j z, p.Prime := by
    rw [append_bands hn h.lower]
    exact prime_mem _ _ _
  have hc := (abs_le.mp (value_estimate n a (separate ..) (separate_top hn h)
    he (prime_mem _ _ _))).1
  have hd := defect_round n a (separate ..) (separate_top hn h)
    (prime_mem _ _ _) (prime_mem _ _ _) (prime_mem _ _ _)
  rw [append_bands hn h.lower] at hc hd
  rw [append_bands hn h.total] at hd
  have ht (x : ℝ) : (n:ℝ)*(x/n) = x := mul_div_cancel₀ _ hp
  unfold low edge mass
  rw [mul_sub, mul_sub, ht, ← mul_div_assoc, mul_add,
    mul_left_comm (n:ℝ) 3, ht, ht]
  linarith only [hc, hd]

theorem upper_estimate {n : ℕ} (hn : 1 ≤ n) {u j z v : ℝ} (h : Balanced u j z v)
    (a : ℕ → ℕ) :
    value n (band n u j) (band n j z) (band n z v) a +
      fee n (band n u z) (band n z v) a ≤ n * high n u z v := by
  have hp : (n:ℝ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  have he : ∀ p ∈ band n u j ∪ band n j z, p.Prime := by
    rw [append_bands hn h.lower]
    exact prime_mem _ _ _
  have hu := value_up n a (separate ..) (separate_top hn h) he (prime_mem _ _ _)
  rw [append_bands hn h.lower] at hu
  unfold high mass edge
  rw [mul_add, mul_div_cancel₀ _ hp]
  exact hu

#print axioms separate_top
#print axioms lower_estimate
#print axioms upper_estimate
end Erdos688.Harmony
