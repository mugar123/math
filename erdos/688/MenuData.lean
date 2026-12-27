import MenuScale
import Baseline

/-!
# Listas en (n^0,37,n^0,495] y redondeos

Para cada n se pide una familia fija antes de elegir la parte y las
clases. La familia puede depender de n. La pertenencia solo se exige
en la parte efectivamente retenida.
-/
namespace Erdos688.MenuBound
open Finset Anchor Bands PrimeBridge Energy

noncomputable abbrev u : ℝ := 37/100
noncomputable abbrev v : ℝ := 99/200
noncomputable abbrev σ : ℝ := 1/300

noncomputable def P (n : ℕ) := band n u v
noncomputable def s : ℝ := Real.log (v/u)
noncomputable def α (n : ℕ) := (n:ℝ) ^ (-σ)
noncomputable def Q (n : ℕ) := (n:ℝ) ^ v
noncomputable def H (n : ℕ) := ⌊(n:ℝ) ^ ((199:ℝ)/200)⌋₊+1
noncomputable def r (n : ℕ) := 1 - (n:ℝ) ^ (-(u-σ))
noncomputable def y (n : ℕ) := (((P n).card:ℝ)/Q n)^2
noncomputable def z (n : ℕ) := Q n ^ 2 / (H n:ℝ)
noncomputable def t (n : ℕ) := (H n:ℝ) / n
noncomputable def diagScale (n : ℕ) := Sync.diag (P n) / (α n)^2

/-- Hipótesis finita de B-171 (13), con factor multiplicativo d. -/
def Lists (n : ℕ) (d : ℝ) : Prop :=
  ∃ M : ℕ → Finset ℕ,
    (∀ p ∈ P n, ∀ b ∈ M p, b < p) ∧
    (∀ p ∈ P n, (M p).card = ⌊α n * p⌋₊) ∧
    ∀ A : Finset ℕ, A ⊆ P n → Sync.weight A ≤ 3/10 * α n →
      ∀ b : ℕ → ℕ, (∀ p ∈ A, b p ∈ M p) →
        d * (∑ x ∈ Icc 1 n, (B (degree A b x) : ℝ)) ≤ n * α n ^ 3

theorem alpha_pos {n : ℕ} (hn : 0 < n) : 0 < α n :=
  Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _

theorem height_pos (n : ℕ) : 0 < H n := Nat.succ_pos _

theorem cap_identity {n : ℕ} (hn : 0 < n) :
    (n:ℝ) * α n ^ 3 = Q n ^ 2 := by
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  unfold α Q
  rw [← Real.rpow_mul_natCast hn'.le, ← Real.rpow_mul_natCast hn'.le v]
  calc
    _ = (n:ℝ)^((1:ℝ) + -σ * (↑(3:ℕ) : ℝ)) := by
      rw [Real.rpow_add hn', Real.rpow_one]
    _ = _ := by congr 1; norm_num [v,σ]

theorem y_identity {n : ℕ} (hn : 0 < n) :
    ((P n).card:ℝ)^2 = n*α n^3*y n := by
  have hq : 0 < Q n := Real.rpow_pos_of_pos (Nat.cast_pos.mpr hn) _
  rw [cap_identity hn, y, div_pow, mul_div_cancel₀ _ (pow_ne_zero 2 hq.ne')]

theorem height_lower (n : ℕ) : (n:ℝ)^((199:ℝ)/200) ≤ H n := by
  rw [H, Nat.cast_add, Nat.cast_one]
  exact (Nat.lt_floor_add_one _).le

theorem Q_bound {n : ℕ} (hn : 1 ≤ n) : Q n ^ 2 ≤ H n := by
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  rw [Q, ← Real.rpow_mul_natCast (Nat.cast_nonneg _)]
  exact (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num [v] :
    v * (↑(2:ℕ) : ℝ) ≤ 199/200)).trans (height_lower n)

theorem product_bound {n : ℕ} (hn : 1 ≤ n) :
    ∀ p ∈ P n, ∀ q ∈ P n, p*q ≤ H n := by
  intro p hp q hq
  have hp' : (p:ℝ) ≤ Q n := ((mem_band _ _ _ _).mp hp).1.2
  have hq' : (q:ℝ) ≤ Q n := ((mem_band _ _ _ _).mp hq).1.2
  have h := mul_le_mul hp' hq' (Nat.cast_nonneg _) ((Nat.cast_nonneg _).trans hp')
  have hh := Q_bound hn
  rw [pow_two] at hh
  exact_mod_cast h.trans hh

theorem admissible {n : ℕ} (hn : 1 ≤ n) : ∀ p ∈ P n, Admissible n p := by
  intro p hp
  obtain ⟨⟨h₁,h₂⟩,hp'⟩ := (mem_band _ _ _ _).mp hp
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  refine ⟨(prime_iff_isPrime _).mp hp', (rational_cut_iff n p 9 (k:=25) (by decide)).mp
    ((Real.rpow_le_rpow_of_exponent_le hn' (by norm_num [u])).trans_lt h₁), ?_⟩
  have he := h₂.trans (Real.rpow_le_rpow_of_exponent_le hn' (show v ≤ 1 by norm_num [v]))
  rw [Real.rpow_one] at he
  exact_mod_cast he

theorem density_range {n : ℕ} {M : ℕ → Finset ℕ} (hn : 0 < n)
    (hm : ∀ p ∈ P n, (M p).card = ⌊α n * p⌋₊) :
    ∀ p ∈ P n, α n * r n ≤ density M p ∧ density M p ≤ α n ∧
      ((M p).card:ℝ) ≤ α n * Q n := by
  intro p hp
  obtain ⟨⟨h₁,h₂⟩,hp'⟩ := (mem_band _ _ _ _).mp hp
  have hpr : 0 < (p:ℝ) := by exact_mod_cast hp'.pos
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hα := alpha_pos hn
  have h₃ : α n*r n = α n - ((n:ℝ)^u)⁻¹ := by
    rw [r, mul_sub, mul_one]
    congr 1
    rw [α, ← Real.rpow_add hn', show -σ + -(u-σ) = -u by ring, Real.rpow_neg hn'.le]
  have h₄ : (p:ℝ)⁻¹ ≤ ((n:ℝ)^u)⁻¹ := by
    exact one_div_le_one_div_of_le (Real.rpow_pos_of_pos hn' _) h₁.le |>.trans_eq (one_div _)
      |>.trans' (one_div _).symm.le
  have hf : (⌊α n * (p:ℝ)⌋₊ : ℝ) ≤ α n * (p:ℝ) := Nat.floor_le (by positivity)
  have he : α n * (p:ℝ) * (p:ℝ)⁻¹ = α n := by field_simp
  rw [density, hm p hp, h₃]
  refine ⟨?_,(mul_le_mul_of_nonneg_right hf (by positivity)).trans_eq he,
    hf.trans (mul_le_mul_of_nonneg_left h₂ hα.le)⟩
  have hu := mul_le_mul_of_nonneg_right (Nat.lt_floor_add_one (α n * (p:ℝ))).le
    (inv_nonneg.mpr hpr.le)
  rw [add_mul, one_mul, he] at hu
  linarith only [hu,h₄]

#print axioms alpha_pos
#print axioms height_pos
#print axioms cap_identity
#print axioms y_identity
#print axioms height_lower
#print axioms Q_bound
#print axioms product_bound
#print axioms admissible
#print axioms density_range

end Erdos688.MenuBound
