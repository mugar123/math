import MassLower
import Rectangle

/-!
# Erdős 688 · B-03, dos franjas de primos

Para 0 < u < v ≤ 1, todo d < log(v/u) es una cota inferior eventual
para la suma de ⌊n/p⌋ dividida por n sobre los primos de (n^u, n^v].
El coste de redondear los pares en el rectángulo es o(n) porque los
exponentes superiores de las dos franjas suman 1.
-/

open Filter
namespace Erdos688.Bands
open PrimeBridge

noncomputable def band (n : ℕ) (u v : ℝ) : Finset ℕ :=
  (Finset.Ioc ⌊(n : ℝ) ^ u⌋₊ ⌊(n : ℝ) ^ v⌋₊).filter Nat.Prime

theorem mem_band (n p : ℕ) (u v : ℝ) :
    p ∈ band n u v ↔ ((n : ℝ) ^ u < (p : ℝ) ∧ (p : ℝ) ≤ (n : ℝ) ^ v) ∧ p.Prime := by
  simp only [band, Finset.mem_filter, Finset.mem_Ioc,
    Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _),
    Nat.le_floor_iff (Real.rpow_nonneg (Nat.cast_nonneg n) _)]

theorem count_small {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ x : ℝ in atTop, x⁻¹ * (Nat.primeCounting ⌊x⌋₊ : ℝ) ≤ ε := by
  have hlog := Real.tendsto_log_atTop.const_div_atTop 2
  filter_upwards [primeCounting_ratio_upper (by norm_num : (1:ℝ) < 2), eventually_gt_atTop (1:ℝ),
    hlog.eventually_lt_const hε] with x hx hx1 hl
  have hx0 := zero_lt_one.trans hx1
  refine (mul_le_mul_of_nonneg_left hx (by positivity : 0 ≤ x⁻¹)).trans ?_
  change 2 / Real.log x < ε at hl
  refine le_trans (le_of_eq ?_) hl.le
  have := Real.log_pos hx1
  field_simp

theorem eventually_band_mass {u v d : ℝ} (hu : 0 < u) (huv : u < v)
    (hd : 0 ≤ d) (hlog : d < Real.log (v / u)) :
    ∀ᶠ n : ℕ in atTop, d ≤ ∑ p ∈ band n u v, (p : ℝ)⁻¹ := by
  have hpos := hd.trans_lt hlog
  obtain ⟨c, hc, hc1⟩ := exists_between ((div_lt_one hpos).mpr hlog)
  have hc0 := (div_nonneg hd hpos.le).trans hc.le
  have heps := sub_pos.mpr ((div_lt_iff₀ hpos).mp hc)
  obtain ⟨T, hT⟩ := eventually_atTop.1 (primeCounting_ratio_lower hc1)
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop hu).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), hy.eventually (eventually_ge_atTop T),
    hy.eventually (eventually_gt_atTop 1), hy.eventually (count_small heps)]
    with n hn hTn hn1 hcnt
  let y := (n : ℝ) ^ u
  change T ≤ y at hTn
  change 1 < y at hn1
  change y⁻¹ * (Nat.primeCounting ⌊y⌋₊ : ℝ) ≤ c * Real.log (v / u) - d at hcnt
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hle : y ≤ (n:ℝ) ^ v := Real.rpow_le_rpow_of_exponent_le hn'.le huv.le
  have hb := abel_lower hn1 hle hc0 (fun t ht => hT t (hTn.trans ht))
  have he : Real.log (Real.log ((n:ℝ) ^ v)) - Real.log (Real.log y) = Real.log (v / u) := by
    dsimp [y]
    have hv := hu.trans huv
    rw [Real.log_rpow hn0, Real.log_rpow hn0, Real.log_mul hv.ne' (Real.log_pos hn').ne',
      Real.log_mul hu.ne' (Real.log_pos hn').ne', Real.log_div hv.ne' hu.ne']
    ring
  rw [he] at hb
  have hh := le_trans (show d ≤ c * Real.log (v / u) -
    y⁻¹ * (Nat.primeCounting ⌊y⌋₊ : ℝ) by linarith) hb
  rw [band, Finset.sum_filter]
  simpa [primeIndicator, y] using hh

