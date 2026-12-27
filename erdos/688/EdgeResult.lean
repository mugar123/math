import EdgeCoeff

/-!
# Enunciados con los cortes estrictamente positivos

La comparación se hace entre los dos supremos y, en un intervalo
común de cortes, también directamente entre los dos tipos de cobertura.
-/

open Filter
namespace Erdos688.Edge
open Fractional Bands Gap Finset

theorem positive :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      (1/10^20) * (n:ℝ)^(1 - 3*Real.exp (-1)) <
        sSup {c : ℝ | 0 < c ∧ Covers n c} - sSup {c : ℝ | 0 < c ∧ Erdos688Prop n c} ∧
      ∀ c : ℝ, exponent n - (1/10^20) * (n:ℝ)^(1 - 3*Real.exp (-1)) ≤ c →
        c < exponent n → 0 < c ∧ Covers n c ∧ ¬ Erdos688Prop n c ∧
        ∀ a : ℕ → ℕ, ∃ U : Finset ℕ,
          40 * (1/10^20) * (n:ℝ)^(2 - 3*Real.exp (-1)) < (U.card:ℝ) ∧
          ∀ x ∈ U, 1 ≤ x ∧ x ≤ n ∧ ∀ p : ℕ, p.Prime → (n:ℝ)^c < p → p ≤ n →
            ¬ a p ≡ x [MOD p] := by
  apply eventually_atTop.mp
  filter_upwards [eventually_gt_atTop (1:ℕ),separation] with n hn he
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr (zero_lt_one.trans hn)
  exact Pass.positive_range hn (by positivity) he.1 he.2

theorem witness :
    ∀ᶠ n : ℕ in atTop, ∃ c : ℝ,
      c = exponent n - (1/10^20) * (n:ℝ)^(1 - 3*Real.exp (-1)) ∧
      0 < c ∧ Covers n c ∧ ¬ Erdos688Prop n c ∧
      ∀ a : ℕ → ℕ, ∃ U : Finset ℕ,
        40 * (1/10^20) * (n:ℝ)^(2 - 3*Real.exp (-1)) < (U.card:ℝ) ∧
        ∀ x ∈ U, 1 ≤ x ∧ x ≤ n ∧ ∀ p : ℕ, p.Prime → (n:ℝ)^c < p → p ≤ n →
          ¬ a p ≡ x [MOD p] := by
  obtain ⟨N,hN⟩ := positive
  filter_upwards [eventually_gt_atTop (0:ℕ),eventually_ge_atTop N] with n hn hnN
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  refine ⟨_,rfl,(hN n hnN).2 _ le_rfl (sub_lt_self _ ?_)⟩
  positivity

#print axioms positive
#print axioms witness

end Erdos688.Edge
