import BandLimit
import Dispersion

/-!
# Erdős 688 · Límite del recuento de pares

Para primos distintos de una franja n^u < p ≤ n^v, con 0 < u < v ≤ 1/2,
el recuento de pares ordenados dividido por n tiende a log(v/u)^2.
Los residuos pueden depender de n. La diagonal y los redondeos se estiman
por separado, sin usar información sobre los residuos.
-/

open Filter Topology
namespace Erdos688.Bands
open PrimeBridge

noncomputable def pairMass (L : List (ℕ × ℕ)) : ℝ :=
  (L.map (fun t => (t.1 : ℝ)⁻¹ * (t.2 : ℝ)⁻¹)).sum

private theorem pairMass_rows (P : List ℕ) (Q : ℕ → List ℕ) :
    pairMass (P.flatMap (fun p => (Q p).map (fun q => (p,q)))) =
      (P.map (fun p : ℕ => (p : ℝ)⁻¹ * ((Q p).map (fun q : ℕ => (q : ℝ)⁻¹)).sum)).sum := by
  unfold pairMass
  induction P with
  | nil => simp
  | cons p ps ih =>
    rw [List.flatMap_cons, List.map_append, List.sum_append, ih, List.map_cons, List.sum_cons]
    simp only [List.map_map, Function.comp_def, List.sum_map_mul_left]

