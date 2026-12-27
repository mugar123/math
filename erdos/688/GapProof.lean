import GapBound

/-!
# Separación de los exponentes para todo tamaño suficientemente grande

La potencia se elige una vez. No hay hipótesis de que el exponente
entero sea positivo ni de que el supremo se alcance.
-/

open Filter
namespace Erdos688.Gap
open Fractional Bands

theorem near_holes {ρ : ℝ} (hr : 3*Real.exp (-1)-1 < ρ) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^(-ρ) ≤ exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (n:ℝ)^(-ρ) ≤ c → ∀ a : ℕ → ℕ,
        (n:ℝ)^(1-ρ) < ((holes n (band n c 1) a).card:ℝ) := by
  have hb : 3*Real.exp (-1)-1 < 1/8 := by linarith only [exp_range.2]
  obtain ⟨τ,ht,h⟩ := exists_between (lt_min hr hb)
  obtain ⟨htρ,ht'⟩ := lt_min_iff.mp h
  exact reduce_scale (by linarith only [exp_range.1,ht]) (by linarith only [ht'])
    htρ (endpoint_holes ht ht')

theorem separation {ρ : ℝ} (hr : 3*Real.exp (-1)-1 < ρ) :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^(-ρ) < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (n:ℝ)^(-ρ) ≤ c → ∀ a : ℕ → ℕ,
        (n:ℝ)^(1-ρ) < ((holes n (band n c 1) a).card:ℝ) := by
  obtain ⟨σ,hs,hsr⟩ := exists_between hr
  filter_upwards [eventually_gt_atTop (1:ℕ),near_holes hs] with n hn h
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have he := Real.rpow_lt_rpow_of_exponent_lt hn' (neg_lt_neg hsr)
  refine ⟨he.trans_le h.1,fun c hc a => ?_⟩
  have hc' := (sub_le_sub_left he.le (exponent n)).trans hc
  exact (Real.rpow_lt_rpow_of_exponent_lt hn' (sub_lt_sub_left hsr (1:ℝ))).trans
    (h.2 c hc' a)

theorem integer_positive_sup {n : ℕ} (hn : 1 < n) :
    epsilonFunction n = sSup {c : ℝ | 0 < c ∧ Erdos688Prop n c} := by
  let S := {c : ℝ | 0 < c ∧ Erdos688Prop n c}
  have hub : ∀ c ∈ S, c ≤ epsilonFunction n := fun _ hc => exponent_le_sup hn.le hc.2
  have hb : BddAbove S := ⟨_, hub⟩
  have hnS : 0 ≤ sSup S := by
    rcases S.eq_empty_or_nonempty with h|⟨c,hc⟩
    · rw [h, Real.sSup_empty]
    · exact hc.1.le.trans (le_csSup hb hc)
  apply le_antisymm _ (Real.sSup_le hub (sup_nonneg hn.le))
  by_contra! h
  obtain ⟨d,hd,hd'⟩ := exists_between h
  have hpos : 0 < d := hnS.trans_lt hd
  have hdS : d ∈ S := ⟨hpos, (admissible_iff_lt_sup hn hpos.le).mpr hd'⟩
  exact hd.not_ge (le_csSup hb hdS)

#print axioms near_holes
#print axioms separation
#print axioms integer_positive_sup

end Erdos688.Gap
