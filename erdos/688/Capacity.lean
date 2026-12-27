import PrimeBridge
import RealBridge
import Mathlib.NumberTheory.LSeries.WeakPNT
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-!
# Erdős 688 · Capacidad en el corte 9/25

Separamos la pérdida del redondeo y la suma de recíprocos de primos.
Para la segunda aplicamos sumación de Abel y el teorema de los números primos.
-/

open Filter Topology MeasureTheory
namespace Erdos688.PrimeBridge

noncomputable def reciprocalMass (n : ℕ) : ℝ :=
  ∑ p ∈ (primes n).toFinset, (p : ℝ)⁻¹

/-- El redondeo cuesta a lo sumo una unidad por primo. -/
theorem capacity_le_mass (n : ℕ) :
    (capacity n : ℝ) ≤ n * reciprocalMass n + n.primeCounting := by
  let S := (primes n).toFinset
  have hsub : S ⊆ n.primesLE := by
    intro p hp
    obtain ⟨hpr, _, hpn⟩ := (mem_primes n p).mp (List.mem_toFinset.mp hp)
    exact Nat.mem_primesLE.mpr ⟨hpn, (prime_iff_isPrime p).mpr hpr⟩
  have hcard : S.card ≤ n.primeCounting :=
    (Finset.card_le_card hsub).trans (Nat.primesLE_card_eq_primeCounting n).le
  unfold capacity reciprocalMass
  rw [← List.sum_toFinset _ (primes_nodup n), Nat.cast_sum, Finset.mul_sum]
  calc
    _ ≤ ∑ p ∈ S, ((n : ℝ) * (p : ℝ)⁻¹ + 1) := by
      refine Finset.sum_le_sum fun p hp => ?_
      have hpos := (Nat.mem_primesLE.mp (hsub hp)).2.pos
      have hpos' : (0 : ℝ) < p := Nat.cast_pos.mpr hpos
      refine Nat.cast_div_le.trans ?_
      have hle : (↑(n + p - 1) : ℝ) ≤ (n : ℝ) + p := by
        exact_mod_cast Nat.sub_le (n+p) 1
      rw [← div_eq_mul_inv]
      exact (div_le_div_of_nonneg_right hle hpos'.le).trans (by rw [add_div, div_self hpos'.ne'])
    _ ≤ _ := by
      rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, mul_one]
      exact add_le_add_right (Nat.cast_le.mpr hcard) _

noncomputable def primeIndicator (k : ℕ) : ℝ := if k.Prime then 1 else 0

theorem primeIndicator_sum_eq (m : ℕ) :
    ∑ k ∈ Finset.Icc 0 m, primeIndicator k = (m.primeCounting : ℝ) := by
  rw [← Nat.primesLE_card_eq_primeCounting, Nat.primesLE, Nat.primesBelow,
      Nat.range_succ_eq_Icc_zero, Finset.card_eq_sum_ones, Finset.sum_filter, Nat.cast_sum]
  simp [primeIndicator]

private theorem mass_sum (n : ℕ) :
    reciprocalMass n =
    ∑ k ∈ Finset.Ioc ⌊(n : ℝ) ^ ((9 : ℝ) / 25)⌋₊ ⌊(n : ℝ)⌋₊, (k : ℝ)⁻¹ * primeIndicator k := by
  rw [Nat.floor_natCast]
  have he : (primes n).toFinset =
      (Finset.Ioc ⌊(n : ℝ) ^ ((9 : ℝ) / 25)⌋₊ n).filter Nat.Prime := by
    ext p
    have hc : (n : ℝ) ^ ((9 : ℝ) / 25) < (p : ℝ) ↔ n ^ 9 < p ^ 25 := by
      simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
    simp only [List.mem_toFinset, mem_primes, Admissible, Finset.mem_filter, Finset.mem_Ioc,
      Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _), hc, prime_iff_isPrime]
    tauto
  rw [reciprocalMass, he, Finset.sum_filter]
  exact Finset.sum_congr rfl fun p _ => by simp [primeIndicator]

