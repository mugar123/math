import GapWindow
import JumpPrice
import MixTransfer

/-!
# Primos entre P y 2P

La estimación se formula primero para P real arbitrario. Solo se usa
el teorema cualitativo de los números primos en dos puntos.
-/

open Filter Topology
namespace Erdos688.Mobile
open Finset PrimeBridge

noncomputable def dyadic (P : ℝ) : Finset ℕ :=
  (⌊2*P⌋₊).primesLE \ (⌊P⌋₊).primesLE

theorem mem_dyadic {P : ℝ} (hp : 0 ≤ P) {p : ℕ} :
    p ∈ dyadic P ↔ (P < (p:ℝ) ∧ (p:ℝ) ≤ 2*P) ∧ p.Prime := by
  rw [dyadic, Finset.mem_sdiff, Nat.mem_primesLE, Nat.mem_primesLE,
    Nat.le_floor_iff hp, Nat.le_floor_iff (by positivity : 0 ≤ 2*P)]
  constructor
  · rintro ⟨⟨hu,h⟩,hl⟩
    exact ⟨⟨lt_of_not_ge (fun he => hl ⟨he,h⟩),hu⟩,h⟩
  · rintro ⟨⟨hl,hu⟩,h⟩
    exact ⟨⟨hu,h⟩,fun he => hl.not_ge he.1⟩

theorem dyadic_card {P : ℝ} (hp : 0 ≤ P) :
    ((dyadic P).card:ℝ) = (Nat.primeCounting ⌊2*P⌋₊:ℝ) - Nat.primeCounting ⌊P⌋₊ := by
  have hs : (⌊P⌋₊).primesLE ⊆ (⌊2*P⌋₊).primesLE := by
    intro p h
    obtain ⟨hl,hpr⟩ := Nat.mem_primesLE.mp h
    exact Nat.mem_primesLE.mpr ⟨hl.trans (Nat.floor_mono (by linarith)), hpr⟩
  rw [dyadic, card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs),
    Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting]

theorem dyadic_lower :
    ∀ᶠ P : ℝ in atTop, P / (4 * Real.log P) ≤ ((dyadic P).card:ℝ) := by
  have ht := (tendsto_id : Tendsto (fun x : ℝ => x) atTop atTop).const_mul_atTop
    (by norm_num : (0:ℝ) < 2)
  filter_upwards [eventually_gt_atTop (1:ℝ),
    Real.tendsto_log_atTop.eventually (eventually_ge_atTop (5*Real.log 2)),
    ht.eventually (primeCounting_ratio_lower (c := 9/10) (by norm_num)),
    primeCounting_ratio_upper (c := 11/10) (by norm_num)] with P hp he hl hu
  have hp0 := zero_lt_one.trans hp
  have hlog := Real.log_pos hp
  change 5 * Real.log 2 ≤ Real.log P at he
  change 9/10 * (2*P / Real.log (2*P)) ≤ (Nat.primeCounting ⌊2*P⌋₊:ℝ) at hl
  have hlog' := Real.log_pos (show 1 < 2*P by linarith)
  have he' : Real.log (2*P) ≤ (6/5)*Real.log P := by
    rw [Real.log_mul (by norm_num) hp0.ne']
    linarith only [he]
  have hlow : 3/2 * (P / Real.log P) ≤ (Nat.primeCounting ⌊2*P⌋₊:ℝ) := by
    calc
      _ = 9/10 * (2*P / (6/5*Real.log P)) := by field_simp; ring
      _ ≤ _ := le_trans (mul_le_mul_of_nonneg_left
        (div_le_div_of_nonneg_left (by positivity) hlog' he') (by norm_num : (0:ℝ) ≤ 9/10)) hl
  rw [dyadic_card hp0.le, show P / (4 * Real.log P) = (P/Real.log P)/4 by ring]
  linarith only [hu, hlow, div_pos hp0 hlog]

#print axioms mem_dyadic
#print axioms dyadic_card
#print axioms dyadic_lower

end Erdos688.Mobile
