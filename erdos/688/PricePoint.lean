import PriceWeights

/-!
# El margen puntual de los tres contadores

En un entero, d y b son los grados verdadero y candidato. El tercer
contador c registra las etiquetas que aciertan en ambos a la vez.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def lead (d b c : ℕ) : ℝ :=
  ((d : ℝ)-1)*slope d*(d*((d : ℝ)-2-b)+2*c)

noncomputable def change (d b c : ℕ) : ℝ :=
  ((b : ℝ)-c)*rise b - ((d : ℝ)-c)*rise (b+1)

noncomputable def pairDiff (d b c : ℕ) : ℝ :=
  (d : ℝ)*b-c-((d : ℝ)*d-d)

noncomputable def slack (d b c : ℕ) : ℝ :=
  lead d b c + change d b c + pairDiff d b c/2 +
    39/25 * (↑(d-1) : ℝ) - (↑(b-1) : ℝ)

theorem slack_zero (b : ℕ) : 0 ≤ slack 0 b 0 := by
  have ha : 0 ≤ adjust b := by unfold adjust; split <;> norm_num
  unfold slack lead change pairDiff
  rw [slope, ite_eq_left (show 0 < 2 by decide)]
  simp only [Nat.cast_zero, Nat.zero_sub]
  linarith only [ha, rise_cost b]

theorem slack_one (b c : ℕ) (hc : c ≤ 1) (hb : c ≤ b) : 0 ≤ slack 1 b c := by
  interval_cases c
  · by_cases h : b ≤ 1
    · interval_cases b <;> norm_num [slack, lead, change, pairDiff, rise]
    have ha : 0 ≤ adjust b := by unfold adjust; split <;> norm_num
    have hu : (2 : ℝ) ≤ b := by exact_mod_cast (show 2 ≤ b by omega)
    simp only [slack, lead, change, pairDiff, Nat.cast_zero, Nat.cast_one, Nat.sub_self]
    linarith only [ha, hu, rise_cost b, rise_small (b+1)]
  · by_cases h : b = 1
    · subst b; norm_num [slack, lead, change, pairDiff, rise]
    have hu : (2 : ℝ) ≤ b := by exact_mod_cast (show 2 ≤ b by omega)
    have hm := mul_le_mul_of_nonneg_left (rise_half (show 2 ≤ b by omega))
      (show 0 ≤ (b : ℝ)-1 by linarith only [hu])
    rw [slack, Nat.cast_sub hb, lead, change, pairDiff]
    simp only [Nat.cast_zero, Nat.cast_one, Nat.sub_self]
    linarith only [hm]

theorem slack_mono {d : ℕ} (b c : ℕ) (hd : 2 ≤ d) :
    slack d b 0 ≤ slack d b c := by
  have hi := mul_le_mul_of_nonneg_left (twice_step hd) (Nat.cast_nonneg (α := ℝ) c)
  have hj := mul_le_mul_of_nonneg_left (rise_step b) (Nat.cast_nonneg (α := ℝ) c)
  simp only [slack, lead, change, pairDiff, Nat.cast_zero]
  linarith only [hi, hj]

noncomputable def tilt (d : ℕ) : ℝ :=
  (d : ℝ)/2 - (d : ℝ)*((d : ℝ)-1)*slope d

theorem slack_expand {d : ℕ} (b : ℕ) (hd : 2 ≤ d) :
    slack d b 0 =
      tilt d * ((b : ℝ)+1-((d : ℝ)-1)) + d/((b : ℝ)+1) + 3*(d : ℝ)/50 -
      39/25 + adjust b - d*chip b := by
  unfold slack
  rw [Nat.cast_sub (show 1 ≤ d by omega), Nat.cast_one, lead, change, pairDiff,
    Nat.cast_zero, sub_zero, rise_cost, rise_next, tilt]
  ring

theorem slack_early {d : ℕ} (b : ℕ) (hd : 2 ≤ d) (hu : d ≤ 3) : 0 ≤ slack d b 0 := by
  rw [slack_expand b hd]
  have htilt : tilt d = 1/2 := by interval_cases d <;> norm_num [tilt, slope]
  rw [htilt]
  have ha : 0 ≤ adjust b := by unfold adjust; split <;> norm_num
  have hc : chip b ≤ 1/300 := by unfold chip; split <;> norm_num
  have hy : 0 < (b : ℝ)+1 := by positivity
  interval_cases d
  · have h : (2 : ℝ) ≤ ((b : ℝ)+1)/2+2/((b : ℝ)+1) := by
      field_simp
      linarith only [sq_nonneg ((b : ℝ)-1)]
    norm_num
    linarith only [ha, hc, h]
  · have h : (12 : ℝ)/5 ≤ ((b : ℝ)+1)/2+3/((b : ℝ)+1) := by
      field_simp
      linarith only [sq_nonneg (5*((b : ℝ)+1)-12)]
    norm_num
    linarith only [ha, hc, h]

#print axioms slack_zero
#print axioms slack_one
#print axioms slack_expand
#print axioms slack_early
end Erdos688.Price
