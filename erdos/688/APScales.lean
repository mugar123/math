import Moderate

/-!
# Erdős 688 · Escalas para las proyecciones aritméticas

Los bloques tienen longitud ⌊n^(87/200)⌋ y los pesos se redondean hacia
arriba. El margen para el término lineal con peso de exponente w es 1 − 2w.
Da 133/220 para los triples y 439/700 para el patrón de seis índices.
-/

namespace Erdos688.AP

open PrimeBridge Bands Filter Finset

noncomputable def scale (n : ℕ) := ⌊(n:ℝ)^((87:ℝ)/200)⌋₊

noncomputable def weight (n : ℕ) := ⌈(n:ℝ)^((87:ℝ)/440)⌉₊

noncomputable def patternWeight (n : ℕ) := ⌈(n:ℝ)^((261:ℝ)/1400)⌉₊

private theorem scale_pow_aux (n u v : ℕ) (w : ℝ) (hw : (87:ℝ)/200*u = w*v) :
    (scale n)^u ≤ ⌈(n:ℝ)^w⌉₊ ^ v := by
  have hn := Nat.cast_nonneg (α := ℝ) n
  have h : (scale n : ℝ)^u ≤ (⌈(n:ℝ)^w⌉₊ : ℝ)^v := by
    calc
      _ ≤ ((n : ℝ)^((87:ℝ)/200))^u :=
        pow_le_pow_left₀ (Nat.cast_nonneg _) (Nat.floor_le (Real.rpow_nonneg hn _)) _
      _ = ((n : ℝ)^w)^v := by
        rw [← Real.rpow_mul_natCast hn, ← Real.rpow_mul_natCast hn, hw]
      _ ≤ _ := pow_le_pow_left₀ (Real.rpow_nonneg hn _) (Nat.le_ceil _) _
  exact_mod_cast h

theorem scale_pow (n : ℕ) : (scale n)^5 ≤ (weight n)^11 :=
  scale_pow_aux n 5 11 (87/440) (by norm_num)

theorem pattern_scale_pow (n : ℕ) : (scale n)^3 ≤ (patternWeight n)^7 :=
  scale_pow_aux n 3 7 (261/1400) (by norm_num)

/-- La suma de los cocientes enteros en cualquier subfamilia es menor
    que el numerador, porque la masa de recíprocos de la banda es menor que 1. -/
private theorem short_floors :
    ∀ᶠ n : ℕ in atTop, ∀ (ps : List ℕ), ps.Sublist (smallPrimes n) →
      ∀ L : ℕ, (ps.map (fun p => L/p)).sum ≤ L := by
  have hlog : Real.log ((1/2)/(9/25)) < 1 := by
    linarith [Real.log_le_sub_one_of_pos (show (0:ℝ) < (1/2)/(9/25) by norm_num)]
  filter_upwards [eventually_gt_atTop (1:ℕ),
    eventually_band_mass_lt (by norm_num) (by norm_num) hlog] with n hn hm ps hsub L
  have hs : ps.toFinset ⊆ band n (9/25) (1/2) := by
    rw [← smallPrimes_eq_band n hn]
    exact fun p hp => List.mem_toFinset.mpr (hsub.subset (List.mem_toFinset.mp hp))
  have hr : (∑ p ∈ ps.toFinset, (p:ℝ)⁻¹) ≤ 1 :=
    (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)).trans hm.le
  apply Nat.cast_le (α := ℝ) |>.mp
  rw [← List.sum_toFinset _ ((smallPrimes_nodup n).sublist hsub), Nat.cast_sum]
  have hu := mul_le_mul_of_nonneg_left hr (Nat.cast_nonneg L)
  rw [mul_one, mul_sum] at hu
  exact le_trans (sum_le_sum fun p _ => by rw [← div_eq_mul_inv]; exact Nat.cast_div_le) hu

theorem eventually_scale (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, 0 < scale n ∧ C * (Window.lower n).length ≤ scale n ∧
      (Window.lower n).length ≤ scale n ∧
      ((Window.lower n).map (fun p => scale n / p)).sum ≤ scale n ∧
      simpleSum n ≤ n ∧ (smallPrimes n).length * scale n ≤ n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), Window.eventually_lower_length C,
    Window.eventually_lower_length 1, short_floors, eventually_smallPrimes_length_real]
    with n hn hc hl hf hs
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hpos : 1 ≤ (n:ℝ)^((87:ℝ)/200) := Real.one_le_rpow hn' (by norm_num)
  rw [Nat.cast_one, one_mul] at hl
  refine ⟨Nat.le_floor (by simpa only [Nat.cast_one] using hpos),
    Nat.le_floor (by rwa [Nat.cast_mul]), Nat.le_floor hl,
    hf _ List.filter_sublist _, hf _ (List.Sublist.refl _) _, ?_⟩
  have h₁ : ((smallPrimes n).length : ℝ) ≤ Real.sqrt n := by
    linarith [Real.sqrt_nonneg (n:ℝ)]
  have h₂ : (scale n : ℝ) ≤ Real.sqrt n := by
    rw [Real.sqrt_eq_rpow]
    exact (Nat.floor_le (zero_le_one.trans hpos)).trans
      (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num))
  have h := mul_le_mul h₁ h₂ (Nat.cast_nonneg _) (Real.sqrt_nonneg _)
  rw [Real.mul_self_sqrt (Nat.cast_nonneg n)] at h
  exact_mod_cast h

