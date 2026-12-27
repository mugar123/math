import Bands

/-!
# Erdős 688 · Límites en franjas fijas de primos

La segunda estimación de Mertens entre potencias fijas se deduce del teorema
de los números primos y las cotas de Abel. Para 0 < u < v ≤ 1 también se
obtiene el límite tras redondear n/p en cada sumando, incluso si los
redondeos dependen simultáneamente de n y del primo.
-/

open Filter Topology
namespace Erdos688.Bands
open PrimeBridge

theorem eventually_band_mass_lt {u v d : ℝ} (hu : 0 < u) (huv : u < v)
    (hd : Real.log (v / u) < d) :
    ∀ᶠ n : ℕ in atTop, ∑ p ∈ band n u v, (p : ℝ)⁻¹ < d := by
  have hv := hu.trans huv
  have hpos := Real.log_pos ((one_lt_div hu).mpr huv)
  obtain ⟨c, hc1, hc⟩ := exists_between ((one_lt_div hpos).mpr hd)
  have heps := sub_pos.mpr ((lt_div_iff₀ hpos).mp hc)
  obtain ⟨T, hT⟩ := eventually_atTop.1 (primeCounting_ratio_upper hc1)
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop hu).comp hnat
  have hz := (tendsto_rpow_atTop hv).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), hy.eventually (eventually_ge_atTop T),
    hy.eventually (eventually_gt_atTop 1), hz.eventually (count_small (half_pos heps))]
    with n hn hTn hn1 hcnt
  let y := (n : ℝ) ^ u
  let z := (n : ℝ) ^ v
  change T ≤ y at hTn
  change 1 < y at hn1
  change z⁻¹ * (Nat.primeCounting ⌊z⌋₊ : ℝ) ≤ (d - c * Real.log (v / u)) / 2 at hcnt
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hle : y ≤ z := Real.rpow_le_rpow_of_exponent_le hn'.le huv.le
  have hb := abel_upper hn1 hle (fun t ht => hT t (hTn.trans ht))
  have he : Real.log (Real.log z) - Real.log (Real.log y) = Real.log (v / u) := by
    dsimp [y, z]
    rw [Real.log_rpow hn0, Real.log_rpow hn0, Real.log_mul hv.ne' (Real.log_pos hn').ne',
      Real.log_mul hu.ne' (Real.log_pos hn').ne', Real.log_div hv.ne' hu.ne']
    ring
  rw [he] at hb
  have hh := hb.trans_lt (show z⁻¹ * (Nat.primeCounting ⌊z⌋₊ : ℝ) + c * Real.log (v / u) < d by
    linarith only [hcnt, heps])
  rw [band, Finset.sum_filter]
  simpa [primeIndicator, y, z] using hh

/-- La suma de recíprocos admite exponentes superiores arbitrarios. -/
theorem tendsto_band_mass {u v : ℝ} (hu : 0 < u) (huv : u < v) :
    Tendsto (fun n : ℕ => ∑ p ∈ band n u v, (p : ℝ)⁻¹) atTop (𝓝 (Real.log (v / u))) := by
  refine tendsto_order.mpr ⟨?_, fun _ hd => eventually_band_mass_lt hu huv hd⟩
  intro d hd
  have hpos := Real.log_pos ((one_lt_div hu).mpr huv)
  obtain ⟨c, hc, hc'⟩ := exists_between (max_lt hd hpos)
  exact (eventually_band_mass hu huv ((le_max_right _ _).trans hc.le) hc').mono
    fun _ h => ((le_max_left _ _).trans_lt hc).trans_le h

/-- El número de primos de la franja es o(n^v). -/
theorem tendsto_band_length_pow {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hv : 0 < v) :
    Tendsto (fun n : ℕ => ((P n).length : ℝ) / (n:ℝ) ^ v) atTop (𝓝 0) := by
  refine tendsto_order.mpr ⟨fun _ h => Eventually.of_forall fun _ => h.trans_le (by positivity), ?_⟩
  intro ε hε
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_band_length hnd hP hv (half_pos hε)]
    with n hn h
  rw [mul_comm] at h
  exact ((div_le_iff₀ (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _)).mpr h).trans_lt
    (half_lt_self hε)

