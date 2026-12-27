import RepairReserve
import CenterPrimes

/-!
# Coste de la reparación para dos cortes de exponente fijo

El teorema de los números primos controla el tamaño de la reserva. La suma
de recíprocos de una franja intermedia controla la fracción de posiciones
que quedan tras las decisiones sucesivas.
-/

namespace Erdos688.Repair
open Filter Topology Bands Center Finset

/-- Existe una asignación con a lo sumo C n / log n huecos cuando n > 1. -/
def Few (n : ℕ) (a C : ℝ) : Prop :=
  ∃ f : ℕ → ℕ, normFactor n * (missed (Icc 1 n) (band n a 1) f).card ≤ C

theorem rate_limit {b a : ℝ} (hb : 0 < b) (hba : b < a) :
    Tendsto (fun n => rate (band n b a)) atTop (𝓝 (b / a)) := by
  have he := (tendsto_band_mass hb hba).neg.rexp
  rw [Real.exp_neg, Real.exp_log (div_pos (hb.trans hba) hb), inv_div] at he
  exact he

theorem below_half {a : ℝ} (ha : a < 1) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^a < (n:ℝ)/2 := by
  have ht := (tendsto_rpow_atTop (sub_pos.mpr ha)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually (eventually_gt_atTop (2:ℝ))]
    with n hn hm
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  change (2:ℝ)<(n:ℝ)^((1:ℝ)-a) at hm
  rw [Real.rpow_sub hn', Real.rpow_one, lt_div_iff₀ (Real.rpow_pos_of_pos hn' a)] at hm
  rw [lt_div_iff₀ (by norm_num : (0:ℝ)<2),mul_comm]
  exact hm

theorem budget_limit {a b C : ℝ} (hb : 0 < b) (hba : b < a)
    (hc : b/a * (C + 1) < 1/2) :
    ∀ᶠ n : ℕ in atTop, rate (band n b a) *
      (C + 2 * (normFactor n * (freePrimes n).card)) <
        normFactor n * (freePrimes n).card := by
  have hh := ((rate_limit hb hba).mul ((free_count.const_mul 2).const_add C)).sub free_count
  have h : b/a * (C + 2 * (1/2)) - 1/2 < 0 := by linarith
  filter_upwards [hh.eventually_lt_const h] with n hn
  exact sub_neg.mp hn

theorem bands_patch {n : ℕ} {a b : ℝ} (hf : (n:ℝ)^a < (n:ℝ)/2) (hba : b < a)
    (hn : 1 < n) (f : ℕ → ℕ)
    (hbudget : rate (band n b a) *
      (((missed (Icc 1 n) (band n a 1) f).card:ℝ) + 2 * (freePrimes n).card) ≤
        (freePrimes n).card) :
    Erdos688Prop n b := by
  have hp : ∀ p ∈ band n b a, 0 < p := fun p h => ((mem_band ..).mp h).2.pos
  have hd : Disjoint (band n b a) (band n a 1) := by
    refine disjoint_left.mpr fun p h h' => ?_
    exact ((mem_band ..).mp h').1.1.not_ge ((mem_band ..).mp h).1.2
  have ht (p : ℕ) (h : p ∈ freePrimes n) :
      p.Prime ∧ (n:ℝ)^a < p ∧ p ≤ n := by
    obtain ⟨hl,hu⟩ := mem_Ioc.mp (mem_filter.mp h).1
    have hg : (n:ℝ) < 2*p := by exact_mod_cast (show n < 2*p by omega)
    exact ⟨(mem_filter.mp h).2,by linarith,hu⟩
  have hpt : Disjoint (band n b a) (freePrimes n) :=
    disjoint_left.mpr fun p h h' => (ht p h').2.1.not_ge ((mem_band ..).mp h).1.2
  obtain ⟨g,hg⟩ := patch f hp hd hpt hbudget
  have hab := Real.rpow_le_rpow_of_exponent_le
    (show (1:ℝ) ≤ n by exact_mod_cast hn.le) hba.le
  refine ⟨g,fun i hi hn' => ?_⟩
  obtain ⟨p,hp',he⟩ := hg i (mem_Icc.mpr ⟨hi,hn'⟩)
  rcases mem_union.mp hp' with h|h
  · rcases mem_union.mp h with h|h
    · obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp h
      rw [Real.rpow_one] at hu
      exact ⟨p,hpr,hab.trans_lt hl,Nat.cast_le.mp hu,he⟩
    · obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp h
      have hpn : (p:ℝ) ≤ n := by linarith
      exact ⟨p,hpr,hl,Nat.cast_le.mp hpn,he⟩
  · obtain ⟨hpr,hl,hu⟩ := ht p h
    exact ⟨p,hpr,hab.trans_lt hl,hu,he⟩

/-- El criterio usa constantes fijas, sin uniformidad en a, b ni C. -/
theorem eventual_patch {a b C : ℝ} (hb : 0 < b) (hba : b < a) (ha : a < 1)
    (hc : b/a * (C + 1) < 1/2) :
    ∀ᶠ n : ℕ in atTop, Few n a C → Erdos688Prop n b := by
  filter_upwards [eventually_gt_atTop (1:ℕ), below_half ha, budget_limit hb hba hc]
    with n hn hf hcost
  rintro ⟨f,hf'⟩
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hpos : 0 < normFactor n :=
    div_pos (Real.log_pos hn') (zero_lt_one.trans hn')
  refine bands_patch hf hba hn f ((mul_le_mul_iff_right₀ hpos).mp ?_)
  refine le_trans ?_ hcost.le
  rw [mul_left_comm (normFactor n),mul_add (normFactor n),mul_left_comm (normFactor n) 2]
  exact mul_le_mul_of_nonneg_left (add_le_add_left hf' _) (rate_pos _).le

end Erdos688.Repair

