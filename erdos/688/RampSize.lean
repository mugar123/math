import RampLoss
import JointScale

/-!
# Número de filas y coste de la poda

Contar los cincuenta rectángulos por separado evita usar la unicidad
de factorización. La diferencia de exponentes absorbe el factor 50.
-/
open Filter
namespace Erdos688.Ramp
open Finset Bands Sync

theorem rows_size (n k : ℕ) (hn : 0 < n) (hk : k < 50) :
    ((rows n k).card : ℝ) ≤ (n:ℝ)^((87:ℝ)/100) := by
  obtain ⟨_,_,_,_,_,he⟩ := limits hk
  rw [rows,card_product,Nat.cast_mul,← he,Real.rpow_add (Nat.cast_pos.mpr hn)]
  exact mul_le_mul (band_card_power n (Subset.refl _)) (band_card_power n (Subset.refl _))
    (by positivity) (by positivity)

theorem eligible_size {n : ℕ} (hn : 0 < n) (E : Finset ℕ) :
    ((eligible n E).card : ℝ) ≤ 50 * (n:ℝ)^((87:ℝ)/100) := by
  have hc : (eligible n E).card ≤ ∑ k ∈ range 50, (rows n k).card :=
    (card_le_card (filter_subset _ _)).trans card_biUnion_le
  have hh : ((eligible n E).card:ℝ) ≤ ((∑ k ∈ range 50, (rows n k).card : ℕ):ℝ) :=
    Nat.cast_le.mpr hc
  rw [Nat.cast_sum] at hh
  refine hh.trans ((sum_le_sum (fun k hk => rows_size n k hn (mem_range.mp hk))).trans ?_)
  simp

theorem rounding :
    ∀ᶠ n : ℕ in atTop, ∀ E : Finset ℕ, ((eligible n E).card : ℝ) ≤ n/20000 := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    product_small (x:=87/100) (b:=0) (by norm_num)
      (by norm_num : (0:ℝ) < 1/1000000)] with n hn h E
  rw [Real.rpow_zero,mul_one] at h
  linarith only [eligible_size hn E,h]

noncomputable def scale (n : ℕ) := (n:ℝ)^((1:ℝ)/8)

theorem scale_size {n : ℕ} (hn : 1 < n) (E : Finset ℕ) :
    ((eligible n E).card : ℝ) ≤ (2*scale n)^7 := by
  have hl : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  rw [scale,mul_pow,← Real.rpow_mul_natCast (Nat.cast_nonneg _)]
  exact (eligible_size (by omega) _).trans (mul_le_mul (by norm_num)
    (Real.rpow_le_rpow_of_exponent_le hl (by norm_num)) (by positivity) (by positivity))

theorem prune_cost :
    ∀ᶠ n : ℕ in atTop, ∀ E : Finset ℕ,
    2*(1200*scale n)*((eligible n E).card : ℝ) < (n:ℝ)/2500 := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    product_small (x:=1/8) (b:=87/100) (by norm_num)
      (by norm_num : (0:ℝ) < 1/600000000)] with n hn h E
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have hh := mul_le_mul_of_nonneg_left (eligible_size hn E)
    (show 0 ≤ (n:ℝ)^((1:ℝ)/8) by positivity)
  unfold scale
  linarith only [hh,h,hn']

#print axioms rows_size
#print axioms eligible_size
#print axioms rounding
#print axioms scale_size
#print axioms prune_cost
end Erdos688.Ramp
