import HarmonyFrame

/-!
# Equivalencia de la brecha armónica y un margen de pérdida

La comparación cuantitativa directa convierte el déficit ρ en pérdida
al menos 2ρ/5, en el sentido de límites inferiores. En sentido inverso
basta el coste por ocupar la primera posición de cada cruce.
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology

def Margin (u j z v ρ : ℝ) : Prop :=
  ∀ w < ρ, ∀ᶠ n : ℕ in atTop,
    Ceiling n (band n u j) (band n j z) (band n z v) (n*(target u z v - w))

theorem margin_to_loss {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : Margin u j z v ρ) : LossMargin u v (2*ρ/5) := by
  intro d hd
  obtain ⟨w,hdw,hw⟩ := exists_between (show 5/2*d < ρ by linarith only [hd])
  have he := (low_limit h).eventually_const_lt
    (show target u z v - w + 5/2*d < target u z v by linarith only [hdw])
  filter_upwards [ht w hw, he, eventually_ge_atTop (1:ℕ)] with n hc he hn
  intro a
  have hv := (ceiling_iff (fun p hp => (prime_mem n z v p hp).pos)
    (separate_top hn h)).mp hc a
  linarith only [hv, lower_estimate hn h a, mul_le_mul_of_nonneg_left he.le
    (Nat.cast_nonneg (α:=ℝ) n)]

theorem first_to_margin {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : FirstMargin u z v ρ) : Margin u j z v ρ := by
  intro d hd
  obtain ⟨w,hdw,hw⟩ := exists_between hd
  have he := (high_limit h.total).eventually_lt_const
    (show target u z v < target u z v - d + w by linarith only [hdw])
  filter_upwards [ht w hw, he, eventually_ge_atTop (1:ℕ)] with n hc he hn
  intro a _
  have hf := (all_iff_cheapest (fun p hp => (prime_mem n z v p hp).pos)
    (separate n u z v)).mpr hc a
  linarith only [hf, upper_estimate hn h a, mul_le_mul_of_nonneg_left he.le
    (Nat.cast_nonneg (α:=ℝ) n)]

theorem loss_to_margin {u j z v ρ : ℝ} (h : Balanced u j z v)
    (ht : LossMargin u v ρ) : Margin u j z v (ρ/3) := by
  have he := loss_margin_back h.total ht
  rw [h.twice, show scale 1 * ρ = ρ/3 by norm_num [scale, factor]; ring] at he
  exact first_to_margin h he

theorem positive_iff {u j z v : ℝ} (h : Balanced u j z v) :
    (∃ ρ > 0, Margin u j z v ρ) ↔ (∃ ρ > 0, LossMargin u v ρ) := by
  constructor
  · rintro ⟨ρ,hρ,ht⟩
    exact ⟨_, by positivity, margin_to_loss h ht⟩
  rintro ⟨ρ,hρ,ht⟩
  exact ⟨_, by positivity, loss_to_margin h ht⟩

#print axioms margin_to_loss
#print axioms first_to_margin
#print axioms loss_to_margin
#print axioms positive_iff
end Erdos688.Harmony
