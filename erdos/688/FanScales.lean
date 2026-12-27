import TripleBands

/-!
# Escalas para los seis índices con origen marcado

Los exponentes satisfacen 3 + 3·76 = 231 y 6·3 + 7·76 = 550.
El factor 8192 cubre los trece redondeos en el producto final.
-/

open Filter
namespace Erdos688.AP
open Bands Finset

private theorem fan_round {x w : ℝ} (hx : 1 ≤ x) (hw : 0 ≤ w) :
    (⌈x^w⌉₊ : ℝ) ≤ 2*x^w := by
  have hh := Real.one_le_rpow hx hw
  linarith [Nat.ceil_lt_add_one (zero_le_one.trans hh)]

private theorem fan_band (C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C * (band n (9/25) (21/50)).card ≤
      ⌈(n:ℝ)^((3:ℝ)/550)⌉₊ * ⌈(n:ℝ)^((76:ℝ)/550)⌉₊^3 := by
  have hb := eventual_band_weight (w:=(7:ℝ)/50) (by norm_num) (8*C)
  rw [show (3:ℝ)*(7/50)=21/50 by norm_num] at hb
  filter_upwards [hb,eventually_gt_atTop (1:ℕ)] with n hc hn
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hn₀ := zero_lt_one.trans_le hn'
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 8 by decide)
  rw [← Nat.mul_assoc]
  refine hc.trans ?_
  apply Nat.cast_le (α:=ℝ) |>.mp
  push_cast
  calc
    _ ≤ (2*(n:ℝ)^((7:ℝ)/50))^3 :=
      pow_le_pow_left₀ (by positivity) (fan_round hn' (by norm_num)) _
    _ = 8*((n:ℝ)^((3:ℝ)/550)*((n:ℝ)^((76:ℝ)/550))^3) := by
      rw [mul_pow,← Real.rpow_mul_natCast hn₀.le,← Real.rpow_mul_natCast hn₀.le,
        ← Real.rpow_add hn₀]
      norm_num
    _ ≤ _ := by gcongr <;> apply Nat.le_ceil

private theorem fan_top {n : ℕ} (hn : 1 ≤ (n:ℝ)) :
    ⌈(n:ℝ)^((3:ℝ)/550)⌉₊^6 * ⌈(n:ℝ)^((76:ℝ)/550)⌉₊^7 ≤ 8192*n := by
  have hn₀ := zero_lt_one.trans_le hn
  apply Nat.cast_le (α:=ℝ) |>.mp
  push_cast
  calc
    _ ≤ (2*(n:ℝ)^((3:ℝ)/550))^6 * (2*(n:ℝ)^((76:ℝ)/550))^7 := by
      gcongr <;> exact fan_round hn (by norm_num)
    _ = _ := by
      rw [mul_pow,mul_pow,← Real.rpow_mul_natCast hn₀.le,← Real.rpow_mul_natCast hn₀.le,
        mul_mul_mul_comm,← Real.rpow_add hn₀]
      norm_num

theorem eventual_fan_sizes (C M : ℕ) :
    ∀ᶠ n : ℕ in atTop,
      let H := ⌈(n:ℝ)^((3:ℝ)/550)⌉₊
      let W := ⌈(n:ℝ)^((76:ℝ)/550)⌉₊
      let K := H^4*W
      let R := H^5*W^4
      let S := band n (9/25) (21/50)
      0 < H ∧ 0 < W ∧ S.card ≤ H*W^3 ∧ C*(K+1)*S.card ≤ R ∧
        S.card*R ≤ n ∧ (∀ p ∈ S, M < p) := by
  have hnat : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hM := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ),fan_band (2*C),fan_band 8192,
    hM.eventually (eventually_gt_atTop (M:ℝ))] with n hn hc hs hM'
  let H := ⌈(n:ℝ)^((3:ℝ)/550)⌉₊
  let W := ⌈(n:ℝ)^((76:ℝ)/550)⌉₊
  let S := band n (9/25) (21/50)
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hn₀ := zero_lt_one.trans_le hn'
  have hp : 0 < H := Nat.ceil_pos.mpr (by positivity)
  have hw : 0 < W := Nat.ceil_pos.mpr (by positivity)
  have hk : 0 < H^4*W := by positivity
  change 2*C * S.card ≤ H*W^3 at hc
  change 8192 * S.card ≤ H*W^3 at hs
  refine ⟨hp,hw,?_,?_,?_,?_⟩
  · change S.card ≤ H*W^3
    omega
  · calc
      C*(H^4*W+1)*S.card ≤ C*(2*(H^4*W))*S.card :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))
      _ = 2*C*S.card*(H^4*W) := by ring
      _ ≤ H*W^3*(H^4*W) := Nat.mul_le_mul_right _ hc
      _ = H^5*W^4 := by ring
  · apply Nat.le_of_mul_le_mul_left _ (show 0 < 8192 by decide)
    calc
      8192*(S.card*(H^5*W^4)) = 8192*S.card*(H^5*W^4) := by ring
      _ ≤ H*W^3*(H^5*W^4) := Nat.mul_le_mul_right _ hs
      _ = H^6*W^7 := by ring
      _ ≤ _ := fan_top hn'
  · intro p h
    change (M:ℝ) < (n:ℝ)^((9:ℝ)/25) at hM'
    exact_mod_cast hM'.trans ((mem_band ..).mp h).1.1

#print axioms eventual_fan_sizes
end Erdos688.AP
