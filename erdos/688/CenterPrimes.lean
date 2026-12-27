import CenterDistribution

/-!
# Límite del peso de los primos libres

Se aplica el teorema de los números primos a intervalos cuya longitud
es una fracción fija de n, y se integra el recuento acumulado.
-/

open Filter Topology
namespace Erdos688.Center
open Finset

theorem prime_fraction {t : ℝ} (ht : 0 < t) :
    Tendsto (fun n : ℕ => normFactor n * (Nat.primeCounting ⌊t*n⌋₊ : ℝ)) atTop (𝓝 t) := by
  have hn : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hx := hn.const_mul_atTop ht
  have hpi := (Asymptotics.isEquivalent_iff_tendsto_one (by
    filter_upwards [eventually_gt_atTop (1:ℝ)] with x he
    exact (div_pos (zero_lt_one.trans he) (Real.log_pos he)).ne')).mp Nat.isEquivalent_primeCounting
  have hlog := (Real.tendsto_log_atTop.comp hx).inv_tendsto_atTop
  have hratio : Tendsto (fun n : ℕ => 1 - Real.log t * (Real.log (t*n))⁻¹) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds (x := (1:ℝ))).sub (hlog.const_mul (Real.log t))
  have h := ((hpi.comp hx).mul hratio).const_mul t
  rw [mul_one,mul_one] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop (1:ℕ), hx.eventually (eventually_gt_atTop (1:ℝ))]
    with n hn' ht'
  have hn₀ : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hl : 0 < Real.log (t*n) := Real.log_pos ht'
  change t*((Nat.primeCounting ⌊t*n⌋₊ : ℝ)/(t*n / Real.log (t*n)) *
    (1-Real.log t*(Real.log (t*n))⁻¹)) = _
  unfold normFactor
  field_simp
  rw [Real.log_mul ht.ne' hn₀.ne']
  ring

private theorem floor_half (n : ℕ) : ⌊(1/2:ℝ)*n⌋₊ = n/2 := by
  rw [one_div, inv_mul_eq_div]
  simpa only [Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 2

theorem prime_cumulative {t : ℝ} (ht : t ∈ Set.Icc (1/2:ℝ) 1) :
    Tendsto (fun n => cumulative freePrimes location n t) atTop (𝓝 (t-1/2)) := by
  have ht0 : 0 < t := lt_of_lt_of_le (by norm_num) ht.1
  refine ((prime_fraction ht0).sub (prime_fraction (by norm_num : (0:ℝ) < 1/2))).congr' ?_
  filter_upwards [eventually_gt_atTop (0:ℕ)] with n hn
  have hn0 : (0:ℝ) < n := Nat.cast_pos.mpr hn
  have hlo : n/2 ≤ ⌊t*n⌋₊ := by
    rw [← floor_half]
    exact Nat.floor_le_floor (mul_le_mul_of_nonneg_right ht.1 hn0.le)
  have hhi : ⌊t*n⌋₊ ≤ n :=
    (Nat.floor_le_floor (mul_le_mul_of_nonneg_right ht.2 hn0.le)).trans
      (by rw [one_mul, Nat.floor_natCast])
  have hs : (n/2).primesLE ⊆ (⌊t*n⌋₊).primesLE := by
    intro p hp
    obtain ⟨hl, hpr⟩ := Nat.mem_primesLE.mp hp
    exact Nat.mem_primesLE.mpr ⟨hl.trans hlo, hpr⟩
  have he : ((freePrimes n).filter fun p => location n p ≤ t) =
      (⌊t*n⌋₊).primesLE \ (n/2).primesLE := by
    apply Finset.ext
    intro p
    have hloc : location n p ≤ t ↔ p ≤ ⌊t*n⌋₊ := by
      rw [location, div_le_iff₀ hn0, Nat.le_floor_iff (by positivity)]
    simp only [freePrimes,mem_filter,mem_Ioc,hloc,Finset.mem_sdiff,Nat.mem_primesLE]
    constructor
    · rintro ⟨⟨⟨h₁,_⟩,hp⟩,h₂⟩
      exact ⟨⟨h₂,hp⟩,fun h => h₁.not_ge h.1⟩
    · rintro ⟨⟨h₂,hp⟩,h₁⟩
      exact ⟨⟨⟨lt_of_not_ge (fun h => h₁ ⟨h,hp⟩), h₂.trans hhi⟩,hp⟩,h₂⟩
  rw [cumulative, he, card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs),
    Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting, floor_half, mul_sub]

theorem free_count :
    Tendsto (fun n => normFactor n * (freePrimes n).card) atTop (𝓝 (1/2:ℝ)) := by
  have he (n : ℕ) : cumulative freePrimes location n 1 = normFactor n * (freePrimes n).card := by
    unfold cumulative
    rw [filter_true_of_mem]
    intro p hp
    obtain ⟨hl,hu⟩ := mem_Ioc.mp (mem_filter.mp hp).1
    have hn0 : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
    exact (div_le_one hn0).mpr (by exact_mod_cast hu)
  simpa only [he, show (1:ℝ)-1/2 = 1/2 by norm_num] using
    prime_cumulative (show (1:ℝ) ∈ Set.Icc (1/2:ℝ) 1 from ⟨by norm_num,le_rfl⟩)

theorem budget_limit {r : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1/2) :
    Tendsto (fun n => normFactor n * ∑ p ∈ freePrimes n, budget r (location n p))
      atTop (𝓝 (1/2 + r^2)) := by
  have h := ramp_limit freePrimes location (show (1:ℝ)/2 ≤ 1/2+r by linarith)
    (fun t => t-1/2) (fun t ht => prime_cumulative ⟨ht.1,by linarith [ht.2]⟩)
  rw [intervalIntegral.integral_sub (by exact continuous_id.intervalIntegrable _ _)
    intervalIntegrable_const, integral_id, intervalIntegral.integral_const, smul_eq_mul] at h
  have he (n p : ℕ) (hp : p ∈ freePrimes n) :
      budget r (location n p) = 1+2*max (1/2+r-max (1/2) (location n p)) 0 := by
    have hpn := mem_Ioc.mp (mem_filter.mp hp).1
    have hn : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
    have hpl : (1:ℝ)/2 ≤ location n p := by
      have h₂ : (n:ℝ) ≤ 2*p := by exact_mod_cast (show n ≤ 2*p by omega)
      exact (le_div_iff₀ hn).mpr (by linarith)
    unfold budget
    rw [max_eq_right hpl, mul_max_of_nonneg _ _ (by norm_num : (0:ℝ) ≤ 2), mul_zero, max_comm]
    ring_nf
  convert free_count.add (h.const_mul 2) using 1
  · funext n
    rw [sum_congr rfl (he n), sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
    ring
  · congr 1
    ring

#print axioms prime_fraction
#print axioms prime_cumulative
#print axioms budget_limit
end Erdos688.Center
