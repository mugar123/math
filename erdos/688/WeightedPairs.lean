import Redundancy
import WindowBound

/-!
# Pares con pesos a ambos lados del corte 21/50

Si j y k son los grados inferior y superior, contamos j(j−1)+4jk.
Hasta grado cuatro bastan seis unidades por incidencia redundante.
El margen restante exige un término mixto de tamaño lineal en grados altos.
-/
open Filter Topology
namespace Erdos688.AP
open Window PrimeBridge Bands Energy Finset

noncomputable def base (n : ℕ) := band n (9/25) (21/50)

noncomputable def jB (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := degree (base n) a m

noncomputable def kB (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := d n a m - jB n a m

noncomputable def weightedPairs (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  pairs (jB n a m) + 4*jB n a m*kB n a m

theorem base_split {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    jB n a m + degree (band n (21/50) (1/2)) a m = d n a m := by
  let S := (smallPrimes n).toFinset
  let f := fun p : ℕ => a p % p = m % p
  let g := fun p : ℕ => (p:ℝ) ≤ (n:ℝ)^((21:ℝ)/50)
  have he : degree S a m = d n a m := by
    rw [d, smallHits_eq]
    exact degree_hits a m (smallPrimes_nodup n)
  have hx : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hu := Real.rpow_le_rpow_of_exponent_le hx (show (21:ℝ)/50 ≤ 1/2 by norm_num)
  have hl := Real.rpow_le_rpow_of_exponent_le hx (show (9:ℝ)/25 ≤ 21/50 by norm_num)
  have h₁ : S.filter g = base n := by
    ext p
    rw [mem_filter,show S = _ from smallPrimes_eq_band n hn, mem_band,base,mem_band]
    exact ⟨fun ⟨⟨⟨h,_⟩,hp⟩,h'⟩ => ⟨⟨h,h'⟩,hp⟩,
      fun ⟨⟨h,h'⟩,hp⟩ => ⟨⟨⟨h,h'.trans hu⟩,hp⟩,h'⟩⟩
  have h₂ : (S.filter fun p => ¬g p) = band n (21/50) (1/2) := by
    ext p
    rw [mem_filter,show S = _ from smallPrimes_eq_band n hn,mem_band,mem_band]
    unfold g
    rw [not_le]
    exact ⟨fun ⟨⟨⟨_,h⟩,hp⟩,h'⟩ => ⟨⟨h',h⟩,hp⟩,
      fun ⟨⟨h,h'⟩,hp⟩ => ⟨⟨⟨hl.trans_lt h,h'⟩,hp⟩,h⟩⟩
  rw [jB, ← h₁, ← h₂, ← he]
  simpa only [degree,filter_filter,and_comm] using card_filter_add_card_filter_not (s := S.filter f) g

private theorem weighted_identity (x y : ℕ) :
    (pairs x + 4*x*y) + pairs x + 2*pairs y = 2*pairs (x+y) := by
  have he (z : ℕ) : pairs z + z = z*z := by
    cases z with
    | zero => rfl
    | succ z => simp only [pairs,Nat.succ_sub_one]; ring
  nlinarith only [he x,he y,he (x+y)]

private theorem weighted_total {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) :
    (∑ m ∈ interval n, weightedPairs n a m) + Redundancy.T n (base n) a +
      2*Redundancy.T n (band n (21/50) (1/2)) a = 2*pairCount n a := by
  have he : pairCount n a = ∑ m ∈ interval n, pairs (d n a m) := by
    rw [interval,List.sum_toFinset _ (List.nodup_range' 1)]
    rfl
  rw [he,Redundancy.T,Redundancy.T,interval,
    mul_sum,mul_sum,← sum_add_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro m _
  have hx := base_split hn a m
  rw [weightedPairs,kB,← hx,Nat.add_sub_cancel_left]
  exact weighted_identity _ _

private theorem band_upper {u v : ℝ} (hu : 0 < u) (huv : u < v) (hv : v ≤ 1/2)
    (A : ℕ) (h : Real.log (v/u)^2 < (A:ℝ)/1000000) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 1000000*Redundancy.T n (band n u v) a ≤ A*n := by
  classical
  let good := fun n a => 1000000*Redundancy.T n (band n u v) a ≤ A*n
  have hex : ∀ n : ℕ, ∃ a, good n a → ∀ b, good n b := by
    intro n
    by_cases h : ∀ b, good n b
    · exact ⟨fun _ => 0, fun _ => h⟩
    obtain ⟨a,ha⟩ := not_forall.mp h
    exact ⟨a,fun e => (ha e).elim⟩
  choose a ha using hex
  have hm := tendsto_band_pairs (P := fun n => (band n u v).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hu huv hv a
  filter_upwards [eventually_gt_atTop (0:ℕ), hm.eventually_lt_const h] with n hn he
  apply ha n
  unfold good
  rw [Redundancy.T_eq_jointCount]
  have hh := (div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (by norm_num)).mp he
  rw [mul_comm _ (1000000:ℝ)] at hh
  exact_mod_cast hh.le

theorem weighted_lower :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      13126*n ≤ 100000 * ∑ m ∈ interval n, weightedPairs n a m := by
  have hx : Real.log ((21/50)/(9/25))^2 < 23763/1000000 := by
    have hu : Real.log ((21/50)/(9/25)) < 154151/1000000 := by
      apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < (21/50)/(9/25))).mpr
      refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 7)
      norm_num [Finset.sum_range_succ, Nat.factorial]
    have hpos := Real.log_pos (by norm_num : (1:ℝ) < (21/50)/(9/25))
    exact lt_of_le_of_lt (pow_le_pow_left₀ hpos.le hu.le 2) (by norm_num)
  have hy : Real.log ((1/2)/(21/50))^2 < 30400/1000000 := by
    have hu : Real.log ((1/2)/(21/50)) < 174354/1000000 := by
      apply (Real.log_lt_iff_lt_exp (by norm_num : (0:ℝ) < (1/2)/(21/50))).mpr
      refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 7)
      norm_num [Finset.sum_range_succ, Nat.factorial]
    have hpos := Real.log_pos (by norm_num : (1:ℝ) < (1/2)/(21/50))
    exact lt_of_le_of_lt (pow_le_pow_left₀ hpos.le hu.le 2) (by norm_num)
  have hz : 107914/1000000 < Real.log (25/18)^2 := by
    exact lt_of_lt_of_le (by norm_num) (pow_le_pow_left₀ (by norm_num) log_lower.le 2)
  filter_upwards [eventually_gt_atTop (1:ℕ),
    band_upper (u := 9/25) (v := 21/50) (by norm_num) (by norm_num) (by norm_num) 23763 (by exact_mod_cast hx),
    band_upper (u := 21/50) (v := 1/2) (by norm_num) (by norm_num) (by norm_num) 30400 (by exact_mod_cast hy),
    eventually_pairCount_mem (lt_mem_nhds hz)] with n hn h₁ h₂ h₃ a
  have h₄ : 107914/1000000 < (pairCount n a : ℝ)/n := h₃ a
  have hp := (div_lt_div_iff₀ (by norm_num) (Nat.cast_pos.mpr (show 0 < n by omega))).mp h₄
  rw [mul_comm _ (1000000:ℝ)] at hp
  have hp' : 107914*n ≤ 1000000 * pairCount n a := by exact_mod_cast hp.le
  have hl := h₁ a
  have hu := h₂ a
  have he := weighted_total hn a
  unfold base at he
  omega

/-- La holgura es 0,00130 n respecto de seis veces la redundancia. -/
theorem weighted_margin :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      13*n + 60000 * Rows.redundancy n a ≤ 10000 * ∑ m ∈ interval n, weightedPairs n a m := by
  filter_upwards [weighted_lower, eventually_capacity_le] with n hl hc a ha
  have hr := Rows.redundancy_le n a
  rw [Stair.zero_holes ha,List.length_nil] at hr
  have := hl a
  omega

private theorem weighted_point (j k t : ℕ) (h : j+k ≤ t) :
    pairs j + 4*j*k ≤ 6*(t-1) + 4*(if 5 ≤ j+k then (j+k)*j else 0) := by
  by_cases hd : 5 ≤ j+k
  · rw [ite_eq_left hd,pairs]
    have h₁ := Nat.mul_le_mul_left j (Nat.sub_le j 1)
    nlinarith
  · rw [ite_eq_right hd]
    have hj : j ≤ 4 := by omega
    have hk : k ≤ 4 := by omega
    interval_cases j <;> interval_cases k <;> norm_num [pairs] <;> omega

theorem weighted_large :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      13*n ≤ 40000 * ∑ m ∈ (interval n).filter (fun m => 5 ≤ d n a m),
        d n a m * jB n a m := by
  filter_upwards [weighted_margin, eventually_gt_atTop (1:ℕ)] with n hw hn a ha
  have hp (m : ℕ) (_ : m ∈ interval n) :
      weightedPairs n a m ≤ 6*(total (primes n) a m - 1) +
        4*(if 5 ≤ d n a m then d n a m * jB n a m else 0) := by
    have he : jB n a m + kB n a m = d n a m := by
      have := base_split hn a m
      unfold kB
      omega
    have ht : d n a m ≤ total (primes n) a m := List.length_filter_le _ _
    have h := weighted_point (jB n a m) (kB n a m) _ (he.le.trans ht)
    rwa [he] at h
  have h := sum_le_sum hp
  rw [sum_add_distrib,← mul_sum,← mul_sum,← sum_filter] at h
  have hw' := hw a ha
  unfold Rows.redundancy at hw'
  unfold interval at h ⊢
  unfold interval at hw'
  omega

#print axioms base_split
#print axioms weighted_lower
#print axioms weighted_margin
#print axioms weighted_large
end Erdos688.AP
