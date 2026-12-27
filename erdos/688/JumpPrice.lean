import JumpPriceFinite
import GapRange
import CenterPrimes

/-!
# Cota uniforme para los pesos en el salto fraccionario

El coste de reponer el primo del extremo es de orden menor que n/log n.
En esa escala los recuentos de primos por encima de n/3 y n/2 tienden a
2/3 y 1/2. Por tanto basta cualquier C con (2/3)(C-2)+1/2 > 1.
-/

open Filter Topology
namespace Erdos688.JumpPrice
open Finset Fractional Bands Center

private def tail (n : ℕ) := n.primesLE \ (n/3).primesLE

private theorem mem_tail {p n : ℕ} :
    p ∈ tail n ↔ (n/3 < p ∧ p ≤ n) ∧ p.Prime := by
  rw [tail, Finset.mem_sdiff, Nat.mem_primesLE, Nat.mem_primesLE]
  constructor
  · rintro ⟨⟨hu,hp⟩,h⟩
    exact ⟨⟨lt_of_not_ge (fun hl => h ⟨hl,hp⟩),hu⟩,hp⟩
  · rintro ⟨⟨hl,hu⟩,hp⟩
    exact ⟨⟨hu,hp⟩,fun h => hl.not_ge h.1⟩

private theorem count_margin {C : ℝ} (hC : 11/4 < C) :
    ∀ᶠ n : ℕ in atTop,
      normFactor n * n.primeCounting + 2 * (Real.log n / (n:ℝ)^(1/3:ℝ)) <
      normFactor n * (tail n).card * (C-2) + normFactor n * (freePrimes n).card := by
  have hall : Tendsto (fun n : ℕ => normFactor n * n.primeCounting) atTop (𝓝 1) := by
    simpa only [one_mul, Nat.floor_natCast] using prime_fraction (t := 1) (by norm_num)
  have hthird : Tendsto (fun n : ℕ => normFactor n * (n/3).primeCounting)
      atTop (𝓝 (1/3:ℝ)) := by
    refine (prime_fraction (t := 1/3) (by norm_num)).congr ?_
    intro n
    rw [one_div, inv_mul_eq_div]
    simp only [show ⌊(n:ℝ)/3⌋₊ = n/3 from by
      simpa only [Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 3]
  have htail : Tendsto (fun n => normFactor n * (tail n).card) atTop (𝓝 (1-1/3:ℝ)) := by
    refine (hall.sub hthird).congr ?_
    intro n
    have hs := Nat.primesLE_mono (Nat.div_le_self n 3)
    rw [tail, card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs),
      Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting, mul_sub]
  have hlog : Tendsto (fun n : ℕ => Real.log n / (n:ℝ)^(1/3:ℝ)) atTop (𝓝 0) :=
    (isLittleO_log_rpow_atTop (by norm_num : (0:ℝ) < 1/3)).tendsto_div_nhds_zero.comp
      tendsto_natCast_atTop_atTop
  exact (hall.add (hlog.const_mul 2)).eventually_lt ((htail.mul_const (C-2)).add free_count)
    (by linarith only [hC])

private theorem cost_of_endpoint {n r : ℕ} (hn : 1 < (n:ℝ)) (hr : 0 < r) (hrn : r ≤ n)
    (hl : (n:ℝ)^(1/3:ℝ) ≤ r) :
    normFactor n * (((n+r-1)/r:ℕ):ℝ) ≤ 2 * (Real.log n / (n:ℝ)^(1/3:ℝ)) := by
  have hn0 := zero_lt_one.trans hn
  have hp : (0:ℝ) < r := Nat.cast_pos.mpr hr
  have hh : (1:ℝ) ≤ (n:ℝ)/r := (one_le_div hp).mpr (Nat.cast_le.mpr hrn)
  have hlog := Real.log_pos hn
  calc
    _ ≤ normFactor n * (2 * ((n:ℝ)/r)) := by
      apply mul_le_mul_of_nonneg_left _ (div_nonneg hlog.le hn0.le)
      exact (length_le n hr).trans (by linarith only [hh])
    _ = 2 * (Real.log n / r) := by unfold normFactor; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_left hlog.le (Real.rpow_pos_of_pos hn0 _) hl) (by norm_num)

