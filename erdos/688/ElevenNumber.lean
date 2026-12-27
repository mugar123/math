import TenSets
import RampLoss

/-!
# Certificados racionales para los cortes 0,445 y 0,454

Los denominadores son 100000 para la masa de una franja
y 1000000 para la suma sobre 127 bloques de parejas.
-/
open Filter
namespace Erdos688.Prefix
open Finset Energy Window PrimeBridge Bands Peak Stair

set_option maxRecDepth 8192

structure Parameters where
  b : ℝ
  M : ℕ
  L : ℕ
  D : ℕ
  start : 9/25 < b
  stop : b ≤ 1/2
  small : (M:ℝ)/100000 < Real.log (b/(9/25))
  large : (L:ℝ)/1000000 < constant b 128
  ok : 300000000000 + 6501704400*D ≤ (M*M + 100000*L)*D

noncomputable def lowBand (c : Parameters) (n : ℕ) := band n (9/25) c.b

theorem low_mass (c : Parameters) :
    ∀ᶠ n : ℕ in atTop, (c.M:ℝ)/100000 ≤ Sync.weight (lowBand c n) :=
  eventually_band_mass (by norm_num) c.start (by positivity) c.small

set_option maxHeartbeats 3200000 in
set_option maxRecDepth 8192 in
theorem stair_mass_wide : (62144 : ℝ)/1000000 < constant (227/500) 128 := by
  have h : (62144/1000000 : ℚ) < certificate (227/500) 128 := by decide +kernel
  have hh := lt_of_lt_of_le (Rat.cast_lt (K := ℝ) |>.mpr h)
    (certificate_le (by norm_num) (by norm_num) (by decide))
  push_cast at hh
  exact hh

set_option maxHeartbeats 3200000 in
set_option maxRecDepth 8192 in
theorem stair_mass_narrow : (62544 : ℝ)/1000000 < constant (89/200) 128 := by
  have h : (62544/1000000 : ℚ) < certificate (89/200) 128 := by decide +kernel
  have hh := lt_of_lt_of_le (Rat.cast_lt (K := ℝ) |>.mpr h)
    (certificate_le (by norm_num) (by norm_num) (by decide))
  push_cast at hh
  exact hh

noncomputable def wide : Parameters where
  b := 227/500
  M := 23198
  L := 62144
  D := 1200
  start := by norm_num
  stop := by norm_num
  small := by
    have h := (rel_bounds (x:=227/500) (y:=9/25) (by norm_num) (by norm_num)).2
    push_cast at h
    refine lt_of_lt_of_le ?_ h
    norm_num [rel]
  large := by push_cast; exact stair_mass_wide
  ok := by decide

noncomputable def narrow : Parameters where
  b := 89/200
  M := 21196
  L := 62544
  D := 1500
  start := by norm_num
  stop := by norm_num
  small := by
    have h := (rel_bounds (x:=89/200) (y:=9/25) (by norm_num) (by norm_num)).2
    push_cast at h
    refine lt_of_lt_of_le ?_ h
    norm_num [rel]
  large := by push_cast; exact stair_mass_narrow
  ok := by decide

set_option maxRecDepth 8192 in
theorem stair_floor (c : Parameters) :
    ∀ᶠ n : ℕ in atTop, c.L*n ≤
      1000000 * ((stair c.b n 128).map (fun t => n / (t.1 * t.2))).sum :=
  eventually_floor_lower _ _ c.start c.stop (by decide)
    (A := c.L) (B := 1000000) (by decide) (by push_cast; exact c.large)

#print axioms low_mass
#print axioms stair_mass_wide
#print axioms stair_mass_narrow
#print axioms stair_floor
end Erdos688.Prefix
