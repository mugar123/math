import PassScale

/-!
# Consecuencias para la formulación con exponentes estrictamente positivos
-/

open Filter
namespace Erdos688.Pass
open Fractional Bands Gap Finset

theorem positive_range {n : ℕ} (hn : 1 < n) {V H : ℝ} (hv : 0 < V)
    (hgap : V < exponent n - epsilonFunction n)
    (hholes : ∀ c : ℝ, exponent n - (3/2)*V ≤ c → ∀ a : ℕ → ℕ,
      H < ((holes n (band n c 1) a).card:ℝ)) :
    V < sSup {c : ℝ | 0 < c ∧ Covers n c} - sSup {c : ℝ | 0 < c ∧ Erdos688Prop n c} ∧
    ∀ c : ℝ, exponent n - V ≤ c → c < exponent n →
      0 < c ∧ Covers n c ∧ ¬ Erdos688Prop n c ∧
      ∀ a : ℕ → ℕ, ∃ U : Finset ℕ, H < (U.card:ℝ) ∧
        ∀ x ∈ U, 1 ≤ x ∧ x ≤ n ∧ ∀ p : ℕ, p.Prime → (n:ℝ)^c < p → p ≤ n →
          ¬ a p ≡ x [MOD p] := by
  rw [← positive_sup hn,← integer_positive_sup hn]
  refine ⟨hgap,?_⟩
  intro c hc hc'
  have he := (lt_sub_comm.mp hgap).trans_le hc
  have hp := (sup_nonneg hn.le).trans_lt he
  refine ⟨hp,(criterion hn hp.le).mpr hc',fun hi => he.not_ge (exponent_le_sup hn.le hi),?_⟩
  intro a
  refine ⟨holes n (band n c 1) a,hholes c (by linarith only [hc,hv]) a,?_⟩
  intro x hx
  obtain ⟨⟨hl,hh⟩,hne⟩ := mem_holes.mp hx
  exact ⟨hl,hh,fun p hpr hcut hpn hm =>
    hne ⟨p,(mem_primes ..).mpr ⟨⟨hcut,hpn⟩,hpr⟩,hm⟩⟩

#print axioms positive_range

end Erdos688.Pass
