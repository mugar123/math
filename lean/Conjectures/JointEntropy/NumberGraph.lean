import Conjectures.JointEntropy.FockOperators

/-! Selection rules and the number operator graph. The ladder steps are
P ± iX, scalar multiples of the conventional creation and annihilation
operators. Only the genuine common graph is used. -/
open Real InnerProductSpace
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.Fock
open Quantum High

/-- Spectral graph, with both coordinates required to be square integrable. -/
def NumberGraph (f g : H) : Prop := ∀ k : ℕ, coeff g k = (k:ℂ) * coeff f k

theorem NumberGraph.unique {f g u : H} (h : NumberGraph f g) (h' : NumberGraph f u) :
    g = u := ext fun k => (h k).trans (h' k).symm

theorem NumberGraph.projection {f g : H} (h : NumberGraph f g) (n : ℕ) :
    NumberGraph (proj n f) (proj n g) := by
  intro k
  rw [coeff_proj, coeff_proj, h k]
  split <;> simp

theorem number_basis (m : ℕ) : NumberGraph (level m).ket ((m:ℂ) • (level m).ket) := by
  intro k
  simp only [coeff, inner_smul_right, orthonormal_iff_ite.mp orthonormal]
  split <;> simp_all

theorem lower_ground : (level_domain 0).pKet - I • (level_domain 0).xKet = 0 := by
  apply ext
  intro k
  rw [(wave_forms (level_domain 0)).lower_coeff]
  simp [coeff,orthonormal_iff_ite.mp orthonormal]

theorem lower_succ (n : ℕ) :
    (level_domain (n+1)).pKet - I • (level_domain (n+1)).xKet =
      (-I * ↑(√(2*(n+1:ℝ)))) • (level n).ket := by
  apply ext
  intro k
  rw [(wave_forms (level_domain (n+1))).lower_coeff]
  simp only [coeff,inner_smul_right,orthonormal_iff_ite.mp orthonormal,Nat.succ_inj]
  by_cases h : k = n
  · subst k; simp
  · simp [h]

variable {f x p : H}

theorem Quadratures.raise_coeff (h : Quadratures f x p) (k : ℕ) :
    coeff (p + I • x) k =
      ⟪(level_domain k).pKet - I • (level_domain k).xKet, f⟫_ℂ := by
  have ht := wave_forms (level_domain k)
  rw [coeff, inner_add_right, inner_smul_right, ht.inner_X h, ht.inner_P h,
    inner_sub_left, inner_smul_left, Complex.conj_I,neg_mul, sub_neg_eq_add]

inductive LadderWord : ℕ → H → H → Prop
  | nil (u : H) : LadderWord 0 u u
  | up {k : ℕ} {u f x p : H} (prev : LadderWord k u f) (dom : Quadratures f x p) :
    LadderWord (k+1) u (p + I • x)
  | down {k : ℕ} {u f x p : H} (prev : LadderWord k u f) (dom : Quadratures f x p) :
    LadderWord (k+1) u (p - I • x)

theorem LadderWord.selection {m k : ℕ} {u : H} (w : LadderWord k u f)
    (hu : u = (level m).ket) (n : ℕ) (hn : m+k < n ∨ n+k < m) :
    coeff f n = 0 := by
  induction w generalizing n with
  | nil u =>
    have hne : n ≠ m := by omega
    simp [hu,coeff,orthonormal_iff_ite.mp orthonormal,hne]
  | up prev dom ih =>
    rw [dom.raise_coeff]
    cases n with
    | zero => rw [lower_ground,inner_zero_left]
    | succ n =>
      rw [lower_succ,inner_smul_left]
      exact mul_eq_zero_of_right _ (ih hu n (by omega))
  | down prev dom ih =>
    rw [dom.lower_coeff,ih hu (n+1) (by omega),mul_zero]

theorem selection_three {k : ℕ} (hk : k ≤ 2)
    (w : LadderWord k (level 0).ket f) : ⟪(level 3).ket, f⟫_ℂ = 0 :=
  w.selection rfl 3 (by omega)

end JointEntropy.Fock
