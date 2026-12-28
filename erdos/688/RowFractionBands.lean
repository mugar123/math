import BandLimit

/-!
# Erdős 688 · Fracción ocupada en una sola franja de primos

Para cada longitud M se vuelve a minimizar sobre todas las elecciones
de una clase por primo de (M^a,M^b]. El límite inferior permite perder
una cantidad que tienda a cero, uniforme en las clases.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter

/-- Índices de [1,M] alcanzados por al menos una clase de la franja. -/
noncomputable def sites (a b : ℝ) (M : ℕ) (z : ℕ → ℕ) : Finset ℕ := by
  classical
  exact (Icc 1 M).filter fun i => ∃ q ∈ band M a b, z q % q = i % q

/-- Hipótesis abierta. El umbral para M es común a todas las elecciones. -/
def Uniform (a b δ : ℝ) : Prop :=
  ∀ᶠ M : ℕ in atTop, ∀ z : ℕ → ℕ, δ * M ≤ ((sites a b M z).card : ℝ)

/-- El mínimo se alcanza, incluso si la franja es vacía. -/
noncomputable def minimum (a b : ℝ) (M : ℕ) : ℕ :=
  sInf (Set.range fun z => (sites a b M z).card)

/-- Ocupación mínima normalizada. El valor en M = 0 es cero. -/
noncomputable def fraction (a b : ℝ) (M : ℕ) : ℝ :=
  (minimum a b M : ℝ) / M

/-- Se permite cambiar toda la asignación cada vez que cambia M. -/
noncomputable def density (a b : ℝ) : ℝ :=
  liminf (fraction a b) atTop

theorem attained (a b : ℝ) (M : ℕ) :
    ∃ z, (sites a b M z).card = minimum a b M :=
  Nat.sInf_mem (Set.range_nonempty _)

theorem minimum_le (a b : ℝ) (M : ℕ) (z : ℕ → ℕ) :
    minimum a b M ≤ (sites a b M z).card :=
  Nat.sInf_le (Set.mem_range_self z)

theorem fraction_bounds (a b : ℝ) (M : ℕ) :
    0 ≤ fraction a b M ∧ fraction a b M ≤ 1 := by
  obtain ⟨z,hz⟩ := attained a b M
  have he := hz.ge.trans (show (sites a b M z).card ≤ (Icc 1 M).card from card_filter_le _ _)
  rw [Nat.card_Icc] at he
  unfold fraction
  exact ⟨by positivity, div_le_one_of_le₀ (Nat.cast_le.mpr (by omega)) (Nat.cast_nonneg _)⟩

theorem le_density_of_uniform {a b δ : ℝ} (h : Uniform a b δ) :
    δ ≤ density a b := by
  have hb : IsBoundedUnder (· ≤ ·) atTop (fraction a b) :=
    isBoundedUnder_of_eventually_le (Eventually.of_forall fun M => (fraction_bounds a b M).2)
  refine le_liminf_of_le hb.isCoboundedUnder_ge ?_
  filter_upwards [h, eventually_gt_atTop (0:ℕ)] with M hM hm
  obtain ⟨z,hz⟩ := attained a b M
  rw [fraction, ← hz]
  exact (le_div_iff₀ (Nat.cast_pos.mpr hm)).mpr (hM z)

/-- Equivalencia con una cota eventual para cada fracción estrictamente menor.
    El mínimo se toma antes de pasar al límite inferior. -/
theorem le_density_iff {a b δ : ℝ} :
    δ ≤ density a b ↔ ∀ d : ℝ, d < δ → Uniform a b d := by
  constructor
  · intro h d hd
    have hb : IsBoundedUnder (· ≥ ·) atTop (fraction a b) :=
      isBoundedUnder_of_eventually_ge (Eventually.of_forall fun M => (fraction_bounds a b M).1)
    have ht := eventually_lt_of_lt_liminf (hd.trans_le h) hb
    filter_upwards [ht, eventually_gt_atTop (0:ℕ)] with M hM hm z
    exact ((lt_div_iff₀ (Nat.cast_pos.mpr hm)).mp hM).le.trans
      (Nat.cast_le.mpr (minimum_le a b M z))
  · intro h
    by_contra! hlt
    obtain ⟨d,hd,hd'⟩ := exists_between hlt
    exact hd.not_ge (le_density_of_uniform (h d hd'))

#print axioms attained
#print axioms minimum_le
#print axioms fraction_bounds
#print axioms le_density_of_uniform
#print axioms le_density_iff
end Erdos688.RowFraction
