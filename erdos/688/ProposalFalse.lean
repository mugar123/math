import ProposalMass

/-!
# Residuos alternativos con muchos huecos

Los pares de filas diferentes se controlan por separado del término
diagonal. Así el coste de los falsos positivos depende del cardinal
del conjunto de huecos y de la masa de las alternativas.
-/
namespace Erdos688.Proposal
open Finset

noncomputable def hits (P : Pool) (R : Rows) (x : ℕ) :=
  ∑ p ∈ P, if x ∈ R p then (1:ℝ) else 0

noncomputable def visits (H P : Pool) (R : Rows) :=
  ∑ x ∈ H, hits P R x

theorem visits_eq (H P : Pool) (R : Rows) :
    visits H P R = ∑ p ∈ P, ((H ∩ R p).card:ℝ) := by
  unfold visits hits
  rw [sum_comm]
  exact sum_congr rfl fun p _ => by simp

theorem hits_sq (H P : Pool) (R : Rows) :
    ∑ x ∈ H, hits P R x ^ 2 =
      ∑ p ∈ P, ∑ q ∈ P, ((H ∩ (R p ∩ R q)).card:ℝ) := by
  unfold hits
  simp only [pow_two,sum_mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun p _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun q _ => ?_
  have hi : ∀ x : ℕ, (if x ∈ R p then (1:ℝ) else 0) *
      (if x ∈ R q then (1:ℝ) else 0) = if x ∈ R p ∩ R q then 1 else 0 := by
    intro x
    simp only [mem_inter]
    split_ifs <;> simp_all
  simp only [hi,← sum_filter,filter_mem_eq_inter,sum_const,nsmul_eq_mul,mul_one]

theorem visits_pair {H P : Pool} {R : Rows} {n : ℝ} {w : Weight}
    (hn : 0 ≤ n)
    (hp : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → ((R p ∩ R q).card:ℝ) ≤ n * (w p * w q) + 1) :
    ∑ x ∈ H, hits P R x ^ 2 ≤ visits H P R + n * mass w P ^ 2 + (P.card:ℝ)^2 := by
  rw [hits_sq,visits_eq,mass,pow_two,Finset.sum_mul_sum]
  have hc : (P.card:ℝ)^2 = ∑ _p ∈ P, ∑ _q ∈ P, (1:ℝ) := by simp [pow_two]
  rw [hc,Finset.mul_sum,← sum_add_distrib,← sum_add_distrib]
  refine sum_le_sum fun p h => ?_
  have he : ((H ∩ R p).card:ℝ) =
      ∑ q ∈ P, if p=q then ((H ∩ R q).card:ℝ) else 0 := by simp [h]
  rw [he,mul_sum,← sum_add_distrib,← sum_add_distrib]
  refine sum_le_sum fun q hq => ?_
  by_cases hh : p=q
  · subst q
    have hz : 0 ≤ n * (w p * w p) := mul_nonneg hn (mul_self_nonneg _)
    simp only [inter_self,ite_true]
    linarith only [hz]
  · rw [ite_eq_right hh,zero_add]
    exact (Nat.cast_le.mpr (card_le_card inter_subset_right)).trans (hp p h q hq hh)

theorem visits_cauchy {H P : Pool} {R : Rows} {n : ℝ} {w : Weight}
    (hn : 0 ≤ n)
    (hp : ∀ p ∈ P, ∀ q ∈ P, p ≠ q → ((R p ∩ R q).card:ℝ) ≤ n * (w p * w q) + 1) :
    visits H P R ^ 2 ≤ H.card * (visits H P R + n * mass w P ^ 2 + (P.card:ℝ)^2) := by
  have hc := sum_sq_le_sum_mul_sum_of_sq_le_mul H (r:=hits P R)
    (f:=fun _ => (1:ℝ)) (g:=fun x => hits P R x ^ 2) (fun _ _ => zero_le_one)
    (fun _ _ => sq_nonneg _) (fun _ _ => by simp)
  simp only [sum_const,nsmul_eq_mul,mul_one] at hc
  exact hc.trans (mul_le_mul_of_nonneg_left (visits_pair hn hp) (Nat.cast_nonneg _))

/-- Campos normalizados de (8), con redondeo e en el momento de pares. -/
theorem false_cap {x r e d b z : ℝ} (hb : 0 ≤ b) (hd : 0 < d) (he : 0 ≤ e)
    (hz : 0 < z) (hp : b < d^2) (ha : b ≤ d*z)
    (hm : b*d*z + b*e < (d^2-b)*z^2)
    (hl : d*r ≤ x) (hc : x^2 ≤ b*(x+r^2+e)) : r < z := by
  by_contra! h
  have hz' := hz.trans_le h
  have hh : b ≤ d*r := ha.trans (mul_le_mul_of_nonneg_left h hd.le)
  have heq : (d^2-b)*r^2 ≤ b*d*r+b*e := by
    have hmul := mul_nonneg (sub_nonneg.mpr hl)
      (show 0 ≤ x+d*r-b by linarith only [hl,hh,hb])
    nlinarith only [hc,hmul]
  have h₁ := mul_le_mul_of_nonneg_right heq hz.le
  have h₂ := mul_lt_mul_of_pos_right hm hz'
  have h₃ := mul_le_mul_of_nonneg_left h (mul_nonneg hb he)
  have h₄ := mul_le_mul_of_nonneg_left h
    (mul_nonneg (sub_nonneg.mpr hp.le) (mul_nonneg hz.le hz'.le))
  linarith only [h₁,h₂,h₃,h₄]

#print axioms visits_cauchy
#print axioms false_cap
end Erdos688.Proposal
