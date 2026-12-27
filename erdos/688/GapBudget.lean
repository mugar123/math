import GapHoles
import OutsideCharge

/-!
# Cuántos huecos pueden cubrir los nuevos primos al bajar el corte

Solo usamos que los nuevos módulos son enteros distintos. El intervalo
incluye el primo que desaparece al alcanzar el supremo fraccionario.
-/

namespace Erdos688.Gap
open Finset Repair Bands PrimeBridge

theorem old_holes {n : ℕ} {c d : ℝ} (a : ℕ → ℕ) :
    (holes n (band n d 1) a).card ≤ (holes n (band n c 1) a).card +
      ∑ p ∈ band n c d, (classMembers n p (a p)).length := by
  let row := fun p => (classMembers n p (a p)).toFinset
  have hs : holes n (band n d 1) a ⊆ holes n (band n c 1) a ∪ (band n c d).biUnion row := by
    intro i hi
    obtain ⟨hb,hnot⟩ := mem_holes.mp hi
    by_cases h : Hit (band n c 1) a i
    · obtain ⟨p,hp,he⟩ := h
      obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp hp
      have hpd : (p:ℝ) ≤ (n:ℝ)^d := le_of_not_gt fun h' =>
        hnot ⟨p,(mem_band ..).mpr ⟨⟨h',hu⟩,hpr⟩,he⟩
      exact mem_union_right _ (mem_biUnion.mpr
        ⟨p,(mem_band ..).mpr ⟨⟨hl,hpd⟩,hpr⟩,List.mem_toFinset.mpr
          ((mem_classMembers ..).mpr ⟨hb,he⟩)⟩)
    · exact mem_union_left _ (mem_holes.mpr ⟨hb,h⟩)
  refine (card_le_card hs).trans ((card_union_le _ _).trans (Nat.add_le_add_left ?_ _))
  exact card_biUnion_le.trans (sum_le_sum fun p _ => List.toFinset_card_le _)

theorem slice_card {n : ℕ} (hn : 1 ≤ n) {c d : ℝ} (hcd : c ≤ d) :
    ((band n c d).card:ℝ) ≤ (n:ℝ)^d - (n:ℝ)^c + 1 := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have h := Real.rpow_le_rpow_of_exponent_le hn' hcd
  have hs := card_filter_le (Ioc ⌊(n:ℝ)^c⌋₊ ⌊(n:ℝ)^d⌋₊) Nat.Prime
  rw [Nat.card_Ioc] at hs
  have hc : ((band n c d).card:ℝ) ≤ (↑(⌊(n:ℝ)^d⌋₊ - ⌊(n:ℝ)^c⌋₊) : ℝ) :=
    Nat.cast_le.mpr hs
  rw [Nat.cast_sub (Nat.floor_mono h)] at hc
  linarith only [hc, Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg n) d),
    Nat.lt_floor_add_one ((n:ℝ)^c)]

theorem slice_class {n : ℕ} (hn : 1 ≤ n) {c d : ℝ} (hd : d ≤ 1) (a : ℕ → ℕ)
    {p : ℕ} (hp : p ∈ band n c d) :
    ((classMembers n p (a p)).length:ℝ) ≤ (2:ℝ)*n / (n:ℝ)^c := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp hp
  have hpn := hu.trans (Real.rpow_le_rpow_of_exponent_le hn' hd)
  rw [Real.rpow_one] at hpn
  refine (Outside.one_price (a p) hpr (Nat.cast_le.mp hpn)).trans ?_
  rw [mul_one_div]
  exact div_le_div_of_nonneg_left (by positivity)
    (Real.rpow_pos_of_pos (zero_lt_one.trans_le hn') _) hl.le

theorem slice_cost {n : ℕ} (hn : 1 ≤ n) {c d : ℝ} (hcd : c ≤ d) (hd : d ≤ 1)
    (a : ℕ → ℕ) :
    ((holes n (band n d 1) a).card:ℝ) ≤ (holes n (band n c 1) a).card +
      2 * (n:ℝ) * ((n:ℝ)^(d-c) - 1 + (n:ℝ)^(-c)) := by
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  have he := (Nat.cast_le (α := ℝ)).mpr (old_holes (c := c) (d := d) (n := n) a)
  rw [Nat.cast_add,Nat.cast_sum] at he
  refine he.trans (add_le_add le_rfl ?_)
  calc
    _ ≤ ∑ _p ∈ band n c d, (2:ℝ)*n / (n:ℝ)^c :=
      sum_le_sum fun _ hp => slice_class hn hd a hp
    _ = ((band n c d).card:ℝ) * ((2:ℝ)*n / (n:ℝ)^c) := by rw [sum_const,nsmul_eq_mul]
    _ ≤ ((n:ℝ)^d - (n:ℝ)^c + 1) * ((2:ℝ)*n / (n:ℝ)^c) :=
      mul_le_mul_of_nonneg_right (slice_card hn hcd) (by positivity)
    _ = _ := by
      rw [Real.rpow_sub hn',Real.rpow_neg hn'.le]
      have hp := Real.rpow_pos_of_pos hn' c
      field_simp

#print axioms old_holes
#print axioms slice_card
#print axioms slice_class
#print axioms slice_cost

end Erdos688.Gap
