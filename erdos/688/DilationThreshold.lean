import DilationBound

/-!
# Umbral para una ley de supervivencia general

Con cualquier ganancia estricta en el factor de supervivencia la constante
de transferencia mejora de forma estricta.
-/

namespace Erdos688.Dilation
open Finset Repair Center Bands Filter Topology

theorem law_transfer {a b s C : ℝ} (hba : b < a) (ha : a < 1)
    (hs : 0 < s) (hs' : s < 1) (law : Estimates a b s)
    (hc : C < allowance s) :
    ∀ᶠ n : ℕ in atTop, Few n a C → Erdos688Prop n b := by
  have hh := mul_lt_mul_of_pos_left hc hs
  rw [allowance_mul hs] at hh
  let M := 1-s+s*Real.log s - s*C
  let d := M/(|C|+1)
  have hM : 0 < M := sub_pos.mpr hh
  have hd : 0 < d := by unfold d; positivity
  have hmul : d*(|C|+1) = M := div_mul_cancel₀ _ (by positivity)
  have hcost : (s+d)*C - (1-s+s*Real.log s) + d ≤ 0 := by
    have hu := mul_le_mul_of_nonneg_left (le_abs_self C) hd.le
    unfold M at hmul
    linarith only [hmul,hu]
  filter_upwards [eventually_gt_atTop (1:ℕ),full_bound hba ha hs hs' law hd] with n hn h
  rintro ⟨f,hf⟩
  apply loss_zero hn
  refine few_mono (h f) (max_le le_rfl ?_)
  have hf' : loss n a f ≤ C := hf
  linarith only [hcost,mul_le_mul_of_nonneg_left hf' (add_pos hs hd).le]

theorem better_factor {s t : ℝ} (hs : 0 < s) (hst : s < t) (ht : t ≤ 1) :
    allowance t < allowance s := by
  have ht' := hs.trans hst
  have hl := Real.log_lt_sub_one_of_pos (div_pos ht' hs)
    ((one_lt_div hs).mpr hst).ne'
  rw [Real.log_div ht'.ne' hs.ne'] at hl
  have hc : t/s-1 ≤ 1/s-1/t := by
    have hh := mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hst.le)
    field_simp
    linarith only [hh,ht]
  unfold allowance
  linarith only [hc,hl]

theorem improved_transfer {a b s : ℝ} (hb : 0 < b) (hba : b < a) (ha : a < 1)
    (hs : 0 < s) (himprove : s < b/a) (law : Estimates a b s) :
    ∃ C : ℝ, allowance (b/a) < C ∧
      ∀ᶠ n : ℕ in atTop, Few n a C → Erdos688Prop n b := by
  have ht := (div_lt_one (hb.trans hba)).mpr hba
  obtain ⟨C,hC,hC'⟩ := exists_between (better_factor hs himprove ht.le)
  exact ⟨C,hC,law_transfer hba ha hs (himprove.trans ht) law hC'⟩

theorem monotone_law {a b s t : ℝ} (hst : s ≤ t) (ht : t ≤ 1)
    (law : Estimates a b s) : Estimates a b t := by
  intro K e he
  filter_upwards [law K e he] with n h
  intro f
  obtain ⟨D,h₁,h₂⟩ := h f
  refine ⟨D,fun x hx => (h₁ x hx).trans (by linarith only [hst]),fun k hk => ?_⟩
  refine le_trans ?_ (h₂ k hk)
  unfold target
  have hf : 0 ≤ ((k:ℝ)+1)⁻¹-((k:ℝ)+2)⁻¹ := by
    apply sub_nonneg.mpr
    simpa only [one_div] using one_div_le_one_div_of_le (by positivity)
      (show (k:ℝ)+1 ≤ k+2 by linarith)
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sub_nonneg.mpr ht)
    (sub_le_sub_left hst 1) (k+2)) hf

end Erdos688.Dilation
