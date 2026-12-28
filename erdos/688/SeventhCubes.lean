import SeventhBlocks
import LocalReduction
import Mathlib.Data.Nat.Log

/-!
# Erdős 688 · Una hipótesis en longitudes 8^j y el descuento de una fila

En la fila p solo se cobran los encuentros con primos q mayores que p.
Se descarta un último bloque y se completa cada bloque entero de longitud
8^j con las clases que falten entre 4^j y p, incluida la de p si corresponde.
Los módulos usados en la hipótesis son exactamente los de (4^j, 8^j].
-/

namespace Erdos688.Seventh
open Finset Filter Local PrimeBridge

/-- Hipótesis abierta. Un resto simultáneo por primo, elegido de forma arbitraria.
    La longitud es el cubo de 2^j y el extremo inferior estricto su cuadrado. -/
def Cubes : Prop :=
  ∀ d : ℝ, d < 1/7 → ∀ᶠ j : ℕ in atTop, ∀ b : ℕ → ℕ,
    d * ((8^j : ℕ) : ℝ) ≤ ((covered (8^j) (4^j) b).card : ℝ)

private theorem ready (h : Cubes) :
    ∀ᶠ j : ℕ in atTop, 1 < (4:ℕ)^j ∧
      7 / Real.log ((4^j : ℕ) : ℝ) ≤ Real.log (1+eta) ∧
      Real.log (8*(width:ℝ)) ≤ eta * Real.log ((8^j : ℕ) : ℝ) ∧
      ∀ b : ℕ → ℕ, (1/7-eta)*((8^j : ℕ) : ℝ) ≤
        ((covered (8^j) (4^j) b).card : ℝ) := by
  have he := eta_pos
  have hl := Real.log_pos (by linarith only [he] : (1:ℝ) < 1+eta)
  have hn := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  have h4 := tendsto_pow_atTop_atTop_of_one_lt (by decide : 1 < (4:ℕ))
  have h8 := tendsto_pow_atTop_atTop_of_one_lt (by decide : 1 < (8:ℕ))
  filter_upwards [h4.eventually (eventually_gt_atTop 1),
    ((hn.comp h4).const_div_atTop 7).eventually_lt_const hl,
    (hn.comp h8).eventually (eventually_ge_atTop (Real.log (8*(width:ℝ)) / eta)),
    h (1/7-eta) (sub_lt_self _ he)] with j hj hq hw hc
  refine ⟨hj,hq.le,?_,hc⟩
  rw [mul_comm eta]
  exact (div_le_iff₀ he).mp hw

/-- Mayor cubo diádico que deja al menos width bloques. -/
private theorem choose_cube {M J : ℕ} (h : width * 8^J ≤ M) :
    ∃ j : ℕ, J ≤ j ∧ width * 8^j ≤ M ∧ M < 8^j * 8 * width := by
  have hw : 0 < width := by decide
  have hm : 8^J ≤ M / width := (Nat.le_div_iff_mul_le hw).mpr (by rwa [mul_comm])
  let j := Nat.log 8 (M/width)
  refine ⟨j,Nat.le_log_of_pow_le (by decide) hm,?_,?_⟩
  · rw [mul_comm, ← Nat.le_div_iff_mul_le hw]
    exact Nat.pow_log_le_self _ (ne_of_gt (lt_of_lt_of_le (by positivity) hm))
  · apply (Nat.div_lt_iff_lt_mul hw).mp
    rw [← pow_succ]
    exact Nat.lt_pow_succ_log_self (by decide) _

private theorem scale_bound {n p j : ℕ} (hp : 0 < p) (hn : 0 < n)
    (hu : n / p < 8^j * 8 * width)
    (hw : Real.log (8*(width:ℝ)) ≤ eta * Real.log ((8^j : ℕ) : ℝ)) :
    2*(Real.log n - Real.log p) ≤ 3 * Real.log ((4^j : ℕ) : ℝ) * (1+eta) := by
  have hp' : (0:ℝ) < p := by exact_mod_cast hp
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have hu' : (n:ℝ)/p < ((8^j : ℕ) : ℝ) * (8 * (width:ℝ)) := by
    rw [div_lt_iff₀ hp', ← mul_assoc ((8^j : ℕ) : ℝ) 8]
    exact_mod_cast (Nat.div_lt_iff_lt_mul hp).mp hu
  have hb := Real.log_le_log (div_pos hn' hp') hu'.le
  have hw' : 0 < width := by decide
  rw [Real.log_div hn'.ne' hp'.ne', Real.log_mul (by positivity) (by positivity)] at hb
  have he : 2 * Real.log ((8^j : ℕ) : ℝ) = 3 * Real.log ((4^j : ℕ) : ℝ) := by
    have hh : ((8^j : ℕ) : ℝ)^2 = ((4^j : ℕ) : ℝ)^3 := by
      rw [Nat.cast_pow, Nat.cast_pow, ← pow_mul, ← pow_mul, Nat.mul_comm j 2,
        Nat.mul_comm j 3, pow_mul, pow_mul]
      norm_num
    have hh' := congrArg Real.log hh
    simpa only [Real.log_pow, Nat.cast_ofNat] using hh'
  rw [← he]
  linarith only [hb,hw]

/-- Una longitud de cubo por fila. No se supone una velocidad de convergencia. -/
theorem row (h : Cubes) :
    ∀ᶠ n : ℕ in atTop, ∀ p ∈ (smallPrimes n).toFinset, ∀ a : ℕ → ℕ,
      (1-cap*ratio (Real.log n - Real.log p) p) * ((n:ℝ)/p) ≤ (rowActive n a p : ℝ) := by
  obtain ⟨J,hJ⟩ := eventually_atTop.1 (ready h)
  filter_upwards [eventually_ge_atTop ((width * 8^J)^2)] with n hn p hp a
  obtain ⟨hpr,hpn,_⟩ := row_parameters hp
  have hpp := hpr.pos
  have hlt : p < n := by
    have hs := (Nat.le_div_iff_mul_le hpp).mp hpn
    exact (by nlinarith [hpr.one_lt] : p < p*p).trans_le hs
  have hsp := sub_pos.mpr (Real.log_lt_log (Nat.cast_pos.mpr hpp) (Nat.cast_lt.mpr hlt))
  obtain ⟨j,hj,hlo,hhi⟩ := choose_cube (row_length hp hn)
  obtain ⟨hk,hb,hw,hc⟩ := hJ j hj
  let S := Real.log n - Real.log p
  have he := inverse_product p hk hsp hb (scale_bound hpp (hpp.trans hlt) hhi hw)
  have htile : ∀ g, (1-fee * ratio S p) * ((8^j : ℕ) : ℝ) ≤
      ((covered (8^j) p g).card : ℝ) := by
    intro g
    refine le_trans ?_ (complete hc p g)
    apply mul_le_mul_of_nonneg_right _ (Nat.cast_nonneg _)
    have hpos : (0:ℝ) ≤ 6/7+eta := by linarith only [eta_pos]
    unfold fee S
    linarith only [mul_le_mul_of_nonneg_left he hpos]
  obtain ⟨b,hb'⟩ := transfer n p a hp
  exact (blocks hpp (by positivity) hlo (ratio_one S p) htile b).trans (Nat.cast_le.mpr hb')

#print axioms row
end Erdos688.Seventh
