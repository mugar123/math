import MenuLoss

/-!
# De una familia de listas al límite superior del exponente

Además de impedir una cobertura, el argumento conserva el número de
huecos. La banda de la conclusión va desde n^c hasta n.
-/
namespace Erdos688.MenuBound
open Finset Bands Filter Topology Redundancy

noncomputable def gain (d : ℝ) := s^2/2 - 1/d
noncomputable def threshold (d : ℝ) := Real.exp (-1 - gain d)

/-- Incluso sin suponer cobertura, los huecos superan cualquier fracción
fija menor que 1 + gain d − log(1/c). -/
theorem holes_eventually {d c h : ℝ} (hd : 0 < d) (hc : 0 < c) (hu : c ≤ u)
    (hh : h < 1 + gain d - Real.log (1/c)) :
    ∀ᶠ n : ℕ in atTop, Lists n d →
      ∀ a : ℕ → ℕ, (n:ℝ)*h < ((missing n (band n c 1) a).card : ℝ) := by
  obtain ⟨w, hw₁, hw₂⟩ := exists_between
    (show h + Real.log (1/c) - 1 < gain d by linarith only [hh])
  have ht := tendsto_band_ceil (P:=fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hc
    (hu.trans_lt (by norm_num [u])) le_rfl
  have ht' := ht.eventually_lt_const
    (show Real.log (1/c) < 1 + w - h by linarith only [hw₁])
  filter_upwards [extended_loss_eventually hd hw₂ hu, ht', eventually_gt_atTop (0:ℕ)]
    with n he hn₁ hn hl a
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hn₂ : (nominal n (band n c 1) : ℝ) < (1+w-h)*n :=
    (div_lt_iff₀ hn').mp hn₁
  have he' := lost_le (n:=n) (P:=band n c 1) a
    (fun p hp => ((mem_band _ _ _ _).mp hp).2.pos)
  have he'' : (n:ℝ) + (lost n (band n c 1) a:ℝ) ≤
      (nominal n (band n c 1):ℝ) + ((missing n (band n c 1) a).card:ℝ) := by
    exact_mod_cast he'
  linarith only [he'', hn₂, he hl a]

theorem no_cover_eventually {d c : ℝ} (hd : 0 < d) (hc : threshold d < c)
    (hu : c ≤ u) :
    ∀ᶠ n : ℕ in atTop, Lists n d → ¬ Erdos688Prop n c := by
  have hc' : 0 < c := (Real.exp_pos _).trans hc
  have he := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at he
  have hh : 0 < 1 + gain d - Real.log (1/c) := by
    rw [Real.log_div one_ne_zero hc'.ne',Real.log_one]
    linarith only [he]
  filter_upwards [holes_eventually hd hc' hu hh] with n hn hl
  rintro ⟨a,ha⟩
  have h := hn hl a
  rw [missing_empty ha, card_empty, Nat.cast_zero, mul_zero] at h
  exact lt_irrefl _ h

theorem sup_eventually {d c : ℝ} (hd : 0 < d) (hc : threshold d < c) (hu : c ≤ u)
    (hl : ∀ᶠ n : ℕ in atTop, Lists n d) :
    ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ c := by
  filter_upwards [eventually_ge_atTop (1:ℕ), no_cover_eventually hd hc hu, hl]
    with n hn h h'
  exact sup_le_of_no_cover hn ((Real.exp_pos _).trans hc).le (h h')

/-- La existencia eventual de listas verifica toda la conclusión asintótica
si la ganancia deja el umbral por debajo del extremo inferior de la banda. -/
theorem limsup_le_threshold {d : ℝ} (hd : 0 < d) (hu : threshold d < u)
    (hl : ∀ᶠ n : ℕ in atTop, Lists n d) :
    limsup epsilonFunction atTop ≤ threshold d := by
  by_contra! h
  obtain ⟨c,hc,hlt⟩ := exists_between (lt_min hu h)
  obtain ⟨hcu,hcc⟩ := lt_min_iff.mp hlt
  apply hcc.not_ge
  refine limsup_le_of_le ?_ (sup_eventually hd hc hcu.le hl)
  refine ⟨0,fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1:ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_,hn,hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

#print axioms holes_eventually
#print axioms no_cover_eventually
#print axioms sup_eventually
#print axioms limsup_le_threshold

end Erdos688.MenuBound
