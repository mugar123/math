import RecycleStep

/-!
# Puntuación para la recuperación simultánea

El primer término contabiliza los huecos supervivientes. El segundo descuenta
las clases que ya se podrán mover sin perder ninguno de sus puntos.
-/

namespace Erdos688.Repair
open Finset

noncomputable def fee (P : Finset ℕ) : ℝ := ∑ p ∈ P, ((p:ℝ)⁻¹)^2

noncomputable def gain (P X : Finset ℕ) := (1-rate P)^X.card - fee P

noncomputable def score (T P X : Finset ℕ) (A : ℕ → Finset ℕ) :=
  rate P * X.card - ∑ q ∈ T, gain P (A q)

theorem rate_le_one (P : Finset ℕ) : rate P ≤ 1 := by
  rw [rate, Real.exp_le_one_iff]
  exact neg_nonpos.mpr (sum_nonneg fun _ _ => by positivity)

theorem rate_insert {P : Finset ℕ} {p : ℕ} (h : p ∉ P) :
    rate P * (1-(p:ℝ)⁻¹) ≤ rate (insert p P) := by
  rw [rate, rate, sum_insert h, neg_add_rev, Real.exp_add, sub_eq_neg_add]
  exact mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (Real.exp_pos _).le

theorem sum_gain {P : Finset ℕ} {p : ℕ} (hp : 0 < p) (h : p ∉ P) (X : Finset ℕ) :
    (p:ℝ) * gain (insert p P) X ≤ ∑ r ∈ range p, gain P (rest X p r) := by
  let t := 1-rate P
  have ht : 0 ≤ t := sub_nonneg.mpr (rate_le_one P)
  have ht' : t ≤ 1 := sub_le_self _ (rate_pos P).le
  have hg : 1-rate (insert p P) ≤ t + (1-t)*(p:ℝ)⁻¹ := by
    unfold t
    linarith only [rate_insert h]
  have hpow := pow_le_pow_left₀ (sub_nonneg.mpr (rate_le_one (insert p P))) hg X.card
  have hf : fee (insert p P) = ((p:ℝ)⁻¹)^2 + fee P := by rw [fee,fee,sum_insert h]
  unfold gain
  rw [hf, sum_sub_distrib,sum_const,card_range,nsmul_eq_mul,← sub_sub,mul_sub]
  exact sub_le_sub (le_trans
    (mul_le_mul_of_nonneg_left (sub_le_sub hpow le_rfl) (by positivity))
      (sum_powers hp ht ht' X)) le_rfl

theorem sum_rest {p : ℕ} (hp : 0 < p) (X : Finset ℕ) :
    ∑ r ∈ range p, ((rest X p r).card:ℝ) = ((p:ℝ)-1) * X.card := by
  have he (r : ℕ) : ((rest X p r).card:ℝ) =
      (X.card:ℝ) - (X.filter fun i => i%p = r).card := by
    have hc : ((X.filter fun i => i%p = r).card:ℝ) + (rest X p r).card = X.card := by
      exact_mod_cast card_filter_add_card_filter_not (s:=X) (fun i => i%p = r)
    linarith only [hc]
  simp_rw [he]
  rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, ← Nat.cast_sum,
    sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
  · ring
  · exact fun i _ => mem_range.mpr (Nat.mod_lt i hp)

theorem sum_survivors {P : Finset ℕ} {p : ℕ} (hp : 0 < p) (h : p ∉ P) (X : Finset ℕ) :
    (∑ r ∈ range p, rate P * (rest X p r).card) ≤
      (p:ℝ) * (rate (insert p P) * X.card) := by
  have hp0 : 0 < (p:ℝ) := Nat.cast_pos.mpr hp
  rw [← mul_sum, sum_rest hp]
  calc
    _ = (p:ℝ) * (rate P * (1-(p:ℝ)⁻¹) * X.card) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right (rate_insert h) (by positivity)) hp0.le

/-- Siempre hay un residuo que no aumenta el coste restante. -/
theorem choose_score {P : Finset ℕ} {p : ℕ} (hp : 0 < p) (h : p ∉ P)
    (T X : Finset ℕ) (A : ℕ → Finset ℕ) :
    ∃ r ∈ range p, score T P (rest X p r) (fun q => rest (A q) p r) ≤
      score T (insert p P) X A := by
  apply exists_le_of_sum_le (nonempty_range_iff.mpr hp.ne')
  simp only [score]
  rw [sum_sub_distrib, sum_comm (s := range p) (t := T), sum_const,card_range,
    nsmul_eq_mul, mul_sub, mul_sum]
  exact sub_le_sub (sum_survivors hp h X) (sum_le_sum fun q _ => sum_gain hp h (A q))

end Erdos688.Repair