/-- El umbral en n depende de C, uniformemente en el certificado y en la posición. -/
theorem eventually_lt {C : ℝ} (hC : 11/4 < C) :
    ∀ᶠ n : ℕ in atTop, ∀ {w M : ℕ → ℝ},
      Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M →
      ∀ i ∈ Icc 1 n, w i < C/n := by
  have hlo := Gap.above (c := 1/3) (by norm_num) (by linarith only [Gap.exp_range.1])
  have hhi := Gap.at_most (c := 1/2) (by linarith only [Gap.exp_range.2]) (by norm_num)
  filter_upwards [eventually_ge_atTop (9:ℕ), hlo, hhi, count_margin hC]
    with n hn hl hu hmargin w M hc i hi
  have hn1 : 1 < n := by omega
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn1
  have hn0 := zero_lt_one.trans hn'
  have hnorm : 0 < normFactor n := div_pos (Real.log_pos hn') hn0
  obtain ⟨r, hr, hrn, he, hf⟩ := endpoint_prime hn1 (lt_trans (by norm_num) hl)
  have hnot : r ∉ band n (exponent n) 1 := fun h =>
    ((Fractional.mem_primes ..).mp h).1.1.ne he
  have hrlo := (Real.rpow_le_rpow_of_exponent_le hn'.le hl.le).trans_eq he
  have hcost := cost_of_endpoint hn' hr.pos hrn hrlo
  have hrhi : r ≤ n/3 := by
    have h := Real.rpow_le_rpow_of_exponent_le hn'.le hu
    rw [he, ← Real.sqrt_eq_rpow] at h
    have h9 : (9:ℝ) ≤ n := by exact_mod_cast hn
    have hs : Real.sqrt n ≤ (n:ℝ)/3 := Real.sqrt_le_iff.mpr ⟨by positivity,by nlinarith⟩
    have h3 : r * 3 ≤ n := by
      exact_mod_cast (le_div_iff₀ (by norm_num : (0:ℝ) < 3)).mp (h.trans hs)
    omega
  have hQ : tail n ⊆ band n (exponent n) 1 := by
    intro p hp
    obtain ⟨⟨hlp,hpn⟩,hpr⟩ := mem_tail.mp hp
    rw [Fractional.mem_primes, he]
    exact ⟨⟨Nat.cast_lt.mpr (hrhi.trans_lt hlp),hpn⟩,hpr⟩
  have hT : freePrimes n ⊆ tail n := by
    intro p hp
    obtain ⟨h,hpr⟩ := mem_filter.mp hp
    obtain ⟨hlp,hpn⟩ := mem_Ioc.mp h
    exact mem_tail.mpr ⟨⟨by omega,hpn⟩,hpr⟩
  have hdisc := finite_discount hnot hf hQ hT (fun _ hp => (mem_tail.mp hp).1.1)
    (fun _ hp => (mem_Ioc.mp (mem_filter.mp hp).1).1) hc hi
  have hsub : band n (exponent n) 1 ⊆ n.primesLE := by
    intro p hp
    obtain ⟨⟨_,hpn⟩,hpr⟩ := (Fractional.mem_primes ..).mp hp
    exact Nat.mem_primesLE.mpr ⟨hpn,hpr⟩
  have hcard : ((band n (exponent n) 1).card:ℝ) ≤ n.primeCounting :=
    Nat.cast_le.mpr ((card_le_card hsub).trans (Nat.primesLE_card_eq_primeCounting n).le)
  apply (lt_div_iff₀ hn0).mpr
  rw [mul_comm]
  apply lt_of_not_ge
  intro hw
  have hs := mul_le_mul_of_nonneg_left (sub_le_sub_right hw 2) (Nat.cast_nonneg (tail n).card)
  have ht := (add_le_add_left hs _).trans_lt (hdisc.trans_le (add_le_add_left hcard _))
  linarith only [hmargin, hcost, mul_lt_mul_of_pos_left ht hnorm]

theorem eventually_le_eight :
    ∀ᶠ n : ℕ in atTop, ∀ {w M : ℕ → ℝ},
      Certificate (band n (exponent n) 1) (Icc 1 n) 1 w M →
      ∀ i ∈ Icc 1 n, w i ≤ (8:ℝ)/n := by
  filter_upwards [eventually_lt (C := 8) (by norm_num)] with n h w M hc i hi
  exact (h hc i hi).le

#print axioms eventually_lt
#print axioms eventually_le_eight

end Erdos688.JumpPrice
