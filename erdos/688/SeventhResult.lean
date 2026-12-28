import SeventhLoss
import MenuLoss
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Erdős 688 · La séptima parte bastaría para 0,35999

Cubes es el único supuesto pendiente. Todas las cotas numéricas se verifican
con fracciones, series positivas y estimaciones de sumas sobre primos.
La conclusión sobre los huecos es uniforme en las clases.
-/

namespace Erdos688.Seventh
open Finset Filter Bands Redundancy

private theorem left_log : (10536050:ℝ)/100000000 < Real.log ((2/5)/(9/25)) := by
  rw [show (2:ℝ)/5/(9/25) = 1+1/9 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 1/9)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (range 3) (fun k _ => by positivity))
  norm_num [sum_range_succ]

private theorem right_log : (8961214:ℝ)/100000000 < Real.log ((7/16)/(2/5)) := by
  rw [show (7:ℝ)/16/(2/5) = 1+3/32 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 3/32)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (range 3) (fun k _ => by positivity))
  norm_num [sum_range_succ]

private theorem tail_log :
    Real.log ((1-2/5)/(1-7/16)) < (6453853:ℝ)/100000000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < (1-2/5)/(1-7/16))).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 6)
  norm_num [sum_range_succ,Nat.factorial]

private theorem cap_log :
    Real.log (1/(35999/100000)) < (102167904:ℝ)/100000000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 1/(35999/100000))).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 14)
  norm_num [sum_range_succ,Nat.factorial]

theorem gain_lower :
    ∀ᶠ n : ℕ in atTop, (2168530:ℝ)/100000000 < gain n := by
  have ha := (tendsto_band_mass (u:=9/25) (v:=2/5) (by norm_num) (by norm_num)).eventually_const_lt left_log
  have hb := (tendsto_band_mass (u:=2/5) (v:=7/16) (by norm_num) (by norm_num)).eventually_const_lt right_log
  have hc := kernel_eventually (u:=2/5) (v:=7/16)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num : (0:ℝ) < 1/100000000)
  filter_upwards [ha,hb,hc] with n hl hr hk
  unfold gain cap
  linarith only [hl,hr,hk,tail_log]

/-- Una consecuencia estricta para todas las elecciones, no solo para coberturas. -/
theorem holes (h : Cubes) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)*(6/1000000) < ((missing n (band n (35999/100000) 1) a).card : ℝ) := by
  let c : ℝ := 35999/100000
  have hm := tendsto_band_ceil (P:=fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _)
    (by norm_num [c]) (by norm_num [c]) le_rfl
  filter_upwards [eventually_gt_atTop (0:ℕ), gain_lower, hm.eventually_lt_const cap_log,
    loss_for_cut (by norm_num [c] : c ≤ 9/25) h] with n hn hg hcap hl a
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  have hs : (nominal n (band n c 1) : ℝ) < 102167904/100000000 * n :=
    (div_lt_iff₀ hn').mp hcap
  have hw : (n:ℝ) * (2168530/100000000) < (lost n (band n c 1) a : ℝ) :=
    (mul_lt_mul_of_pos_left hg hn').trans_le (hl a)
  have he : (n:ℝ) + (lost n (band n c 1) a : ℝ) ≤
      (nominal n (band n c 1) : ℝ) + ((missing n (band n c 1) a).card : ℝ) := by
    exact_mod_cast lost_le (n:=n) (P:=band n c 1) a
      (fun p hp => ((mem_band _ _ _ _).mp hp).2.pos)
  change (n:ℝ)*(6/1000000) < ((missing n (band n c 1) a).card : ℝ)
  linarith only [hn',hs,hw,he]

theorem exclude (h : Cubes) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n (35999/100000) := by
  filter_upwards [holes h] with n hn
  rintro ⟨a,ha⟩
  have he := hn a
  rw [MenuBound.missing_empty ha, card_empty, Nat.cast_zero] at he
  exact he.not_ge (by positivity)

/-- La hipótesis de densidad de una sola copia sigue abierta. -/
theorem limit (h : Cubes) :
    limsup epsilonFunction atTop ≤ (35999:ℝ)/100000 := by
  have he : ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ (35999:ℝ)/100000 := by
    filter_upwards [eventually_ge_atTop (1:ℕ), exclude h] with n hn hu
    exact sup_le_of_no_cover hn (by norm_num) hu
  refine limsup_le_of_le ?_ he
  refine ⟨0,fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1:ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_,hn,hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

#print axioms gain_lower
#print axioms holes
#print axioms exclude
#print axioms limit
end Erdos688.Seventh
