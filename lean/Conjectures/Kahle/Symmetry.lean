import Conjectures.Kahle.Constants
import Conjectures.Kahle.Deletion

/-! Symmetry is used only to construct sharpness witnesses. The product and
the two kinds of pair sum reduce to functions of the cardinality alone. -/
noncomputable section
namespace Kahle
open Finset
variable {k : ℕ} {C : Finset (Fin k)} {s t : ℝ}

def symmetric (s t : ℝ) (A : Finset (Fin k)) : ℝ := if A.card = 1 then s else t

theorem symmetric_strict (hs : 0 < s ∧ s < 1) (ht : 0 < t ∧ t < 1) :
    Strict 2 (symmetric (k := k) s t) := by
  intro A _ _
  unfold symmetric
  split <;> assumption

@[simp] theorem symmetric_one (s t : ℝ) (i : Fin k) : symmetric s t {i} = s := by
  simp [symmetric]

theorem symmetric_two (s t : ℝ) (h : C.card = 2) : symmetric s t C = t := by
  simp [symmetric, h]

theorem symmetric_P (s t : ℝ) (C : Finset (Fin k)) :
    P 2 (symmetric s t) C = s ^ C.card * t ^ (C.card.choose 2) := by
  have he : (∏ B ∈ C.powersetCard 2, symmetric s t B) = ∏ _B ∈ C.powersetCard 2, t :=
    prod_congr rfl fun _ h => symmetric_two s t (mem_powersetCard.mp h).2
  simp only [P_two, symmetric_one, he, prod_const, card_powersetCard]

theorem symmetric_X (s t : ℝ) (C : Finset (Fin k)) :
    X (symmetric s t) C = C.card * (1 / s) := by
  simp only [X, symmetric_one, sum_const, nsmul_eq_mul]

theorem symmetric_V (s t : ℝ) (C : Finset (Fin k)) :
    V (symmetric s t) C = (C.card.choose 2 : ℝ) * (1 / t) := by
  rw [V, ← card_powersetCard, ← nsmul_eq_mul, ← sum_const]
  exact sum_congr rfl fun B h => by rw [symmetric_two s t (mem_powersetCard.mp h).2]

theorem symmetric_Y (s t : ℝ) (C : Finset (Fin k)) :
    Y (symmetric s t) C = (C.card.choose 2 : ℝ) * (1 / (s ^ 2 * t)) := by
  rw [Y, ← card_powersetCard, ← nsmul_eq_mul, ← sum_const]
  refine sum_congr rfl fun B h => ?_
  simp [symmetric_P, (mem_powersetCard.mp h).2]

/-- The order-two expression on any set with equal parameters within each layer. -/
def scalar (r s t : ℝ) (m : ℕ) : ℝ :=
  s ^ m * t ^ (m.choose 2) *
    (a m ^ 2 + r * m * b m ^ 2 / s + r * (m.choose 2 : ℝ) / t)

theorem symmetric_printed (h : 3 ≤ C.card) (r s t : ℝ) :
    value (.printed r) 2 (symmetric s t) C = scalar r s t C.card := by
  rw [value_printed h, symmetric_P, symmetric_X, symmetric_V, scalar]
  ring

theorem symmetric_ratio (h : 3 ≤ C.card) (s t : ℝ) :
    value .ratio 2 (symmetric s t) C = s ^ C.card * t ^ (C.card.choose 2) *
      (a C.card ^ 2 + C.card * b C.card ^ 2 / s + (C.card.choose 2 : ℝ) / (s ^ 2 * t)) := by
  rw [value_ratio h, symmetric_P, symmetric_X, symmetric_Y]
  ring

/-- Clear the two *different* denominators from the normalized manuscript.
The same identity with an arbitrary multiplier r also covers the literal
formula after taking common denominators. -/
private theorem scalar_clear (m : ℕ) (hm : 3 ≤ m) (r S L T E : ℝ)
    (hs : 0 < S) (hl : 0 < L) (ht : 0 < T) (he : 0 < E) :
    scalar r (S/L) (T/E) m =
      (a m ^ 2 * S^m * T^(m.choose 2) +
       m * b m ^ 2 * r * S^(m-1) * L * T^(m.choose 2) +
       (m.choose 2 : ℝ) * r * S^m * T^(m.choose 2 - 1) * E) /
        (L^m * E^(m.choose 2)) := by
  have hq : 1 ≤ m.choose 2 := Nat.choose_pos (by omega)
  have su : S ^ m = S ^ (m - 1) * S := by rw [← pow_succ, Nat.sub_add_cancel (by omega)]
  have tu : T ^ (m.choose 2) = T ^ (m.choose 2 - 1) * T := by
    rw [← pow_succ, Nat.sub_add_cancel hq]
  rw [scalar, div_pow, div_pow, su, tu]
  field_simp

private theorem cast_a0 {m : ℕ} (hm : 3 ≤ m) : (KahleChecks.a0 m : ℝ) = a m ^ 2 := by
  have he : KahleChecks.a0 m = ((m-1).choose 2)^2 := by
    rw [KahleChecks.a0, Nat.choose_two_right, show m-1-1 = m-2 by omega]
  rw [he, Nat.cast_pow, ← W_zero hm]
  simp [W]

private theorem cast_a1 {m : ℕ} (hm : 3 ≤ m) : (KahleChecks.a1 m : ℝ) = m * b m ^ 2 := by
  simp [KahleChecks.a1, b, Nat.cast_sub (show 2 ≤ m by omega)]

private theorem q_eq (m : ℕ) : KahleChecks.q m = m.choose 2 := (Nat.choose_two_right m).symm

theorem scalar_num {m S L T E : ℕ} (hm : 3 ≤ m)
    (hs : 0 < S) (hl : 0 < L) (ht : 0 < T) (he : 0 < E) :
    scalar 1 (S/L) (T/E) m = (KahleChecks.num m S L T E : ℝ) / KahleChecks.den m L E := by
  rw [scalar_clear m hm 1 S L T E (by positivity) (by positivity) (by positivity)
    (by positivity), KahleChecks.num, KahleChecks.den, KahleChecks.a2]
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, q_eq, cast_a0 hm, cast_a1 hm, mul_one]

theorem scalar_unnum {m R S T D : ℕ} (hm : 3 ≤ m) (hs : 0 < S) (ht : 0 < T) (hd : 0 < D) :
    scalar (R/D) (S/D) (T/D) m = (KahleChecks.unnum m R S T : ℝ) / KahleChecks.unden m D := by
  rw [scalar_clear m hm (R / D) S D T D (by positivity) (by positivity) (by positivity)
    (by positivity), KahleChecks.unnum, KahleChecks.unden, KahleChecks.a2, pow_add]
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, q_eq, cast_a0 hm, cast_a1 hm]
  field_simp

end Kahle
