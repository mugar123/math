import ScaleDensity

/-!
# Un criterio de densidad con holgura uniforme

Para la parte II basta que, cualquiera que sea el umbral positivo, en todo
prefijo suficientemente largo las excepciones ocupen como máximo la misma
proporción δ < 1. El primer prefijo admitido puede depender del umbral.
-/

namespace Erdos688.Scale
open Filter Topology Finset

def Sparse : Prop := ∃ δ : ℝ, δ < 1 ∧ ∀ c : ℝ, 0 < c →
  ∀ᶠ n : ℕ in atTop, frequency c n ≤ δ

theorem small_index {n : ℕ} (hn : 0 < n) {δ c : ℝ} (hd : δ < 1)
    (h : frequency c n ≤ δ) :
    ∃ m : ℕ, m ≤ n ∧ (n:ℝ) ≤ (1-δ)⁻¹*m ∧ epsilonFunction m ≤ c := by
  let S := (range n).filter fun i => c < epsilonFunction (i+1)
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  change (S.card:ℝ)/n ≤ δ at h
  have hc := (div_le_iff₀ hn').mp h
  have hlt : S.card < n := Nat.cast_lt (α := ℝ) |>.mp
    (hc.trans_lt (mul_lt_of_lt_one_left hn' hd))
  have hmiss : ¬ Ico (n-S.card-1) n ⊆ S := by
    intro hs
    have hh := card_le_card hs
    rw [Nat.card_Ico] at hh
    omega
  obtain ⟨i,hi,hi'⟩ := Finset.not_subset.mp hmiss
  obtain ⟨hlo,hup⟩ := mem_Ico.mp hi
  refine ⟨i+1,hup,?_,le_of_not_gt fun he => hi' (mem_filter.mpr ⟨mem_range.mpr hup,he⟩)⟩
  have hd' := sub_pos.mpr hd
  rw [← div_eq_inv_mul,le_div_iff₀ hd']
  have hh : (n:ℝ) ≤ ↑(i+1:ℕ)+S.card := by exact_mod_cast (show n ≤ (i+1)+S.card by omega)
  linarith

theorem sparse_iff_target : Sparse ↔ Blueprint.TargetII := by
  constructor
  · rintro ⟨δ,hd,h⟩
    have he := sub_pos.mpr hd
    have hn : 0 ≤ δ := by
      obtain ⟨n,hf⟩ := (h 1 one_pos).exists
      exact le_trans (by unfold frequency; positivity) hf
    apply target_of_local (K := (1-δ)⁻¹) ((one_le_inv₀ he).mpr (by linarith))
    intro c hc
    filter_upwards [h c hc,eventually_gt_atTop (0:ℕ)] with n hf hn'
    exact small_index hn' hd hf
  · intro h
    refine ⟨1/2,by norm_num,fun c hc => ?_⟩
    filter_upwards [(density_iff_target.mpr h c hc).eventually_lt_const
      (show (0:ℝ)<1/2 by norm_num)] with n hn
    exact hn.le

theorem sparse_iff_littleO :
    Sparse ↔ epsilonFunction =o[atTop] (fun _ : ℕ => (1:ℝ)) :=
  sparse_iff_target.trans targetII_iff_littleO

end Erdos688.Scale
