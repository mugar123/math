import FixedLift
import RowFractionBands

/-!
# Erdős 688 · Una identidad finita sin restricción de tamaño en los primos

El exponente en el divisor fijo domina siempre el coste de completar
una clase y se anula si ya hay una clase completa fuera de las raíces.
Estos dos hechos dan la igualdad de los mínimos para cualquier franja.
-/

namespace Erdos688.Fixed
open Finset Bands RowFraction

/-- Si hay una clase sin raíces, el primo no divide al divisor fijo.
    En este paso no se necesita p² > M. -/
theorem order_zero_of_miss {T : Finset ℕ} {p c : ℕ} (hp : p.Prime)
    (h : ∀ x ∈ T, x % p ≠ c % p) : (divisor T).factorization p = 0 := by
  apply Nat.factorization_eq_zero_of_not_dvd
  intro hd
  have hc := hd.trans (divisor_dvd T (c : ℤ))
  rw [value, Int.natAbs_prod] at hc
  clear hd
  induction T using Finset.induction_on with
  | empty =>
    rw [prod_empty] at hc
    exact hp.not_dvd_one hc
  | @insert x T hx ih =>
    rw [prod_insert hx] at hc
    rcases hp.dvd_mul.mp hc with he | ht
    · have hdiv := Int.dvd_natAbs.mp (Int.natCast_dvd_natCast.mpr he)
      exact h x (mem_insert_self _ _) (Nat.modEq_iff_dvd.mpr hdiv)
    · exact ih (fun y hy => h y (mem_insert_of_mem hy)) ht

/-- Suma de exponentes del divisor fijo para los primos de la franja. -/
noncomputable def orderSum (a b : ℝ) (M : ℕ) (T : Finset ℕ) : ℕ :=
  ∑ p ∈ band M a b, (divisor T).factorization p

/-- Conjunto inicial S más el coste del divisor fijo de su complemento. -/
noncomputable def cost (a b : ℝ) (M : ℕ) (S : Finset ℕ) : ℕ :=
  S.card + orderSum a b M (Icc 1 M \ S)

theorem minimum_le_cost (a b : ℝ) (M : ℕ) (S : Finset ℕ) :
    minimum a b M ≤ cost a b M S := by
  classical
  let T := Icc 1 M \ S
  choose z hz using fun p => least_attained T p
  let A (p : ℕ) := fiber T p (z p)
  have he : sites a b M z ⊆ S ∪ (band M a b).biUnion A := by
    intro x hx
    obtain ⟨hi,p,hp,hc⟩ := mem_filter.mp hx
    by_cases h : x ∈ S
    · exact mem_union_left _ h
    · exact mem_union_right _ (mem_biUnion.mpr
        ⟨p,hp,mem_filter.mpr ⟨mem_sdiff.mpr ⟨hi,h⟩,hc.symm⟩⟩)
  have hA (p : ℕ) (hp : p ∈ band M a b) :
      (A p).card ≤ (divisor T).factorization p :=
    (hz p).trans_le (least_le_order T ((mem_band ..).mp hp).2)
  exact (minimum_le a b M z).trans ((card_le_card he).trans
    ((card_union_le _ _).trans (Nat.add_le_add (le_refl _)
      (card_biUnion_le.trans (sum_le_sum hA)))))

theorem orderSum_sites (a b : ℝ) (M : ℕ) (z : ℕ → ℕ) :
    orderSum a b M (Icc 1 M \ sites a b M z) = 0 := by
  classical
  apply sum_eq_zero
  intro p hp
  apply order_zero_of_miss (c := z p) ((mem_band ..).mp hp).2
  intro x hx he
  obtain ⟨hi, hno⟩ := mem_sdiff.mp hx
  exact hno (mem_filter.mpr ⟨hi, p, hp, he.symm⟩)

theorem cost_sites (a b : ℝ) (M : ℕ) (z : ℕ → ℕ) :
    cost a b M (sites a b M z) = (sites a b M z).card := by
  rw [cost, orderSum_sites, Nat.add_zero]

/-- Mínimo exacto sobre los subconjuntos de [1,M]. Vale también con M=0,
    con la franja vacía y con raíces en todas las posiciones. -/
theorem minimum_isLeast (a b : ℝ) (M : ℕ) :
    IsLeast {k : ℕ | ∃ S : Finset ℕ, S ⊆ Icc 1 M ∧ cost a b M S = k}
      (minimum a b M) := by
  constructor
  · obtain ⟨z,hz⟩ := attained a b M
    exact ⟨sites a b M z, filter_subset _ _, (cost_sites a b M z).trans hz⟩
  · rintro k ⟨S,_,rfl⟩
    exact minimum_le_cost a b M S

theorem minimum_eq (a b : ℝ) (M : ℕ) :
    minimum a b M = sInf {k : ℕ | ∃ S : Finset ℕ, S ⊆ Icc 1 M ∧ cost a b M S = k} := by
  have h := minimum_isLeast a b M
  exact le_antisymm (h.2 (Nat.sInf_mem ⟨_,h.1⟩)) (Nat.sInf_le h.1)

#print axioms order_zero_of_miss
#print axioms minimum_le_cost
#print axioms orderSum_sites
#print axioms cost_sites
#print axioms minimum_isLeast
#print axioms minimum_eq
end Erdos688.Fixed
