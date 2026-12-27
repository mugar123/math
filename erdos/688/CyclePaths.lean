import CycleConflict

/-!
# De un producto de matrices al peso de paseos con posiciones numeradas

Los vértices se suman sin restricciones. Un factor nulo elimina cada
paso que no sea una arista del grafo elegido.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]

noncomputable def chain {m : ℕ} (A : Fin (m+1) → Mat V) (x y : V) (z : Fin m → V) :=
  ∏ i : Fin (m+1), A i (Fin.cons (α:=fun _ => V) x z i) (Fin.snoc (α:=fun _ => V) z y i)

noncomputable def lap {m : ℕ} [NeZero m] (A : Fin m → Mat V) (z : Fin m → V) :=
  ∏ i : Fin m, A i (z i) (z (i+1))

omit [DecidableEq V] in
theorem split_paths {m : ℕ} (f : (Fin (m+1) → V) → ℝ) :
    ∑ z, f z = ∑ x, ∑ z, f (Fin.cons (α:=fun _ => V) x z) := by
  rw [← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (m+1) => V)) f,Fintype.sum_prod_type]
  rfl

omit [Fintype V] [DecidableEq V] in
theorem chain_step {m : ℕ} (A : Fin (m+2) → Mat V) (x y u : V) (z : Fin m → V) :
    chain A x y (Fin.cons (α:=fun _ => V) u z) =
      A 0 x u * chain (fun i => A i.succ) u y z := by
  unfold chain
  rw [Fin.prod_univ_succ,← Fin.cons_snoc_eq_snoc_cons]
  simp only [Fin.cons_zero, Fin.cons_succ]

theorem chain_total {m : ℕ} (A : Fin (m+1) → Mat V) (x y : V) :
    ∑ z, chain A x y z = (List.ofFn A).prod x y := by
  induction m generalizing x with
  | zero =>
    rw [Fintype.sum_unique,List.ofFn_succ,List.ofFn_zero, List.prod_cons, List.prod_nil, mul_one]
    simp [chain, Fin.snoc_zero]
  | succ m ih =>
    rw [split_paths,List.ofFn_succ,List.prod_cons,Matrix.mul_apply]
    apply sum_congr rfl
    intro u _
    simp only [chain_step]
    rw [← Finset.mul_sum,ih]

omit [Fintype V] [DecidableEq V] in
theorem lap_eq_chain {m : ℕ} (A : Fin (m+1) → Mat V) (x : V) (z : Fin m → V) :
    lap A (Fin.cons (α:=fun _ => V) x z) = chain A x x z := by
  apply prod_congr rfl
  intro i _
  induction i using Fin.lastCases with
  | last => rw [Fin.last_add_one,Fin.cons_zero,Fin.snoc_last]
  | cast j => rw [Fin.coeSucc_eq_succ, Fin.cons_succ,Fin.snoc_castSucc]

theorem lap_total {m : ℕ} [NeZero m] (A : Fin m → Mat V) :
    ∑ z, lap A z = (List.ofFn A).prod.trace := by
  cases m with
  | zero => exact (NeZero.ne 0 rfl).elim
  | succ m =>
    rw [split_paths]
    simp only [lap_eq_chain, chain_total,trace,diag_apply]

theorem lap_power {m : ℕ} [NeZero m] (B : Mat V) :
    ∑ z, lap (fun _ : Fin m => B) z = (B^m).trace := by
  rw [lap_total,List.ofFn_const,List.prod_replicate]

omit [Fintype V] [DecidableEq V] in
theorem lap_nonneg {m : ℕ} [NeZero m] (A : Fin m → Mat V)
    (h : ∀ i, NonnegEntries (A i)) (z : Fin m → V) : 0 ≤ lap A z :=
  prod_nonneg (fun i _ => h i _ _)

#print axioms split_paths
#print axioms chain_step
#print axioms chain_total
#print axioms lap_eq_chain
#print axioms lap_total
#print axioms lap_power
#print axioms lap_nonneg
end Erdos688.Cycle
