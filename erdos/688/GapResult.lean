import GapProof

/-!
# Problema 688. Separación de potencias entre los dos modelos

Se exponen los supremos restringidos a exponentes positivos y una
comparación en un único corte donde la cobertura fraccionaria existe.
-/

open Filter
namespace Erdos688.Gap
open Fractional Bands Finset

theorem separation_positive {ρ : ℝ} (hr : 3*Real.exp (-1)-1 < ρ) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      (n:ℝ)^(-ρ) < sSup {c : ℝ | 0 < c ∧ Covers n c} -
        sSup {c : ℝ | 0 < c ∧ Erdos688Prop n c} := by
  apply eventually_atTop.mp
  filter_upwards [eventually_gt_atTop (1:ℕ),separation hr] with n hn h
  rw [← positive_sup hn,← integer_positive_sup hn]
  exact h.1

theorem separated_cut {ρ : ℝ} (hr : 3*Real.exp (-1)-1 < ρ) :
    ∀ᶠ n : ℕ in atTop, ∀ c : ℝ, exponent n - (n:ℝ)^(-ρ) ≤ c → c < exponent n →
      0 < c ∧ Covers n c ∧ ¬ Erdos688Prop n c ∧
      ∀ a : ℕ → ℕ, (n:ℝ)^(1-ρ) < ((holes n (band n c 1) a).card:ℝ) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),separation hr] with n hn h c hc hc'
  have he : epsilonFunction n < c := (lt_sub_comm.mp h.1).trans_le hc
  have hp := (sup_nonneg hn.le).trans_lt he
  exact ⟨hp,(criterion hn hp.le).mpr hc',fun hi => he.not_ge (exponent_le_sup hn.le hi),
    h.2 c hc⟩

theorem witness {ρ : ℝ} (hr : 3*Real.exp (-1)-1 < ρ) :
    ∀ᶠ n : ℕ in atTop, ∃ c : ℝ, c = exponent n - (n:ℝ)^(-ρ) ∧
      0 < c ∧ Covers n c ∧ ¬ Erdos688Prop n c ∧
      ∀ a : ℕ → ℕ, ∃ U : Finset ℕ, (n:ℝ)^(1-ρ) < (U.card:ℝ) ∧
        ∀ x ∈ U, 1 ≤ x ∧ x ≤ n ∧ ∀ p : ℕ, p.Prime → (n:ℝ)^c < p → p ≤ n →
          ¬ a p ≡ x [MOD p] := by
  filter_upwards [eventually_gt_atTop (0:ℕ),separated_cut hr] with n hn h
  let c := exponent n - (n:ℝ)^(-ρ)
  have hc : c < exponent n :=
    sub_lt_self _ (Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _)
  obtain ⟨hp,hf,hi,hu⟩ := h c le_rfl hc
  refine ⟨c,rfl,hp,hf,hi,fun a => ⟨holes n (band n c 1) a,hu a,?_⟩⟩
  intro x hx
  obtain ⟨⟨hl,hh⟩,hne⟩ := mem_holes.mp hx
  exact ⟨hl,hh,fun p hpr hcut hpn hm =>
    hne ⟨p,(mem_primes ..).mpr ⟨⟨hcut,hpn⟩,hpr⟩,hm⟩⟩

theorem numerical :
    ∀ᶠ n : ℕ in atTop, (n:ℝ)^(-(0.10364:ℝ)) < exponent n - epsilonFunction n ∧
      ∀ c : ℝ, exponent n - (n:ℝ)^(-(0.10364:ℝ)) ≤ c → ∀ a : ℕ → ℕ,
        (n:ℝ)^(0.89636:ℝ) < ((holes n (band n c 1) a).card:ℝ) := by
  have he : 3*Real.exp (-1)-1 < 0.10364 := by
    rw [Real.exp_neg,inv_eq_one_div,← mul_div_assoc,sub_lt_iff_lt_add,
      div_lt_iff₀ (Real.exp_pos _)]
    linarith only [Real.exp_one_gt_d9]
  simpa only [show (1:ℝ)-0.10364 = 0.89636 by norm_num] using separation he

#print axioms separation_positive
#print axioms separated_cut
#print axioms witness
#print axioms numerical

end Erdos688.Gap
