import HarmonyLimit

/-!
# De un margen de pérdida al exponente

Versión del argumento de FirstBands que recibe directamente la pérdida
en toda la franja. Esto evita el factor inverso de la primera opción.
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology

theorem loss_holes {u z v ρ c h : ℝ} (hs : Span u z v) (hc : 0 < c) (hcu : c ≤ u)
    (ht : LossMargin u v ρ) (hh : h < 1 + ρ - Real.log (1/c)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)*h < ((missing n (band n c 1) a).card : ℝ) := by
  obtain ⟨w, hw₁, hw₂⟩ := exists_between
    (show h + Real.log (1/c) - 1 < ρ by linarith only [hh])
  have hm := tendsto_band_ceil (P:=fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hc (hcu.trans_lt (by linarith only [hs.low,hs.high,hs.top])) le_rfl
  have hm' := hm.eventually_lt_const
    (show Real.log (1/c) < 1 + w - h by linarith only [hw₁])
  filter_upwards [ht w hw₂, hm', eventually_gt_atTop (0:ℕ)] with n hn₁ hn₂ hn a
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have he : (nominal n (band n c 1) : ℝ) < (1 + w - h)*n :=
    (div_lt_iff₀ hn').mp hn₂
  have he' := lost_le (n:=n) (P:=band n c 1) a
    (fun p hp => ((mem_band _ _ _ _).mp hp).2.pos)
  have he'' : (n:ℝ) + (lost n (band n c 1) a:ℝ) ≤
      (nominal n (band n c 1):ℝ) + ((missing n (band n c 1) a).card:ℝ) := by
    exact_mod_cast he'
  have hl := waste_mono (band_inside hn hcu
    (show v ≤ 1 by linarith only [hs.top])) hn₁ a
  linarith only [he'', he, hl]

theorem loss_exclude {u z v ρ c : ℝ} (hs : Span u z v) (hc : cut ρ < c)
    (hcu : c ≤ u) (ht : LossMargin u v ρ) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c := by
  have hpos : 0 < c := (Real.exp_pos _).trans hc
  have he := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at he
  have hh : 0 < 1 + ρ - Real.log (1/c) := by
    rw [Real.log_div one_ne_zero hpos.ne',Real.log_one]
    linarith only [he]
  filter_upwards [loss_holes hs hpos hcu ht hh] with n hn
  rintro ⟨a,ha⟩
  have h := hn a
  rw [MenuBound.missing_empty ha, card_empty, Nat.cast_zero, mul_zero] at h
  exact lt_irrefl _ h

theorem loss_upper {u z v ρ : ℝ} (hs : Span u z v) (hcut : cut ρ < u)
    (ht : LossMargin u v ρ) : limsup epsilonFunction atTop ≤ cut ρ := by
  by_contra! h
  obtain ⟨c,hc,hlt⟩ := exists_between (lt_min hcut h)
  obtain ⟨hcu,hcc⟩ := lt_min_iff.mp hlt
  have he : ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ c := by
    filter_upwards [eventually_ge_atTop (1:ℕ), loss_exclude hs hc hcu.le ht]
      with n hn hn'
    exact sup_le_of_no_cover hn ((Real.exp_pos _).trans hc).le hn'
  apply hcc.not_ge
  refine limsup_le_of_le ?_ he
  refine ⟨0,fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1:ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_,hn,hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

#print axioms loss_holes
#print axioms loss_exclude
#print axioms loss_upper
end Erdos688.Harmony
