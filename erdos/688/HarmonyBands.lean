import HarmonyPick

/-!
# Tres franjas de masas límite s, s y 2s

Los centros de los intervalos no dependen de n. La igualdad de masas se
exige solo en el límite. Las cotas auxiliares absorben los redondeos.
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology

structure Balanced (u j z v : ℝ) : Prop where
  lower : Span u j z
  total : Span u z v
  equal : ratio u j z = 1
  twice : ratio u z v = 1

noncomputable def target (u z v : ℝ) : ℝ :=
  Real.log (z/u) * Real.log (v/z)

noncomputable def mass (n : ℕ) (u z v : ℝ) : ℝ :=
  weight (band n u z) * weight (band n z v)

noncomputable def edge (n : ℕ) (u z v : ℝ) : ℝ :=
  ((band n u z).card:ℝ) * (band n z v).card / n

noncomputable def low (n : ℕ) (u j z v : ℝ) : ℝ :=
  mass n u z v - edge n u z v -
    (3*(toll n (band n u j) (band n j z) 1 / n) +
        toll n (band n u z) (band n z v) 1 / n) / 2

noncomputable def high (n : ℕ) (u z v : ℝ) : ℝ :=
  mass n u z v + edge n u z v

theorem mass_limit {u z v : ℝ} (h : Span u z v) :
    Tendsto (fun n : ℕ => mass n u z v) atTop (𝓝 (target u z v)) :=
  (tendsto_band_mass h.pos h.low).mul (tendsto_band_mass (h.pos.trans h.low) h.high)

theorem edge_limit {u z v : ℝ} (h : Span u z v) :
    Tendsto (fun n : ℕ => edge n u z v) atTop (𝓝 0) := by
  refine Tendsto.squeeze' tendsto_const_nhds small_card_sq
    (Eventually.of_forall fun n => by unfold edge; positivity) ?_
  filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
  have he : ((band n u z).card:ℝ) ≤ (band n 0 (1/2)).card :=
    Nat.cast_le.mpr (card_le_card (band_inside hn h.pos.le (h.high.le.trans h.top)))
  have ht : ((band n z v).card:ℝ) ≤ (band n 0 (1/2)).card :=
    Nat.cast_le.mpr (card_le_card (band_inside hn (h.pos.trans h.low).le h.top))
  unfold edge
  rw [sq]
  exact div_le_div_of_nonneg_right
    (mul_le_mul he ht (Nat.cast_nonneg _) (Nat.cast_nonneg _)) (Nat.cast_nonneg _)

theorem low_limit {u j z v : ℝ} (h : Balanced u j z v) :
    Tendsto (fun n : ℕ => low n u j z v) atTop (𝓝 (target u z v)) := by
  have h₁ := toll_limit h.lower
  have h₂ := toll_limit h.total
  rw [h.equal] at h₁
  rw [h.twice] at h₂
  have hl := ((mass_limit h.total).sub (edge_limit h.total)).sub
    (((h₁.const_mul 3).add h₂).div_const 2)
  simpa only [low, mul_zero, add_zero, zero_div, sub_zero] using hl

theorem high_limit {u z v : ℝ} (h : Span u z v) :
    Tendsto (fun n : ℕ => high n u z v) atTop (𝓝 (target u z v)) := by
  simpa only [high, add_zero] using (mass_limit h).add (edge_limit h)

#print axioms mass_limit
#print axioms edge_limit
#print axioms low_limit
#print axioms high_limit
end Erdos688.Harmony