theorem pairMass_offDiag (P : List ℕ) (hnd : P.Nodup) :
    pairMass (offDiag P) = (∑ p ∈ P.toFinset, (p : ℝ)⁻¹) ^ 2 -
      ∑ p ∈ P.toFinset, ((p : ℝ)⁻¹) ^ 2 := by
  rw [offDiag, pairMass_rows P (fun p => P.filter (fun q => q != p)),
    ← List.sum_toFinset _ hnd, pow_two, Finset.sum_mul, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun p hp => ?_
  rw [← List.sum_toFinset _ (hnd.filter _), List.toFinset_filter]
  simp only [bne_iff_ne, Finset.filter_ne', Finset.sum_erase_eq_sub hp, mul_sub, pow_two]

private theorem tendsto_band_diagonal {u v : ℝ} (hu : 0 < u) (huv : u < v) :
    Tendsto (fun n : ℕ => ∑ p ∈ band n u v, ((p : ℝ)⁻¹) ^ 2) atTop (𝓝 0) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have h := (tendsto_band_mass hu huv).div_atTop ((tendsto_rpow_atTop hu).comp hnat)
  refine tendsto_const_nhds.squeeze' h (Eventually.of_forall fun _ => by positivity) ?_
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  change _ ≤ (∑ p ∈ band n u v, (p : ℝ)⁻¹) / (n:ℝ) ^ u
  rw [div_eq_mul_inv, Finset.sum_mul]
  refine Finset.sum_le_sum fun p hp => ?_
  have hpn := ((mem_band n p u v).mp hp).1.1
  have hy : 0 < (n : ℝ) ^ u := Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _
  rw [pow_two]
  exact mul_le_mul_of_nonneg_left ((inv_le_inv₀ (hy.trans hpn) hy).mpr hpn.le) (by positivity)

theorem tendsto_pairMass_offDiag {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) :
    Tendsto (fun n : ℕ => pairMass (offDiag (P n))) atTop (𝓝 (Real.log (v / u) ^ 2)) := by
  have h := ((tendsto_band_mass hu huv).pow 2).sub (tendsto_band_diagonal hu huv)
  rw [sub_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
  rw [pairMass_offDiag _ (hnd n), hP n hn]

private theorem pair_rounding (n : ℕ) (L : List (ℕ × ℕ)) (hp : ∀ t ∈ L, primePair t) :
    (n : ℝ) * pairMass L ≤
      ((L.map (fun t => n / (t.1 * t.2))).sum : ℝ) + L.length ∧
    ((L.map (fun t => (n + t.1 * t.2 - 1) / (t.1 * t.2))).sum : ℝ) ≤
      (n : ℝ) * pairMass L + L.length := by
  unfold pairMass
  induction L with
  | nil => simp
  | cons t ts ih =>
    have h := hp t (List.mem_cons_self (a := t) (l := ts))
    have ht := ih (fun s hs => hp s (List.mem_cons_of_mem _ hs))
    have hp₁ : 0 < t.1 := Nat.lt_of_lt_of_le (by decide : 0 < 2) h.1.1
    have hp₂ : 0 < t.2 := Nat.lt_of_lt_of_le (by decide : 0 < 2) h.2.1.1
    let r := t.1 * t.2
    have hr : 0 < r := Nat.mul_pos hp₁ hp₂
    have hr' : (0 : ℝ) < r := Nat.cast_pos.mpr hr
    have hh : (n : ℝ) * ((t.1 : ℝ)⁻¹ * (t.2 : ℝ)⁻¹) = (n:ℝ) / r := by
      simp only [r, Nat.cast_mul, div_eq_mul_inv, mul_inv]
    have hlo : (n:ℝ) / r ≤ (↑(n / r) : ℝ) + 1 := by
      rw [div_le_iff₀ hr', mul_comm _ (r:ℝ)]
      exact_mod_cast (Nat.lt_mul_div_succ n hr).le
    have hhi : (↑((n + r - 1) / r) : ℝ) ≤ (n:ℝ) / r + 1 := by
      refine Nat.cast_div_le.trans ?_
      have hle : (↑(n + r - 1) : ℝ) ≤ (n : ℝ) + r := by exact_mod_cast Nat.sub_le (n+r) 1
      exact (div_le_div_of_nonneg_right hle hr'.le).trans (by rw [add_div, div_self hr'.ne'])
    simp only [List.map_cons, List.sum_cons, Nat.cast_add, List.length_cons, Nat.cast_one, mul_add, hh]
    dsimp [r] at hlo hhi ⊢
    constructor
    · linarith only [hlo, ht.1]
    · linarith only [hhi, ht.2]

theorem tendsto_pair_round {L : ℕ → List (ℕ × ℕ)} {c : ℝ}
    (hp : ∀ᶠ n in atTop, ∀ t ∈ L n, primePair t)
    (hm : Tendsto (fun n => pairMass (L n)) atTop (𝓝 c))
    (hl : Tendsto (fun n => ((L n).length : ℝ) / n) atTop (𝓝 0))
    {K : ℕ → ℕ}
    (hk : ∀ᶠ n in atTop,
      ((L n).map (fun t => n / (t.1 * t.2))).sum ≤ K n ∧
      K n ≤ ((L n).map (fun t => (n + t.1 * t.2 - 1) / (t.1 * t.2))).sum) :
    Tendsto (fun n => (K n : ℝ) / n) atTop (𝓝 c) := by
  have h₁ := hm.sub hl
  have h₂ := hm.add hl
  rw [sub_zero] at h₁
  rw [add_zero] at h₂
  refine h₁.squeeze' h₂ ?_ ?_
  · filter_upwards [eventually_gt_atTop (0:ℕ), hp, hk] with n hn hpr h
    have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
    have hbound := (pair_rounding n (L n) hpr).1.trans
      (add_le_add_left (Nat.cast_le.mpr h.1) _)
    rw [le_div_iff₀ hn', sub_mul, div_mul_cancel₀ _ hn'.ne']
    linarith
  · filter_upwards [eventually_gt_atTop (0:ℕ), hp, hk] with n hn hpr h
    have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
    rw [div_le_iff₀ hn', add_mul, div_mul_cancel₀ _ hn'.ne', mul_comm _ (n:ℝ)]
    exact (Nat.cast_le.mpr h.2).trans (pair_rounding n (L n) hpr).2

private theorem eventually_primePair_band {P : ℕ → List ℕ} {u v : ℝ}
    (hP : ∀ n, 1 < n → (P n).toFinset = band n u v) :
    ∀ᶠ n in atTop, ∀ t ∈ offDiag (P n), primePair t := by
  filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
  have hp : ∀ r ∈ P n, Blueprint.IsPrime r := by
    intro r hr
    have h := List.mem_toFinset.mpr hr
    rw [hP n hn, mem_band] at h
    exact (prime_iff_isPrime r).mp h.2
  intro t ht
  obtain ⟨p, hpp, hmap⟩ := List.mem_flatMap.mp ht
  obtain ⟨q, hfilter, rfl⟩ := List.mem_map.mp hmap
  obtain ⟨hq, hne⟩ := List.mem_filter.mp hfilter
  exact ⟨hp p hpp, hp q hq, (bne_iff_ne.mp hne).symm⟩

private theorem tendsto_length_offDiag {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hv : 0 < v) (hv2 : v ≤ 1 / 2) :
    Tendsto (fun n : ℕ => ((offDiag (P n)).length : ℝ) / n) atTop (𝓝 0) := by
  have hl := tendsto_band_length_product hnd hP hnd hP hv hv (by linarith)
  refine tendsto_const_nhds.squeeze' hl (Eventually.of_forall fun _ => by positivity) ?_
  filter_upwards with n
  refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg _)
  rw [offDiag_length _ (hnd n), pairs, ← Nat.cast_mul]
  exact Nat.cast_le.mpr (Nat.mul_le_mul_left _ (Nat.sub_le _ _))

/-- Límite para cualquier franja de primos por debajo de la raíz cuadrada. -/
theorem tendsto_band_pairs {P : ℕ → List ℕ} {u v : ℝ}
    (hnd : ∀ n, (P n).Nodup) (hP : ∀ n, 1 < n → (P n).toFinset = band n u v)
    (hu : 0 < u) (huv : u < v) (hv2 : v ≤ 1 / 2) (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => (jointCount n (a n) (offDiag (P n)) : ℝ) / n)
      atTop (𝓝 (Real.log (v / u) ^ 2)) := by
  have hp := eventually_primePair_band hP
  exact tendsto_pair_round hp (tendsto_pairMass_offDiag hnd hP hu huv)
    (tendsto_length_offDiag hnd hP (hu.trans huv) hv2)
    (hp.mono fun n h => joint_bounds n (a n) _ h)

theorem tendsto_pairCount (a : ℕ → ℕ → ℕ) :
    Tendsto (fun n : ℕ => (pairCount n (a n) : ℝ) / n)
      atTop (𝓝 (Real.log (25 / 18) ^ 2)) := by
  simpa only [square_eq, show (1:ℝ) / 2 / (9 / 25) = 25 / 18 by norm_num] using
    tendsto_band_pairs smallPrimes_nodup smallPrimes_eq_band
      (by norm_num) (by norm_num) le_rfl a

theorem tendsto_pairFloor :
    Tendsto (fun n : ℕ => (pairFloor n : ℝ) / n)
      atTop (𝓝 (Real.log (25 / 18) ^ 2)) := by
  have hm := tendsto_pairMass_offDiag smallPrimes_nodup smallPrimes_eq_band
    (by norm_num) (by norm_num)
  rw [show (1:ℝ) / 2 / (9 / 25) = 25 / 18 by norm_num] at hm
  refine tendsto_pair_round (Eventually.of_forall primePair_square) hm
    (tendsto_length_offDiag smallPrimes_nodup smallPrimes_eq_band (by norm_num) le_rfl) ?_
  filter_upwards with n
  have h := square_bounds n (fun _ => 0)
  exact ⟨le_rfl, h.1.trans h.2⟩

/-- Uniformidad explícita, en cualquier entorno del límite. -/
theorem eventually_pairCount_mem {S : Set ℝ} (hS : S ∈ 𝓝 (Real.log (25 / 18) ^ 2)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, (pairCount n a : ℝ) / n ∈ S := by
  classical
  have hex : ∀ n : ℕ, ∃ a : ℕ → ℕ,
      (pairCount n a : ℝ) / n ∈ S → ∀ b : ℕ → ℕ, (pairCount n b : ℝ) / n ∈ S := by
    intro n
    by_cases h : ∀ b : ℕ → ℕ, (pairCount n b : ℝ) / n ∈ S
    · exact ⟨fun _ => 0, fun _ => h⟩
    push Not at h
    obtain ⟨a, ha⟩ := h
    exact ⟨a, fun h => (ha h).elim⟩
  choose a ha using hex
  exact ((tendsto_pairCount a).eventually hS).mono ha

theorem tendsto_pair_gap :
    Tendsto (fun n : ℕ => (pairFloor n : ℝ) / n + 4 - 4 * ((capacity n : ℝ) / n))
      atTop (𝓝 (Real.log (25 / 18) ^ 2 + 4 - 4 * Real.log (25 / 9))) :=
  (tendsto_pairFloor.add_const 4).sub (tendsto_capacity.const_mul 4)

private theorem log_small_precise : 328504066 / 1000000000 < Real.log (25 / 18) := by
  rw [show (25:ℝ) / 18 = 1 + 7 / 18 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 7/18)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 5) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

private theorem log_all_precise : Real.log (25 / 9) < 1021651248 / 1000000000 := by
  apply (Real.log_lt_iff_lt_exp (by norm_num : (0 : ℝ) < 25 / 9)).mpr
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num) 13)
  norm_num [Finset.sum_range_succ, Nat.factorial]

theorem pair_gap_lower :
    213099 / 10000000 < Real.log (25 / 18) ^ 2 + 4 - 4 * Real.log (25 / 9) := by
  have h := pow_le_pow_left₀ (by norm_num) log_small_precise.le 2
  linarith only [h, log_all_precise]

theorem eventually_pair_gap :
    ∀ᶠ n : ℕ in atTop,
      213099 * n + 40000000 * capacity n ≤ 10000000 * pairFloor n + 40000000 * n := by
  filter_upwards [eventually_gt_atTop (0:ℕ), tendsto_pair_gap.eventually_const_lt pair_gap_lower]
    with n hn h
  have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  change 213099 / 10000000 < (pairFloor n : ℝ) / n + 4 - 4 * ((capacity n : ℝ) / n) at h
  field_simp at h
  have hh : (213099:ℝ) * n + 40000000 * capacity n ≤ 10000000 * pairFloor n + 40000000 * n := by
    linarith
  exact_mod_cast hh

/-- El exceso y los huecos juntos tienen coste lineal, para todos los residuos. -/
theorem eventually_excess_holes :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      213099 * n ≤ 10000000 * (excessCount n 4 a + 4 * (Peak.holes n a).length) := by
  filter_upwards [eventually_pair_gap] with n h a
  have hp := (square_bounds n a).1
  have hh := Dispersion.holes_bound n a
  omega

theorem eventually_excess_of_cover :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      213099 * n ≤ 10000000 * excessCount n 4 a := by
  filter_upwards [eventually_pair_gap] with n h a ha
  have hp := (square_bounds n a).1
  have hh := prime_interval_bound n 4 a ha
  have hi := incidences_le_capacity n a
  omega

#print axioms tendsto_pairMass_offDiag
#print axioms tendsto_band_pairs
#print axioms tendsto_pairCount
#print axioms tendsto_pairFloor
#print axioms eventually_pairCount_mem
#print axioms tendsto_pair_gap
#print axioms eventually_pair_gap
#print axioms eventually_excess_holes
#print axioms eventually_excess_of_cover

end Erdos688.Bands