theorem tendsto_band_length {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hv : 0 < v) (hv1 : v ≤ 1) :
    Tendsto (fun n : ℕ => ((P n).length : ℝ) / n) atTop (𝓝 0) := by
  refine tendsto_const_nhds.squeeze' (tendsto_band_length_pow hnd hP hv)
    (Eventually.of_forall fun _ => by positivity) ?_
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hnv : (n:ℝ) ^ v ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using Real.rpow_le_rpow_of_exponent_le hn'.le hv1
  exact div_le_div_of_nonneg_left (Nat.cast_nonneg _)
    (Real.rpow_pos_of_pos (zero_lt_one.trans hn') v) hnv

private theorem ceil_loss (n : ℕ) (P : List ℕ) (hnd : P.Nodup) (hp : ∀ p ∈ P, 0 < p) :
    ((P.map (fun p => (n + p - 1) / p)).sum : ℝ) ≤
      (n : ℝ) * (∑ p ∈ P.toFinset, (p : ℝ)⁻¹) + P.length := by
  rw [← List.sum_toFinset _ hnd, Nat.cast_sum,
    ← List.toFinset_card_of_nodup hnd, Finset.mul_sum]
  have hcard : (P.toFinset.card : ℝ) = ∑ _p ∈ P.toFinset, (1 : ℝ) := by simp
  rw [hcard, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun p h => ?_
  have hpos : (0 : ℝ) < p := Nat.cast_pos.mpr (hp p (List.mem_toFinset.mp h))
  refine Nat.cast_div_le.trans ?_
  have hle : (↑(n + p - 1) : ℝ) ≤ (n : ℝ) + p := by exact_mod_cast Nat.sub_le (n+p) 1
  rw [← div_eq_mul_inv]
  exact (div_le_div_of_nonneg_right hle hpos.le).trans (by rw [add_div, div_self hpos.ne'])

/-- El límite es uniforme con respecto a la elección de cada redondeo. -/
theorem tendsto_band_round {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ 1)
    (f : ℕ → ℕ → ℕ) (hf : ∀ n p, 0 < p → n / p ≤ f n p ∧ f n p ≤ (n + p - 1) / p) :
    Tendsto (fun n : ℕ => (((P n).map (f n)).sum : ℝ) / n) atTop (𝓝 (Real.log (v / u))) := by
  have hm := tendsto_band_mass hu huv
  have hl := tendsto_band_length hnd hP (hu.trans huv) hv
  have h₁ := hm.sub hl
  have h₂ := hm.add hl
  rw [sub_zero] at h₁
  rw [add_zero] at h₂
  have hpos : ∀ᶠ n : ℕ in atTop, (0 : ℝ) < n ∧ ∀ p ∈ P n, 0 < p := by
    filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
    refine ⟨Nat.cast_pos.mpr (zero_lt_one.trans hn), fun p hp => ?_⟩
    have hh := List.mem_toFinset.mpr hp
    rw [hP n hn, mem_band] at hh
    exact hh.2.pos
  refine h₁.squeeze' h₂ ?_ ?_
  · filter_upwards [hpos, eventually_gt_atTop (1:ℕ)] with n hn hn1
    have h := floor_loss n (P n) (hnd n) hn.2
    have he : ((P n).map (fun p => n / p)).sum ≤ ((P n).map (f n)).sum :=
      List.sum_le_sum fun p hp => (hf n p (hn.2 p hp)).1
    rw [hP n hn1] at h
    have he' : (↑((P n).map (fun p => n / p)).sum : ℝ) ≤ ((P n).map (f n)).sum :=
      Nat.cast_le.mpr he
    rw [le_div_iff₀ hn.1, sub_mul, div_mul_cancel₀ _ hn.1.ne']
    linarith
  · filter_upwards [hpos, eventually_gt_atTop (1:ℕ)] with n hn hn1
    have h := ceil_loss n (P n) (hnd n) hn.2
    have he : ((P n).map (f n)).sum ≤ ((P n).map (fun p => (n + p - 1) / p)).sum :=
      List.sum_le_sum fun p hp => (hf n p (hn.2 p hp)).2
    rw [hP n hn1] at h
    rw [div_le_iff₀ hn.1, add_mul, div_mul_cancel₀ _ hn.1.ne', mul_comm _ (n:ℝ)]
    exact (Nat.cast_le.mpr he).trans h

theorem tendsto_band_floor {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ 1) :
    Tendsto (fun n : ℕ => (((P n).map (fun p => n / p)).sum : ℝ) / n)
      atTop (𝓝 (Real.log (v / u))) :=
  tendsto_band_round hnd hP hu huv hv (fun n p => n / p)
    (fun _ _ hp => ⟨le_rfl, Nat.div_le_div_right (by omega)⟩)

theorem tendsto_band_ceil {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ 1) :
    Tendsto (fun n : ℕ => (((P n).map (fun p => (n + p - 1) / p)).sum : ℝ) / n)
      atTop (𝓝 (Real.log (v / u))) :=
  tendsto_band_round hnd hP hu huv hv (fun n p => (n + p - 1) / p)
    (fun _ _ hp => ⟨Nat.div_le_div_right (by omega), le_rfl⟩)

/-- Los residuos pueden cambiar con n. -/
theorem tendsto_band_classes {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv : v ≤ 1) (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => (((P n).map (fun p => (classMembers n p (a n p)).length)).sum : ℝ) / n)
      atTop (𝓝 (Real.log (v / u))) :=
  tendsto_band_round hnd hP hu huv hv _ (fun n p hp =>
    ⟨class_lower n p (a n p) hp, class_upper n p (a n p) hp⟩)

theorem primes_eq_band (n : ℕ) (_hn : 1 < n) :
    (primes n).toFinset = band n (9 / 25) 1 := by
  ext p
  have hc : (n : ℝ) ^ ((9 : ℝ) / 25) < (p : ℝ) ↔ n ^ 9 < p ^ 25 := by
    simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
  rw [List.mem_toFinset, mem_primes, Admissible, mem_band, Real.rpow_one, hc,
    Nat.cast_le, prime_iff_isPrime]
  tauto

theorem smallPrimes_eq_band (n : ℕ) (_hn : 1 < n) :
    (smallPrimes n).toFinset = band n (9 / 25) (1 / 2) := by
  rw [smallPrimes_eq, band, Real.sqrt_eq_rpow]

theorem tendsto_capacity :
    Tendsto (fun n : ℕ => (capacity n : ℝ) / n) atTop (𝓝 (Real.log (25 / 9))) := by
  simpa only [capacity, show (1:ℝ) / (9 / 25) = 25 / 9 by norm_num] using
    tendsto_band_ceil primes_nodup primes_eq_band (by norm_num) (by norm_num) le_rfl

theorem tendsto_incidences (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => (incidences n (a n) : ℝ) / n) atTop (𝓝 (Real.log (25 / 9))) := by
  simpa only [incidences_eq, show (1:ℝ) / (9 / 25) = 25 / 9 by norm_num] using
    tendsto_band_classes primes_nodup primes_eq_band (by norm_num) (by norm_num) le_rfl a

theorem tendsto_simpleSum :
    Tendsto (fun n : ℕ => (simpleSum n : ℝ) / n) atTop (𝓝 (Real.log (25 / 18))) := by
  simpa only [simpleSum, show (1:ℝ) / 2 / (9 / 25) = 25 / 18 by norm_num] using
    tendsto_band_floor smallPrimes_nodup smallPrimes_eq_band (by norm_num) (by norm_num) (by norm_num)

#print axioms tendsto_band_mass
#print axioms tendsto_band_length_pow
#print axioms tendsto_band_floor
#print axioms tendsto_band_ceil
#print axioms tendsto_capacity
#print axioms tendsto_incidences
#print axioms tendsto_simpleSum

/-- La pérdida de redondeo en un rectángulo es o(n) si la suma de
los dos exponentes superiores no excede uno. -/
theorem tendsto_band_length_product {P Q : ℕ → List ℕ} {u v w z : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hnd' : ∀ n, (Q n).Nodup) (hQ : ∀ n, 1 < n → (Q n).toFinset = band n w z)
    (hv : 0 < v) (hz : 0 < z) (hs : v + z ≤ 1) :
    Tendsto (fun n : ℕ => ((P n).length : ℝ) * (Q n).length / n) atTop (𝓝 0) := by
  have h := (tendsto_band_length_pow hnd hP hv).mul (tendsto_band_length_pow hnd' hQ hz)
  rw [zero_mul] at h
  refine tendsto_const_nhds.squeeze' h (Eventually.of_forall fun _ => by positivity) ?_
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hnv : (n:ℝ) ^ (v + z) ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using Real.rpow_le_rpow_of_exponent_le hn'.le hs
  rw [div_mul_div_comm, ← Real.rpow_add (zero_lt_one.trans hn')]
  exact div_le_div_of_nonneg_left (by positivity)
    (Real.rpow_pos_of_pos (zero_lt_one.trans hn') _) hnv

#print axioms tendsto_band_length_product
end Erdos688.Bands
