import SieveSliceCount
import GapBudget

/-!
# Coste de bajar el corte de d a d − v

La longitud empleada en la criba es el techo de n^d v log n.
Solo se cobran las clases de los primos de la franja original.
-/

namespace Erdos688.SieveSlice
open Finset Bands Gap

/-- La tangente a la exponencial en cero acota la anchura real de la franja. -/
theorem width {n : ℕ} (hn : 1 < n) (d v : ℝ) :
    (n : ℝ)^d ≤ (n : ℝ)^(d-v) + (n : ℝ)^d * v * Real.log n := by
  have hn0 : 0 < (n : ℝ) := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  have he := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (Real.log n * -v))
    (Real.rpow_nonneg hn0.le d)
  rw [← Real.rpow_def_of_pos hn0, ← Real.rpow_add hn0, ← sub_eq_add_neg] at he
  linarith only [he]

/-- Recuento de los primos que se incorporan, incluido n^d si es primo. -/
theorem band_count (n : ℕ) (d v : ℝ) (hn : 1 < n) (hl : 40 ≤ Real.log n)
    (hv : 0 < v) (hs : v * Real.log n ≤ 1/8)
    (hw : (n : ℝ)^(1/5 : ℝ) ≤ (n : ℝ)^d * v * Real.log n) :
    ((band n (d-v) d).card : ℝ) ≤ 160 * (n : ℝ)^d * v := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  let w := (n : ℝ)^d * v * Real.log n
  have hw1 : 1 ≤ w := (Real.one_le_rpow hn'.le (by norm_num : (0 : ℝ) ≤ 1/5)).trans hw
  have hlog : Real.log n / 5 ≤ Real.log w := by
    have h := Real.log_le_log (Real.rpow_pos_of_pos hn0 _) hw
    rw [Real.log_rpow hn0] at h
    linarith only [h]
  have h8 : 8 ≤ Real.log w := by linarith only [hl, hlog]
  have hx : 2 * w ≤ (n : ℝ)^(d-v) := by
    have h := mul_le_mul_of_nonneg_left hs (Real.rpow_nonneg hn0.le d)
    linarith only [h, hw1, width hn d v]
  refine (padded_count hw1 h8 hx (width hn d v)).trans ?_
  rw [div_le_iff₀ (by linarith only [h8])]
  have h := mul_le_mul_of_nonneg_left hlog (show 0 ≤ (n : ℝ)^d * v by positivity)
  linarith only [h]

/-- Cota uniforme para una clase por primo, con la misma elección en ambos cortes. -/
theorem cost (n : ℕ) (d v : ℝ) (hn : 1 < n) (hl : 40 ≤ Real.log n)
    (hd : d ≤ 1) (hv : 0 < v) (hs : v * Real.log n ≤ 1/8)
    (hw : (n : ℝ)^(1/5 : ℝ) ≤ (n : ℝ)^d * v * Real.log n) (a : ℕ → ℕ) :
    ((holes n (band n d 1) a).card : ℝ) ≤
      ((holes n (band n (d-v) 1) a).card : ℝ) + 640 * (n : ℝ) * v := by
  have he := (Nat.cast_le (α := ℝ)).mpr (old_holes (n := n) (c := d-v) (d := d) a)
  rw [Nat.cast_add, Nat.cast_sum] at he
  refine he.trans (add_le_add le_rfl ?_)
  have hy := Real.rpow_nonneg (Nat.cast_nonneg n) d
  have hratio : (n : ℝ)^d ≤ 2 * (n : ℝ)^(d-v) := by
    linarith only [hy, width hn d v, mul_le_mul_of_nonneg_left hs hy]
  calc
    _ ≤ ∑ _p ∈ band n (d-v) d, 2 * (n : ℝ) / (n : ℝ)^(d-v) :=
      sum_le_sum fun _ hp => slice_class hn.le hd a hp
    _ = ((band n (d-v) d).card : ℝ) * (2 * (n : ℝ) / (n : ℝ)^(d-v)) := by
      rw [sum_const, nsmul_eq_mul]
    _ ≤ 160 * (n : ℝ)^d * v * (2 * (n : ℝ) / (n : ℝ)^(d-v)) :=
      mul_le_mul_of_nonneg_right (band_count n d v hn hl hv hs hw) (by positivity)
    _ ≤ _ := by
      rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
      linarith only [mul_le_mul_of_nonneg_right hratio (show 0 ≤ (n : ℝ) * v by positivity)]

#print axioms width
#print axioms band_count
#print axioms cost

end Erdos688.SieveSlice
