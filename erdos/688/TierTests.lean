import TierLegal

/-!
# Dos aplicaciones al mismo libro de pesos

Para las filas se acota el crecimiento de v. Para cada nivel se acota
la diferencia de incrementos de w entre verdades y propuestas fallidas.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal Tier

variable (d : Menu) (p : Play) {J j i : ℕ} {T : Pool}

noncomputable def tierLog (X : Pool) := Real.log (2*(X.card:ℝ)^2)

theorem fee_scale (δ C D m t : ℝ) :
    fee δ C (D*m) (D*t) = D * fee δ C m t := by
  unfold fee
  ring

theorem weighted_total (i J : ℕ) (T : Pool) :
    ∑ l ∈ range i, p.points (v J) l (T ∩ p.B l) ≤ 2^J * (T.card:ℝ) := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (p.B_total i T) (by positivity))
  rw [mul_sum]
  exact sum_le_sum fun l _ => p.points_cap _ _ (v_le J)

theorem change_total (j : ℕ) :
    ∑ l ∈ range p.k, p.points (change j) l (p.B l) ≤ 2^j * (p.X.card:ℝ) := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (p.B_total p.k p.X) (by positivity))
  rw [mul_sum]
  refine sum_le_sum fun l _ => ?_
  have he := ((p.sub_B l).trans inter_subset_left).trans (p.V_sub l)
  rw [inter_eq_right.mpr he]
  exact p.points_cap _ _ (change_cap j)

theorem weighted_row (h : d.Legal p) (hj : 1 ≤ J) (hn : J ≤ p.X.card)
    (hc : (d.tiered p.X p.k J p).Chooses p) (hi : i < p.k) (ht : T ∈ d.options i) :
    ∑ l ∈ range i, (p.points (v J) l (T ∩ p.A l) - p.points (v J) l (T ∩ p.B l)) ≤
      2^J * fee d.δ (tierLog p.X) (d.m i) (d.r i) := by
  let b := d.tiered p.X p.k J p
  have hr : (i,T) ∈ b.tests :=
    mem_union_left _ ((d.cell_iff _ _).mpr ⟨hi,ht⟩)
  have he : ∑ l ∈ range (b.stop (i,T)), b.value (i,T) l (p.B l) ≤ 2^J * d.r i := by
    simp only [b,tiered,hi,↓reduceIte,min_eq_right hi.le]
    exact (weighted_total p i J T).trans
      (mul_le_mul_of_nonneg_left (h.data.cap i hi _ ht) (by positivity))
  have hg := b.gain_le p (d.ok p h) (d.tiered_admissible p h hj) hc
    (d.tiered_funded p h hj hn) hr (mul_nonneg (by positivity) (h.data.width _ hi)) he
  simpa only [b,Book.gain,Book.rate,tiered,min_eq_right hi.le,hi,not_le.mpr hi,
    ↓reduceIte,tierLog,fee_scale] using hg

theorem weighted_cell (h : d.Legal p) (hj : 1 ≤ J) (hn : J ≤ p.X.card)
    (hc : (d.tiered p.X p.k J p).Chooses p) (hi : i < p.k) (ht : T ∈ d.options i) :
    p.points (v J) i (p.V i ∩ T) ≤ T.card + 2^J * fee d.δ (tierLog p.X) (d.m i) (d.r i) := by
  have he := (sum_le_sum (s := range i) fun l hl =>
    p.points_gain (d.ok p h) ((mem_range.mp hl).trans hi) T J).trans
      (d.weighted_row p h hj hn hc hi ht)
  rw [sum_range_sub (fun l => p.points (v J) l (T ∩ p.V l)),
    p.V_zero,inter_eq_left.mpr (h.data.sub _ hi T ht),p.points_zero,v_zero,mul_one] at he
  rw [inter_comm,add_comm]
  exact sub_le_iff_le_add.mp he

theorem weighted_global (h : d.Legal p) (hj : 1 ≤ j) (hl : j ≤ J) (hn : J ≤ p.X.card)
    (hc : (d.tiered p.X p.k J p).Chooses p) :
    ∑ i ∈ range p.k, (p.points (change j) i (p.B i) - p.points (change j) i (p.A i)) ≤
      2^j * fee d.δ (tierLog p.X) d.peak p.X.card := by
  let b := d.tiered p.X p.k J p
  have hr : (p.k+j,p.X) ∈ b.tests :=
    mem_union_right _ (mem_image.mpr ⟨j,mem_Icc.mpr ⟨hj,hl⟩,rfl⟩)
  have hx : p.k ≤ p.k+j := Nat.le_add_right _ _
  have he : ∑ i ∈ range (b.stop (p.k+j,p.X)), b.value (p.k+j,p.X) i (p.B i) ≤
      2^j * (p.X.card:ℝ) := by
    simpa only [b,tiered,not_lt.mpr hx,↓reduceIte,min_eq_left hx,Nat.add_sub_cancel_left]
      using change_total p j
  have hg := b.gain_le p (d.ok p h) (d.tiered_admissible p h (hj.trans hl)) hc
    (d.tiered_funded p h (hj.trans hl) hn) hr (by positivity) he
  simpa only [b,Book.gain,Book.rate,tiered,min_eq_left hx,hx,not_lt.mpr hx,
    ↓reduceIte,Nat.add_sub_cancel_left,neg_sub_neg,tierLog,fee_scale] using hg

#print axioms weighted_cell
#print axioms weighted_global
end Erdos688.Forecast.Menu