/-- Cauchy y la cota del segundo momento absorben cualquier peso redondeado
    de exponente no negativo w cuando b + 2w < 1. -/
theorem short_sum_weight (K : ℕ) {w b : ℝ} (hw₀ : 0 ≤ w) (hb : b < 1-2*w) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ Window.interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      (K * ⌈(n:ℝ)^w⌉₊ + K) * (∑ m ∈ H, Window.d n a m) ≤ n := by
  have hnat : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hp := (tendsto_rpow_atTop (sub_pos.mpr hb)).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), Window.eventually_d_sq,
    hp.eventually (eventually_ge_atTop (18 * (K:ℝ)^2))] with n hn hd he a H hH hsize
  change 18 * (K:ℝ)^2 ≤ (n:ℝ)^(1-2*w - b) at he
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn₀ := zero_lt_one.trans hn'
  have hu : (∑ m ∈ H, (Window.d n a m)^2) ≤ 2*n :=
    (sum_le_sum_of_subset_of_nonneg hH fun _ _ _ => Nat.zero_le _).trans (hd a)
  have hc := sq_sum_le_card_mul_sum_sq (s := H) (f := Window.d n a)
  rw [Nat.cast_id] at hc
  have hc' : (∑ m ∈ H, Window.d n a m)^2 ≤ H.card * (2*n) :=
    hc.trans (Nat.mul_le_mul_left _ hu)
  have hc'' : ((∑ m ∈ H, Window.d n a m):ℝ)^2 ≤ (n:ℝ)^b * (2*n) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_right hsize (by positivity : 0 ≤ (2:ℝ)*n))
    exact_mod_cast hc'
  have hw : (⌈(n:ℝ)^w⌉₊ : ℝ) + 1 ≤ 3 * (n:ℝ)^w := by
    have h₁ : 1 ≤ (n:ℝ)^w := Real.one_le_rpow hn'.le hw₀
    have h₂ : (⌈(n:ℝ)^w⌉₊ : ℝ) < (n:ℝ)^w + 1 :=
      Nat.ceil_lt_add_one (zero_le_one.trans h₁)
    linarith
  have hw' : (K:ℝ) * ⌈(n:ℝ)^w⌉₊ + K ≤ 3 * (K:ℝ) * (n:ℝ)^w := by
    linarith [mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg K)]
  have h : ((K:ℝ) * ⌈(n:ℝ)^w⌉₊ + K) * ((∑ m ∈ H, Window.d n a m):ℝ) ≤ n := by
    apply (sq_le_sq₀ (by positivity) hn₀.le).mp
    rw [mul_pow]
    calc
      _ ≤ (3 * (K:ℝ) * (n:ℝ)^w)^2 * ((n:ℝ)^b * (2*n)) :=
        mul_le_mul (pow_le_pow_left₀ (by positivity) hw' 2) hc'' (by positivity) (by positivity)
      _ = 18 * (K:ℝ)^2 * (((n:ℝ)^w)^2 * (n:ℝ)^b) * n := by ring
      _ ≤ (n:ℝ)^(1-2*w-b) * (((n:ℝ)^w)^2 * (n:ℝ)^b) * n := by gcongr
      _ = (n:ℝ)^2 := by
        rw [← Real.rpow_mul_natCast hn₀.le, ← Real.rpow_add hn₀, ← Real.rpow_add hn₀]
        rw [show 1-2*w - b + (w * (2:ℕ) + b) = 1 by push_cast; ring]
        rw [Real.rpow_one, sq]
  exact_mod_cast h

theorem eventually_short_sum (K : ℕ) {b : ℝ} (hb : b < 133/220) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ Window.interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      (K * weight n + K) * (∑ m ∈ H, Window.d n a m) ≤ n :=
  short_sum_weight K (w := 87/440) (by norm_num) (by linarith)

theorem pattern_short_sum (K : ℕ) {b : ℝ} (hb : b < 439/700) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ Window.interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b →
      (K * patternWeight n + K) * (∑ m ∈ H, Window.d n a m) ≤ n :=
  short_sum_weight K (w := 261/1400) (by norm_num) (by linarith)

#print axioms pattern_scale_pow
#print axioms short_sum_weight
#print axioms pattern_short_sum
#print axioms scale_pow
#print axioms eventually_scale
#print axioms eventually_short_sum
end Erdos688.AP
