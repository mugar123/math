import MassLower

/-!
# Erdős 688 · Primos en la franja diádica inicial

Sea y el suelo de n^(9/25). El conjunto S reúne todos los primos del
intervalo (y, 2y]. Las estimaciones se deducen del teorema de los números
primos aplicado a n^(9/25) y a 9/5 veces esa potencia.
-/

open Filter Topology
namespace Erdos688.Redundancy
open PrimeBridge

noncomputable def y (n : ℕ) := ⌊(n:ℝ)^((9:ℝ)/25)⌋₊

noncomputable def S (n : ℕ) := (Finset.Ioc (y n) (2*y n)).filter Nat.Prime

theorem mem_S (n p : ℕ) : p ∈ S n ↔ (y n < p ∧ p ≤ 2 * y n) ∧ p.Prime := by
  simp only [S, Finset.mem_filter, Finset.mem_Ioc]

theorem y_le (n : ℕ) : (y n : ℝ) ≤ (n:ℝ)^((9:ℝ)/25) :=
  Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg n) _)

theorem eventually_y_lower :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^((9:ℝ)/25) ≤ 2 * (y n:ℝ) := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hy := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 9/25)).comp hn
  filter_upwards [hy.eventually (eventually_ge_atTop (2:ℝ))] with n h
  change 2 ≤ (n:ℝ)^((9:ℝ)/25) at h
  unfold y
  linarith [Nat.lt_floor_add_one ((n:ℝ)^((9:ℝ)/25))]

private theorem eventually_pow_large {a : ℝ} (ha : 0 < a) (c : ℝ) :
    ∀ᶠ n : ℕ in atTop, c ≤ (n:ℝ)^a := by
  have hn : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  exact ((tendsto_rpow_atTop ha).comp hn).eventually (eventually_ge_atTop c)

theorem eventually_square_le : ∀ᶠ n : ℕ in atTop, 8 * (y n)^2 ≤ n := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    eventually_pow_large (by norm_num : (0:ℝ) < 7/25) 8] with n hn h
  have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  have he : (n:ℝ)^((7:ℝ)/25) * ((n:ℝ)^((9:ℝ)/25))^2 = n := by
    rw [← Real.rpow_mul_natCast hn'.le, ← Real.rpow_add hn']
    norm_num
  have hle := mul_le_mul h (pow_le_pow_left₀ (Nat.cast_nonneg _) (y_le n) 2)
    (by positivity) (by positivity)
  rw [he] at hle
  exact_mod_cast hle

theorem eventually_double_le : ∀ᶠ n : ℕ in atTop, 2 * y n ≤ n := by
  filter_upwards [eventually_square_le] with n hn
  have := Nat.le_self_pow (by decide : (2:ℕ) ≠ 0) (y n)
  omega

theorem eventually_admissible :
    ∀ᶠ n : ℕ in atTop, ∀ p ∈ S n, Admissible n p := by
  filter_upwards [eventually_double_le] with n hn p hp
  obtain ⟨⟨h₁,h₂⟩,hpr⟩ := (mem_S n p).mp hp
  have hc : (n : ℝ) ^ ((9 : ℝ) / 25) < (p : ℝ) ↔ n ^ 9 < p ^ 25 := by
    simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
  exact ⟨(prime_iff_isPrime p).mp hpr,
    hc.mp ((Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _)).mp h₁), h₂.trans hn⟩

