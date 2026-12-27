import EnergyPeak
import PairLimit

/-!
# Erdős 688 · La banda inferior en conjuntos de hasta n^(113/200) puntos

El corte en el exponente 87/200 da dos bandas complementarias de primos
pequeños. La energía de la banda inferior sobre estos conjuntos es o(n),
uniformemente en los residuos y en los puntos seleccionados.
-/

namespace Erdos688.Window

open PrimeBridge Bands Filter Finset

noncomputable def lower (n : ℕ) :=
  (smallPrimes n).filter (fun p : ℕ => decide ((p : ℝ) ≤ (n : ℝ)^((87 : ℝ)/200)))

noncomputable def upper (n : ℕ) :=
  (smallPrimes n).filter (fun p : ℕ => decide ((n : ℝ)^((87 : ℝ)/200) < (p : ℝ)))

def d (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := (smallHits n a m).length

noncomputable def j (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := (hits (lower n) a m).length

noncomputable def k (n : ℕ) (a : ℕ → ℕ) (m : ℕ) := (hits (upper n) a m).length

theorem lower_nodup (n : ℕ) : (lower n).Nodup := (smallPrimes_nodup n).filter _

theorem upper_nodup (n : ℕ) : (upper n).Nodup := (smallPrimes_nodup n).filter _

theorem lower_eq_band (n : ℕ) (hn : 1 < n) :
    (lower n).toFinset = band n (9/25) (87/200) := by
  ext p
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
  have h := Real.rpow_le_rpow_of_exponent_le hn' (show (87:ℝ)/200 ≤ 1/2 by norm_num)
  rw [lower, List.mem_toFinset, List.mem_filter, ← List.mem_toFinset,
    smallPrimes_eq_band n hn, mem_band, decide_eq_true_iff, mem_band]
  exact ⟨fun ⟨⟨⟨hl,_⟩,hp⟩,hu⟩ => ⟨⟨hl,hu⟩,hp⟩,
    fun ⟨⟨hl,hu⟩,hp⟩ => ⟨⟨⟨hl,hu.trans h⟩,hp⟩,hu⟩⟩

theorem upper_eq_band (n : ℕ) (hn : 1 < n) :
    (upper n).toFinset = band n (87/200) (1/2) := by
  ext p
  have hn' : 1 ≤ (n : ℝ) := by exact_mod_cast hn.le
  have h := Real.rpow_le_rpow_of_exponent_le hn' (show (9:ℝ)/25 ≤ 87/200 by norm_num)
  rw [upper, List.mem_toFinset, List.mem_filter, ← List.mem_toFinset,
    smallPrimes_eq_band n hn, mem_band, decide_eq_true_iff, mem_band]
  exact ⟨fun ⟨⟨⟨_,hu⟩,hp⟩,hl⟩ => ⟨⟨hl,hu⟩,hp⟩,
    fun ⟨⟨hl,hu⟩,hp⟩ => ⟨⟨⟨h.trans_lt hl,hu⟩,hp⟩,hl⟩⟩

theorem j_add_k (n : ℕ) (a : ℕ → ℕ) (m : ℕ) : j n a m + k n a m = d n a m := by
  rw [j, k, d, smallHits_eq, lower, upper]
  induction smallPrimes n with
  | nil => simp [hits]
  | cons p ps ih =>
    by_cases h : (p : ℝ) ≤ (n : ℝ)^((87 : ℝ)/200)
    · simp [h, not_lt.mpr h, hits, List.filter_cons] at ih ⊢
      split <;> simp_all
      omega
    · simp [h, lt_of_not_ge h, hits, List.filter_cons] at ih ⊢
      split <;> simp_all
      omega

theorem d_sq_le (n : ℕ) (a : ℕ → ℕ) :
    (∑ m ∈ (List.range' 1 n).toFinset, (d n a m)^2) ≤ pairCount n a + capacity n := by
  have he (m : ℕ) : (d n a m)^2 ≤ pairs (smallHits n a m).length + total (primes n) a m := by
    have hu : d n a m ≤ total (primes n) a m := List.length_filter_le _ _
    rw [← show d n a m = (smallHits n a m).length from rfl, pairs, pow_two]
    by_cases hz : d n a m = 0
    · simp [hz]
    · have h := Nat.sub_add_cancel (Nat.pos_of_ne_zero hz)
      calc
        _ = d n a m * (d n a m - 1 + 1) := by rw [h]
        _ ≤ _ := by rw [Nat.mul_add, Nat.mul_one]; omega
  rw [List.sum_toFinset _ (List.nodup_range' 1)]
  refine le_trans (List.sum_le_sum (fun m _ => he m)) ?_
  rw [List.sum_map_add]
  exact Nat.add_le_add_left (incidences_le_capacity n a) _

theorem eventually_d_sq :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (∑ m ∈ (List.range' 1 n).toFinset, (d n a m)^2) ≤ 2*n := by
  have hlog : Real.log (25 / 18) ^ 2 < 1 / 2 := by
    have hl := Real.log_pos (show (1:ℝ) < 25/18 by norm_num)
    have hu := Real.log_le_sub_one_of_pos (show (0:ℝ) < 25/18 by norm_num)
    nlinarith
  filter_upwards [eventually_gt_atTop (0 : ℕ), eventually_capacity_le,
    eventually_pairCount_mem (gt_mem_nhds hlog)] with n hn hc hp a
  have h : (pairCount n a : ℝ) / n < 1 / 2 := hp a
  have h' : (2 : ℝ) * pairCount n a < n := by
    rw [div_lt_iff₀ (Nat.cast_pos.mpr hn)] at h
    linarith
  have h'' : 2 * pairCount n a < n := by exact_mod_cast h'
  exact (d_sq_le n a).trans (by omega)

theorem lower_energy (n : ℕ) (a : ℕ → ℕ) (H : Finset ℕ) (hh : ∀ m ∈ H, m ≤ n) :
    (∑ m ∈ H, (j n a m)^2) ≤ (lower n).length * ((lower n).length + 2 * H.card) := by
  have hs : ∀ p ∈ (lower n).toFinset, Admissible n p := by
    intro p hp
    exact (mem_primes n p).mp (List.mem_filter.mp (List.mem_filter.mp
      (List.mem_toFinset.mp hp)).1).1
  simpa only [Energy.degree_hits a _ (lower_nodup n),
    List.toFinset_card_of_nodup (lower_nodup n), j] using Energy.energy_bound a hs hh

/-- La estimación de la cantidad de primos se obtiene del teorema
    de los números primos aplicado a la potencia n^(87/200). -/
theorem eventually_lower_length (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, (C:ℝ) * (lower n).length ≤ (n:ℝ)^((87:ℝ)/200) := by
  have h := (tendsto_band_length_pow lower_nodup lower_eq_band (by norm_num)).const_mul (C:ℝ)
  rw [mul_zero] at h
  filter_upwards [eventually_gt_atTop (0 : ℕ), h.eventually_lt_const zero_lt_one] with n hn hc
  rw [← mul_div_assoc, div_lt_one (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _)] at hc
  exact hc.le

/-- El intervalo completo no interviene en la elección de H. Solo hacen falta
    la cota superior de las posiciones y la de su número. -/
theorem eventually_j_sq (D : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), (∀ m ∈ H, m ≤ n) →
      (H.card : ℝ) ≤ (n : ℝ)^((113:ℝ)/200) → D * (∑ m ∈ H, (j n a m)^2) ≤ n := by
  filter_upwards [eventually_gt_atTop (1 : ℕ), eventually_lower_length 1,
    eventually_lower_length (3*D)] with n hn h₁ hD a H hh hH
  have hn' : 1 < (n : ℝ) := by exact_mod_cast hn
  rw [Nat.cast_one, one_mul] at h₁
  rw [Nat.cast_mul, Nat.cast_ofNat] at hD
  have hu : ((lower n).length : ℝ) ≤ (n:ℝ)^((113:ℝ)/200) :=
    h₁.trans (Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num))
  refine (Nat.mul_le_mul_left D (lower_energy n a H hh)).trans ?_
  have h : (D:ℝ) * ((lower n).length * ((lower n).length + 2 * (H.card : ℝ))) ≤ n := by
    calc
      _ ≤ (D:ℝ) * ((lower n).length *
          ((n:ℝ)^((113:ℝ)/200) + 2 * (n:ℝ)^((113:ℝ)/200))) := by gcongr
      _ = (3 * (D:ℝ) * (lower n).length) * (n:ℝ)^((113:ℝ)/200) := by ring
      _ ≤ (n:ℝ)^((87:ℝ)/200) * (n:ℝ)^((113:ℝ)/200) :=
        mul_le_mul_of_nonneg_right hD (Real.rpow_nonneg (Nat.cast_nonneg _) _)
      _ = (n:ℝ) := by
        rw [← Real.rpow_add (zero_lt_one.trans hn'),
          show (87:ℝ)/200 + 113/200 = 1 by norm_num, Real.rpow_one]
  exact_mod_cast h

#print axioms upper_eq_band
#print axioms lower_eq_band
#print axioms j_add_k
#print axioms eventually_d_sq
#print axioms lower_energy
#print axioms eventually_lower_length
#print axioms eventually_j_sq
end Erdos688.Window
