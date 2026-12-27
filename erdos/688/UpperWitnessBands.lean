import UpperWitnessFinite
import WeightedLimit
import RepairScale

/-!
# Corte logarítmico y tramos de la mitad superior

Se usan el corte de Weighted y la distribución de Center. Si cada precio
que se sustituye es al menos uno, ampliar T aumenta el ahorro disponible.
-/

namespace Erdos688.Witness
open Finset Center Filter Topology

noncomputable def allowed (ξ : ℝ) (n : ℕ) := Bands.band n (Weighted.cut n ξ) 1

noncomputable def window (β : ℝ) (n : ℕ) :=
  (freePrimes n).filter fun p => location n p ≤ β

theorem shifted_cut {n : ℕ} (hn : 1 < n) (ξ : ℝ) :
    (n:ℝ) ^ Weighted.cut n ξ = Real.exp ξ * (n:ℝ) ^ Real.exp (-1) := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hp := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  rw [Weighted.cut,Real.rpow_def_of_pos hp,Real.rpow_def_of_pos hp,← Real.exp_add]
  congr 1
  field_simp
  ring

theorem allowed_zero (n : ℕ) : allowed 0 n = Bands.band n (Real.exp (-1)) 1 := by
  simp [allowed,Weighted.cut]

theorem free_allowed (ξ : ℝ) : ∀ᶠ n in atTop, freePrimes n ⊆ allowed ξ n := by
  have he : Real.exp (-1) < 1 := Real.exp_lt_one_iff.mpr (by norm_num)
  obtain ⟨u,hl,hu⟩ := exists_between he
  have hs := (Real.tendsto_log_atTop.comp
    (tendsto_natCast_atTop_atTop (R := ℝ))).const_div_atTop ξ
  filter_upwards [hs.eventually_lt_const (sub_pos.mpr hl), Repair.below_half hu,
    eventually_gt_atTop (1:ℕ)] with n ht hh hn
  change ξ / Real.log n < u - Real.exp (-1) at ht
  have hc : Weighted.cut n ξ ≤ u := by unfold Weighted.cut; linarith only [ht]
  have hl' := Real.rpow_le_rpow_of_exponent_le
    (show (1:ℝ) ≤ n by exact_mod_cast hn.le) hc
  intro p hp
  obtain ⟨hi,hp⟩ := mem_filter.mp hp
  obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hi
  have hpn : (n:ℝ) < 2 * p := by exact_mod_cast (show n < 2 * p by omega)
  rw [allowed,Bands.mem_band,Real.rpow_one]
  exact ⟨⟨by linarith only [hl',hh,hpn],Nat.cast_le.mpr h₂⟩,hp⟩

theorem window_subset (β : ℝ) (n : ℕ) : window β n ⊆ freePrimes n :=
  filter_subset _ _

theorem window_limit {β : ℝ} (hb : β ∈ Set.Icc (1/2:ℝ) 1) :
    Tendsto (fun n => normFactor n * (window β n).card) atTop (𝓝 (β-1/2)) :=
  prime_cumulative hb

theorem scale_pos {n : ℕ} (hn : 1 < n) : 0 < normFactor n := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  exact div_pos (Real.log_pos hn') (zero_lt_one.trans hn')

theorem saving_mono {n : ℕ} {P T U : Finset ℕ} {w M : ℕ → ℝ}
    (ht : T ⊆ U) (hu : U ⊆ P) (hm : ∀ p ∈ U \ T, 1 ≤ M p) :
    saving n P T w M ≤ saving n P U w M := by
  have he : P \ T = P \ U ∪ (U \ T) := by
    ext p
    have h₁ : p ∈ T → p ∈ U := fun hp => ht hp
    have h₂ : p ∈ U → p ∈ P := fun hp => hu hp
    simp only [Finset.mem_sdiff,mem_union]
    tauto
  have hd : Disjoint (P \ U) (U \ T) :=
    disjoint_left.mpr fun _ hp hq => (mem_sdiff.mp hp).2 (mem_sdiff.mp hq).1
  have hh : ((U \ T).card : ℝ) ≤ ∑ p ∈ U \ T, M p := by
    simpa using sum_le_sum hm
  rw [card_sdiff_of_subset ht,Nat.cast_sub (card_le_card ht)] at hh
  rw [saving,saving,he,sum_union hd]
  linarith only [hh]

#print axioms shifted_cut
#print axioms allowed_zero
#print axioms free_allowed
#print axioms window_subset
#print axioms window_limit
#print axioms scale_pos
#print axioms saving_mono
end Erdos688.Witness
