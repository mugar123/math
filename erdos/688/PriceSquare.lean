import PricePoint

/-!
# El cuadrado de la diferencia entre b+1 y d-1

En grados verdaderos a partir de cuatro se conserva este cuadrado.
La corrección en el grado candidato tres cubre el único término
constante negativo, que se da cuando d=5.
-/

namespace Erdos688.Price
open Finset Window Sync Redundancy Recover
open Energy (degree)

noncomputable def squarePart (d b : ℕ) : ℝ :=
  (d : ℝ)*((b : ℝ)+1-((d : ℝ)-1))^2/(((d : ℝ)-1)^2*((b : ℝ)+1))

noncomputable def offset (d : ℕ) : ℝ :=
  1/((d : ℝ)-1) + 3*((d : ℝ)-1)/50 - 1/2

theorem square_nonneg {d : ℕ} (b : ℕ) (hd : 4 ≤ d) : 0 ≤ squarePart d b := by
  have hh : (1 : ℝ) < d := by exact_mod_cast (show 1 < d by omega)
  unfold squarePart
  positivity

theorem slack_square {d : ℕ} (b : ℕ) (hd : 4 ≤ d) :
    slack d b 0 = squarePart d b + offset d + adjust b - d*chip b := by
  have hh : (1 : ℝ) < d := by exact_mod_cast (show 1 < d by omega)
  have he : 0 < (d : ℝ)-1 := sub_pos.mpr hh
  have ht : tilt d = (d : ℝ)/((d : ℝ)-1)^2 := by
    rw [tilt, slope, ite_eq_right (show ¬d < 2 by omega), ite_eq_right (show ¬d ≤ 3 by omega)]
    field_simp
    ring
  rw [slack_expand b (show 2 ≤ d by omega), ht, squarePart, offset]
  field_simp
  ring

theorem offset_nonneg {d : ℕ} (hd : 6 ≤ d) : 0 ≤ offset d := by
  have hh : (6 : ℝ) ≤ d := by exact_mod_cast hd
  have he : 0 < (d : ℝ)-1 := by linarith only [hh]
  unfold offset
  field_simp
  nlinarith only [hh, sq_nonneg ((d : ℝ)-6)]

theorem square_two {d : ℕ} (hd : 5 ≤ d) : (d : ℝ)/48 ≤ squarePart d 2 := by
  have hh : (5 : ℝ) ≤ d := by exact_mod_cast hd
  have he : 0 < (d : ℝ)-1 := by linarith only [hh]
  have hm : (1 : ℝ)/48 ≤ ((2 : ℝ)+1-((d : ℝ)-1))^2/(((d : ℝ)-1)^2*(2+1)) := by
    field_simp
    nlinarith only [hh, sq_nonneg ((d : ℝ)-5)]
  unfold squarePart
  push_cast
  simpa only [← mul_div_assoc, mul_one] using
    mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg (α := ℝ) d)

theorem square_five {b : ℕ} (hb : b ≠ 3) : 1/16 ≤ squarePart 5 b := by
  by_cases hu : b ≤ 3
  · interval_cases b <;> first | contradiction | norm_num [squarePart]
  have hh : (4 : ℝ) ≤ b := by exact_mod_cast (show 4 ≤ b by omega)
  unfold squarePart
  push_cast
  field_simp
  nlinarith only [hh, sq_nonneg ((b : ℝ)-4)]

theorem slack_late {d : ℕ} (b : ℕ) (hd : 4 ≤ d) : 0 ≤ slack d b 0 := by
  rw [slack_square b hd]
  have ha : 0 ≤ adjust b := by unfold adjust; split <;> norm_num
  have hc : chip b ≤ 1/300 := by unfold chip; split <;> norm_num
  have hs := square_nonneg b hd
  by_cases h : d = 4
  · subst d
    have hu : offset 4 = 1/75 := by norm_num [offset]
    push_cast
    linarith only [ha, hc, hs, hu]
  by_cases he : d = 5
  · subst d
    have hu : offset 5 = -1/100 := by norm_num [offset]
    by_cases h3 : b = 3
    · subst b; norm_num [squarePart, offset, adjust, chip]
    push_cast
    linarith only [ha, hc, hu, square_five h3]
  have ht := offset_nonneg (show 6 ≤ d by omega)
  by_cases h2 : b = 2
  · subst b
    rw [chip, ite_eq_left rfl]
    linarith only [ha, ht, square_two (show 5 ≤ d by omega), Nat.cast_nonneg (α := ℝ) d]
  rw [chip, ite_eq_right h2, mul_zero, sub_zero]
  exact add_nonneg (add_nonneg hs ht) ha

/-- La comparación puntual conserva los grados cero y uno. -/
theorem point (d b c : ℕ) (hd : c ≤ d) (hb : c ≤ b) :
    (↑(b-1) : ℝ) - 39/25 * (↑(d-1) : ℝ) ≤
      lead d b c + change d b c + pairDiff d b c/2 := by
  suffices hh : 0 ≤ slack d b c by
    unfold slack at hh
    linarith only [hh]
  by_cases hz : d = 0
  · subst d
    exact (show c = 0 by omega) ▸ slack_zero b
  by_cases h1 : d = 1
  · subst d
    exact slack_one b c hd hb
  have h2 : 2 ≤ d := by omega
  refine le_trans ?_ (slack_mono b c h2)
  by_cases hu : d ≤ 3
  · exact slack_early b h2 hu
  · exact slack_late b (by omega)

#print axioms slack_square
#print axioms slack_late
#print axioms point
end Erdos688.Price
