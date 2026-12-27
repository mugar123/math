import FractionalCut

/-!
# El primo que desaparece al llegar al supremo

Antes de retirar el primo todavía se puede cubrir con fracciones.
Se requiere un supremo positivo para identificar ese primo.
-/

namespace Erdos688.Fractional
open Finset Weighted Bands

theorem preceding_power {n : ℕ} (hn : 1 < n) {c : ℝ} (hc : 0 < c) :
    ∃ b : ℝ, 0 ≤ b ∧ b < c ∧
      ∀ p : ℕ, (n : ℝ)^b < p → (n : ℝ)^c ≤ p := by
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hlog := Real.log_pos hn'
  let y := (n : ℝ)^c
  have hy : 1 < y := Real.one_lt_rpow hn' hc
  let k := ⌈y⌉₊ - 1
  have hj : 1 < ⌈y⌉₊ := by exact_mod_cast hy.trans_le (Nat.le_ceil y)
  have hk : 1 ≤ k := by unfold k; omega
  have hk' : 1 ≤ (k : ℝ) := by exact_mod_cast hk
  have hk0 := zero_lt_one.trans_le hk'
  have hky : (k : ℝ) < y := by
    rw [show (k : ℝ) = (⌈y⌉₊ : ℝ) - 1 by
      unfold k
      rw [Nat.cast_sub hj.le, Nat.cast_one]]
    linarith only [Nat.ceil_lt_add_one ((zero_lt_one.trans hy).le)]
  let b := Real.log k / Real.log n
  have hb : 0 ≤ b := div_nonneg (Real.log_nonneg hk') hlog.le
  have hbc : b < c := by
    apply (div_lt_iff₀ hlog).mpr
    have hh := Real.log_lt_log hk0 hky
    rw [show y = (n:ℝ)^c by rfl, Real.log_rpow hn0] at hh
    simpa only [mul_comm] using hh
  refine ⟨b,hb,hbc,fun p hp => ?_⟩
  have hkl : (k:ℝ) ≤ (n:ℝ)^b := by
    apply le_of_not_gt
    rw [Real.rpow_lt_iff_lt_log hn0 hk0]
    dsimp only [b]
    rw [div_mul_cancel₀ _ hlog.ne']
    exact lt_irrefl _
  have hkp : k < p := by exact_mod_cast hkl.trans_lt hp
  have hp' : ⌈y⌉₊ ≤ p := by unfold k at hkp; omega
  exact (Nat.le_ceil y).trans (Nat.cast_le.mpr hp')

theorem endpoint_prime {n : ℕ} (hn : 1 < n) (hpos : 0 < exponent n) :
    ∃ p : ℕ, p.Prime ∧ p ≤ n ∧ (n : ℝ) ^ exponent n = (p : ℝ) ∧
      Feasible (insert p (band n (exponent n) 1)) (Icc 1 n) 1 := by
  obtain ⟨b,hb,hbc,hstep⟩ := preceding_power hn hpos
  have hc := (criterion hn hb).mpr hbc
  have he : ¬ band n b 1 ⊆ band n (exponent n) 1 :=
    fun h => strict_endpoint hn (enlarge h (modules_pos n _) hc)
  obtain ⟨p,hp,hnot⟩ := not_subset.mp he
  obtain ⟨⟨hpb,hpn⟩,hpr⟩ := (mem_primes n p b).mp hp
  have hpe : (n : ℝ)^exponent n = (p:ℝ) :=
    le_antisymm (hstep p hpb) (le_of_not_gt fun h =>
      hnot ((mem_primes n p _).mpr ⟨⟨h,hpn⟩,hpr⟩))
  refine ⟨p,hpr,hpn,hpe,enlarge ?_ ?_ hc⟩
  · intro q hq
    obtain ⟨⟨hqb,hqn⟩,hqr⟩ := (mem_primes n q b).mp hq
    rcases (hstep q hqb).eq_or_lt with h|h
    · exact mem_insert.mpr (.inl (Nat.cast_injective (h.symm.trans hpe)))
    · exact mem_insert.mpr (.inr ((mem_primes n q _).mpr ⟨⟨h,hqn⟩,hqr⟩))
  · intro q hq
    rcases mem_insert.mp hq with rfl|hq
    · exact hpr.pos
    · exact modules_pos n _ q hq

#print axioms preceding_power
#print axioms endpoint_prime

end Erdos688.Fractional
