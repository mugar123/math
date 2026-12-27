import BandPressure

/-!
# Consecuencia para el corte 0,36, incluso con huecos

Si hay pocas posiciones de grado al menos tres con dos aciertos en la
franja baja, se pierde una proporción explícita del intervalo.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands
open Peak (holes)

noncomputable def demanded (n : ℕ) (a : ℕ → ℕ) :=
  (interval n).filter fun m => 0 < pressure n a m ∧ (d n a m:ℝ) < (n:ℝ)^(0.125:ℝ)

theorem demanded_hits {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) {m : ℕ} (h : m ∈ demanded n a) :
    3 ≤ d n a m ∧ 2 ≤ lowerHits n a m ∧ (d n a m:ℝ) < (n:ℝ)^(0.125:ℝ) := by
  obtain ⟨_,hp,ht⟩ := mem_filter.mp h
  have hh := (pressure_facts hn a m).2 hp
  exact ⟨hh.1,hh.2,ht⟩

theorem sparse_pressure :
    ∀ᶠ n : ℕ in atTop, ∀ (H : Finset ℕ) (a : ℕ → ℕ), H ⊆ interval n →
    (H.card:ℝ) ≤ (n:ℝ)^(0.752:ℝ) → 100000 * (∑ m ∈ H, pressure n a m) ≤ n := by
  have hs := dispersed_0388 (1/(2*200000^2)) (by norm_num)
  filter_upwards [eventually_gt_atTop (1:ℕ),hs,eventually_d_sq] with n hn hh hd H a hH hc
  have hl := hh H a hH hc
  have hj : 2*200000^2*(∑ m ∈ H, (lowerHits n a m)^2) ≤ n := by
    have hh' : (2:ℝ)*200000^2*(∑ m ∈ H, (degree (band n (9/25) 0.388) a m:ℝ)^2) ≤ n := by
      linarith only [hl]
    unfold lowerHits
    exact_mod_cast hh'
  have hd' : ∑ m ∈ H, (d n a m)^2 ≤ 2*n := (sum_le_sum_of_subset hH).trans (hd a)
  have hc' := sum_mul_sq_le_sq_mul_sq H (d n a) (lowerHits n a)
  have hm : 200000*(∑ m ∈ H, d n a m*lowerHits n a m) ≤ n := by
    apply (Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)).mp
    rw [mul_pow]
    calc
      _ ≤ 200000^2 * ((2*n) * ∑ m ∈ H, (lowerHits n a m)^2) :=
        Nat.mul_le_mul_left _ (hc'.trans (Nat.mul_le_mul_right _ hd'))
      _ = n * (2*200000^2 * ∑ m ∈ H, (lowerHits n a m)^2) := by ring
      _ ≤ n*n := Nat.mul_le_mul_left n hj
      _ = n^2 := (sq _).symm
  have hf := sum_le_sum (s:=H) (fun m _ => (pressure_facts hn a m).1)
  rw [← mul_sum] at hf
  omega

theorem demanded_mass :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 28*n ≤
      100000*((∑ m ∈ demanded n a, pressure n a m)+2*(holes n a).length) := by
  have ht := (tendsto_rpow_atTop (show (0:ℝ) < 0.752+2*0.125-1 by norm_num)).comp
    (tendsto_natCast_atTop_atTop (R:=ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually (eventually_ge_atTop 2),
    eventually_d_sq,sparse_pressure,pressure_margin] with n hn hr hd hs hm a
  have hc := AP.upper_card a 0.125 0.752 hn (hd a) hr
  have hu := hs (AP.high n a 0.125) a (filter_subset _ _) hc
  have hh : (∑ m ∈ interval n, pressure n a m) ≤ (∑ m ∈ demanded n a, pressure n a m) +
      (∑ m ∈ AP.high n a 0.125, pressure n a m) := by
    rw [demanded,AP.high,sum_filter,sum_filter,← sum_add_distrib]
    apply sum_le_sum
    intro m _
    by_cases h : (n:ℝ)^(0.125:ℝ) ≤ (d n a m:ℝ)
    · rw [ite_eq_left h]
      omega
    · have h' := lt_of_not_ge h
      rw [ite_eq_right h]
      by_cases hp : 0 < pressure n a m
      · rw [ite_eq_left ⟨hp,h'⟩]
        omega
      · omega
  have := hm a
  omega

theorem holes_of_sparse_demand :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      ((demanded n a).card:ℝ) ≤ (n:ℝ)^(0.752:ℝ) → 27*n ≤ 200000*(holes n a).length := by
  filter_upwards [demanded_mass,sparse_pressure] with n hm hs a h
  have h1 := hs (demanded n a) a (filter_subset _ _) h
  have h2 := hm a
  omega

theorem support_036 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^(0.752:ℝ) < ((demanded n a).card:ℝ) := by
  filter_upwards [holes_of_sparse_demand,eventually_gt_atTop (0:ℕ)] with n hf hn a ha
  apply lt_of_not_ge
  intro hcard
  have h := hf a hcard
  rw [Stair.zero_holes ha,List.length_nil] at h
  omega

theorem both_supports :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      (n:ℝ)^(0.752:ℝ) < ((demanded n a).card:ℝ) ∧
      (n:ℝ)^(0.723:ℝ) < ((AP.criticalMiddle n a 0.139).card:ℝ) := by
  filter_upwards [support_036,AP.eventual_critical_support (b:=0.723) (θ:=0.139)
    (by norm_num) (by norm_num)] with n hf hg a ha
  exact ⟨hf a ha,hg a ha⟩

#print axioms demanded_hits
#print axioms sparse_pressure
#print axioms demanded_mass
#print axioms holes_of_sparse_demand
#print axioms support_036
#print axioms both_supports
end Erdos688.Pack
