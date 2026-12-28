import FixedLog
import RowFractionNumbers

/-!
# Erdős 688 · Criterio del divisor fijo para una mejora de 1/e

La hipótesis aritmética que sigue está abierta para la franja buscada.
Para una misma ε, cualquier cota positiva de escala M log M implica
densidad al menos ε. Recíprocamente, con densidad al menos δ se obtiene
el factor a(δ-ε) para cada ε < δ, perdiendo un margen arbitrario.
-/

namespace Erdos688.Fixed
open Finset Filter RowFraction

/-- Hipótesis uniforme sobre los complementos de conjuntos pequeños. -/
def Budget (a b ε η : ℝ) : Prop :=
  ∀ᶠ M : ℕ in atTop, ∀ S : Finset ℕ, S ⊆ Icc 1 M → (S.card : ℝ) ≤ ε * M →
    η * M * Real.log M ≤ Real.log (part a b M (Icc 1 M \ S))

theorem budget_of_uniform {a b δ ε : ℝ} (ha : 0 ≤ a) (h : Uniform a b δ) :
    Budget a b ε (a * (δ - ε)) := by
  filter_upwards [h, eventually_gt_atTop (0:ℕ)] with M hu hm S _ hs
  exact log_lower hm ha hu hs

/-- Basta probar el presupuesto para una sola ε y una sola η positivas. -/
theorem uniform_of_budget {a b ε η : ℝ} (hη : 0 < η) (h : Budget a b ε η) :
    Uniform a b ε := by
  filter_upwards [h, eventually_gt_atTop (1:ℕ)] with M hM hm z
  by_contra! hsmall
  have hc := hM (sites a b M z) (filter_subset _ _) hsmall.le
  rw [part_sites,Nat.cast_one,Real.log_one] at hc
  have hm' : (1:ℝ) < M := by exact_mod_cast hm
  exact (mul_pos (mul_pos hη (zero_lt_one.trans hm')) (Real.log_pos hm')).not_ge hc

theorem le_density_of_budget {a b ε η : ℝ} (hη : 0 < η) (h : Budget a b ε η) :
    ε ≤ density a b :=
  le_density_of_uniform (uniform_of_budget hη h)

/-- En el umbral δ evito exigir una cota uniforme sin margen. -/
theorem density_iff {a b δ : ℝ} (ha : 0 < a) :
    δ ≤ density a b ↔ ∀ ε : ℝ, ε < δ → ∃ η : ℝ, 0 < η ∧ Budget a b ε η := by
  constructor
  · intro h ε hε
    obtain ⟨d,h₁,h₂⟩ := exists_between hε
    exact ⟨a * (d - ε), mul_pos ha (sub_pos.mpr h₁),
      budget_of_uniform ha.le (le_density_iff.mp h d h₂)⟩
  · intro h
    apply le_density_iff.mpr
    intro ε hε
    obtain ⟨η,hη,hb⟩ := h ε hε
    exact uniform_of_budget hη hb

/-- Equivalencia de las condiciones A y B de B-357. -/
theorem positive_iff {a b : ℝ} (ha : 0 < a) :
    0 < density a b ↔ ∃ ε η : ℝ, 0 < ε ∧ 0 < η ∧ Budget a b ε η := by
  constructor
  · intro h
    obtain ⟨ε,hε,hd⟩ := exists_between h
    obtain ⟨η,hη,hf⟩ := (density_iff (b := b) ha).mp le_rfl ε hd
    exact ⟨ε,η,hε,hη,hf⟩
  · rintro ⟨ε,η,hε,hη,hf⟩
    exact hε.trans_le (le_density_of_budget hη hf)

theorem strict_of_budget {a b ε η : ℝ} (ha : 1 / (Real.exp 1 - 1) ≤ a)
    (hab : a < b) (hb : b ≤ 1) (hε : 0 < ε) (hη : 0 < η) (h : Budget a b ε η) :
    limsup epsilonFunction atTop < Real.exp (-1) :=
  RowFraction.strict ha hab hb hε (le_density_of_budget hη h)

theorem shifted_of_budget {a b ε η : ℝ} (ha : 0 < a)
    (hab : a < b) (hb : b ≤ 1) (hε : 0 < ε) (hη : 0 < η) (h : Budget a b ε η)
    (hshift : (1 - ε) / (Real.exp 1 - 1) < a) :
    limsup epsilonFunction atTop < Real.exp (-1) :=
  shifted ha hab hb hε (le_density_of_budget hη h) hshift

theorem below36_of_budget {η : ℝ} (hη : 0 < η)
    (h : Budget (3/4) (99/100) (10504/100000) η) :
    limsup epsilonFunction atTop < (9:ℝ)/25 :=
  below36 (le_density_of_budget hη h)

#print axioms budget_of_uniform
#print axioms uniform_of_budget
#print axioms le_density_of_budget
#print axioms density_iff
#print axioms positive_iff
#print axioms strict_of_budget
#print axioms shifted_of_budget
#print axioms below36_of_budget
end Erdos688.Fixed
