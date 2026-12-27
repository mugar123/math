import MixScale

/-!
# Cota numérica del coste de los huecos

Si L es una cota para las ternas y L ≥ n, el criterio usa la escala
n² |S|³ / (L P³). Se usa una constante pequeña para evitar emplear
estimaciones precisas de los momentos a tamaños finitos.
-/

namespace Erdos688.Mix
open Finset Sync

theorem cube_scale {n L : ℝ} (hn : 0 < n) (hl : n ≤ L) :
    4 * (8 / n) * L + 8 ≤ 40 * L / n := by
  field_simp
  linarith

theorem cost_scale {n h : ℕ} {S T : Finset ℕ} {P H L : ℝ}
    (hn : 0 < (n:ℝ)) (hp : 0 < P) (hs : 0 < (S.card:ℝ)) (ht : weight T ≤ 1)
    (htn : (T.card:ℝ)^2 ≤ n) (hl : (n:ℝ) ≤ L)
    (hh : (h:ℝ) ≤ H) (hu : H ≤ n)
    (hc : 20000000000 * H * P^3 * L ≤ (n:ℝ)^2 * (S.card:ℝ)^3) :
    trimmedCost n h T (8 / n) L H < ((S.card:ℝ)/(80*P))^3 := by
  have hL : 0 < L := hn.trans_le hl
  have hH := (Nat.cast_nonneg _).trans hh
  have hw : 8 / (n:ℝ) * (h + H) ≤ 16 * H / n := by
    calc
      _ ≤ 8 / (n:ℝ) * (H + H) := mul_le_mul_of_nonneg_left (add_le_add hh le_rfl) (by positivity)
      _ = _ := by ring
  have hw' : 16 * H / n ≤ 16 := by
    rw [div_le_iff₀ hn]
    exact mul_le_mul_of_nonneg_left hu (by norm_num)
  have hy : 8 / (n:ℝ) * (n * weight T^2 + (T.card:ℝ)^2) + 8 / n * (h + H) ≤ 32 :=
    (add_le_add (side_cost hn ht htn) (hw.trans hw')).trans (by norm_num)
  unfold trimmedCost
  calc
    _ ≤ 40 * L / n * 32 * (16 * H / n) :=
      mul_le_mul (mul_le_mul (cube_scale hn hl) hy (by positivity) (by positivity))
        hw (by positivity) (by positivity)
    _ < _ := by
      have hm : 0 < (n:ℝ)^2 * (S.card:ℝ)^3 := by positivity
      field_simp
      linarith only [hm, hc]

theorem power_scale {n h : ℕ} {S T : Finset ℕ} {P H : ℝ}
    (hn : 0 < (n:ℝ)) (hp : 0 < P) (ht : weight T ≤ 1)
    (htn : (T.card:ℝ)^2 ≤ n) (hl : (n:ℝ) ≤ (S.card:ℝ)^3)
    (hh : (h:ℝ) ≤ H) (hu : H ≤ n)
    (hc : 20000000000 * H * P^3 ≤ (n:ℝ)^2) :
    cost n h S T (8 / n) H < ((S.card:ℝ)/(80*P))^3 := by
  have hs : 0 < (S.card:ℝ) := by
    by_contra! h
    have hz := le_antisymm h (Nat.cast_nonneg S.card)
    rw [hz, zero_pow (by decide : 3 ≠ 0)] at hl
    exact hn.not_ge hl
  exact cost_scale hn hp hs ht htn hl hh hu (mul_le_mul_of_nonneg_right hc (by positivity))

#print axioms cube_scale
#print axioms cost_scale
#print axioms power_scale

end Erdos688.Mix
