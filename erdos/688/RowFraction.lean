import RowFractionCut
import RowFractionTail

/-!
# Erdős 688 · Una sola franja y una mejora estricta en el exponente

RowFractionCut da exp(-1-δ log(v/u)) con 1/e ≤ u < v ≤ a/(1+a).
Aquí se empieza a sumar en el propio corte c y se aprovechan también
filas más allá de a/(1+a). Esto da una mejora estricta incluso para
a = 1/(e-1). La densidad local positiva sigue siendo una hipótesis.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Redundancy

/-- Los cobros de los dos tramos se suman en una única familia de primos.
    El primero empieza en c, con extremo inferior estricto. -/
theorem combined_loss {a b c v s δ w : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hc : 0 < c) (hcv : c < v) (hv : v = a/(1+a)) (hvs : v < s) (hs : s < 1)
    (hδ : 0 < δ) (hδ1 : δ ≤ 1) (h : δ ≤ density a b)
    (hw : w < δ * Real.log (v/c) + tailGain a v s δ) :
    ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ, (n:ℝ) * w < (lost n (band n c 1) z : ℝ) := by
  obtain ⟨x,hx,hx'⟩ := exists_between (sub_lt_iff_lt_add.mpr hw)
  have hy : w-x < tailGain a v s δ := by linarith only [hx]
  filter_upwards [eventually_ge_atTop (1:ℕ),
    charged_lower ha hb hc hcv hv.le hδ h hx',
    tail_charged ha hb hv.ge hvs hs hδ1 h hy] with n hn h₁ h₂ z
  have hd : Disjoint (band n c v) (band n v s) := by
    refine disjoint_left.mpr fun p hp hq => ?_
    exact ((mem_band ..).mp hq).1.1.not_ge ((mem_band ..).mp hp).1.2
  have ht := add_lt_add (h₁ c le_rfl z) (h₂ c hcv.le z)
  rw [← sum_union hd, ← mul_add, add_sub_cancel] at ht
  rw [← sum_charged,Nat.cast_sum]
  have hu : band n c v ∪ band n v s ⊆ band n c 1 :=
    union_subset (Sync.band_inside hn le_rfl (hvs.trans hs).le)
      (Sync.band_inside hn hcv.le hs.le)
  exact ht.trans_le (sum_le_sum_of_subset_of_nonneg hu fun _ _ _ => Nat.cast_nonneg _)

/-- Fórmula con los dos tramos y todo margen estricto de huecos. -/
theorem combined_holes {a b c v s δ r : ℝ} (ha : 0 < a) (hb : b ≤ 1)
    (hc : 0 < c) (hcv : c < v) (hv : v = a/(1+a)) (hvs : v < s) (hs : s < 1)
    (hδ : 0 < δ) (hδ1 : δ ≤ 1) (h : δ ≤ density a b)
    (hr : r < 1 + (δ * Real.log (v/c) + tailGain a v s δ) + Real.log c) :
    ∀ᶠ n : ℕ in atTop, ∀ z : ℕ → ℕ,
      (n:ℝ) * r < ((missing n (band n c 1) z).card : ℝ) :=
  holes_of_margin hc (hcv.trans (hvs.trans hs))
    (fun _ hw => combined_loss ha hb hc hcv hv hvs hs hδ hδ1 h hw) hr

/-- El término del segundo tramo es estrictamente positivo en su extremo
    natural. Se usa la desigualdad estricta de logaritmos en v/s. -/