theorem eventually_band_length {P : ℕ → List ℕ} {u v ε : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hv : 0 < v) (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ((P n).length : ℝ) ≤ (n : ℝ) ^ v * ε := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop hv).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), hy.eventually (count_small hε)] with n hn hcnt
  let y := (n : ℝ) ^ v
  change y⁻¹ * (Nat.primeCounting ⌊y⌋₊ : ℝ) ≤ ε at hcnt
  have hy0 : 0 < y := Real.rpow_pos_of_pos (Nat.cast_pos.mpr (zero_lt_one.trans hn)) _
  rw [inv_mul_le_iff₀ hy0] at hcnt
  refine le_trans (Nat.cast_le.mpr ?_) hcnt
  rw [← List.toFinset_card_of_nodup (hnd n), hP n hn, ← Nat.primesLE_card_eq_primeCounting]
  apply Finset.card_le_card
  intro p hp
  obtain ⟨h, hpr⟩ := Finset.mem_filter.mp hp
  exact Nat.mem_primesLE.mpr ⟨(Finset.mem_Ioc.mp h).2, hpr⟩

theorem floor_loss (n : ℕ) (P : List ℕ) (hnd : P.Nodup) (hp : ∀ p ∈ P, 0 < p) :
    (n : ℝ) * (∑ p ∈ P.toFinset, (p : ℝ)⁻¹) ≤
      ((P.map (fun p => n / p)).sum : ℝ) + P.length := by
  rw [← List.sum_toFinset _ hnd, Nat.cast_sum,
    ← List.toFinset_card_of_nodup hnd, Finset.mul_sum]
  have hcard : (P.toFinset.card : ℝ) = ∑ _p ∈ P.toFinset, (1 : ℝ) := by simp
  rw [hcard, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun p h => ?_
  have hpos := hp p (List.mem_toFinset.mp h)
  have hpos' : (0 : ℝ) < p := Nat.cast_pos.mpr hpos
  rw [← div_eq_mul_inv, div_le_iff₀ hpos', mul_comm _ (p : ℝ)]
  exact_mod_cast (Nat.lt_mul_div_succ n hpos).le

theorem eventually_band_sum {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ 1)
    {A B : ℕ} (hB : 0 < B) (hlog : (A : ℝ) / B < Real.log (v / u)) :
    ∀ᶠ n : ℕ in atTop, A * n ≤ B * ((P n).map (fun p => n / p)).sum := by
  obtain ⟨d, hd, hd'⟩ := exists_between hlog
  have hε := sub_pos.mpr hd
  filter_upwards [eventually_gt_atTop (1:ℕ),
    eventually_band_mass hu huv ((by positivity : (0:ℝ) ≤ A / B).trans hd.le) hd',
    eventually_band_length hnd hP (hu.trans huv) hε] with n hn hm hl
  rw [← hP n hn] at hm
  have hp : ∀ p ∈ P n, 0 < p := by
    intro p h
    have hh := List.mem_toFinset.mpr h
    rw [hP n hn, mem_band] at hh
    exact hh.2.pos
  have hs := (mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg n)).trans (floor_loss n _ (hnd n) hp)
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hnv : (n:ℝ) ^ v ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using Real.rpow_le_rpow_of_exponent_le hn'.le hv
  have hb := hl.trans (mul_le_mul_of_nonneg_right hnv hε.le)
  rw [mul_sub, ← mul_div_assoc, mul_comm _ (A:ℝ)] at hb
  have h' : (A : ℝ) * n / B ≤ (((P n).map (fun p => n / p)).sum : ℝ) := by linarith
  rw [div_le_iff₀ (Nat.cast_pos.mpr hB), mul_comm _ (B:ℝ)] at h'
  exact_mod_cast h'

private theorem left_nd (n : ℕ) : (leftPrimes n).Nodup :=
  List.Nodup.sublist List.filter_sublist (smallPrimes_nodup n)

private theorem right_nd (n : ℕ) : (rightPrimes n).Nodup :=
  List.Nodup.sublist List.filter_sublist (primes_nodup n)

theorem left_set_eq (n : ℕ) (hn : 1 < n) :
    (leftPrimes n).toFinset = band n (9 / 25) (43 / 100) := by
  ext p
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hc : p ^ 100 ≤ n ^ 43 ↔ (p:ℝ) ≤ (n:ℝ) ^ ((43:ℝ) / 100) := by
    simpa only [Nat.cast_ofNat, not_lt] using
      (not_congr (rational_cut_iff n p 43 (k := 100) (by decide))).symm
  have hsq : (n:ℝ) ^ ((43:ℝ) / 100) ≤ Real.sqrt n := by
    rw [Real.sqrt_eq_rpow]
    exact Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num)
  rw [leftPrimes, List.mem_toFinset, List.mem_filter, ← List.mem_toFinset, smallPrimes_eq n,
    Finset.mem_filter, Finset.mem_Ioc, Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _),
    Nat.le_floor_iff (Real.sqrt_nonneg _), decide_eq_true_eq, hc, mem_band]
  exact ⟨fun ⟨⟨⟨h, _⟩, hp⟩, h2⟩ => ⟨⟨h, h2⟩, hp⟩,
    fun ⟨⟨h, h2⟩, hp⟩ => ⟨⟨⟨h, h2.trans hsq⟩, hp⟩, h2⟩⟩

