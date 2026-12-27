import ErrorTerm
import Capacity

/-!
# Erdős 688 · A-02, estimación inferior para los pares

Sumación de Abel entre n^(9/25) y √n. La diferencia de logaritmos iterados
es exactamente log (25/18). Controlamos el error de redondeo por π(√n).
-/

open Filter MeasureTheory
namespace Erdos688.PrimeBridge

theorem primeCounting_ratio_lower {c : ℝ} (hc : c < 1) :
    ∀ᶠ x : ℝ in atTop, c * (x / Real.log x) ≤ (Nat.primeCounting ⌊x⌋₊ : ℝ) := by
  have h := (Asymptotics.isEquivalent_iff_tendsto_one (by
    filter_upwards [eventually_gt_atTop (1 : ℝ)] with x hx
    exact (div_pos (zero_lt_one.trans hx) (Real.log_pos hx)).ne')).mp Nat.isEquivalent_primeCounting
  filter_upwards [eventually_gt_atTop (1 : ℝ), h.eventually_const_lt hc] with x hx he
  exact ((lt_div_iff₀ (div_pos (zero_lt_one.trans hx) (Real.log_pos hx))).mp he).le

theorem abel_lower {a b c : ℝ} (ha : 1 < a) (hab : a ≤ b) (hc : 0 ≤ c)
    (hπ : ∀ t ≥ a, c * (t / Real.log t) ≤ (Nat.primeCounting ⌊t⌋₊ : ℝ)) :
    c * (Real.log (Real.log b) - Real.log (Real.log a)) -
      a⁻¹ * (Nat.primeCounting ⌊a⌋₊ : ℝ) ≤
    ∑ k ∈ Finset.Ioc ⌊a⌋₊ ⌊b⌋₊, (k : ℝ)⁻¹ * primeIndicator k := by
  have ha0 := zero_lt_one.trans ha
  have hd : ∀ t ∈ Set.Icc a b, DifferentiableAt ℝ (fun x : ℝ => x⁻¹) t := by
    intro t ht
    exact differentiableAt_inv (ha0.trans_le ht.1).ne'
  have hg : IntegrableOn (fun x : ℝ => (x ^ 2)⁻¹) (Set.Icc a b) := by
    refine ContinuousOn.integrableOn_Icc fun t ht => ContinuousAt.continuousWithinAt ?_
    have ht0 := (ha0.trans_le ht.1).ne'
    fun_prop (disch := positivity)
  have hi : IntegrableOn (deriv (fun x : ℝ => x⁻¹)) (Set.Icc a b) := by
    rw [deriv_inv']
    exact hg.neg
  have hgi := (integrableOn_mul_sum_Icc primeIndicator (m := 0) ha0.le hg).mono_set
    Set.Ioc_subset_Icc_self
  simp only [primeIndicator_sum_eq] at hgi
  have hInt : (∫ t in Set.Ioc a b, c * (t⁻¹ / Real.log t)) ≤
      ∫ t in Set.Ioc a b, (t ^ 2)⁻¹ * (Nat.primeCounting ⌊t⌋₊ : ℝ) := by
    refine integral_mono_of_nonneg ?_ hgi ?_
    · filter_upwards [ae_restrict_mem (μ := volume) (measurableSet_Ioc (a := a) (b := b))] with t ht
      change 0 ≤ c * (t⁻¹ / Real.log t)
      exact mul_nonneg hc (div_nonneg (inv_nonneg.mpr (ha0.trans ht.1).le)
        (Real.log_pos (ha.trans ht.1)).le)
    · filter_upwards [ae_restrict_mem (μ := volume) (measurableSet_Ioc (a := a) (b := b))] with t ht
      have ht0 := (ha0.trans ht.1).ne'
      change c * (t⁻¹ / Real.log t) ≤ (t ^ 2)⁻¹ * (Nat.primeCounting ⌊t⌋₊ : ℝ)
      refine le_trans ?_ (mul_le_mul_of_nonneg_left (hπ t ht.1.le) (by positivity : 0 ≤ (t ^ 2)⁻¹))
      apply le_of_eq
      have hlog := (Real.log_pos (ha.trans ht.1)).ne'
      field_simp
  rw [integral_const_mul, ← intervalIntegral.integral_of_le hab,
    integral_inv_div_log ha (ha.trans_le hab)] at hInt
  rw [sum_mul_eq_sub_sub_integral_mul primeIndicator ha0.le hab hd hi]
  simp only [primeIndicator_sum_eq, deriv_inv, neg_mul, integral_neg, sub_neg_eq_add]
  have hb : 0 < b := ha0.trans_le hab
  linarith [show 0 ≤ b⁻¹ * (Nat.primeCounting ⌊b⌋₊ : ℝ) by positivity]
theorem log_lower : 3285039 / 10000000 < Real.log (25 / 18) := by
  rw [show (25:ℝ) / 18 = 1 + 7 / 18 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 7/18)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum
    (Finset.range 5) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem eventually_count_small_real :
    ∀ᶠ x : ℝ in atTop, x⁻¹ * (Nat.primeCounting ⌊x⌋₊ : ℝ) ≤ 1 / 10000000 := by
  have hlog := Real.tendsto_log_atTop.const_div_atTop 2
  filter_upwards [primeCounting_ratio_upper (by norm_num : (1:ℝ) < 2), eventually_gt_atTop (1:ℝ),
    hlog.eventually_lt_const (by norm_num : (0:ℝ) < 1/10000000)] with x hx hx1 hl
  have hx0 := zero_lt_one.trans hx1
  refine (mul_le_mul_of_nonneg_left hx (by positivity : 0 ≤ x⁻¹)).trans ?_
  change 2 / Real.log x < (1:ℝ)/10000000 at hl
  refine le_trans (le_of_eq ?_) hl.le
  have := Real.log_pos hx1
  field_simp

theorem eventually_small_mass :
    ∀ᶠ n : ℕ in atTop, (328503:ℝ) / 1000000 ≤
      ∑ k ∈ Finset.Ioc ⌊(n : ℝ) ^ ((9:ℝ)/25)⌋₊ ⌊Real.sqrt n⌋₊, (k : ℝ)⁻¹ * primeIndicator k := by
  obtain ⟨T, hT⟩ := eventually_atTop.1
    (primeCounting_ratio_lower (by norm_num : (999999:ℝ)/1000000 < 1))
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 9/25)).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), hy.eventually (eventually_ge_atTop T),
    hy.eventually (eventually_gt_atTop 1), hy.eventually eventually_count_small_real]
    with n hn hTn hn1 hcnt
  let y := (n : ℝ) ^ ((9:ℝ)/25)
  change T ≤ y at hTn
  change 1 < y at hn1
  change y⁻¹ * (Nat.primeCounting ⌊y⌋₊ : ℝ) ≤ 1 / 10000000 at hcnt
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hle : y ≤ Real.sqrt n := by
    rw [Real.sqrt_eq_rpow]
    exact Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num : (9:ℝ)/25 ≤ 1/2)
  have hb := abel_lower (c:=(999999:ℝ)/1000000) hn1 hle (by norm_num)
    (fun t ht => hT t (hTn.trans ht))
  refine le_trans ?_ hb
  have he : Real.log (Real.log (Real.sqrt n)) - Real.log (Real.log y) = Real.log (25 / 18) := by
    dsimp [y]
    rw [Real.sqrt_eq_rpow, Real.log_rpow hn0, Real.log_rpow hn0,
      Real.log_mul (by norm_num : (1:ℝ)/2 ≠ 0) (Real.log_pos hn').ne',
      Real.log_mul (by norm_num : (9:ℝ)/25 ≠ 0) (Real.log_pos hn').ne',
      show (25:ℝ)/18 = ((1:ℝ)/2)/((9:ℝ)/25) by norm_num,
      Real.log_div (by norm_num : (1:ℝ)/2 ≠ 0) (by norm_num : (9:ℝ)/25 ≠ 0)]
    ring
  rw [he]
  linarith [log_lower]

#print axioms eventually_small_mass

theorem smallPrimes_nodup (n : ℕ) : (smallPrimes n).Nodup :=
  List.Nodup.sublist List.filter_sublist (primes_nodup n)

theorem smallPrimes_eq (n : ℕ) :
    (smallPrimes n).toFinset =
    (Finset.Ioc ⌊(n : ℝ) ^ ((9:ℝ)/25)⌋₊ ⌊Real.sqrt n⌋₊).filter Nat.Prime := by
  ext p
  have hc : (n : ℝ) ^ ((9 : ℝ) / 25) < (p : ℝ) ↔ n ^ 9 < p ^ 25 := by
    simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
  have he : (p : ℝ) ≤ Real.sqrt n ↔ p * p ≤ n := by
    rw [Real.le_sqrt (Nat.cast_nonneg p) (Nat.cast_nonneg n), pow_two]
    exact_mod_cast Iff.rfl
  simp only [List.mem_toFinset, smallPrimes, List.mem_filter, mem_primes, Admissible,
    decide_eq_true_eq, Finset.mem_filter, Finset.mem_Ioc, Nat.le_floor_iff (Real.sqrt_nonneg _),
    Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _), hc, prime_iff_isPrime, he]
  exact ⟨fun ⟨⟨hp, h, _⟩, h2⟩ => ⟨⟨h, h2⟩, hp⟩,
    fun ⟨⟨h, h2⟩, hp⟩ => ⟨⟨hp, h, (Nat.le_mul_of_pos_right _ (by have := hp.1; omega)).trans h2⟩, h2⟩⟩

theorem smallPrimes_length_le (n : ℕ) :
    (smallPrimes n).length ≤ Nat.primeCounting ⌊Real.sqrt n⌋₊ := by
  rw [← List.toFinset_card_of_nodup (smallPrimes_nodup n), smallPrimes_eq,
    ← Nat.primesLE_card_eq_primeCounting]
  apply Finset.card_le_card
  intro p hp
  obtain ⟨h, hpr⟩ := Finset.mem_filter.mp hp
  exact Nat.mem_primesLE.mpr ⟨(Finset.mem_Ioc.mp h).2, hpr⟩

theorem eventually_smallPrimes_length_real :
    ∀ᶠ n : ℕ in atTop, ((smallPrimes n).length : ℝ) ≤ Real.sqrt n / 1000000 := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := Real.tendsto_sqrt_atTop.comp hnat
  filter_upwards [eventually_gt_atTop (0:ℕ), hy.eventually eventually_count_small_real] with n hn h
  change (Real.sqrt n)⁻¹ * (Nat.primeCounting ⌊Real.sqrt n⌋₊ : ℝ) ≤ 1 / 10000000 at h
  have hy0 : 0 < Real.sqrt n := by positivity
  refine (Nat.cast_le.mpr (smallPrimes_length_le n)).trans ?_
  rw [inv_mul_le_iff₀ hy0] at h
  linarith

theorem eventually_smallPrimes_length_sq :
    ∀ᶠ n : ℕ in atTop, 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n := by
  filter_upwards [eventually_smallPrimes_length_real] with n h
  have h' : (1000 : ℝ) * (smallPrimes n).length ≤ Real.sqrt n := by
    linarith [Real.sqrt_nonneg (n : ℝ)]
  have hs := (Real.le_sqrt (by positivity) (Nat.cast_nonneg n)).mp h'
  rw [pow_two, mul_mul_mul_comm] at hs
  norm_num at hs
  rw [Nat.mul_assoc]
  exact_mod_cast hs

/-- La pérdida al redondear hacia abajo es a lo sumo la cantidad de primos. -/
theorem mass_le_simpleSum (n : ℕ) :
    (n : ℝ) * (∑ p ∈ (smallPrimes n).toFinset, (p : ℝ)⁻¹) ≤
      (simpleSum n : ℝ) + (smallPrimes n).length := by
  rw [simpleSum, ← List.sum_toFinset _ (smallPrimes_nodup n), Nat.cast_sum,
    ← List.toFinset_card_of_nodup (smallPrimes_nodup n), Finset.mul_sum]
  have hcard : ((smallPrimes n).toFinset.card : ℝ) = ∑ _p ∈ (smallPrimes n).toFinset, (1 : ℝ) := by
    simp
  rw [hcard, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun p hp => ?_
  have hpos := (Finset.mem_filter.mp ((smallPrimes_eq n) ▸ hp)).2.pos
  have hpos' : (0 : ℝ) < p := Nat.cast_pos.mpr hpos
  rw [← div_eq_mul_inv, div_le_iff₀ hpos', mul_comm _ (p : ℝ)]
  exact_mod_cast (Nat.lt_mul_div_succ n hpos).le

theorem eventually_simpleSum_lower :
    ∀ᶠ n : ℕ in atTop, 3285 * n ≤ 10000 * simpleSum n := by
  filter_upwards [eventually_small_mass, eventually_smallPrimes_length_real,
    eventually_ge_atTop (1:ℕ)] with n h hl hn
  have hmass : (328503:ℝ) / 1000000 ≤
      ∑ p ∈ (smallPrimes n).toFinset, (p : ℝ)⁻¹ := by
    rw [smallPrimes_eq, Finset.sum_filter]
    simpa [primeIndicator] using h
  have hb := (mul_le_mul_of_nonneg_left hmass (Nat.cast_nonneg n)).trans (mass_le_simpleSum n)
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have hsq : Real.sqrt n ≤ (n : ℝ) :=
    Real.sqrt_le_iff.mpr ⟨Nat.cast_nonneg n, by nlinarith⟩
  have h' : (3285:ℝ) * n ≤ 10000 * (simpleSum n : ℝ) := by linarith
  exact_mod_cast h'
#print axioms eventually_simpleSum_lower
#print axioms eventually_smallPrimes_length_sq

theorem eventually_pairFloor_lower :
    ∀ᶠ n : ℕ in atTop, 1079 * n ≤ 10000 * pairFloor n := by
  filter_upwards [eventually_ge_atTop (1000000 ^ 25 : ℕ), eventually_smallPrimes_length_sq,
    eventually_capacity_le, eventually_simpleSum_lower] with n hn hl hc hs
  exact pairFloor_of_length_capacity n (hn.trans (Nat.le_self_pow (by decide) n)) hl hc hs

/-- A-02, cota uniforme en todas las elecciones de residuos. -/
theorem eventually_pairCount_lower :
    ∀ᶠ n : ℕ in atTop, ∀ a, 1079 * n ≤ 10000 * pairCount n a :=
  eventually_pairFloor_lower.mono fun n h a =>
    h.trans (Nat.mul_le_mul_left 10000 (square_bounds n a).1)

#print axioms eventually_pairFloor_lower
#print axioms eventually_pairCount_lower

end Erdos688.PrimeBridge
