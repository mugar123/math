import HarmonyRange
import RepairScale

/-!
# Límite de cualquier método basado en una pérdida uniforme

En una franja sola hay por lo menos una elección con pocos huecos.
Contar sus repeticiones impide que la pérdida mínima sea demasiado grande.
-/

namespace Erdos688.Harmony
open Finset Sync Bands Redundancy First Filter Topology Window

theorem missed_eq (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :
    missing n P a = Repair.missed (interval n) P a := by
  ext i
  rw [missing, mem_filter, Repair.mem_missed]
  simp only [interval, Energy.degree, card_eq_zero, filter_eq_empty_iff, Repair.Hit,
    not_exists, not_and]

theorem greedy_bound (n : ℕ) (P : Finset ℕ) (hp : ∀ p ∈ P, 0 < p) :
    ∃ a : ℕ → ℕ, (n:ℝ) + lost n P a ≤ nominal n P + Repair.rate P * n := by
  obtain ⟨a,ha⟩ := Repair.greedy (interval n) P hp
  have hc : (interval n).card = n := by
    rw [interval, List.toFinset_card_of_nodup (List.nodup_range' 1), List.length_range']
  rw [hc, ← missed_eq] at ha
  have hl : (n:ℝ) + lost n P a ≤ (nominal n P:ℝ) + (missing n P a).card := by
    exact_mod_cast lost_le (n:=n) a hp
  exact ⟨a,hl.trans (add_le_add_right ha _)⟩

theorem loss_cap {u v ρ : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1)
    (ht : LossMargin u v ρ) : 1 + ρ ≤ Real.log (v/u) + u/v := by
  have hm := tendsto_band_ceil (P:=fun n => (band n u v).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hu huv hv
  have hb : Tendsto (fun n : ℕ =>
      (nominal n (band n u v):ℝ)/n + Repair.rate (band n u v)) atTop
      (𝓝 (Real.log (v/u) + u/v)) := hm.add (Repair.rate_limit hu huv)
  by_contra! h
  obtain ⟨w,hw,hw'⟩ := exists_between (show Real.log (v/u)+u/v-1 < ρ by linarith only [h])
  obtain ⟨n,hl,hr,hn⟩ := ((ht w hw').and ((hb.eventually_lt_const
    (show Real.log (v/u) + u/v < 1+w by linarith only [hw])).and
    (eventually_gt_atTop (0:ℕ)))).exists
  obtain ⟨a,ha⟩ := greedy_bound n (band n u v) (fun p hp => (prime_mem n u v p hp).pos)
  rw [← lt_sub_iff_add_lt] at hr
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  linarith only [ha, hl a, (div_lt_iff₀ hn').mp hr]

#print axioms missed_eq
#print axioms greedy_bound
#print axioms loss_cap
end Erdos688.Harmony
