import RowFractionLoss
import MenuLoss

/-!
# Erdős 688 · De la densidad local al exponente

Los huecos se estiman para cada elección. Para el límite superior se
excluyen cortes fijos arbitrariamente próximos por arriba. No se precisa
que el supremo finito admita cobertura.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Redundancy

/-- Conversión de una pérdida asintótica en huecos para un corte fijo. -/
theorem holes_of_margin {c ρ r : ℝ} (hc : 0 < c) (hc1 : c < 1)
    (h : ∀ w < ρ, ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ,
      (n:ℝ) * w < (lost n (band n c 1) z : ℝ))
    (hr : r < 1 + ρ + Real.log c) :
    ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ,
      (n:ℝ) * r < ((missing n (band n c 1) z).card : ℝ) := by
  obtain ⟨w,hw₁,hw₂⟩ := exists_between
    (show r - Real.log c - 1 < ρ by linarith only [hr])
  have hm := tendsto_band_ceil (P := fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hc hc1 le_rfl
  have hlog : Real.log (1/c) < 1 + w - r := by
    rw [one_div,Real.log_inv]
    linarith only [hw₁]
  filter_upwards [eventually_gt_atTop (0:ℕ), hm.eventually_lt_const hlog,
    h w hw₂] with n hn hm' hl z
  have hcap : (nominal n (band n c 1) : ℝ) < (1 + w - r) * n :=
    (div_lt_iff₀ (Nat.cast_pos.mpr hn)).mp hm'
  have he : (n:ℝ) + (lost n (band n c 1) z : ℝ) ≤
      (nominal n (band n c 1) : ℝ) + ((missing n (band n c 1) z).card : ℝ) := by
    exact_mod_cast lost_le (n:=n) (P:=band n c 1) z
      (fun p hp => ((mem_band ..).mp hp).2.pos)
  linarith only [hcap,he,hl z]

/-- La fracción de huecos supera todo número estrictamente inferior
    a 1 + δ log(v/u) + log c para cada corte fijo 0 < c ≤ u. -/
theorem holes {a b u v δ c r : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (huv : u < v) (hv : v ≤ a/(1+a)) (hδ : 0 < δ) (h : δ ≤ density a b)
    (hc : 0 < c) (hcu : c ≤ u) (hr : r < 1 + δ * Real.log (v/u) + Real.log c) :
    ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ,
      (n:ℝ) * r < ((missing n (band n c 1) z).card : ℝ) := by
  have hv1 := hv.trans ((div_le_one (by positivity : 0 < 1+a)).mpr (by linarith))
  refine holes_of_margin hc ((hcu.trans_lt huv).trans_le hv1) ?_ hr
  intro w hw
  exact (loss ha hb (hc.trans_le hcu) huv hv hδ h hw).mono fun _ hl => hl c hcu

theorem exclude_of_holes {c : ℝ}
    (h : ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ,
      (n:ℝ) * 0 < ((missing n (band n c 1) z).card : ℝ)) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c := by
  filter_upwards [h] with n hn
  rintro ⟨z,hz⟩
  have he := hn z
  rw [MenuBound.missing_empty hz,card_empty,Nat.cast_zero,mul_zero] at he
  exact lt_irrefl _ he

theorem exclude {a b u v δ c : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (huv : u < v) (hv : v ≤ a/(1+a)) (hδ : 0 < δ) (h : δ ≤ density a b)
    (hc : Real.exp (-1 - δ * Real.log (v/u)) < c) (hcu : c ≤ u) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c := by
  have hpos := (Real.exp_pos _).trans hc
  have hlog := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at hlog
  have hr : 0 < 1 + δ * Real.log (v/u) + Real.log c := by linarith only [hlog]
  exact exclude_of_holes (holes ha hb huv hv hδ h hpos hcu hr)

theorem limit_of_exclusion {C v : ℝ} (hC : 0 < C) (hv : C < v)
    (h : ∀ c : ℝ, C < c → c < v → ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c) :
    limsup epsilonFunction atTop ≤ C := by
  by_contra! hlt
  obtain ⟨c,hc,hc'⟩ := exists_between (lt_min hv hlt)
  obtain ⟨hcv,hcl⟩ := lt_min_iff.mp hc'
  have he : ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ c := by
    filter_upwards [eventually_ge_atTop (1:ℕ), h c hc hcv] with n hn hno
    exact sup_le_of_no_cover hn (hC.trans hc).le hno
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1:ℕ)).mono fun _ hn => sup_nonneg hn
  exact hcl.not_ge (limsup_le_of_le
    (isBoundedUnder_of_eventually_ge hnn).isCoboundedUnder_le he)

/-- Los dos extremos u = 1/e y v = a/(1+a) están permitidos a la vez. -/
theorem limit_of_liminf {a b u v δ : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hu : Real.exp (-1) ≤ u) (huv : u < v) (hv : v ≤ a/(1+a))
    (hδ : 0 < δ) (h : δ ≤ density a b) :
    limsup epsilonFunction atTop ≤ Real.exp (-1 - δ * Real.log (v/u)) := by
  have hlog := Real.log_pos ((one_lt_div ((Real.exp_pos _).trans_le hu)).mpr huv)
  have he := Real.exp_lt_exp.mpr (sub_lt_self (-1) (mul_pos hδ hlog))
  exact limit_of_exclusion (Real.exp_pos _) (he.trans_le hu)
    (fun _ hc hcu => exclude ha hb huv hv hδ h hc hcu.le)

/-- Versión con un umbral eventual fijo para la densidad. -/
theorem limit {a b u v δ : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hu : Real.exp (-1) ≤ u) (huv : u < v) (hv : v ≤ a/(1+a))
    (hδ : 0 < δ) (h : Uniform a b δ) :
    limsup epsilonFunction atTop ≤ Real.exp (-1 - δ * Real.log (v/u)) :=
  limit_of_liminf ha hb hu huv hv hδ (le_density_of_uniform h)

theorem critical {a : ℝ} (ha : 1/(Real.exp 1 - 1) < a) :
    0 < a ∧ Real.exp (-1) < a/(1+a) := by
  have he := sub_pos.mpr (Real.one_lt_exp_iff.mpr (by norm_num : (0:ℝ) < 1))
  have ha' := (one_div_pos.mpr he).trans ha
  refine ⟨ha',?_⟩
  rw [Real.exp_neg, ← one_div,div_lt_div_iff₀ (Real.exp_pos _) (by positivity)]
  linarith only [(div_lt_iff₀ he).mp ha]

theorem below_baseline_of_liminf {a b δ : ℝ}
    (ha : 1/(Real.exp 1 - 1) < a) (hb : b ≤ 1)
    (hδ : 0 < δ) (h : δ ≤ density a b) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  obtain ⟨ha',hv⟩ := critical ha
  have hlog := Real.log_pos ((one_lt_div (Real.exp_pos _)).mpr hv)
  exact (limit_of_liminf ha' hb le_rfl hv le_rfl hδ h).trans_lt
    (Real.exp_lt_exp.mpr (sub_lt_self _ (mul_pos hδ hlog)))

theorem below_baseline {a b δ : ℝ}
    (ha : 1/(Real.exp 1 - 1) < a) (hb : b ≤ 1)
    (hδ : 0 < δ) (h : Uniform a b δ) :
    limsup epsilonFunction atTop < Real.exp (-1) :=
  below_baseline_of_liminf ha hb hδ (le_density_of_uniform h)

#print axioms holes_of_margin
#print axioms holes
#print axioms exclude_of_holes
#print axioms exclude
#print axioms limit_of_exclusion
#print axioms limit_of_liminf
#print axioms limit
#print axioms critical
#print axioms below_baseline_of_liminf
#print axioms below_baseline
end Erdos688.RowFraction
