import ScaleDrop

/-!
# Persistencia de un exponente positivo

La transferencia es unilateral. Si n admite una cobertura, los tamaños
comparables m ≤ n admiten una cobertura con un exponente menor.
-/

namespace Erdos688.Scale
open Filter Topology Repair

theorem shrink {K a r : ℝ} (hK : 1 ≤ K) (ha : 0 < a) (ha' : a < 1)
    (hr : 0 < r) (hr' : r < 1) (hcost : K-1 < allowance r) :
    ∀ᶠ m : ℕ in atTop, ∀ n : ℕ, m ≤ n → (n : ℝ) ≤ K*m →
      a < epsilonFunction n → a*r < epsilonFunction m := by
  obtain ⟨C,hC,hC'⟩ := exists_between hcost
  filter_upwards [eventually_gt_atTop (1:ℕ),local_few hK ha.le hC,
    lower_sup ha ha' hr hr' hC'] with m hm hf he
  intro n hmn hn hc
  exact he (hf n hmn hn ((admissible_iff_lt_sup (hm.trans_le hmn) ha.le).mpr hc))

theorem shrink_half_interval {a : ℝ} (ha : 0 < a) (ha' : a < 1) :
    ∀ᶠ m : ℕ in atTop, ∀ n : ℕ, m ≤ n → n ≤ 2*m →
      a < epsilonFunction n → a/4 < epsilonFunction m := by
  have hh : (2:ℝ)-1 < allowance (1/4) := by
    have hl := Real.log_two_lt_d9
    have he : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4:ℝ) = 2^2 by norm_num,Real.log_pow]
      norm_num
    rw [allowance,show (1:ℝ)/4 = (4:ℝ)⁻¹ by norm_num,Real.log_inv,he]
    norm_num
    linarith
  filter_upwards [shrink (by norm_num) ha ha' (by norm_num) (by norm_num) hh] with m he
  intro n hm hn hc
  rw [div_eq_mul_one_div]
  exact he n hm (by exact_mod_cast hn) hc

theorem shrink_exists {K a : ℝ} (hK : 1 ≤ K) (ha : 0 < a) (ha' : a < 1) :
    ∃ b : ℝ, 0 < b ∧ ∀ᶠ m : ℕ in atTop, ∀ n : ℕ, m ≤ n → (n : ℝ) ≤ K*m →
      a < epsilonFunction n → b < epsilonFunction m := by
  have hK0 := zero_lt_one.trans_le hK
  let b := a / (4 * (K+1))
  have hb : 0 < b := by unfold b; positivity
  have hba : b < a := by
    unfold b
    rw [div_lt_iff₀ (by positivity : 0 < 4*((K:ℝ)+1))]
    nlinarith [mul_nonneg ha.le hK0.le]
  have hc : b/a * (K+1) < 1/2 := by
    have hp : 0 < K+1 := by linarith
    have he : b/a * (K+1) = 1/4 := by unfold b; field_simp
    linarith
  refine ⟨b,hb,?_⟩
  filter_upwards [eventually_gt_atTop (1:ℕ),local_few hK ha.le (sub_lt_self K zero_lt_one),
    eventual_patch hb hba ha' hc] with m hm hf he
  intro n hmn hn hc'
  have hf' := hf n hmn hn ((admissible_iff_lt_sup (hm.trans_le hmn) ha.le).mpr hc')
  exact admissible_lt_sup hm (he hf')

theorem tendsto_iff_target :
    Tendsto epsilonFunction atTop (𝓝 0) ↔ Blueprint.TargetII := by
  rw [targetII_iff_littleO,Asymptotics.isLittleO_one_iff ℝ]

/-- El tamaño m que sirve de testigo puede depender del umbral. -/
def LocalSmall (K : ℝ) : Prop :=
  ∀ c : ℝ, 0 < c → ∀ᶠ n : ℕ in atTop, ∃ m : ℕ, m ≤ n ∧ (n:ℝ) ≤ K*m ∧
    epsilonFunction m ≤ c

theorem target_of_local {K : ℝ} (hK : 1 ≤ K) (h : LocalSmall K) : Blueprint.TargetII := by
  rw [targetII_iff_littleO,Asymptotics.isLittleO_iff]
  simp only [Real.norm_eq_abs,abs_one,mul_one]
  intro c hc
  let a := min c (1/2)
  have ha : 0 < a := lt_min hc (by norm_num)
  have ha' : a < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  obtain ⟨b,hb,he⟩ := shrink_exists hK ha ha'
  obtain ⟨M,hM⟩ := eventually_atTop.1 he
  filter_upwards [h b hb,eventually_ge_atTop (1:ℕ),
    (tendsto_natCast_atTop_atTop (R := ℝ)).eventually (eventually_ge_atTop (K*M))]
    with n hn hn' hbig
  obtain ⟨m,hm,hmn,hsmall⟩ := hn
  have hM' : M ≤ m := Nat.cast_le (α := ℝ) |>.mp
    (le_of_mul_le_mul_left (le_trans hbig hmn) (zero_lt_one.trans_le hK))
  rw [abs_of_nonneg (sup_nonneg hn')]
  refine le_trans (b := a) (le_of_not_gt fun he' => ?_) (min_le_left _ _)
  exact hsmall.not_gt (hM m hM' n hm hmn he')

theorem local_iff_target {K : ℝ} (hK : 1 ≤ K) :
    LocalSmall K ↔ Blueprint.TargetII := by
  refine ⟨target_of_local hK,fun h => ?_⟩
  intro c hc
  filter_upwards [(tendsto_iff_target.mpr h).eventually_lt_const hc] with n he
  refine ⟨n,le_rfl,?_,he.le⟩
  simpa only [one_mul] using mul_le_mul_of_nonneg_right hK (Nat.cast_nonneg n : (0:ℝ) ≤ n)

end Erdos688.Scale
