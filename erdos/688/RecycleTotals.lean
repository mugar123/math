import RecycleBands

/-!
# Límite del número de clases liberadas por tramos de longitud fija
-/

namespace Erdos688.Repair
open Finset Center Bands Filter Topology

noncomputable def lowerSum (n K : ℕ) (P : Finset ℕ) : ℝ :=
  ∑ k ∈ range K, ((layer n k).card:ℝ) * ((1-rate P)^(k+2)-fee P)

noncomputable def series (K : ℕ) (t : ℝ) : ℝ :=
  ∑ k ∈ range K, (((k:ℝ)+1)⁻¹-((k:ℝ)+2)⁻¹) * t^(k+2)

theorem fee_limit {b a : ℝ} (hb : 0 < b) (hba : b < a) :
    Tendsto (fun n => fee (band n b a)) atTop (𝓝 0) := by
  have ht := ((tendsto_rpow_atTop hb).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))).inv_tendsto_atTop
  have h := ht.mul (tendsto_band_mass hb hba)
  rw [zero_mul] at h
  refine tendsto_const_nhds.squeeze' h (Eventually.of_forall fun _ =>
    sum_nonneg fun _ _ => sq_nonneg _) ?_
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  change fee (band n b a) ≤ ((n:ℝ)^b)⁻¹ * ∑ p ∈ band n b a, (p:ℝ)⁻¹
  rw [fee,mul_sum]
  refine sum_le_sum ?_
  intro p hp
  rw [sq]
  have hi := ((mem_band ..).mp hp).1.1
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simpa only [one_div] using
    one_div_le_one_div_of_le (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) b) hi.le

theorem lowerSum_bound (n K : ℕ) (P : Finset ℕ) (f : ℕ → ℕ) :
    lowerSum n K P ≤ ∑ q ∈ layers n K, gain P (cells (Icc 1 n) f q) := by
  induction K with
  | zero =>
    have he : layers n 0 = ∅ := by
      refine eq_empty_iff_forall_notMem.mpr fun p hp => ?_
      obtain ⟨hl,hu⟩ := mem_sdiff.mp hp
      exact hu (mem_lower.mpr (by simpa using Nat.mem_primesLE.mp hl))
    simp [he,lowerSum]
  | succ k ih =>
    rw [layers_succ, sum_union (layers_disjoint n k), lowerSum, sum_range_succ]
    refine add_le_add ih ?_
    have ht := sub_nonneg.mpr (rate_le_one P)
    have ht' := sub_le_self 1 (rate_pos P).le
    calc
      _ = ∑ _p ∈ layer n k, ((1-rate P)^(k+2)-fee P) := by rw [sum_const,nsmul_eq_mul]
      _ ≤ _ := sum_le_sum fun p hp =>
        sub_le_sub (pow_le_pow_of_le_one ht ht' (layer_cap hp f)) le_rfl

theorem lowerSum_limit {a b : ℝ} (hb : 0 < b) (hba : b < a) (K : ℕ) :
    Tendsto (fun n => normFactor n * lowerSum n K (band n b a)) atTop
      (𝓝 (series K (1-b/a))) := by
  have h (k : ℕ) := (layer_limit k).mul
    (((((rate_limit hb hba).const_sub 1).pow (k+2))).sub (fee_limit hb hba))
  simp only [sub_zero] at h
  refine (tendsto_finsetSum (range K) (fun k _ => h k)).congr' ?_
  filter_upwards with n
  rw [lowerSum,mul_sum]
  exact sum_congr rfl fun k _ => mul_assoc _ _ _

theorem truncate_patch {a b C : ℝ} (hb : 0 < b) (hba : b < a) (ha : a < 1)
    {K : ℕ} (h : b/a * C < series K (1-b/a)) :
    ∀ᶠ n : ℕ in atTop, Few n a C → Erdos688Prop n b := by
  have ht := ((rate_limit hb hba).mul_const C).sub (lowerSum_limit hb hba K)
  filter_upwards [eventually_gt_atTop (1:ℕ),layers_eventual ha K,
    ht.eventually_lt_const (sub_neg.mpr h)] with n hn hl hs
  rintro ⟨f,hf⟩
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hpos : 0 < normFactor n := div_pos (Real.log_pos hn') (zero_lt_one.trans hn')
  refine recover_band hba ha hn hl f ?_
  refine le_trans ?_ (lowerSum_bound n K (band n b a) f)
  apply (mul_le_mul_iff_right₀ hpos).mp
  rw [mul_left_comm (normFactor n)]
  exact (mul_le_mul_of_nonneg_left hf (rate_pos _).le).trans (sub_neg.mp hs).le

end Erdos688.Repair

