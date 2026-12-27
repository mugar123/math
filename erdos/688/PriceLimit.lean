import PriceFamily

/-!
# Paso del margen de recuperación a la cota superior del exponente

El margen puede alcanzarse solo en el límite inferior. La cobertura se
descarta para cada corte fijo en el intervalo abierto apropiado. Se usa
la capacidad nominal de toda la banda en la estimación de los huecos.
-/

namespace Erdos688.Price
open Finset Bands Redundancy Filter Topology

def Margin (u ρ : ℝ) : Prop :=
  ∀ w < ρ, ∀ᶠ n : ℕ in atTop, Tested n u w

noncomputable def targetCut (ρ : ℝ) : ℝ := Real.exp (-1 - 25*ρ/39)

theorem holes_eventually {u ρ c h : ℝ} (hu : u < 1) (hc : 0 < c) (hcu : c ≤ u)
    (ht : Margin u ρ) (hh : h < 1 + 25*ρ/39 - Real.log (1/c)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)*h < ((missing n (band n c 1) a).card : ℝ) := by
  obtain ⟨w, hw₁, hw₂⟩ := exists_between
    (show (39:ℝ)/25 * (h + Real.log (1/c) - 1) < ρ by linarith only [hh])
  have hm := tendsto_band_ceil (P:=fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hc (hcu.trans_lt hu) le_rfl
  have hm' := hm.eventually_lt_const
    (show Real.log (1/c) < 1 + 25*w/39 - h by linarith only [hw₁])
  filter_upwards [ht w hw₂, hm', eventually_gt_atTop (0:ℕ)] with n hn₁ hn₂ hn a
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have he : (nominal n (band n c 1) : ℝ) < (1 + 25*w/39 - h)*n :=
    (div_lt_iff₀ hn').mp hn₂
  have he' := lost_le (n:=n) (P:=band n c 1) a
    (fun p hp => ((mem_band _ _ _ _).mp hp).2.pos)
  have he'' : (n:ℝ) + (lost n (band n c 1) a:ℝ) ≤
      (nominal n (band n c 1):ℝ) + ((missing n (band n c 1) a).card:ℝ) := by
    exact_mod_cast he'
  linarith only [he'', he, tested_loss hn hcu hn₁ a]

theorem exclude_eventually {u ρ c : ℝ} (hu : u < 1) (hc : targetCut ρ < c)
    (hcu : c ≤ u) (ht : Margin u ρ) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c := by
  have hpos : 0 < c := (Real.exp_pos _).trans hc
  have he := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at he
  have hh : 0 < 1 + 25*ρ/39 - Real.log (1/c) := by
    rw [Real.log_div one_ne_zero hpos.ne',Real.log_one]
    linarith only [he]
  filter_upwards [holes_eventually hu hpos hcu ht hh] with n hn
  rintro ⟨a,ha⟩
  have h := hn a
  rw [MenuBound.missing_empty ha, card_empty, Nat.cast_zero, mul_zero] at h
  exact lt_irrefl _ h

theorem upper_limit {u ρ : ℝ} (hu : u < 1) (hcut : targetCut ρ < u)
    (ht : Margin u ρ) : limsup epsilonFunction atTop ≤ targetCut ρ := by
  by_contra! h
  obtain ⟨c,hc,hlt⟩ := exists_between (lt_min hcut h)
  obtain ⟨hcu,hcc⟩ := lt_min_iff.mp hlt
  have he : ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ c := by
    filter_upwards [eventually_ge_atTop (1:ℕ), exclude_eventually hu hc hcu.le ht]
      with n hn hn'
    exact sup_le_of_no_cover hn ((Real.exp_pos _).trans hc).le hn'
  apply hcc.not_ge
  refine limsup_le_of_le ?_ he
  refine ⟨0,fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1:ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_,hn,hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

#print axioms holes_eventually
#print axioms exclude_eventually
#print axioms upper_limit
end Erdos688.Price