theorem tail_positive {a v s δ : ℝ} (ha : 0 < a) (hv : 0 < v)
    (hvs : v < s) (hs : s < 1) (hδ : δ < 1) (he : s = a/(1+a-δ)) :
    0 < tailGain a v s δ := by
  have hs0 := hv.trans hvs
  have ht := sub_pos.mpr hs
  have ht' := sub_pos.mpr (hvs.trans hs)
  have h₁ := Real.log_lt_sub_one_of_pos (div_pos hv hs0) ((div_lt_one hs0).mpr hvs).ne
  rw [show v/s = (s/v)⁻¹ by rw [inv_div],Real.log_inv,inv_div] at h₁
  have h₂ := Real.log_le_sub_one_of_pos (div_pos ht' ht)
  have h₃ : (1-δ)/a = (1-s)/s := by
    rw [div_eq_div_iff ha.ne' hs0.ne']
    linarith only [(eq_div_iff (by linarith : 1+a-δ ≠ 0)).mp he]
  have hid : (1-s)/s * ((1-v)/(1-s)-1) = 1-v/s := by field_simp; ring
  have h₄ := (mul_le_mul_of_nonneg_left h₂ (div_pos ht hs0).le).trans_eq hid
  rw [tailGain,h₃]
  linarith only [h₁,h₄]

/-- Corte donde el margen de los dos tramos se anula en el rango de improved. -/
noncomputable def improvedCut (a δ : ℝ) : ℝ :=
  let v := a/(1+a)
  let s := a/(1+a-δ)
  Real.exp ((-1 - δ * Real.log v - tailGain a v s δ)/(1-δ))

private theorem compare {a v s δ : ℝ} (hv : v = a/(1+a)) (hs : s = a/(1+a-δ))
    (he : Real.exp (-1) ≤ v) (hd : 0 < δ) (hd1 : δ < 1)
    (ht : 0 < tailGain a v s δ) :
    improvedCut a δ < Real.exp (-1 - δ * Real.log (v/Real.exp (-1))) ∧
    Real.exp (-1 - δ * Real.log (v/Real.exp (-1))) ≤ Real.exp (-1) := by
  have hv0 := (Real.exp_pos _).trans_le he
  have hl := Real.log_nonneg ((one_le_div (Real.exp_pos _)).mpr he)
  have hgap := mul_nonneg hd.le hl
  refine ⟨?_, Real.exp_le_exp.mpr (sub_le_self _ hgap)⟩
  rw [Real.log_div hv0.ne' (Real.exp_pos _).ne',Real.log_exp] at hgap ⊢
  unfold improvedCut
  rw [← hv,← hs,Real.exp_lt_exp,div_lt_iff₀ (sub_pos.mpr hd1)]
  linarith only [ht,mul_nonneg hd.le hgap]

/-- Cota reforzada para una sola densidad local. Admite ambos casos
    frontera a = 1/(e-1) y b = 1. No se presupone que δ sea menor que uno. -/
theorem improved {a b δ : ℝ} (ha : 1/(Real.exp 1 - 1) ≤ a) (hab : a < b)
    (hb : b ≤ 1) (hδ : 0 < δ) (h : δ ≤ density a b) :
    limsup epsilonFunction atTop ≤ improvedCut a δ ∧
      improvedCut a δ < Real.exp (-1 - δ * Real.log ((a/(1+a))/Real.exp (-1))) ∧
      Real.exp (-1 - δ * Real.log ((a/(1+a))/Real.exp (-1))) ≤ Real.exp (-1) := by
  have he := sub_pos.mpr (Real.one_lt_exp_iff.mpr (by norm_num : (0:ℝ) < 1))
  have ha0 := (one_div_pos.mpr he).trans_le ha
  have hd1 := (h.trans (density_le ha0 (hab.le.trans hb) hb)).trans_lt (sub_lt_self _ ha0)
  let v := a/(1+a)
  let s := a/(1+a-δ)
  have hv : Real.exp (-1) ≤ v := by
    rw [Real.exp_neg,← one_div,show v = a/(1+a) from rfl,
      div_le_div_iff₀ (Real.exp_pos _) (by positivity)]
    linarith only [(div_le_iff₀ he).mp ha]
  have hv0 := (Real.exp_pos _).trans_le hv
  have hpos : 0 < 1+a-δ := by linarith
  have hvs : v < s := div_lt_div_of_pos_left ha0 hpos (sub_lt_self _ hδ)
  have hs : s < 1 := (div_lt_one hpos).mpr (by linarith)
  have ht := tail_positive ha0 hv0 hvs hs hd1 rfl
  have hh := compare rfl rfl hv hδ hd1 ht
  refine ⟨limit_of_exclusion (Real.exp_pos _) ((hh.1.trans_le hh.2).trans_le hv) ?_,hh⟩
  intro c hc hcv
  have hc0 := (show 0 < improvedCut a δ from Real.exp_pos _).trans hc
  have hlog := Real.log_lt_log (show 0 < improvedCut a δ from Real.exp_pos _) hc
  change Real.log (Real.exp ((-1 - δ * Real.log v - tailGain a v s δ)/(1-δ))) <
    Real.log c at hlog
  rw [Real.log_exp,div_lt_iff₀ (sub_pos.mpr hd1)] at hlog
  refine exclude_of_holes (combined_holes ha0 hb hc0 hcv rfl hvs hs hδ hd1.le h ?_)
  rw [Real.log_div hv0.ne' hc0.ne']
  linarith only [hlog]

theorem strict {a b δ : ℝ} (ha : 1/(Real.exp 1 - 1) ≤ a) (hab : a < b)
    (hb : b ≤ 1) (hδ : 0 < δ) (h : δ ≤ density a b) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  obtain ⟨h₁,h₂,h₃⟩ := improved ha hab hb hδ h
  exact h₁.trans_lt (h₂.trans_le h₃)

/-- Por debajo del umbral clásico se puede usar solo la franja adicional,
    empezando en 1/e. La condición a > (1-δ)/(e-1) equivale a s > 1/e. -/
theorem shifted {a b δ : ℝ} (ha : 0 < a) (hab : a < b) (hb : b ≤ 1)
    (hδ : 0 < δ) (h : δ ≤ density a b) (hshift : (1-δ)/(Real.exp 1 - 1) < a) :
    limsup epsilonFunction atTop < Real.exp (-1) := by
  rcases le_total (1/(Real.exp 1 - 1)) a with hu|hu
  · exact strict hu hab hb hδ h
  have he := sub_pos.mpr (Real.one_lt_exp_iff.mpr (by norm_num : (0:ℝ) < 1))
  have hd1 := (h.trans (density_le ha (hab.le.trans hb) hb)).trans_lt (sub_lt_self _ ha)
  let v := Real.exp (-1)
  let s := a/(1+a-δ)
  have hv : a/(1+a) ≤ v := by
    unfold v
    rw [Real.exp_neg,← one_div,div_le_div_iff₀ (by positivity) (Real.exp_pos _)]
    linarith only [(le_div_iff₀ he).mp hu]
  have hv0 : 0 < v := Real.exp_pos _
  have hpos : 0 < 1+a-δ := by linarith
  have hvs : v < s := by
    unfold v s
    rw [Real.exp_neg,← one_div,div_lt_div_iff₀ (Real.exp_pos _) hpos]
    linarith only [(div_lt_iff₀ he).mp hshift]
  have hs : s < 1 := (div_lt_one hpos).mpr (by linarith)
  have ht := tail_positive ha hv0 hvs hs hd1 rfl
  have hcut : Real.exp (-1 - tailGain a v s δ) < v :=
    Real.exp_lt_exp.mpr (sub_lt_self _ ht)
  refine lt_of_le_of_lt (limit_of_exclusion (Real.exp_pos _) hcut ?_) hcut
  intro c hc hcv
  have hc0 := (Real.exp_pos _).trans hc
  have hlog := Real.log_lt_log (Real.exp_pos _) hc
  rw [Real.log_exp] at hlog
  have hr : 0 < 1 + tailGain a v s δ + Real.log c := by linarith only [hlog]
  refine exclude_of_holes (holes_of_margin hc0 (hcv.trans (hvs.trans hs)) ?_ hr)
  intro w hw
  filter_upwards [eventually_ge_atTop (1:ℕ),tail_charged ha hb hv hvs hs hd1.le h hw]
    with n hn hl z
  rw [← sum_charged,Nat.cast_sum]
  exact (hl c hcv.le z).trans_le (sum_le_sum_of_subset_of_nonneg
    (Sync.band_inside hn hcv.le hs.le) fun _ _ _ => Nat.cast_nonneg _)

#print axioms combined_loss
#print axioms combined_holes
#print axioms tail_positive
#print axioms improved
#print axioms strict
#print axioms shifted
end Erdos688.RowFraction