theorem log_capacity_lt : Real.log (25 / 9) < 1021652 / 1000000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0 : ℝ) < 25 / 9)).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 11)
  norm_num [Finset.sum_range_succ, Nat.factorial]

theorem primeCounting_ratio_upper {c : ℝ} (hc : 1 < c) :
    ∀ᶠ x : ℝ in atTop, (Nat.primeCounting ⌊x⌋₊ : ℝ) ≤ c * (x / Real.log x) := by
  have h := (Asymptotics.isEquivalent_iff_tendsto_one (by
    filter_upwards [eventually_gt_atTop (1 : ℝ)] with x hx
    exact (div_pos (zero_lt_one.trans hx) (Real.log_pos hx)).ne')).mp Nat.isEquivalent_primeCounting
  filter_upwards [eventually_gt_atTop (1 : ℝ), h.eventually_lt_const hc] with x hx he
  exact ((div_lt_iff₀ (div_pos (zero_lt_one.trans hx) (Real.log_pos hx))).mp he).le

/-- Estimación de Abel para un intervalo arbitrario por encima de uno.
    El término de borde en a se puede descartar porque tiene signo negativo. -/
theorem abel_upper {a b c : ℝ} (ha : 1 < a) (hab : a ≤ b)
    (hπ : ∀ t ≥ a, (Nat.primeCounting ⌊t⌋₊ : ℝ) ≤ c * (t / Real.log t)) :
    ∑ k ∈ Finset.Ioc ⌊a⌋₊ ⌊b⌋₊, (k : ℝ)⁻¹ * primeIndicator k ≤
      b⁻¹ * (Nat.primeCounting ⌊b⌋₊ : ℝ) +
        c * (Real.log (Real.log b) - Real.log (Real.log a)) := by
  have ha0 := zero_lt_one.trans ha
  have hd : ∀ t ∈ Set.Icc a b, DifferentiableAt ℝ (fun x : ℝ => x⁻¹) t := by
    intro t ht
    exact differentiableAt_inv (ha0.trans_le ht.1).ne'
  have hi : IntegrableOn (deriv (fun x : ℝ => x⁻¹)) (Set.Icc a b) := by
    rw [deriv_inv']
    refine ContinuousOn.integrableOn_Icc fun t ht => ContinuousAt.continuousWithinAt ?_
    have ht0 := (ha0.trans_le ht.1).ne'
    fun_prop (disch := positivity)
  have hg : IntegrableOn (fun t : ℝ => c * (t⁻¹ / Real.log t)) (Set.Ioc a b) := by
    apply IntegrableOn.mono_set _ Set.Ioc_subset_Icc_self
    refine ContinuousOn.integrableOn_Icc fun t ht => ContinuousAt.continuousWithinAt ?_
    have ht0 := (ha0.trans_le ht.1).ne'
    have hlog := (Real.log_pos (ha.trans_le ht.1)).ne'
    fun_prop
  have hInt : (∫ t in Set.Ioc a b, (t ^ 2)⁻¹ * (Nat.primeCounting ⌊t⌋₊ : ℝ)) ≤
      ∫ t in Set.Ioc a b, c * (t⁻¹ / Real.log t) := by
    refine integral_mono_of_nonneg ?_ hg ?_
    · filter_upwards with t
      change 0 ≤ (t ^ 2)⁻¹ * (Nat.primeCounting ⌊t⌋₊ : ℝ)
      positivity
    · filter_upwards [ae_restrict_mem (μ := volume) (measurableSet_Ioc (a := a) (b := b))] with t ht
      have ht0 := (ha0.trans ht.1).ne'
      change (t ^ 2)⁻¹ * (Nat.primeCounting ⌊t⌋₊ : ℝ) ≤ c * (t⁻¹ / Real.log t)
      refine (mul_le_mul_of_nonneg_left (hπ t ht.1.le) (by positivity : 0 ≤ (t ^ 2)⁻¹)).trans ?_
      apply le_of_eq
      have hlog := (Real.log_pos (ha.trans ht.1)).ne'
      field_simp
  rw [integral_const_mul, ← intervalIntegral.integral_of_le hab, ← intervalIntegral.integral_of_le hab,
    integral_inv_div_log ha (ha.trans_le hab), intervalIntegral.integral_of_le hab] at hInt
  rw [sum_mul_eq_sub_sub_integral_mul primeIndicator ha0.le hab hd hi]
  simp only [primeIndicator_sum_eq, deriv_inv, neg_mul, integral_neg, sub_neg_eq_add]
  exact add_le_add (sub_le_self _ (by positivity)) hInt

theorem eventually_count_small :
    ∀ᶠ n : ℕ in atTop, (n.primeCounting : ℝ) ≤ (1/1000000 : ℝ) * n := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (Real.tendsto_log_atTop.comp hnat).const_div_atTop 2
  filter_upwards [hnat.eventually (primeCounting_ratio_upper (by norm_num : (1:ℝ) < 2)),
    hlog.eventually_lt_const (by norm_num : (0:ℝ) < 1/1000000)] with n hn hl
  change (Nat.primeCounting ⌊(n:ℝ)⌋₊ : ℝ) ≤ 2 * (n / Real.log n) at hn
  rw [Nat.floor_natCast] at hn
  refine hn.trans ?_
  change 2 / Real.log n < (1:ℝ)/1000000 at hl
  exact le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_right hl.le (Nat.cast_nonneg n))

theorem eventually_reciprocalMass_le :
    ∀ᶠ n : ℕ in atTop, reciprocalMass n ≤ 1021659 / 1000000 := by
  obtain ⟨T, hT⟩ := eventually_atTop.1
    (primeCounting_ratio_upper (by norm_num : (1 : ℝ) < 1000001/1000000))
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 9/25)).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), hy.eventually (eventually_ge_atTop T),
    hy.eventually (eventually_gt_atTop 1), eventually_count_small] with n hn hTn hn1 hcnt
  let y := (n : ℝ) ^ ((9:ℝ)/25)
  change T ≤ y at hTn
  change 1 < y at hn1
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hle : y ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using
      Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num : (9:ℝ)/25 ≤ 1)
  have hb := abel_upper (c:=(1000001:ℝ)/1000000) hn1 hle (fun t ht => hT t (hTn.trans ht))
  rw [mass_sum]
  refine hb.trans ?_
  have hbd : (n : ℝ)⁻¹ * (Nat.primeCounting ⌊(n:ℝ)⌋₊ : ℝ) ≤ 1/1000000 := by
    rw [Nat.floor_natCast]
    refine (mul_le_mul_of_nonneg_left hcnt (by positivity : 0 ≤ (n : ℝ)⁻¹)).trans ?_
    apply le_of_eq
    field_simp
  have he : Real.log (Real.log (n:ℝ)) - Real.log (Real.log y) = Real.log (25 / 9) := by
    dsimp [y]
    rw [Real.log_rpow hn0, Real.log_mul (by norm_num : (9:ℝ)/25 ≠ 0) (Real.log_pos hn').ne',
      show (25:ℝ)/9 = ((9:ℝ)/25)⁻¹ by norm_num,Real.log_inv]
    ring
  rw [he]
  linarith [log_capacity_lt]

theorem eventually_capacity_le :
    ∀ᶠ n : ℕ in atTop, 100000 * capacity n ≤ 102166 * n := by
  filter_upwards [eventually_reciprocalMass_le, eventually_count_small] with n hs hc
  have h := (capacity_le_mass n).trans
    (add_le_add (mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg n)) hc)
  have h' : (100000 : ℝ) * capacity n ≤ 102166 * (n : ℝ) := by linarith
  exact_mod_cast h'

#print axioms capacity_le_mass
#print axioms eventually_reciprocalMass_le
#print axioms eventually_capacity_le
end Erdos688.PrimeBridge
