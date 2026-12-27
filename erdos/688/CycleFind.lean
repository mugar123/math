import CycleBill

/-!
# Un ciclo sin repeticiones por la traza normalizada

Se usa la cota sencilla de tres veces el cuadrado de la longitud.
Para el argumento asintótico basta cualquier constante fija.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]
variable {m : ℕ} [NeZero m] {B : Mat V} {L : V → Finset ℕ}
    {c : V → V → ℕ} {S : Finset ℕ}

theorem Paint.due (h : Paint B L c S) (z : Fin m → V) (hb : ¬Clean B L c z) :
    lap (fun _ => B) z ≤ ∑ i, ∑ j, charge B L c S z i j := by
  by_contra! hbad
  have hn : 0 ≤ ∑ i, ∑ j, charge B L c S z i j :=
    sum_nonneg fun i _ => sum_nonneg fun j _ => h.charge_nn z i j
  apply hb
  constructor
  · intro i he
    have hh : lap (fun _ => B) z = 0 := prod_eq_zero (mem_univ i) he
    exact (ne_of_gt (hn.trans_lt hbad)) hh
  intro i j hij
  have hp : charge B L c S z i j < lap (fun _ => B) z := by
    refine lt_of_le_of_lt ?_ hbad
    refine le_trans (single_le_sum (f:=charge B L c S z i)
      (fun r _ => h.charge_nn z i r) (mem_univ j)) ?_
    exact single_le_sum (f:=fun a => ∑ b, charge B L c S z a b)
      (fun a _ => sum_nonneg fun b _ => h.charge_nn z a b) (mem_univ i)
  exact ⟨by by_contra hn'; exact hp.not_ge (h.pay_symbol z hij hn'),
    fun he => hp.not_ge (h.pay_edge z hij he)⟩

theorem Paint.no_clean (h : Paint B L c S) (he : Even m)
    (hn : ∀ z : Fin m → V, ¬Clean B L c z) :
    (B^m).trace ≤ 3 * (m:ℝ)^2 * fee B (m-2) := by
  rw [← lap_power]
  refine le_trans (sum_le_sum fun z _ => h.due z (hn z)) ?_
  have eq : ∑ z : Fin m → V, ∑ i, ∑ j, charge B L c S z i j =
      ∑ i, ∑ j, ∑ z : Fin m → V, charge B L c S z i j := by
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_comm
  rw [eq]
  calc
    _ ≤ ∑ _ : Fin m, ∑ _ : Fin m, 3 * fee B (m-2) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => h.charge_le he i j
    _ = _ := by simp; ring

theorem Paint.exists_clean (h : Paint B L c S) (k : ℕ)
    {r u : ℝ} (hr : 0 < r) (hu : 0 ≤ u) (hdiag : ∀ i, (B^2) i i ≤ u)
    (hsize : (Fintype.card V : ℝ) ≤ r^(k+1))
    (ht : 1 ≤ moment B (k+1))
    (hcost : 3*((2*(k+1) : ℕ):ℝ)^2*u*r < 1) :
    ∃ z : Fin (2*(k+1)) → V, Clean B L c z := by
  by_contra! hn
  have hbad := h.no_clean (even_two_mul _) hn
  rw [show 2*(k+1)-2=2*k by omega] at hbad
  have hfee : fee B (2*k) ≤ u * (r*moment B (k+1)) :=
    (fee_le h.nn (2*k) hdiag).trans
      (mul_le_mul_of_nonneg_left (moment_ratio h.sym k hr hsize ht) hu)
  have hc : 0 ≤ 3*((2*(k+1) : ℕ):ℝ)^2 := mul_nonneg (by norm_num) (sq_nonneg _)
  have hle := hbad.trans (mul_le_mul_of_nonneg_left hfee hc)
  have hpos : 0 < moment B (k+1) := lt_of_lt_of_le zero_lt_one ht
  have hlt := mul_lt_mul_of_pos_right hcost hpos
  rw [one_mul,mul_assoc,mul_assoc] at hlt
  exact hlt.not_ge hle

omit [Fintype V] [DecidableEq V] in
theorem Clean.separated {z : Fin m → V} (h : Clean B L c z)
    {i j : Fin m} (hne : i ≠ j) : Disjoint (L (z i)) (L (z j)) ∧
      c (z i) (z (i+1)) ≠ c (z j) (z (j+1)) := by
  rcases lt_or_gt_of_ne hne with hl | hr
  · exact h.2 i j hl
  obtain ⟨hs,hc⟩ := h.2 j i hr
  exact ⟨hs.symm,hc.symm⟩

omit [Fintype V] [DecidableEq V] in
theorem Clean.injective {z : Fin m → V} (h : Clean B L c z)
    (hp : Paint B L c S) : Function.Injective z := by
  intro i j heq
  by_contra hne
  have hs := (h.separated hne).1
  obtain ⟨a,ha⟩ := card_pos.mp (show 0 < (L (z i)).card by rw [hp.size]; decide)
  rw [← heq] at hs
  exact disjoint_left.mp hs ha ha

#print axioms Paint.due
#print axioms Paint.no_clean
#print axioms Paint.exists_clean
#print axioms Clean.separated
#print axioms Clean.injective
end Erdos688.Cycle
