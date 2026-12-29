import Conjectures.Kahle.Symmetry

/-! Exact sharpness witnesses. The comparisons apply to all eligible subsets
of the witness universe, even when the proposed cutoff is below three. -/
noncomputable section
namespace Kahle
open Finset
variable {k c : ℕ} {C : Finset (Fin k)} {μ : Finset (Fin k) → ℝ} {f : Form}

def Witness (f : Form) (k : ℕ) (μ : Finset (Fin k) → ℝ) : Prop :=
  2 < k ∧ Strict 2 μ ∧
  (∀ C : Finset (Fin k), 2 < C.card → C.card < k → value f 2 μ C < 1) ∧
  1 < value f 2 μ univ

theorem Witness.excludes (h : Witness f k μ) (hc : c < k) : ¬ StrictSufficient f 2 c := by
  obtain ⟨hk, hμ, hsmall, hfail⟩ := h
  intro hs
  exact hfail.not_ge (hs k hk.le μ hμ
    (fun C hm hmc => (hsmall C hm (lt_of_le_of_lt hmc hc)).le) univ (by simpa using hk))

private theorem frac_lt {u v : ℕ} (h : u < v) : (u : ℝ) / v < 1 := by
  rw [div_lt_iff₀ (Nat.cast_pos.mpr (Nat.zero_le u |>.trans_lt h)), one_mul]
  exact_mod_cast h

private theorem frac_gt {u v : ℕ} (h : v < u) (hv : 0 < v) : 1 < (u : ℝ) / v := by
  rw [lt_div_iff₀ (Nat.cast_pos.mpr hv), one_mul]
  exact_mod_cast h

theorem normalized_real (h : 2 < C.card) :
    value (.printed 1) 2 (symmetric (9/25) (499/500)) C =
      (KahleChecks.num C.card 9 25 499 500 : ℝ) / KahleChecks.den C.card 25 500 := by
  rw [symmetric_printed h]
  simpa only [Nat.cast_ofNat] using scalar_num (S := 9) (L := 25) (T := 499) (E := 500)
    h (by decide) (by decide) (by decide) (by decide)

theorem normalized_witness : Witness (.printed 1) 5 (symmetric (9/25) (499/500)) := by
  refine ⟨by decide, symmetric_strict (by norm_num) (by norm_num), ?_, ?_⟩
  · intro C h h'
    rw [normalized_real h]
    apply frac_lt
    rcases (show C.card = 3 ∨ C.card = 4 by omega) with he | he <;> rw [he]
    · exact KahleChecks.witness3
    · exact KahleChecks.witness4
  · rw [normalized_real (by simp), card_univ, Fintype.card_fin]
    exact frac_gt KahleChecks.witness5 (by decide)

theorem literal_real {S T : ℕ} (h : 2 < C.card) (hs : 0 < S) (ht : 0 < T) :
    value (.printed (1/1000)) 2 (symmetric (S/1000) (T/1000)) C =
      (KahleChecks.unnum C.card 1 S T : ℝ) / KahleChecks.unden C.card 1000 := by
  rw [symmetric_printed h]
  simpa only [Nat.cast_ofNat, Nat.cast_one] using
    scalar_unnum (R := 1) (D := 1000) h hs ht (by decide)

private theorem common_witness {S T : ℕ} (hk : 2 < k)
    (hs : 0 < S ∧ S < 1000) (ht : 0 < T ∧ T < 1000)
    (hsmall : ∀ m : ℕ, 2 < m → m < k →
      KahleChecks.unnum m 1 S T < KahleChecks.unden m 1000)
    (hfail : KahleChecks.unden k 1000 < KahleChecks.unnum k 1 S T) :
    Witness (.printed (1/1000)) k (symmetric (S/1000) (T/1000)) := by
  refine ⟨hk, symmetric_strict ⟨by have := hs.1; positivity, ?_⟩
    ⟨by have := ht.1; positivity, ?_⟩, ?_, ?_⟩
  · simpa only [Nat.cast_ofNat] using frac_lt hs.2
  · simpa only [Nat.cast_ofNat] using frac_lt ht.2
  · intro C h h'
    rw [literal_real h hs.1 ht.1]
    exact frac_lt (hsmall _ h h')
  · rw [literal_real (by simpa using hk) hs.1 ht.1, card_univ, Fintype.card_fin]
    exact frac_gt hfail (pow_pos (by decide : 0 < (1000 : ℕ)) _)

/-- The separate size-six counterexample from the original manuscript. -/
theorem six_witness :
    Witness (.printed (1/1000)) 6 (symmetric (480/1000) (990/1000)) := by
  have he : ∀ m : ℕ, 2 < m → m < 6 →
      KahleChecks.unnum m 1 480 990 < KahleChecks.unden m 1000 := by
    intro m hm hn
    rcases (show m = 3 ∨ m = 4 ∨ m = 5 by omega) with rfl | rfl | rfl
    · exact KahleChecks.unnormalized3
    · exact KahleChecks.unnormalized4
    · exact KahleChecks.unnormalized5
  simpa only [Nat.cast_ofNat] using common_witness (by decide) (by decide) (by decide)
    he KahleChecks.unnormalized6

/-- The appendix witness passes every constraint of sizes three through six. -/
theorem seven_witness :
    Witness (.printed (1/1000)) 7 (symmetric (464/1000) (999/1000)) := by
  have he : ∀ m : ℕ, 2 < m → m < 7 →
      KahleChecks.unnum m 1 464 999 < KahleChecks.unden m 1000 := by
    intro m hm hn
    rcases (show m = 3 ∨ m = 4 ∨ m = 5 ∨ m = 6 by omega) with rfl | rfl | rfl | rfl <;> decide
  simpa only [Nat.cast_ofNat] using common_witness (by decide) (by decide) (by decide)
    he (by decide)

/-- On a triple, the two expressions lie on opposite sides of one. -/
theorem triple_distinction (h : C.card = 3) :
    value (.printed 1) 2 (symmetric (2/3) (2/3)) C = 640/729 ∧
    value .ratio 2 (symmetric (2/3) (2/3)) C = 1000/729 := by
  rw [symmetric_printed h.ge, symmetric_ratio h.ge, h]
  constructor
  · have he := scalar_num (m := 3) (S := 2) (T := 2) (E := 3) (L := 3)
      (by decide) (by decide) (by decide) (by decide) (by decide)
    rw [KahleChecks.source_printed.1, KahleChecks.source_printed.2] at he
    simpa only [Nat.cast_ofNat] using he
  · rw [← show (↑(2^6 + 3*2^5*3 + 3*2^3*3^3 : ℕ) : ℝ) = 1000 by
       rw [KahleChecks.source_corrected]; norm_num]
    norm_num [a, b, Nat.choose_two_right]

theorem ratio_witness : Witness .ratio 3 (symmetric (2/3) (2/3)) := by
  refine ⟨by decide, symmetric_strict (by norm_num) (by norm_num), ?_, ?_⟩
  · intros; omega
  · rw [(triple_distinction (C := (univ : Finset (Fin 3))) (by simp)).2]
    norm_num

end Kahle
