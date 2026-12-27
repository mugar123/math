import RepairGreedy

/-!
# Un primo nuevo frente a una lista de posiciones

La ganancia de que la lista completa quede cubierta se estima sin asumir
independencia entre puntos. La penalización por primo es uniforme en la lista.
-/
namespace Erdos688.Repair
open Finset

def rest (X : Finset ℕ) (p r : ℕ) := X.filter fun i => i % p ≠ r

theorem power_change {t u : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (k : ℕ) : (t+(1-t)*u)^k ≤ t^k + u := by
  have ha := sub_nonneg.mpr ht'
  have hg : t+(1-t)*u ≤ 1 := by nlinarith
  induction k with
  | zero => simp [hu]
  | succ k ih =>
    have hh : (t+(1-t)*u)^k ≤ 1 := pow_le_one₀ (by positivity) hg
    rw [pow_succ,pow_succ]
    calc
      _ = (t+(1-t)*u)^k * t + (t+(1-t)*u)^k * ((1-t)*u) := by ring
      _ ≤ (t^k+u)*t + 1*((1-t)*u) := by
        gcongr
      _ = _ := by ring

theorem step_algebra {p t : ℝ} (hp : 1 ≤ p) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (k : ℕ) :
    p * ((t+(1-t)*p⁻¹)^(k+1) - (p⁻¹)^2) ≤
      t * (p * ((t+(1-t)*p⁻¹)^k - (p⁻¹)^2)) + (1-t) * t^k := by
  have hp0 : 0 < p := zero_lt_one.trans_le hp
  have hm := power_change ht ht' (inv_nonneg.mpr hp0.le) (inv_le_one_of_one_le₀ hp) k
  let z := t+(1-t)*p⁻¹
  have he : p * (z^(k+1)-(p⁻¹)^2) =
      t * (p * (z^k-(p⁻¹)^2)) + (1-t)*(z^k-p⁻¹) := by
    rw [pow_succ]
    conv_lhs => arg 2; arg 1; arg 2; unfold z
    field_simp
    ring
  rw [he]
  exact add_le_add_right (mul_le_mul_of_nonneg_left (sub_le_iff_le_add.mpr hm)
    (sub_nonneg.mpr ht')) _

theorem insert_power {p : ℕ} (hp : 0 < p) {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    {X : Finset ℕ} {x : ℕ} (hx : x ∉ X) :
    t*(∑ r ∈ range p, t^(rest X p r).card) + (1-t)*t^X.card ≤
      ∑ r ∈ range p, t^(rest (insert x X) p r).card := by
  have hsum : (∑ r ∈ range p, if x%p = r then (1-t)*t^X.card else 0) =
      (1-t)*t^X.card := by simp [Nat.mod_lt x hp]
  rw [← hsum, mul_sum, ← sum_add_distrib]
  refine sum_le_sum ?_
  intro r _
  by_cases h : x%p = r
  · have hrest : rest (insert x X) p r = rest X p r := by
      simp only [rest, filter_insert, h, ne_eq, not_true_eq_false, ite_false]
    rw [hrest,ite_eq_left h]
    have hm : t^X.card ≤ t^(rest X p r).card :=
      pow_le_pow_of_le_one ht ht' (card_le_card (filter_subset _ _))
    nlinarith only [mul_le_mul_of_nonneg_left hm (sub_nonneg.mpr ht')]
  · have hrest : rest (insert x X) p r = insert x (rest X p r) := by
      simp only [rest, filter_insert, ite_eq_left h]
    have hnot : x ∉ rest X p r := fun hm => hx (mem_filter.mp hm).1
    rw [hrest, card_insert_of_notMem hnot, ite_eq_right h, add_zero, pow_succ']

/-- Cota de la media por residuos para una lista de tamaño arbitrario. -/
theorem sum_powers {p : ℕ} (hp : 0 < p) {t : ℝ} (ht : 0 ≤ t) (ht' : t ≤ 1)
    (X : Finset ℕ) :
    (p:ℝ) * ((t + (1-t) * (p:ℝ)⁻¹)^X.card - ((p:ℝ)⁻¹)^2) ≤
      ∑ r ∈ range p, t^(rest X p r).card := by
  have hp' : (1:ℝ) ≤ p := by exact_mod_cast hp
  induction X using Finset.induction_on with
  | empty =>
    simp only [rest,filter_empty,card_empty,pow_zero,sum_const,card_range,nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_left (sub_le_self _ (sq_nonneg _)) (by positivity)
  | @insert x X hx ih =>
    rw [card_insert_of_notMem hx]
    exact (step_algebra hp' ht ht' X.card).trans
      ((add_le_add_left (mul_le_mul_of_nonneg_left ih ht) _).trans (insert_power hp ht ht' hx))

end Erdos688.Repair

