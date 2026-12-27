import Bands

/-!
# Erdős 688 · Segundo rectángulo para cuatro centros

Añadimos los pares con exponentes en (0,36; 0,40] × (0,57; 0,60].
El extremo inferior estricto de la segunda franja evita contar pares
del primer rectángulo. Las cotas 0,105 y 0,051 dejan margen para
absorber el error de redondeo en la cota final 0,005.
-/

open Filter
namespace Erdos688.Bands
open PrimeBridge

def extraLeft (n : ℕ) := (smallPrimes n).filter (fun p => decide (p^5 ≤ n^2))

def extraRight (n : ℕ) :=
  (primes n).filter (fun p => decide (n < p*p ∧ n^57 < p^100 ∧ p^5 ≤ n^3))

def extraRect (n : ℕ) := (extraLeft n).flatMap (fun p =>
  (extraRight n).map (fun q => (p,q)))

theorem extra_length (n : ℕ) :
    (extraRect n).length = (extraLeft n).length * (extraRight n).length :=
  cross_length (extraLeft n) (extraRight n)

theorem extra_hits (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ((extraRect n).filter (pairHit a m)).length =
      (hits (extraLeft n) a m).length * (hits (extraRight n) a m).length :=
  cross_hits (extraLeft n) (extraRight n) a m

theorem extra_disjoint (n : ℕ) : List.Disjoint (rightPrimes n) (extraRight n) := by
  intro p h₁ h₂
  have h := (of_decide_eq_true (List.mem_filter.mp h₁).2).2
  exact Nat.not_lt_of_le h (of_decide_eq_true (List.mem_filter.mp h₂).2).2.1

theorem primePair_extra (n : ℕ) : ∀ t ∈ extraRect n, primePair t := by
  intro t ht
  obtain ⟨p, hp, hmap⟩ := List.mem_flatMap.mp ht
  obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hmap
  obtain ⟨hpm,hps⟩ := List.mem_filter.mp (List.mem_filter.mp hp).1
  obtain ⟨hqm,hqs⟩ := List.mem_filter.mp hq
  refine ⟨((mem_primes n p).mp hpm).1, ((mem_primes n q).mp hqm).1, ?_⟩
  change p ≠ q
  rintro rfl
  exact Nat.not_lt_of_le (of_decide_eq_true hps) (of_decide_eq_true hqs).1

private theorem extraLeft_nd (n : ℕ) : (extraLeft n).Nodup :=
  List.Nodup.sublist List.filter_sublist (smallPrimes_nodup n)

private theorem extraRight_nd (n : ℕ) : (extraRight n).Nodup :=
  List.Nodup.sublist List.filter_sublist (primes_nodup n)

theorem extraLeft_eq (n : ℕ) (hn : 1 < n) :
    (extraLeft n).toFinset = band n (9 / 25) (2 / 5) := by
  ext p
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hc : p ^ 5 ≤ n ^ 2 ↔ (p:ℝ) ≤ (n:ℝ) ^ ((2:ℝ) / 5) := by
    simpa only [Nat.cast_ofNat, not_lt] using
      (not_congr (rational_cut_iff n p 2 (k := 5) (by decide))).symm
  have hsq : (n:ℝ) ^ ((2:ℝ) / 5) ≤ Real.sqrt n := by
    rw [Real.sqrt_eq_rpow]
    exact Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num)
  rw [extraLeft, List.mem_toFinset, List.mem_filter, ← List.mem_toFinset, smallPrimes_eq n,
    Finset.mem_filter, Finset.mem_Ioc, Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _),
    Nat.le_floor_iff (Real.sqrt_nonneg _), decide_eq_true_eq, hc, mem_band]
  exact ⟨fun ⟨⟨⟨h, _⟩, hp⟩, h2⟩ => ⟨⟨h, h2⟩, hp⟩,
    fun ⟨⟨h, h2⟩, hp⟩ => ⟨⟨⟨h, h2.trans hsq⟩, hp⟩, h2⟩⟩

