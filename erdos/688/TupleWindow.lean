import MassLower
import Capacity
import TupleBlocks
import TupleQuadratic

/-!
# Erdős 688 · Ventana uniforme de primos

Los extremos son a y a+W con W ≤ a ≤ 2W. Se descuenta el redondeo
mediante la propia función contadora de primos con parte entera.
-/

namespace Erdos688.Tuple
open Finset Filter PrimeBridge

theorem window :
    ∀ᶠ W : ℝ in atTop, ∀ a : ℝ, W ≤ a → a ≤ 2*W →
      999/1000 * (W / Real.log W) ≤
      (Nat.primeCounting ⌊a+W⌋₊:ℝ) - Nat.primeCounting ⌊a⌋₊ := by
  obtain ⟨A,hA⟩ := eventually_atTop.mp
    (primeCounting_ratio_lower (c := 9999/10000) (by norm_num))
  obtain ⟨B,hB⟩ := eventually_atTop.mp
    (primeCounting_ratio_upper (c := 10001/10000) (by norm_num))
  filter_upwards [eventually_ge_atTop A, eventually_ge_atTop B,
    eventually_gt_atTop (1:ℝ), Real.tendsto_log_atTop.eventually
      (eventually_ge_atTop 30000)] with W hwA hwB hw hL a ha ha'
  have hw0 := zero_lt_one.trans hw
  have hw1 := Real.log_pos hw
  have ha0 := hw0.trans_le ha
  have hL' : 30000 ≤ Real.log W := hL
  have hU := hB a (hwB.trans ha)
  have hD := hA (a+W) (hwA.trans (ha.trans (le_add_of_nonneg_right hw0.le)))
  have he : Real.log (a+W) ≤ Real.log 3 + Real.log W := by
    rw [← Real.log_mul (by norm_num : (3:ℝ) ≠ 0) hw0.ne']
    exact Real.log_le_log (by positivity) (by linarith)
  have he' : (9998/10000:ℝ) * Real.log (a+W) ≤ 9999/10000 * Real.log W := by
    linarith only [he, Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 3), hL']
  have hb : 0 < Real.log (a+W) := Real.log_pos (by linarith)
  have hlow : 9998/10000 * ((a+W)/Real.log W) ≤
      (Nat.primeCounting ⌊a+W⌋₊:ℝ) := by
    refine le_trans ?_ hD
    rw [← mul_div_assoc, ← mul_div_assoc, div_le_div_iff₀ hw1 hb]
    nlinarith only [mul_le_mul_of_nonneg_right he' (show 0 ≤ a+W by positivity)]
  have hu : (Nat.primeCounting ⌊a⌋₊:ℝ) ≤ 10001/10000 * (a/Real.log W) := by
    refine hU.trans (mul_le_mul_of_nonneg_left ?_ (by norm_num))
    exact div_le_div_of_nonneg_left ha0.le hw1 (Real.log_le_log hw0 ha)
  have hq := div_le_div_of_nonneg_right ha' hw1.le
  rw [add_div] at hlow
  rw [mul_div_assoc] at hq
  linarith only [hlow,hu,hq,div_pos hw0 hw1]


theorem log_barrier {M x t : ℕ} (hm : 1 < M) (ht : 0 < t)
    (hu : Real.log t < 2/5 * Real.log M)
    (hc : 999/1000 * (((M:ℝ)/t) / Real.log ((M:ℝ)/t)) ≤ (block M x t ∅).card) :
    999/1000 * M * barrier M t ∅ ≤
      (t:ℝ) * (Real.log M)^3 * (block M x t ∅).card := by
  have hm' : (1:ℝ) < M := by exact_mod_cast hm
  have hm0 := zero_lt_one.trans hm'
  have ht0 : (0:ℝ) < t := Nat.cast_pos.mpr ht
  have hl := Real.log_pos hm'
  have hd : 0 < Real.log M - Real.log t := by linarith
  rw [Real.log_div hm0.ne' ht0.ne', ← mul_div_assoc, div_le_iff₀ hd] at hc
  have hh := mul_le_mul_of_nonneg_left hc ht0.le
  have hit : (t:ℝ) * (999/1000 * ((M:ℝ)/t)) = 999/1000 * M := by field_simp
  rw [hit] at hh
  have he := mul_le_mul_of_nonneg_right hh
    (show 0 ≤ (Real.log M)^2 + Real.log M * Real.log t from
      add_nonneg (sq_nonneg _) (mul_nonneg hl.le (Real.log_natCast_nonneg t)))
  apply le_trans (mul_le_mul_of_nonneg_left (barrier_empty M t) (by positivity))
  apply he.trans
  have hnn := mul_nonneg (mul_nonneg (mul_nonneg ht0.le
    (Nat.cast_nonneg (α := ℝ) (block M x t ∅).card)) hl.le) (sq_nonneg (Real.log t))
  linarith only [hnn]

theorem empty_bound :
    ∀ᶠ M : ℕ in atTop, ∀ x ≤ M, ∀ t : ℕ, 0 < t →
      999/1000 * M * barrier M t ∅ ≤
        (t:ℝ) * (Real.log M)^3 * (block M x t ∅).card := by
  obtain ⟨A,hA⟩ := eventually_atTop.mp window
  have hw := (tendsto_rpow_atTop (by norm_num : (0:ℝ)<3/5)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop 1, hw.eventually (eventually_ge_atTop A)]
    with M hm hMA x hx t ht
  have hm0 : (0:ℝ) < M := Nat.cast_pos.mpr (by omega)
  have ht0 : (0:ℝ) < t := Nat.cast_pos.mpr ht
  have hl := Real.log_natCast_nonneg M
  by_cases hu : Real.log t < 2/5 * Real.log M
  · apply log_barrier hm ht hu
    let W := (M:ℝ)/t
    let a := ((x:ℝ)+M)/t
    have hW : (M:ℝ) ^ (3/5:ℝ) ≤ W := by
      apply (Real.log_le_log_iff (Real.rpow_pos_of_pos hm0 _) (div_pos hm0 ht0)).mp
      rw [Real.log_rpow hm0, Real.log_div hm0.ne' ht0.ne']
      linarith
    have ha : W ≤ a :=
      div_le_div_of_nonneg_right (le_add_of_nonneg_left (Nat.cast_nonneg x)) ht0.le
    have ha' : a ≤ 2*W := by
      unfold a W
      rw [← mul_div_assoc]
      exact div_le_div_of_nonneg_right (by linarith [show (x:ℝ) ≤ M by exact_mod_cast hx]) ht0.le
    have hMA' : A ≤ (M:ℝ) ^ (3/5:ℝ) := hMA
    exact (hA W (hMA'.trans hW) a ha ha').trans
      (first_count ht rfl (by dsimp [a,W]; ring) (hW.trans ha))
  · have hh : barrier M t ∅ ≤ 0 :=
      barrier_nonpos M (by simp) (le_of_not_gt hu)
    exact le_trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) hh) (by positivity)

#print axioms window
#print axioms log_barrier
#print axioms empty_bound
end Erdos688.Tuple
