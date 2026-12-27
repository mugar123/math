import MixCharges
import GapMoment

/-!
# De las ternas a un momento cúbico

La cuenta sin pesos puede ser la de todas las ternas o una estimación
mejor para un grado recortado. El término constante se paga con la
masa uno de los pesos.
-/

namespace Erdos688.Mix
open PrimeBridge Finset Energy Sync

theorem cube_count (x : ℕ) :
    x^3 ≤ 4 * (pairs x * (x-2)) + 8 := by
  by_cases h : x < 3
  · interval_cases x <;> decide
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_gt h)
  rw [hk,pairs,show 3+k-1 = 2+k by omega,show 3+k-2 = 1+k by omega]
  have hid : 4 * ((3+k) * (2+k) * (1+k)) + 8 =
      (3+k)^3 + (3*k^3 + 15*k^2 + 17*k + 5) := by ring
  rw [hid]
  exact Nat.le_add_right _ _

theorem cube_of_count {I : Finset ℕ} (x : ℕ → ℕ)
    {w : ℕ → ℝ} {b L : ℝ} (hw : ∀ i ∈ I, 0 ≤ w i) (hm : ∑ i ∈ I, w i = 1)
    (hu : ∀ i ∈ I, w i ≤ b) (hb : 0 ≤ b)
    (hc : (∑ i ∈ I, ((pairs (x i) * (x i - 2) : ℕ):ℝ)) ≤ L) :
    (∑ i ∈ I, w i * (x i:ℝ)^3) ≤ 4 * b * L + 8 := by
  let f := fun i => ((pairs (x i) * (x i - 2) : ℕ):ℝ)
  calc
    _ ≤ ∑ i ∈ I, (4 * b * f i + 8 * w i) := by
      refine sum_le_sum fun i hi => ?_
      have he : (x i:ℝ)^3 ≤ 4 * f i + 8 := by
        dsimp only [f]
        exact_mod_cast cube_count (x i)
      calc
        _ ≤ w i * (4 * f i + 8) := mul_le_mul_of_nonneg_left he (hw i hi)
        _ = 4 * w i * f i + 8 * w i := by ring
        _ ≤ _ := by
          have hf : 0 ≤ f i := Nat.cast_nonneg _
          gcongr
          exact hu i hi
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, hm, mul_one]
      exact add_le_add (mul_le_mul_of_nonneg_left hc (by positivity)) le_rfl

theorem cube_total {S : Finset ℕ} {n : ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) {w : ℕ → ℝ} {b : ℝ}
    (hw : ∀ i ∈ Icc 1 n, 0 ≤ w i) (hm : ∑ i ∈ Icc 1 n, w i = 1)
    (hu : ∀ i ∈ Icc 1 n, w i ≤ b) (hb : 0 ≤ b) :
    (∑ i ∈ Icc 1 n, w i * (degree S a i:ℝ)^3) ≤ 4 * b * (S.card:ℝ)^3 + 8 := by
  refine cube_of_count _ hw hm hu hb ?_
  have hi : (List.range' 1 n).toFinset = Icc 1 n := by
    ext i
    simp only [List.mem_toFinset, List.mem_range'_1, mem_Icc]
    omega
  have hc := Redundancy.triple_moment a hs
  rw [hi] at hc
  exact_mod_cast hc

#print axioms cube_count
#print axioms cube_of_count
#print axioms cube_total

end Erdos688.Mix
