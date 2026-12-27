import ShortSieve
import SieveMass

/-!
# Primos en un intervalo ampliado por la derecha

La criba y la estimación de la masa usan la misma suma de Möbius.
Para extremos reales mantenemos el suelo del extremo izquierdo y
redondeamos hacia arriba la cota de la longitud.
-/

namespace Erdos688.SieveSlice
open Finset

/-- Recuento uniforme en el inicio del intervalo, con H ≤ A. -/
theorem prime_count_le (H : ℕ) (hH : 8 ≤ Real.log H) (A : ℕ) (hA : H ≤ A) :
    (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) ≤ 16 * (H : ℝ) / Real.log H :=
  SieveMass.prime_count_le ShortSieve.prime_bound H hH A hA

/-- Si y − x ≤ w, el intervalo de longitud ⌈w⌉ contiene todos los primos de (x,y]. -/
theorem padded_count {x y w : ℝ} (hw : 1 ≤ w) (hl : 8 ≤ Real.log w)
    (hx : 2 * w ≤ x) (hy : y ≤ x + w) :
    (((Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime).card : ℝ) ≤ 32 * w / Real.log w := by
  let H := ⌈w⌉₊
  have hw0 := zero_lt_one.trans_le hw
  have hx0 : 0 ≤ x := (by positivity : 0 ≤ 2 * w).trans hx
  have hlow : w ≤ (H : ℝ) := Nat.le_ceil w
  have hupp : (H : ℝ) ≤ 2 * w := by
    linarith only [hw, Nat.ceil_lt_add_one hw0.le]
  have hA : H ≤ ⌊x⌋₊ := (Nat.le_floor_iff hx0).mpr (hupp.trans hx)
  have hright : ⌊y⌋₊ ≤ ⌊x⌋₊ + H := by
    rw [← Nat.floor_add_natCast hx0 H]
    exact Nat.floor_mono (hy.trans (add_le_add le_rfl hlow))
  have hsub : Ioc ⌊x⌋₊ ⌊y⌋₊ ⊆ Ioc ⌊x⌋₊ (⌊x⌋₊ + H) :=
    Ioc_subset_Ioc le_rfl hright
  have hlog := Real.log_le_log hw0 hlow
  refine (Nat.cast_le.mpr (card_le_card (filter_subset_filter Nat.Prime hsub))).trans ?_
  refine (prime_count_le H (hl.trans hlog) _ hA).trans ?_
  exact div_le_div₀ (by positivity) (by linarith only [hupp]) (by linarith only [hl]) hlog

#print axioms prime_count_le
#print axioms padded_count

end Erdos688.SieveSlice
