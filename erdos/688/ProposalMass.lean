import BandLimit

/-!
# Masa de los índices futuros en una lectura ordenada

Al sumar los costes de los índices que quedan en juego hay que contar la
diagonal una vez, y cada par dentro del conjunto analizado una vez. Los
índices ajenos al conjunto se cobran a lo sumo con toda su masa.
-/
namespace Erdos688.Proposal
open Finset

abbrev Pool := Finset ℕ
abbrev Rows := ℕ → Pool
abbrev Weight := ℕ → ℝ

noncomputable def mass (w : Weight) (A : Pool) := ∑ q ∈ A, w q
noncomputable def tail (w : Weight) (A : Pool) (p : ℕ) :=
  ∑ q ∈ A, if p ≤ q then w q else 0

noncomputable def fee (w : Weight) (A : Pool) (b : ℝ) (p : ℕ) :=
  b - ∑ q ∈ A, if q < p then w q else 0

noncomputable def surface (w : Weight) (F : Pool) :=
  ∑ p ∈ F, w p * tail w F p

noncomputable def diag (w : Weight) (F : Pool) := ∑ p ∈ F, (w p)^2

variable {w : Weight} {A F : Pool} {b e : ℝ}

theorem split (w : Weight) (A : Pool) (p : ℕ) :
    (∑ q ∈ A, if q < p then w q else 0) + tail w A p = mass w A := by
  rw [tail,mass,← sum_add_distrib]
  refine sum_congr rfl fun q _ => ?_
  rcases lt_or_ge q p with h|h
  · simp [h,not_le.mpr h]
  · simp [h,not_lt.mpr h]

theorem fee_eq (w : Weight) (A : Pool) (b : ℝ) (p : ℕ) :
    fee w A b p = tail w A p + (b - mass w A) := by
  unfold fee
  linarith only [split w A p]

theorem surface_eq (w : Weight) (F : Pool) :
    2 * surface w F = mass w F ^ 2 + diag w F := by
  let f : ℕ → ℕ → ℝ := fun p q => w p * (if p ≤ q then w q else 0)
  have he : surface w F = ∑ p ∈ F, ∑ q ∈ F, f p q := by
    simp only [surface,tail,f,mul_sum]
  have hc : surface w F = ∑ p ∈ F, ∑ q ∈ F, f q p := by
    rw [he,sum_comm]
  rw [two_mul,he,show (∑ p ∈ F, ∑ q ∈ F, f p q) +
      (∑ p ∈ F, ∑ q ∈ F, f p q) = (∑ p ∈ F, ∑ q ∈ F, f p q) +
      (∑ p ∈ F, ∑ q ∈ F, f q p) from congrArg _ (he.symm.trans hc)]
  rw [mass,diag,pow_two,sum_mul_sum,← sum_add_distrib,← sum_add_distrib]
  refine sum_congr rfl fun p hp => ?_
  have hd : (w p)^2 = ∑ q ∈ F, if p=q then (w q)^2 else 0 := by
    simp [hp]
  rw [hd,← sum_add_distrib,← sum_add_distrib]
  refine sum_congr rfl fun q _ => ?_
  rcases lt_trichotomy p q with h|h|h
  · simp [f,h.le,h.ne,not_le.mpr h]
  · subst q
    simp [f,sq]
  · simp [f,h.le,h.ne',not_le.mpr h,mul_comm]

theorem fee_bound (h : F ⊆ A) (hw : ∀ q ∈ A, 0 ≤ w q)
    (hb : b ≤ mass w A + e) (p : ℕ) :
    fee w A b p ≤ tail w F p + (mass w A - mass w F + e) := by
  have hc : tail w A p - tail w F p ≤ mass w A - mass w F := by
    unfold tail mass
    rw [← sum_sdiff_eq_sub h,← sum_sdiff_eq_sub h]
    refine sum_le_sum fun q hq => ?_
    split_ifs
    · exact le_rfl
    · exact hw _ (mem_sdiff.mp hq).1
  rw [fee_eq]
  linarith only [hb,hc]

theorem fee_total (h : F ⊆ A) (hw : ∀ q ∈ A, 0 ≤ w q)
    (hb : b ≤ mass w A + e) :
    ∑ p ∈ F, w p * fee w A b p ≤
      (mass w F ^ 2 + diag w F)/2 + mass w F * (mass w A - mass w F + e) := by
  have hs : surface w F = (mass w F ^ 2 + diag w F)/2 := by
    linarith only [surface_eq w F]
  rw [← hs,surface,show mass w F * (mass w A - mass w F + e) =
      ∑ p ∈ F, w p * (mass w A - mass w F + e) from sum_mul ..,← sum_add_distrib]
  refine sum_le_sum fun p hp => ?_
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (fee_bound h hw hb p) (hw p (h hp))

#print axioms surface_eq
#print axioms fee_total
end Erdos688.Proposal