private theorem count_le (n : ℕ) {z : ℝ} (hz : z ≤ 2 * (y n:ℝ)) :
    (Nat.primeCounting ⌊z⌋₊ : ℝ) ≤ ((y n).primeCounting:ℝ) + (S n).card := by
  have hle : ⌊z⌋₊ ≤ 2 * y n := by
    have hh : z ≤ (↑(2 * y n) : ℝ) := by simpa only [Nat.cast_mul, Nat.cast_ofNat] using hz
    simpa only [Nat.floor_natCast] using Nat.floor_le_floor hh
  have hsub : (⌊z⌋₊).primesLE ⊆ (y n).primesLE ∪ S n := by
    intro p hp
    obtain ⟨hpz, hpr⟩ := Nat.mem_primesLE.mp hp
    rcases Nat.lt_or_ge (y n) p with h | h
    · exact Finset.mem_union.mpr (Or.inr ((mem_S n p).mpr ⟨⟨h,hpz.trans hle⟩,hpr⟩))
    · exact Finset.mem_union.mpr (Or.inl (Nat.mem_primesLE.mpr ⟨h,hpr⟩))
  have hh := (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  rw [Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting] at hh
  exact_mod_cast hh

/-- El intervalo interior (x, 1,8 x], con x = n^(9/25), basta para obtener
    la cota x/log n. El margen absorbe el redondeo en el extremo superior. -/
theorem eventually_card_lower_real :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^((9:ℝ)/25) / Real.log n ≤ (S n).card := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hx := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp hnat
  have hz := hx.const_mul_atTop (by norm_num : (0:ℝ) < 9/5)
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_pow_large (by norm_num : (0:ℝ) < 1/25) 2,
    hx.eventually (eventually_ge_atTop 10),
    hx.eventually (primeCounting_ratio_upper (by norm_num : (1:ℝ) < 27/25)),
    hz.eventually (primeCounting_ratio_lower (by norm_num : (9:ℝ)/10 < 1))]
    with n hn hn25 hx10 hu hl
  let x := (n:ℝ)^((9:ℝ)/25)
  let z := (9:ℝ)/5*x
  change 10 ≤ x at hx10
  change ((y n).primeCounting:ℝ) ≤ 27/25 * (x / Real.log x) at hu
  change 9/10 * (z / Real.log z) ≤ (Nat.primeCounting ⌊z⌋₊ : ℝ) at hl
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hnlog := Real.log_pos hn'
  have hx0 : 0 < x := by linarith
  have hz1 : 1 < z := by dsimp [z]; linarith
  have hzy : z ≤ 2 * (y n:ℝ) := by
    change 9 / 5 * x ≤ 2 * (⌊x⌋₊:ℝ)
    linarith [Nat.lt_floor_add_one x]
  have hlog : Real.log z ≤ 2/5 * Real.log n := by
    have hzle : z ≤ (n:ℝ)^((2:ℝ)/5) := by
      rw [show (2:ℝ)/5 = 1/25 + 9/25 by norm_num, Real.rpow_add hn0]
      exact mul_le_mul_of_nonneg_right ((by norm_num : (9:ℝ)/5 ≤ 2).trans hn25) hx0.le
    simpa only [Real.log_rpow hn0] using Real.log_le_log (zero_lt_one.trans hz1) hzle
  have hupper : ((y n).primeCounting:ℝ) ≤ 3 * (x / Real.log n) := by
    refine hu.trans (le_of_eq ?_)
    dsimp [x]
    rw [Real.log_rpow hn0]
    ring
  have hlower : 4 * (x / Real.log n) ≤ (Nat.primeCounting ⌊z⌋₊ : ℝ) := by
    refine le_trans ?_ ((mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_left (zero_lt_one.trans hz1).le (Real.log_pos hz1) hlog)
      (by norm_num : (0:ℝ) ≤ 9/10)).trans hl)
    dsimp [z]
    field_simp
    linarith
  change x / Real.log n ≤ _
  linarith only [hupper,hlower,count_le n hzy]

theorem eventually_card_lower :
    ∀ᶠ n : ℕ in atTop, (y n : ℝ) / Real.log n ≤ (S n).card := by
  filter_upwards [eventually_card_lower_real, eventually_gt_atTop (1:ℕ)] with n h hn
  exact (div_le_div_of_nonneg_right (y_le n)
    (Real.log_pos (by exact_mod_cast hn : 1 < (n:ℝ))).le).trans h

theorem eventually_card_square : ∀ᶠ n : ℕ in atTop, n ≤ (S n).card * (y n)^2 := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (isLittleO_log_rpow_atTop (by norm_num : (0:ℝ) < 2/25)).bound
    (by norm_num : (0:ℝ) < 1/8)
  filter_upwards [eventually_card_lower, eventually_y_lower, eventually_gt_atTop (1:ℕ),
    hnat.eventually hlog] with n hc hy hn hl
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hnlog := Real.log_pos hn'
  change ‖Real.log n‖ ≤ 1/8 * ‖(n:ℝ)^((2:ℝ)/25)‖ at hl
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hnlog,
    abs_of_pos (Real.rpow_pos_of_pos hn0 _)] at hl
  have he : ((n:ℝ)^((9:ℝ)/25))^3 = (n:ℝ) * (n:ℝ)^((2:ℝ)/25) := by
    rw [← Real.rpow_mul_natCast hn0.le, show (9:ℝ)/25 * (↑(3:ℕ):ℝ) = 1 + 2/25 by norm_num,
      Real.rpow_add hn0, Real.rpow_one]
  have hpow := pow_le_pow_left₀ (Real.rpow_nonneg hn0.le _) hy 3
  rw [he] at hpow
  have hh := mul_le_mul_of_nonneg_left hl hn0.le
  rw [div_le_iff₀ hnlog] at hc
  have hmul := mul_le_mul_of_nonneg_right hc (by positivity : 0 ≤ (y n:ℝ)^2)
  have hreal : (n:ℝ) ≤ ((S n).card:ℝ) * (y n:ℝ)^2 := by
    apply le_of_mul_le_mul_right _ hnlog
    linarith only [hpow,hh,hmul]
  exact_mod_cast hreal

#print axioms eventually_y_lower
#print axioms eventually_square_le
#print axioms eventually_double_le
#print axioms eventually_admissible
#print axioms eventually_card_lower_real
#print axioms eventually_card_lower
#print axioms eventually_card_square
end Erdos688.Redundancy
