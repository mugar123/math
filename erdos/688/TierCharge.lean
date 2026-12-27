import TierTests

/-!
# Descenso de peso en un turno

Se cobra j por cada punto de la respuesta en un fallo, aunque ya
estuviera cubierto. El exceso y los huecos se computan al final.
-/
namespace Erdos688.Forecast.Play
open Finset Proposal Tier

variable (p : Play) {i j J : ℕ}

noncomputable def dropTerm (j i : ℕ) :=
  p.points (w j) i (p.V i) - p.points (w j) (i+1) (p.V (i+1))

noncomputable def correction (j i : ℕ) :=
  p.points (change j) i (p.B i) - p.points (change j) i (p.A i)

noncomputable def miss (i : ℕ) : ℝ :=
  if p.Q i ≠ p.R i then (p.R i).card else 0

theorem sum_miss :
    ∑ i ∈ range p.k, p.miss i = ∑ i ∈ p.bad, ((p.R i).card:ℝ) := by
  rw [bad,sum_filter]
  rfl

theorem charge (hv : p.Valid) (hi : i < p.k) (hj : j ≤ J) {f : ℝ} (hf : 0 ≤ f)
    (ht : p.points (v J) i (p.V i ∩ p.R i) ≤ (p.R i).card + f) :
    p.dropTerm j i + (j:ℝ) * p.miss i ≤
      (j+2:ℝ)*((p.R i).card:ℝ) + (j+2:ℝ)*f + p.correction j i := by
  rw [dropTerm,p.points_loss hv hi,correction,miss]
  by_cases he : p.Q i = p.R i
  · have hl := (p.points_scale i (p.V i ∩ p.R i) (w_le_v hj)).trans
      (mul_le_mul_of_nonneg_left ht (by positivity))
    simp only [A,B,he,ne_eq,not_true_eq_false,↓reduceIte,points_empty]
    linarith only [hl]
  have hl := (p.points_weight i (p.V i ∩ p.R i) (v_mono hj)).trans ht
  rw [p.points_split,ite_eq_left he]
  have hb : p.B i = p.V i ∩ p.R i := ite_eq_right he
  rw [hb]
  linarith only [hl,mul_nonneg (Nat.cast_nonneg (α := ℝ) j) hf]

theorem total_drop (j : ℕ) :
    (j+2:ℝ)*p.X.card - 2^(j+1) * (p.V p.k).card ≤
    ∑ i ∈ range p.k, p.dropTerm j i := by
  unfold dropTerm
  rw [sum_range_sub' (fun i => p.points (w j) i (p.V i)),p.V_zero,p.points_zero,w_zero,
      mul_comm (p.X.card:ℝ)]
  exact sub_le_sub_left (p.points_cap _ _ (w_cap j)) _

theorem waste_formula (hv : p.Valid) :
    waste (range p.k) p.R =
      (∑ i ∈ range p.k, ((p.R i).card:ℝ)) - p.X.card + (p.V p.k).card := by
  have hs : (range p.k).biUnion p.R ⊆ p.X := by
    intro x hx
    obtain ⟨i,hi,hx⟩ := mem_biUnion.mp hx
    exact (hv i (mem_range.mp hi)).1 hx
  rw [waste,V,card_sdiff_of_subset hs,Nat.cast_sub (card_le_card hs)]
  ring

theorem total_charge (hv : p.Valid) (hj : j ≤ J) {f : Weight} {g : ℝ}
    (hf : ∀ i < p.k, 0 ≤ f i)
    (ht : ∀ i < p.k, p.points (v J) i (p.V i ∩ p.R i) ≤ (p.R i).card + f i)
    (hg : ∑ i ∈ range p.k, p.correction j i ≤ g) :
    (j:ℝ) * (∑ i ∈ p.bad, ((p.R i).card:ℝ)) ≤
      (j+2:ℝ)*waste (range p.k) p.R +
      (2^(j+1) - j - 2:ℝ)*(p.V p.k).card + g +
      (j+2:ℝ)*(∑ i ∈ range p.k, f i) := by
  have he := sum_le_sum (s := range p.k) fun i hi => p.charge hv (mem_range.mp hi) hj
    (hf i (mem_range.mp hi)) (ht i (mem_range.mp hi))
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,←mul_sum,←mul_sum,←mul_sum,p.sum_miss] at he
  rw [p.waste_formula hv]
  linarith only [he,hg,p.total_drop j]

#print axioms charge
#print axioms total_charge
end Erdos688.Forecast.Play
