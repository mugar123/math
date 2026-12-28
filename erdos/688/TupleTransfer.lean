import TupleShift

/-!
# Erdős 688 · De las clases de restos a las tuplas admisibles

Para una elección arbitraria de clases grandes, se completa la criba
sobre los puntos libres. El conjunto resultante omite una clase para
cada primo, incluidos los que superan la longitud del intervalo.
-/

namespace Erdos688.Tuple
open Finset Filter RowFraction Bands

theorem omits_above {A : Finset ℕ} {p M : ℕ} (hA : A ⊆ Icc 1 M) (h : M < p) :
    Omits A p := by
  refine ⟨0,by omega,?_⟩
  intro x hx
  obtain ⟨hl,hu⟩ := mem_Icc.mp (hA hx)
  rw [Nat.mod_eq_of_lt (hu.trans_lt h)]
  omega

theorem omits_band {A : Finset ℕ} {p M : ℕ} {z : ℕ → ℕ}
    (hA : A ⊆ Icc 1 M \ sites (3/5) 1 M z)
    (hp : p.Prime) (hl : (M:ℝ) ^ (3/5:ℝ) < (p:ℝ)) (hu : p ≤ M) :
    Omits A p := by
  have hb : p ∈ band M (3/5) 1 := by
    rw [mem_band,Real.rpow_one]
    exact ⟨⟨hl,Nat.cast_le.mpr hu⟩,hp⟩
  refine ⟨z p % p,Nat.mod_lt _ hp.pos,?_⟩
  intro x hx he
  obtain ⟨hx',hx''⟩ := mem_sdiff.mp (hA hx)
  exact hx'' (mem_filter.mpr ⟨hx',p,hb,he.symm⟩)

theorem transfer :
    ∀ᶠ M : ℕ in atTop, ∀ z : ℕ → ℕ, ∃ A : Finset ℕ, A ⊆ Icc 1 M ∧ Admissible A ∧
      (1021/1000:ℝ) * ((M:ℝ) - (sites (3/5) 1 M z).card) ≤
        (A.card:ℝ) * Real.log M := by
  filter_upwards [sift] with M h z
  let R := Icc 1 M \ sites (3/5) 1 M z
  have hR : R ⊆ Icc 1 M := sdiff_subset
  have hs : sites (3/5) 1 M z ⊆ Icc 1 M := filter_subset _ _
  have hid : (R.card:ℝ) = (M:ℝ) - (sites (3/5) 1 M z).card := by
    unfold R
    rw [card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs),
      Nat.card_Icc, Nat.add_sub_cancel]
  obtain ⟨A,hA,hp,hc⟩ := h R hR
  rw [hid] at hc
  refine ⟨A,hA.trans hR,?_,hc⟩
  intro p hq
  rcases le_or_gt (p:ℝ) ((M:ℝ) ^ (3/5:ℝ)) with hlo|hlo
  · exact hp p hq hlo
  rcases le_or_gt p M with hhi|hhi
  · exact omits_band hA hq hlo hhi
  · exact omits_above (hA.trans hR) hhi

theorem occupied (h : Upper (102/100)) : Uniform (3/5) 1 (1/1021) := by
  filter_upwards [h,transfer] with M hu ht z
  obtain ⟨A,hA,hp,hc⟩ := ht z
  linarith only [hc,hu A hA hp]

#print axioms omits_above
#print axioms omits_band
#print axioms transfer
#print axioms occupied
end Erdos688.Tuple
