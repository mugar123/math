import CycleMark

/-!
# Cota del peso de los conflictos en cada par de posiciones

Solo se cuentan pares en orden estrictamente creciente. El factor
numérico que se usará finalmente es una cota por exceso, suficiente
cuando el grado supera la potencia requerida con margen.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]
variable {m : ℕ} [NeZero m] {B : Mat V} {L : V → Finset ℕ}
    {c : V → V → ℕ} {S : Finset ℕ}

noncomputable def charge (B : Mat V) (L : V → Finset ℕ)
    (c : V → V → ℕ) (S : Finset ℕ) (z : Fin m → V) (i j : Fin m) :=
  if i < j then
    (∑ t ∈ S, lap (marks B (edgePart B c t) i j) z) +
    ∑ t ∈ S, lap (marks B (symbol L t * B) i j) z
  else 0

def Clean (B : Mat V) (L : V → Finset ℕ) (c : V → V → ℕ) (z : Fin m → V) : Prop :=
  (∀ i, B (z i) (z (i+1)) ≠ 0) ∧
  ∀ i j : Fin m, i < j → Disjoint (L (z i)) (L (z j)) ∧ c (z i) (z (i+1)) ≠ c (z j) (z (j+1))

omit [Fintype V] [DecidableEq V] in
theorem marks_nn {M : Mat V} (hB : NonnegEntries B) (hM : NonnegEntries M)
    (i j : Fin m) (z : Fin m → V) : 0 ≤ lap (marks B M i j) z := by
  apply lap_nonneg
  intro k
  unfold marks mark
  split
  · exact hM
  · exact hB

omit [Fintype V] [DecidableEq V] in
theorem marks_eq {M : Mat V} {i j : Fin m} {z : Fin m → V}
    (hi : M (z i) (z (i+1)) = B (z i) (z (i+1)))
    (hj : M (z j) (z (j+1)) = B (z j) (z (j+1))) :
    lap (marks B M i j) z = lap (fun _ => B) z := by
  apply prod_congr rfl
  intro k _
  unfold marks mark
  split
  · next h =>
      rcases h with h | h
      · exact Fin.ext h ▸ hi
      · exact Fin.ext h ▸ hj
  · rfl

theorem Paint.charge_nn (h : Paint B L c S) (z : Fin m → V) (i j : Fin m) :
    0 ≤ charge B L c S z i j := by
  unfold charge
  split
  · exact add_nonneg
      (sum_nonneg fun t _ => marks_nn h.nn (h.edge_nn t) i j z)
      (sum_nonneg fun t _ => marks_nn h.nn ((symbol_nn L t).mul h.nn) i j z)
  · exact le_rfl

theorem Paint.charge_le (h : Paint B L c S) (he : Even m) (i j : Fin m) :
    ∑ z, charge B L c S z i j ≤ 3 * fee B (m-2) := by
  by_cases hij : i < j
  · simp only [charge,ite_eq_left hij,Finset.sum_add_distrib]
    let a := j.val-i.val-1
    let b := m-j.val-1+i.val
    have eq : a+b = m-2 := by dsimp [a,b]; omega
    have hev : Even (a+b) := by
      obtain ⟨t,ht⟩ := he
      exact ⟨t-1,by omega⟩
    rw [sum_comm (s:=univ) (t:=S)]
    simp only [lap_marks _ _ hij]
    rw [sum_comm (s:=univ) (t:=S)]
    simp only [lap_marks_symbol _ _ hij]
    rw [← eq,show (3:ℝ)=1+2 by norm_num,add_mul,one_mul]
    exact add_le_add (h.edge_conflict hev) (h.symbol_conflict hev)
  · simp only [charge,ite_eq_right hij,Finset.sum_const_zero]
    exact mul_nonneg (by norm_num) (fee_nonneg h.nn _)

theorem Paint.pay_edge (h : Paint B L c S) (z : Fin m → V) {i j : Fin m} (hij : i < j)
    (he : c (z i) (z (i+1)) = c (z j) (z (j+1))) :
    lap (fun _ => B) z ≤ charge B L c S z i j := by
  rw [charge,ite_eq_left hij]
  refine le_add_of_le_of_nonneg ?_ (sum_nonneg fun t _ =>
    marks_nn h.nn ((symbol_nn L t).mul h.nn) i j z)
  let t := c (z j) (z (j+1))
  have hi : edgePart B c t (z i) (z (i+1)) = B (z i) (z (i+1)) := by
    simp [edgePart,t,he]
  have hj : edgePart B c t (z j) (z (j+1)) = B (z j) (z (j+1)) := by simp [edgePart,t]
  rw [← marks_eq hi hj]
  exact single_le_sum (f:=fun a => lap (marks B (edgePart B c a) i j) z)
    (fun a _ => marks_nn h.nn (h.edge_nn a) i j z) (h.colors _ _)

theorem Paint.pay_symbol (h : Paint B L c S) (z : Fin m → V) {i j : Fin m} (hij : i < j)
    (he : ¬Disjoint (L (z i)) (L (z j))) :
    lap (fun _ => B) z ≤ charge B L c S z i j := by
  rw [charge,ite_eq_left hij]
  refine le_add_of_nonneg_of_le (sum_nonneg fun t _ => marks_nn h.nn (h.edge_nn t) i j z) ?_
  obtain ⟨t,h₁,h₂⟩ := not_disjoint_iff.mp he
  have hi : (symbol L t * B) (z i) (z (i+1)) = B (z i) (z (i+1)) := by
    simp [symbol,diagonal_mul,h₁]
  have hj : (symbol L t * B) (z j) (z (j+1)) = B (z j) (z (j+1)) := by
    simp [symbol,diagonal_mul,h₂]
  rw [← marks_eq hi hj]
  exact single_le_sum (f:=fun a => lap (marks B (symbol L a * B) i j) z)
    (fun a _ => marks_nn h.nn ((symbol_nn L a).mul h.nn) i j z) (h.labels _ h₁)

#print axioms marks_nn
#print axioms marks_eq
#print axioms Paint.charge_nn
#print axioms Paint.charge_le
#print axioms Paint.pay_edge
#print axioms Paint.pay_symbol
end Erdos688.Cycle
