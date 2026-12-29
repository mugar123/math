import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Cast
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The three systems in the corner-design redundancy problem. Parameters outside
the specified nonempty indices are unconstrained and never used in a test. -/
noncomputable section
namespace Kahle
open Finset

variable {k d : ℕ} {μ : Finset (Fin k) → ℝ} {C B : Finset (Fin k)}

/-- The printed polynomial uses an intercept, set to one for normalization.
The intensity-ratio formula is independent of the intercept. -/
inductive Form where
  | printed (r : ℝ)
  | ratio

def Form.Valid (f : Form) : Prop := match f with
  | .printed r => 0 < r ∧ r ≤ 1
  | .ratio => True

def Admissible (d : ℕ) (μ : Finset (Fin k) → ℝ) :=
  ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → 0 < μ A ∧ μ A ≤ 1

def Strict (d : ℕ) (μ : Finset (Fin k) → ℝ) :=
  ∀ A : Finset (Fin k), A.Nonempty → A.card ≤ d → 0 < μ A ∧ μ A < 1

def indices (d : ℕ) (C : Finset (Fin k)) := C.powerset.filter fun B => B.card ≤ d

def factors (d : ℕ) (C : Finset (Fin k)) := (indices d C).erase ∅

def P (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) := ∏ A ∈ factors d C, μ A

def W (d m j : ℕ) : ℝ := (Nat.choose (m - j - 1) (d - j) : ℝ) ^ 2

def coef (f : Form) (d : ℕ) (μ : Finset (Fin k) → ℝ) (B : Finset (Fin k)) : ℝ := match f with
  | .printed r => if B = ∅ then 1 else r / μ B
  | .ratio => 1 / P d μ B

def value (f : Form) (d : ℕ) (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) : ℝ :=
  ∑ B ∈ indices d C, W d C.card B.card * P d μ C * coef f d μ B

/-- All natural cutoffs are tested, including those with no initial constraints. -/
def Sufficient (f : Form) (d c : ℕ) : Prop :=
  ∀ (k : ℕ), d ≤ k → ∀ (μ : Finset (Fin k) → ℝ), Admissible d μ →
    (∀ C : Finset (Fin k), d < C.card → C.card ≤ c → value f d μ C ≤ 1) →
    ∀ C : Finset (Fin k), d < C.card → value f d μ C ≤ 1

def StrictSufficient (f : Form) (d c : ℕ) : Prop :=
  ∀ (k : ℕ), d ≤ k → ∀ (μ : Finset (Fin k) → ℝ), Strict d μ →
    (∀ C : Finset (Fin k), d < C.card → C.card ≤ c → value f d μ C ≤ 1) →
    ∀ C : Finset (Fin k), d < C.card → value f d μ C ≤ 1

theorem Strict.admissible (h : Strict d μ) : Admissible d μ :=
  fun A hA hn => ⟨(h A hA hn).1, (h A hA hn).2.le⟩

theorem Sufficient.strict {f : Form} {c : ℕ} (h : Sufficient f d c) :
    StrictSufficient f d c := fun k hk μ hμ => h k hk μ hμ.admissible

@[simp] theorem mem_indices : B ∈ indices d C ↔ B ⊆ C ∧ B.card ≤ d := by
  simp [indices]

theorem mem_factors : B ∈ factors d C ↔ B ⊆ C ∧ B.Nonempty ∧ B.card ≤ d := by
  simp only [factors, mem_erase, mem_indices, nonempty_iff_ne_empty, and_left_comm]

@[simp] theorem P_empty (d : ℕ) (μ : Finset (Fin k) → ℝ) : P d μ ∅ = 1 := by
  have he : factors d (∅ : Finset (Fin k)) = ∅ := by
    ext B
    simp [mem_factors, nonempty_iff_ne_empty]
    exact fun h hne => (hne h).elim
  simp [P, he]

theorem factor_bounds (hμ : Admissible d μ) (h : B ∈ factors d C) :
    0 < μ B ∧ μ B ≤ 1 := by
  obtain ⟨_, hn, hc⟩ := mem_factors.mp h
  exact hμ B hn hc

theorem P_pos (hμ : Admissible d μ) (C : Finset (Fin k)) : 0 < P d μ C :=
  prod_pos fun _ h => (factor_bounds hμ h).1

theorem P_le_one (hμ : Admissible d μ) (C : Finset (Fin k)) : P d μ C ≤ 1 :=
  prod_le_one₀ (fun _ h => (factor_bounds hμ h).1.le) (fun _ h => (factor_bounds hμ h).2)

@[simp] theorem coef_empty (f : Form) (d : ℕ) (μ : Finset (Fin k) → ℝ) :
    coef f d μ ∅ = 1 := by cases f <;> simp [coef]

theorem coef_pos {f : Form} (hf : Form.Valid f) (hμ : Admissible d μ) (hB : B.card ≤ d) :
    0 < coef f d μ B := by
  cases f with
  | ratio => exact one_div_pos.mpr (P_pos hμ B)
  | printed r =>
    change 0 < r ∧ r ≤ 1 at hf
    by_cases h : B = ∅
    · simp [h]
    · rw [coef, ite_eq_right h]
      exact div_pos hf.1 (hμ B (nonempty_iff_ne_empty.mpr h) hB).1

end Kahle
