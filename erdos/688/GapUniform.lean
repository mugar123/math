import GapPrices

/-!
# Dos condiciones elementales para cubrir con fracciones

Una es suficiente repartiendo uniformemente cada primo. La otra es
necesaria contando con multiplicidad las posiciones de cada clase.
-/

namespace Erdos688.Gap
open Finset Bands Weighted Fractional PrimeBridge

theorem uniform_cover {n : ℕ} {u : ℝ} (h : 1 ≤ Sync.weight (band n u 1)) :
    Fractional.Covers n u := by
  let μ : ℕ → ℕ → ℝ := fun p _ => (p:ℝ)⁻¹
  refine ⟨μ,⟨modules_pos n u,fun p _ _ _ => by unfold μ; positivity,?_⟩,fun _ _ => h⟩
  intro p hp
  have hpos : (p:ℝ) ≠ 0 := (Nat.cast_pos.mpr (modules_pos n u p hp)).ne'
  simp [μ, hpos]

theorem constant_price {n p r : ℕ} (hr : r ∈ range p) :
    row (Icc 1 n) (fun _ => 1) p r ≤ (((n+p-1)/p:ℕ):ℝ) := by
  have hlt := mem_range.mp hr
  let A := (Icc 1 n).filter (fun x => x % p = r)
  have he : A ⊆ (classMembers n p r).toFinset := by
    intro x hx
    obtain ⟨hb,hm⟩ := mem_filter.mp hx
    exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr
      ⟨mem_Icc.mp hb,(Nat.mod_eq_of_lt hlt).trans hm.symm⟩)
  have hc := (card_le_card he).trans ((List.toFinset_card_le _).trans
    (class_upper n p r (Nat.zero_le r |>.trans_lt hlt)))
  rw [row, ← sum_filter, sum_const, nsmul_eq_mul, mul_one]
  exact Nat.cast_le.mpr hc

theorem nominal_price {n : ℕ} {u : ℝ} (h : Fractional.Covers n u) :
    n ≤ ((band n u 1).toList.map (fun p => (n+p-1)/p)).sum := by
  obtain ⟨μ,hm,hc⟩ := h
  have hcap : ∀ p ∈ band n u 1, ∀ r ∈ range p,
      row (Icc 1 n) (fun _ => 1) p r ≤ (((n+p-1)/p:ℕ):ℝ) :=
    fun _ _ _ hr => constant_price hr
  have he := price_cover hm hcap (fun _ _ => zero_le_one) hc
  rw [sum_const,nsmul_eq_mul,mul_one,Nat.card_Icc, Nat.add_sub_cancel] at he
  rw [← List.sum_toFinset _ (nodup_toList _),toList_toFinset]
  exact_mod_cast he

#print axioms uniform_cover
#print axioms constant_price
#print axioms nominal_price

end Erdos688.Gap
