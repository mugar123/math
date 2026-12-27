import FirstFinite
import OverlapLimit

/-!
# Dos franjas fijas y la pérdida de redondeo

Se toma la razón de masas en el límite. Las masas finitas no tienen
por qué guardar la misma proporción. Se admite el extremo superior 1/2.
-/
namespace Erdos688.First
open Finset Sync Bands Redundancy Filter Topology

structure Span (u a v : ℝ) : Prop where
  pos : 0 < u
  low : u < a
  high : a < v
  top : v ≤ 1/2

noncomputable def ratio (u a v : ℝ) : ℝ :=
  Real.log (v/a) / Real.log (a/u)

theorem ratio_pos {u a v : ℝ} (h : Span u a v) : 0 < ratio u a v :=
  div_pos (Real.log_pos ((one_lt_div (h.pos.trans h.low)).mpr h.high))
    (Real.log_pos ((one_lt_div h.pos).mpr h.low))

theorem prime_mem (n : ℕ) (u v : ℝ) : ∀ p ∈ band n u v, p.Prime :=
  fun _ hp => ((mem_band ..).mp hp).2

theorem separate (n : ℕ) (u a v : ℝ) :
    Disjoint (band n u a) (band n a v) := by
  refine disjoint_left.mpr fun p hp hq => ?_
  exact ((mem_band ..).mp hq).1.1.not_ge ((mem_band ..).mp hp).1.2

theorem append_bands {n : ℕ} (hn : 1 ≤ n) {u a v : ℝ} (h : Span u a v) :
    band n u a ∪ band n a v = band n u v := by
  apply Subset.antisymm
  · exact union_subset (band_inside hn le_rfl h.high.le) (band_inside hn h.low.le le_rfl)
  intro p hp
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  rcases le_or_gt (p:ℝ) ((n:ℝ)^a) with hpa|hpa
  · exact mem_union_left _ ((mem_band ..).mpr ⟨⟨hl,hpa⟩,hp'⟩)
  · exact mem_union_right _ ((mem_band ..).mpr ⟨⟨hpa,hu⟩,hp'⟩)

theorem mass_gap {u a v : ℝ} (h : Span u a v) :
    Tendsto (fun n : ℕ => weight (band n a v) - ratio u a v * weight (band n u a))
      atTop (𝓝 0) := by
  have he := (tendsto_band_mass (h.pos.trans h.low) h.high).sub
    ((tendsto_band_mass h.pos h.low).const_mul (ratio u a v))
  have hz : ratio u a v * Real.log (a / u) = Real.log (v/a) :=
    div_mul_cancel₀ _ (Real.log_pos ((one_lt_div h.pos).mpr h.low)).ne'
  rw [hz, sub_self] at he
  exact he

theorem toll_limit {u a v : ℝ} (h : Span u a v) :
    Tendsto (fun n : ℕ => toll n (band n u a) (band n a v) (ratio u a v) / n)
      atTop (𝓝 0) := by
  let r := ratio u a v
  have hr : 0 < r := ratio_pos h
  have hub := ((mass_gap h).pow 2).add (small_card_sq.const_mul ((1+r)^2))
  rw [show (0:ℝ)^2=0 by norm_num, mul_zero, add_zero] at hub
  refine Tendsto.squeeze' tendsto_const_nhds hub
    (Eventually.of_forall fun n => div_nonneg (toll_nonneg ..) (Nat.cast_nonneg _)) ?_
  filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
  have hn' : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n from hn)
  have ht : ((band n a v).card:ℝ) ≤ (band n 0 (1/2)).card :=
    Nat.cast_le.mpr (card_le_card (band_inside hn (h.pos.trans h.low).le h.top))
  have ha : ((band n u a).card:ℝ) ≤ (band n 0 (1/2)).card :=
    Nat.cast_le.mpr (card_le_card (band_inside hn h.pos.le (h.high.le.trans h.top)))
  have he : ((band n a v).card:ℝ) + r*(band n u a).card ≤
      (1+r)*(band n 0 (1/2)).card := by
    linarith only [ht, mul_le_mul_of_nonneg_left ha hr.le]
  have hs := pow_le_pow_left₀ (by positivity) he 2
  rw [mul_pow] at hs
  unfold toll
  rw [add_div, mul_div_cancel_left₀ _ hn'.ne', ← mul_div_assoc]
  exact add_le_add le_rfl (div_le_div_of_nonneg_right hs hn'.le)

#print axioms ratio_pos
#print axioms prime_mem
#print axioms separate
#print axioms append_bands
#print axioms mass_gap
#print axioms toll_limit
end Erdos688.First
