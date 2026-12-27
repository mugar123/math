import APScales
import TripleRow
import RowPartition

/-!
# El segundo momento en una subfamilia baja

Se toman las dos variables en la misma banda S. Así basta sumar las
filas de S y el tamaño de los bloques se puede adaptar a esa banda.
Se elige K=W y R=W⁴. Si S llega hasta n^(3w), el coste total se
absorbe para 7w ≤ 1 y todo conjunto de hasta n^b puntos con b+2w < 1.
-/

open Filter
namespace Erdos688.AP
open Window Bands PrimeBridge Finset
open Energy (degree)

theorem low_subset {n : ℕ} (hn : 1 < n) {w : ℝ} (hw : 7*w ≤ 1) :
    band n (9/25) (3*w) ⊆ (smallPrimes n).toFinset := by
  rw [smallPrimes_eq_band n hn]
  intro p hp
  obtain ⟨⟨hl,hu⟩,hp⟩ := (mem_band ..).mp hp
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le hn'
    (by linarith))⟩,hp⟩

theorem degree_small_le {n : ℕ} {S : Finset ℕ} (hs : S ⊆ (smallPrimes n).toFinset)
    (a : ℕ → ℕ) (m : ℕ) : degree S a m ≤ d n a m := by
  have he : degree (smallPrimes n).toFinset a m = d n a m :=
    (Energy.degree_hits a m (smallPrimes_nodup n)).trans (by rw [d, smallHits_eq])
  rw [← he]
  exact card_le_card (filter_subset_filter _ hs)

/-- El número de primos de la banda es pequeño frente a W³. -/
theorem eventual_band_weight {w : ℝ} (hw : 0 < w) (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (band n (9/25) (3*w)).card ≤ ⌈(n:ℝ)^w⌉₊^3 := by
  let S := fun n => band n (9/25) (3*w)
  have hc := eventually_band_length (P := fun n => (S n).toList)
    (u := 9/25) (v := 3*w) (ε := ((C:ℝ)+1)⁻¹)
    (fun n => (S n).nodup_toList) (by intro n _; simp [S]) (by positivity) (by positivity)
  filter_upwards [hc,eventually_gt_atTop (0:ℕ)] with n h hn
  rw [length_toList] at h
  have hn' := Nat.cast_pos (α:=ℝ) |>.mpr hn
  apply Nat.cast_le (α:=ℝ) |>.mp
  rw [Nat.cast_mul, Nat.cast_pow]
  calc
    _ ≤ ((C:ℝ)+1) * ((n:ℝ)^(3*w) * ((C:ℝ)+1)⁻¹) :=
      mul_le_mul (by linarith) h (by positivity) (by positivity)
    _ = (n:ℝ)^(3*w) := by field_simp
    _ = ((n:ℝ)^w)^3 := by rw [← Real.rpow_mul_natCast hn'.le]; push_cast; ring_nf
    _ ≤ _ := pow_le_pow_left₀ (by positivity) (Nat.le_ceil _) _

theorem eventual_row_sizes {w : ℝ} (hw : 0 < w) (hw' : 7*w ≤ 1) (C : ℕ) :
    ∀ᶠ n : ℕ in atTop,
      let W := ⌈(n:ℝ)^w⌉₊
      let S := band n (9/25) (3*w)
      0 < W ∧ S.card ≤ W*W^2 ∧ C*(W+1)*S.card ≤ W^4 ∧ S.card*W^4 ≤ n := by
  filter_upwards [eventually_gt_atTop (1:ℕ), eventual_band_weight hw (2*C),
    eventual_band_weight hw 128] with n hn hc hs
  let W := ⌈(n:ℝ)^w⌉₊
  let S := band n (9/25) (3*w)
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hx := Real.one_le_rpow hn'.le hw.le
  have hp : 0 < W := Nat.ceil_pos.mpr (by positivity)
  have hm : W^7 ≤ 128*n := by
    have hh : (W:ℝ) ≤ 2*(n:ℝ)^w := by
      have h := Nat.ceil_lt_add_one (zero_le_one.trans hx)
      unfold W
      linarith
    have hz : (W:ℝ)^7 ≤ 128*(n:ℝ) := by
      calc
        _ ≤ (2*(n:ℝ)^w)^7 := by gcongr
        _ = 128*(n:ℝ)^(7*w) := by
          rw [mul_pow,← Real.rpow_mul_natCast (Nat.cast_nonneg n)]
          push_cast
          ring_nf
        _ ≤ 128*(n:ℝ)^((1:ℝ)) :=
          mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le hn'.le hw') (by norm_num)
        _ = _ := by rw [Real.rpow_one]
    exact_mod_cast hz
  change 2*C * S.card ≤ W^3 at hc
  change 128 * S.card ≤ W^3 at hs
  refine ⟨hp,?_,?_,?_⟩
  · rw [show W*W^2 = W^3 by ring]
    change S.card ≤ _
    omega
  · calc
      C*(W+1)*S.card ≤ C*(2*W)*S.card :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))
      _ = 2*C*S.card*W := by ring
      _ ≤ W^3*W := Nat.mul_le_mul_right W hc
      _ = W^4 := by ring
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < 128 by decide)
    calc
      128*(S.card*W^4) = 128*S.card*W^4 := by ring
      _ ≤ W^3*W^4 := Nat.mul_le_mul_right _ hs
      _ = W^7 := by ring
      _ ≤ _ := hm

theorem eventual_floors :
    ∀ᶠ n : ℕ in atTop, ∀ S ⊆ (smallPrimes n).toFinset, ∀ R : ℕ, (∑ p ∈ S, R/p) ≤ R := by
  have hlog : Real.log ((1/2)/(9/25)) < 1 := by
    linarith [Real.log_le_sub_one_of_pos (show (0:ℝ) < (1/2)/(9/25) by norm_num)]
  filter_upwards [eventually_gt_atTop (1:ℕ),
    eventually_band_mass_lt (by norm_num) (by norm_num) hlog] with n hn hm S hS R
  rw [smallPrimes_eq_band n hn] at hS
  have hr : (∑ p ∈ S, (p:ℝ)⁻¹) ≤ 1 :=
    (sum_le_sum_of_subset_of_nonneg hS (fun _ _ _ => by positivity)).trans hm.le
  apply Nat.cast_le (α := ℝ) |>.mp
  rw [Nat.cast_sum]
  have hu := mul_le_mul_of_nonneg_left hr (Nat.cast_nonneg R)
  rw [mul_one, mul_sum] at hu
  exact le_trans (sum_le_sum fun p _ => by rw [← div_eq_mul_inv]; exact Nat.cast_div_le) hu

#print axioms low_subset
#print axioms degree_small_le
#print axioms eventual_band_weight
#print axioms eventual_row_sizes
#print axioms eventual_floors
end Erdos688.AP