theorem extraRight_eq (n : ℕ) (hn : 1 < n) :
    (extraRight n).toFinset = band n (57 / 100) (3 / 5) := by
  ext p
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hc : p ^ 5 ≤ n ^ 3 ↔ (p:ℝ) ≤ (n:ℝ) ^ ((3:ℝ) / 5) := by
    simpa only [Nat.cast_ofNat, not_lt] using
      (not_congr (rational_cut_iff n p 3 (k := 5) (by decide))).symm
  have hm : n ^ 57 < p ^ 100 ↔ (n:ℝ) ^ ((57:ℝ) / 100) < (p:ℝ) := by
    simpa only [Nat.cast_ofNat] using (rational_cut_iff n p 57 (k := 100) (by decide)).symm
  have he : n < p * p ↔ (n:ℝ) ^ ((1:ℝ) / 2) < (p:ℝ) := by
    simpa only [Nat.cast_ofNat, pow_two] using (reciprocal_cut_iff n p (k := 2) (by decide)).symm
  have hlo : (n:ℝ) ^ ((9:ℝ) / 25) ≤ (n:ℝ) ^ ((1:ℝ) / 2) :=
    Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num)
  have hlo' : (n:ℝ) ^ ((1:ℝ) / 2) ≤ (n:ℝ) ^ ((57:ℝ) / 100) :=
    Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num)
  have hhi : (n:ℝ) ^ ((3:ℝ) / 5) ≤ (n:ℝ) := by
    simpa only [Real.rpow_one] using
      Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num : (3:ℝ)/5 ≤ 1)
  have ht : n ^ 9 < p ^ 25 ↔ (n:ℝ) ^ ((9:ℝ) / 25) < (p:ℝ) := by
    simpa only [Nat.cast_ofNat] using (rational_cut_iff n p 9 (k := 25) (by decide)).symm
  rw [extraRight, List.mem_toFinset, List.mem_filter, mem_primes, Admissible,
    ← prime_iff_isPrime, ht, decide_eq_true_eq, he, hm, hc, mem_band]
  refine ⟨fun ⟨⟨hp, _, _⟩, _, h, h2⟩ => ⟨⟨h, h2⟩, hp⟩, ?_⟩
  rintro ⟨⟨h, h2⟩, hp⟩
  have hs := hlo'.trans_lt h
  exact ⟨⟨hp, hlo.trans_lt hs, Nat.cast_le.mp (h2.trans hhi)⟩, hs, h, h2⟩

theorem eventually_extra_left :
    ∀ᶠ n : ℕ in atTop, 105 * n ≤ 1000 * ((extraLeft n).map (fun p => n / p)).sum := by
  refine eventually_band_sum extraLeft_nd extraLeft_eq (by norm_num) (by norm_num)
    (by norm_num) (by decide) ?_
  rw [show (2:ℝ) / 5 / (9 / 25) = 1 + 1 / 9 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 1/9)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 1) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem eventually_extra_right :
    ∀ᶠ n : ℕ in atTop, 51 * n ≤ 1000 * ((extraRight n).map (fun p => n / p)).sum := by
  refine eventually_band_sum extraRight_nd extraRight_eq (by norm_num) (by norm_num)
    (by norm_num) (by decide) ?_
  rw [show (3:ℝ) / 5 / (57 / 100) = 1 + 1 / 19 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 1/19)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 1) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem eventually_extra_product :
    ∀ᶠ n : ℕ in atTop, 100000 * (extraLeft n).length * (extraRight n).length ≤ n := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    eventually_band_length extraLeft_nd extraLeft_eq (by norm_num) (by norm_num : (0:ℝ) < 1 / 1000),
    eventually_band_length extraRight_nd extraRight_eq (by norm_num) (by norm_num : (0:ℝ) < 1 / 100)]
    with n hn hl hr
  have h := mul_le_mul hl hr (Nat.cast_nonneg _) (by positivity)
  rw [mul_mul_mul_comm ((n:ℝ) ^ ((2:ℝ) / 5)), ← Real.rpow_add (Nat.cast_pos.mpr hn),
    show (2:ℝ) / 5 + 3 / 5 = 1 by norm_num, Real.rpow_one] at h
  have h' : (100000:ℝ) * (extraLeft n).length * (extraRight n).length ≤ n := by
    linarith
  exact_mod_cast h'

/-- Producto de las dos cotas inferiores con la pérdida por redondeo descontada. -/
theorem eventually_extra_strong :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 5345 * n ≤ 1000000 * jointCount n a (extraRect n) := by
  filter_upwards [eventually_gt_atTop (0:ℕ), eventually_extra_left, eventually_extra_right,
    eventually_extra_product] with n hn hl hr hs
  intro a
  have hpos : ∀ q ∈ extraRight n, 0 < q := by
    intro q hq
    have := ((mem_primes n q).mp (List.mem_filter.mp hq).1).1.1
    omega
  have hf := floor_rect n (extraLeft n) (extraRight n) hpos
  have hj := (joint_bounds n a (extraRect n) (primePair_extra n)).1
  have hb := Nat.le_trans hf (Nat.mul_le_mul_left n (Nat.add_le_add_right hj (extraRect n).length))
  rw [Nat.mul_add] at hb
  rw [Nat.mul_assoc, ← extra_length] at hs
  have he := Nat.mul_le_mul_left n hs
  rw [Nat.mul_left_comm n 100000] at he
  have hprod := Nat.mul_le_mul hl hr
  rw [Nat.mul_mul_mul_comm 105, Nat.mul_mul_mul_comm 1000] at hprod
  apply Nat.le_of_mul_le_mul_left _ hn
  rw [Nat.mul_left_comm n 5345, Nat.mul_left_comm n 1000000]
  omega

theorem eventually_extra :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 5 * n ≤ 1000 * jointCount n a (extraRect n) := by
  filter_upwards [eventually_extra_strong] with n h
  intro a
  have := h a
  omega

#print axioms extra_length
#print axioms extra_hits
#print axioms extra_disjoint
#print axioms eventually_extra_product
#print axioms eventually_extra_strong
#print axioms eventually_extra

end Erdos688.Bands