theorem right_set_eq (n : ℕ) (hn : 1 < n) :
    (rightPrimes n).toFinset = band n (1 / 2) (57 / 100) := by
  ext p
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hc : p ^ 100 ≤ n ^ 57 ↔ (p:ℝ) ≤ (n:ℝ) ^ ((57:ℝ) / 100) := by
    simpa only [Nat.cast_ofNat, not_lt] using
      (not_congr (rational_cut_iff n p 57 (k := 100) (by decide))).symm
  have he : n < p * p ↔ (n:ℝ) ^ ((1:ℝ) / 2) < (p:ℝ) := by
    simpa only [Nat.cast_ofNat, pow_two] using (reciprocal_cut_iff n p (k := 2) (by decide)).symm
  have hlo : (n:ℝ) ^ ((9:ℝ) / 25) ≤ (n:ℝ) ^ ((1:ℝ) / 2) :=
    Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num)
  have hhi : (n:ℝ) ^ ((57:ℝ) / 100) ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using
      Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num : (57:ℝ)/100 ≤ 1)
  have ht : n ^ 9 < p ^ 25 ↔ (n:ℝ) ^ ((9:ℝ) / 25) < (p:ℝ) := by
    simpa only [Nat.cast_ofNat] using (rational_cut_iff n p 9 (k := 25) (by decide)).symm
  rw [rightPrimes, List.mem_toFinset, List.mem_filter, mem_primes, Admissible,
    ← prime_iff_isPrime, ht, decide_eq_true_eq, he, hc, mem_band]
  exact ⟨fun ⟨⟨hp, _, _⟩, h, h2⟩ => ⟨⟨h, h2⟩, hp⟩,
    fun ⟨⟨h, h2⟩, hp⟩ => ⟨⟨hp, hlo.trans_lt h, Nat.cast_le.mp (h2.trans hhi)⟩, h, h2⟩⟩

theorem eventually_left :
    ∀ᶠ n : ℕ in atTop, 177 * n ≤ 1000 * ((leftPrimes n).map (fun p => n / p)).sum := by
  refine eventually_band_sum left_nd left_set_eq (by norm_num) (by norm_num)
    (by norm_num) (by decide) ?_
  rw [show (43:ℝ) / 100 / (9 / 25) = 1 + 7 / 36 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 7/36)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 2) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem eventually_right :
    ∀ᶠ n : ℕ in atTop, 130 * n ≤ 1000 * ((rightPrimes n).map (fun p => n / p)).sum := by
  refine eventually_band_sum right_nd right_set_eq (by norm_num) (by norm_num)
    (by norm_num) (by decide) ?_
  rw [show (57:ℝ) / 100 / (1 / 2) = 1 + 7 / 50 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 7/50)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 2) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem eventually_product :
    ∀ᶠ n : ℕ in atTop, 100000 * (leftPrimes n).length * (rightPrimes n).length ≤ n := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    eventually_band_length left_nd left_set_eq (by norm_num) (by norm_num : (0:ℝ) < 1 / 1000),
    eventually_band_length right_nd right_set_eq (by norm_num) (by norm_num : (0:ℝ) < 1 / 100)]
    with n hn hl hr
  have h := mul_le_mul hl hr (Nat.cast_nonneg _) (by positivity)
  rw [mul_mul_mul_comm ((n:ℝ) ^ ((43:ℝ) / 100)), ← Real.rpow_add (Nat.cast_pos.mpr hn),
    show (43:ℝ) / 100 + 57 / 100 = 1 by norm_num, Real.rpow_one] at h
  have h' : (100000:ℝ) * (leftPrimes n).length * (rightPrimes n).length ≤ n := by
    linarith
  exact_mod_cast h'

#print axioms eventually_band_sum
#print axioms eventually_left
#print axioms eventually_right
#print axioms eventually_product

end Erdos688.Bands
