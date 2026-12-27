import ElevenStair

/-!
# Segundo momento de los primos de la franja baja

En la cota se sustraen por separado el coste de
la diagonal y el error del redondeo de cada pareja.
-/
open Filter
namespace Erdos688.Prefix
open Finset Energy Window PrimeBridge Bands

variable (c : Parameters)

noncomputable def lowPairs (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  pairs (degree (lowBand c n) a m)

theorem low_product {n : ℕ} (hn : 1 < n) {p q : ℕ}
    (hp : p ∈ lowBand c n) (hq : q ∈ lowBand c n) : p*q ≤ n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have h₁ := ((mem_band ..).mp hp).1.2
  have h₂ := ((mem_band ..).mp hq).1.2
  have h := mul_le_mul h₁ h₂ (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add (zero_lt_one.trans_le hn')] at h
  have hm := Real.rpow_le_rpow_of_exponent_le hn'
    (show c.b+c.b ≤ 1 by linarith [c.stop])
  rw [Real.rpow_one] at hm
  exact_mod_cast h.trans hm

theorem low_charge {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    lowPairs c n a m ≤ Energy.charge n a m := by
  refine le_trans ?_ (Nat.le_add_right _ _)
  have hh : lowBand c n ⊆ band n (9/25) (1/2) := band_sub hn c.stop
  have hd := Sync.degree_mono hh a m
  rw [← smallPrimes_eq_band n hn,degree_hits a m (smallPrimes_nodup n),← smallHits_eq] at hd
  exact Nat.mul_le_mul hd (Nat.sub_le_sub_right hd 1)

theorem pair_as_real (j : ℕ) :
    (j:ℝ)*j - j = (pairs j : ℝ) := by
  have h : (pairs j : ℝ)+j = (j:ℝ)*j := by exact_mod_cast Ten.pair_square j
  linarith

theorem low_limit :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, c.M*c.M*n ≤
      10000000000*(∑ m ∈ interval n, lowPairs c n a m) + 200000*n := by
  have hprod := eventually_band_product (P:=fun n => (lowBand c n).toList)
    (Q:=fun n => (lowBand c n).toList) (fun _ => nodup_toList _)
    (u:=9/25) (v:=c.b) (w:=9/25) (z:=c.b)
    (fun _ _ => toList_toFinset _) (fun _ => nodup_toList _)
    (fun _ _ => toList_toFinset _) (by linarith [c.start]) (by linarith [c.start])
    (by linarith [c.stop]) 100000
  filter_upwards [eventually_gt_atTop (1:ℕ),low_mass c,Ramp.diag_small,hprod]
    with n hn hl hd hp a
  have hs : lowBand c n ⊆ Ramp.zone n := band_sub hn (c.stop.trans (by norm_num))
  have hd' := (Sync.diag_mono hs).trans hd
  rw [length_toList] at hp
  have hp' : (100000:ℝ)*(lowBand c n).card*(lowBand c n).card ≤ n := by exact_mod_cast hp
  have h := (abs_le.mp (Sync.together_round n (lowBand c n) (lowBand c n) a
    (fun _ hh => ((mem_band ..).mp hh).2) (fun _ hh => ((mem_band ..).mp hh).2))).1
  simp only [Sync.together,inter_self,pair_as_real] at h
  have h0 : (0:ℝ) ≤ c.M/100000 := by positivity
  have hw := mul_le_mul hl hl h0 (h0.trans hl)
  have he : (c.M:ℝ)*c.M*n ≤
      10000000000*(∑ m ∈ interval n, (pairs (degree (lowBand c n) a m):ℝ)) + 200000*n := by
    linarith only [h,hp',mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg n),
      mul_le_mul_of_nonneg_left hd' (Nat.cast_nonneg n),Nat.cast_nonneg (α:=ℝ) n]
  unfold lowPairs
  exact_mod_cast he

#print axioms low_product
#print axioms low_charge
#print axioms pair_as_real
#print axioms low_limit
end Erdos688.Prefix
