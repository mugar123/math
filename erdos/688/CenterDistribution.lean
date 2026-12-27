import CenterWeights

/-!
# De recuentos en intervalos a pesos lineales por tramos

El lema de integración usa funciones de distribución reescaladas por
log(n)/n. El único supuesto de la versión para los huecos es el recuento
en cada intervalo central de anchura fija.
-/

open Filter MeasureTheory Topology
namespace Erdos688.Center
open Finset

noncomputable def normFactor (n : ℕ) := Real.log n / n

noncomputable def cumulative (F : ℕ → Finset ℕ) (x : ℕ → ℕ → ℝ) (n : ℕ) (s : ℝ) : ℝ :=
  normFactor n * ((F n).filter fun m => x n m ≤ s).card

private theorem factor_pos {n : ℕ} (hn : 1 < n) : 0 < normFactor n := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  exact div_pos (Real.log_pos hn') (zero_lt_one.trans hn')

private theorem cumulative_sum (F : ℕ → Finset ℕ) (x : ℕ → ℕ → ℝ) (n : ℕ) (s : ℝ) :
    cumulative F x n s = normFactor n *
      ∑ m ∈ F n, (Set.Ici (x n m)).indicator (fun _ => (1:ℝ)) s := by
  unfold cumulative
  simp only [Set.indicator, Set.mem_Ici, card_filter, Nat.cast_sum, Nat.cast_ite,
    Nat.cast_one, Nat.cast_zero]

private theorem integral_cumulative (F : ℕ → Finset ℕ) (x : ℕ → ℕ → ℝ) (n : ℕ)
    {a b : ℝ} (hab : a ≤ b) :
    (∫ t in a..b, cumulative F x n t) =
      normFactor n * ∑ m ∈ F n, max (b - max a (x n m)) 0 := by
  simp only [cumulative_sum]
  rw [intervalIntegral.integral_of_le hab, ← integral_Icc_eq_integral_Ioc, integral_const_mul,
    integral_finsetSum]
  · congr 1
    refine sum_congr rfl fun m _ => ?_
    have he : Set.Icc a b ∩ Set.Ici (x n m) = Set.Icc (max a (x n m)) b := by
      ext t
      simp only [Set.mem_inter_iff, Set.mem_Icc, Set.mem_Ici, max_le_iff]
      tauto
    rw [setIntegral_indicator measurableSet_Ici, he, setIntegral_const, Real.volume_real_Icc,
      smul_eq_mul, mul_one]
  · intro i _
    exact (integrableOn_const (measure_Icc_lt_top.ne)).indicator measurableSet_Ici

/-- Une los recuentos puntuales con una suma de pesos triangulares. -/
theorem ramp_limit (F : ℕ → Finset ℕ) (x : ℕ → ℕ → ℝ)
    {a b : ℝ} (hab : a ≤ b) (f : ℝ → ℝ)
    (h : ∀ t ∈ Set.Icc a b, Tendsto (fun n => cumulative F x n t) atTop (𝓝 (f t))) :
    Tendsto (fun n => normFactor n * ∑ m ∈ F n, max (b - max a (x n m)) 0)
      atTop (𝓝 (∫ t in a..b, f t)) := by
  simp_rw [← integral_cumulative F x _ hab]
  apply intervalIntegral.tendsto_integral_filter_of_dominated_convergence (fun _ => f b + 1)
  · filter_upwards with n
    change AEStronglyMeasurable (fun t => cumulative F x n t) _
    simp_rw [cumulative_sum]
    apply Measurable.aestronglyMeasurable
    exact measurable_const.mul (Finset.measurable_fun_sum _
      fun i _ => measurable_const.indicator measurableSet_Ici)
  · filter_upwards [eventually_gt_atTop (1:ℕ),
      (h b ⟨hab,le_rfl⟩).eventually_lt_const (show f b < f b + 1 by linarith)] with n hn hb
    filter_upwards with t ht
    rw [Set.uIoc_of_le hab] at ht
    have hn' := factor_pos hn
    have hc : 0 ≤ cumulative F x n t := by unfold cumulative; positivity
    rw [Real.norm_eq_abs, abs_of_nonneg hc]
    refine le_trans ?_ hb.le
    unfold cumulative
    apply mul_le_mul_of_nonneg_left _ hn'.le
    apply Nat.cast_le.mpr
    apply card_le_card
    intro m hm
    exact mem_filter.mpr ⟨(mem_filter.mp hm).1,(mem_filter.mp hm).2.trans ht.2⟩
  · exact intervalIntegrable_const
  · filter_upwards with t ht
    rw [Set.uIoc_of_le hab] at ht
    exact h t ⟨ht.1.le,ht.2⟩

noncomputable def radius (n m : ℕ) := |2*location n m-1|

theorem radius_le {n m : ℕ} (hm : m ∈ Icc 1 n) : radius n m ≤ 1 := by
  obtain ⟨hl,hu⟩ := mem_Icc.mp hm
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr (hl.trans hu)
  have hlo : 0 ≤ location n m := by unfold location; positivity
  have hhi : location n m ≤ 1 := (div_le_one hn).mpr (by exact_mod_cast hu)
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- En intervalos concéntricos de longitud relativa t se pide κ t n / log n al primer orden. -/
def CentralLaw (F : ℕ → Finset ℕ) (κ : ℝ) : Prop :=
  ∀ t ∈ Set.Icc (0:ℝ) 1, Tendsto (fun n => cumulative F radius n t) atTop (𝓝 (κ*t))

theorem demand_limit (F : ℕ → Finset ℕ) {r κ : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hF : ∀ n : ℕ, F n ⊆ Icc 1 n) (hlaw : CentralLaw F κ) :
    Tendsto (fun n => normFactor n * ∑ m ∈ F n, demand r (location n m))
      atTop (𝓝 (κ * (1-(1-r)^2/2))) := by
  have hfull := hlaw 1 ⟨zero_le_one, le_rfl⟩
  have hsum : Tendsto (fun n => normFactor n * (F n).card) atTop (𝓝 κ) := by
    have he (n : ℕ) : cumulative F radius n 1 = normFactor n * (F n).card := by
      unfold cumulative
      rw [filter_true_of_mem]
      exact fun _ h => radius_le (hF n h)
    simpa only [he, mul_one] using hfull
  have h := ramp_limit F radius hr' (fun t => κ*t) (fun t ht => hlaw t ⟨hr.trans ht.1,ht.2⟩)
  rw [intervalIntegral.integral_const_mul, integral_id] at h
  have he (n : ℕ) (m : ℕ) (hm : m ∈ F n) :
      demand r (location n m) = r + max (1-max r (radius n m)) 0 := by
    have hu := radius_le (hF n hm)
    rw [max_eq_left (sub_nonneg.mpr (max_le hr' hu))]
    change 1-max 0 (radius n m-r) = _
    rcases le_total (radius n m) r with h|h
    · rw [max_eq_left h,max_eq_left (sub_nonpos.mpr h)]
      ring
    · rw [max_eq_right h,max_eq_right (sub_nonneg.mpr h)]
      ring
  convert (hsum.mul_const r).add h using 1
  · funext n
    rw [sum_congr rfl (he n), sum_add_distrib, sum_const, nsmul_eq_mul]
    ring
  · congr 1
    ring

#print axioms ramp_limit
#print axioms demand_limit
end Erdos688.Center
