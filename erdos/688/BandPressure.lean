import BandFusion

/-!
# Pares que tocan la franja baja en el corte 9/25

Se descuentan los pares con ambos primos por encima de n^0,388 y el
doble de la redundancia. La desigualdad conserva el número de huecos.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands
open Peak (holes)

noncomputable def lowerHits (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  degree (band n (9/25) 0.388) a m

noncomputable def upperHits (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  degree (band n 0.388 (1/2)) a m

noncomputable def pressure (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  pairs (d n a m) - pairs (upperHits n a m) - 2*(total (primes n) a m-1)

theorem split_hits {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    d n a m = lowerHits n a m + upperHits n a m := by
  rw [lowerHits,upperHits,← degree_partition (by norm_num) (by norm_num) hn.le,
    ← smallPrimes_eq_band n hn,degree_hits a m (smallPrimes_nodup n),d,smallHits_eq]

theorem pressure_point {j k t : ℕ} (ht : j+k ≤ t) :
    pairs (j+k) - pairs k - 2*(t-1) ≤ 2*((j+k)*j) ∧
    (0 < pairs (j+k) - pairs k - 2*(t-1) → 3 ≤ j+k ∧ 2 ≤ j) := by
  have he (z : ℕ) : pairs z + z = z*z := by
    cases z with
    | zero => rfl
    | succ z => simp only [pairs,Nat.succ_sub_one];ring
  have h : pairs (j+k) = pairs j + 2*j*k + pairs k := by
    nlinarith only [he (j+k),he j,he k]
  constructor
  · have H : pairs (j+k) ≤ 2*((j+k)*j)+pairs k := by
      nlinarith only [h,he j,Nat.zero_le j,
        Nat.zero_le (j*j)]
    omega
  · intro hh
    by_cases hj : 2 ≤ j
    · refine ⟨?_,hj⟩
      by_contra! hlt
      have hj' : j=2 := by omega
      have hk : k=0 := by omega
      rw [hj',hk] at hh
      norm_num [pairs] at hh
      omega
    · have h' : j ≤ 1 := by omega
      interval_cases j <;> norm_num [pairs] at h hh
      omega

theorem pressure_facts {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    pressure n a m ≤ 2*(d n a m*lowerHits n a m) ∧
    (0 < pressure n a m → 3 ≤ d n a m ∧ 2 ≤ lowerHits n a m) := by
  have ht : d n a m ≤ total (primes n) a m := List.length_filter_le _ _
  unfold pressure
  rw [split_hits hn a m] at ht ⊢
  exact pressure_point ht

theorem upper_pairs :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      1000000*Redundancy.T n (band n 0.388 (1/2)) a ≤ 64319*n := by
  have h : Real.log ((1/2)/0.388)^2 < 64319/1000000 := by
    have hu : Real.log ((1/2)/0.388) < 0.25361 := by
      apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < (1/2)/0.388)).mpr
      refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 7)
      norm_num [sum_range_succ,Nat.factorial]
    have hpos := Real.log_pos (by norm_num : (1:ℝ) < (1/2)/0.388)
    exact lt_of_le_of_lt (pow_le_pow_left₀ hpos.le hu.le 2) (by norm_num)
  classical
  let good := fun n a => 1000000*Redundancy.T n (band n 0.388 (1/2)) a ≤ 64319*n
  have hx : ∀ n : ℕ, ∃ a, good n a → ∀ b, good n b := by
    intro n
    by_cases hw : ∀ b, good n b
    · exact ⟨fun _ => 0,fun _ => hw⟩
    obtain ⟨a,ha⟩ := not_forall.mp hw
    exact ⟨a,fun e => (ha e).elim⟩
  choose a ha using hx
  have hm := tendsto_band_pairs (P:=fun n => (band n 0.388 (1/2)).toList)
    (u:=0.388) (v:=1/2) (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _)
    (by norm_num) (by norm_num) le_rfl a
  filter_upwards [eventually_gt_atTop (0:ℕ),hm.eventually_lt_const h] with n hn he
  apply ha n
  unfold good
  rw [Redundancy.T_eq_jointCount]
  have hh := (div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (by norm_num)).mp he
  rw [mul_comm _ (1000000:ℝ)] at hh
  exact_mod_cast hh.le

theorem pressure_margin :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      29*n ≤ 100000*((∑ m ∈ interval n, pressure n a m)+2*(holes n a).length) := by
  have hz : 107914/1000000 < Real.log (25/18)^2 := by
    exact lt_of_lt_of_le (by norm_num) Color.log_small_sq_precise.le
  filter_upwards [eventually_gt_atTop (0:ℕ), Color.eventually_capacity_tight, upper_pairs,
    eventually_pairCount_mem (lt_mem_nhds hz)] with n hn hc hu hh a
  have hl : 107914/1000000 < (pairCount n a:ℝ)/n := hh a
  have hp := (div_lt_div_iff₀ (by norm_num) (Nat.cast_pos.mpr hn)).mp hl
  rw [mul_comm _ (1000000:ℝ)] at hp
  have hp' : 107914*n ≤ 1000000*pairCount n a := by exact_mod_cast hp.le
  have h (m : ℕ) : pairs (d n a m) ≤ pairs (upperHits n a m) +
      2*(total (primes n) a m-1)+pressure n a m := by unfold pressure;omega
  have hs := sum_le_sum (s:=interval n) (fun m _ => h m)
  rw [sum_add_distrib,sum_add_distrib,← mul_sum] at hs
  have he : pairCount n a = ∑ m ∈ interval n, pairs (d n a m) := by
    rw [interval,List.sum_toFinset _ (List.nodup_range' 1)]
    rfl
  rw [← he] at hs
  change pairCount n a ≤ Redundancy.T n (band n 0.388 (1/2)) a +
    2*Rows.redundancy n a + (∑ m ∈ interval n, pressure n a m) at hs
  have hr := Rows.redundancy_le n a
  have hw := hu a
  omega

#print axioms pressure_facts
#print axioms upper_pairs
#print axioms pressure_margin
end Erdos688.Pack
