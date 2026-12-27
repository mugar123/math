import CyclePaint

/-!
# Coste de dos posiciones en conflicto

La cantidad común es la traza del producto de la diagonal de B²
y de la potencia restante. Se cuentan colores y símbolos por separado.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]

noncomputable def fee (B : Mat V) (m : ℕ) :=
  ((diagonal fun i => (B^2) i i) * B^m).trace

variable {B : Mat V} {L : V → Finset ℕ} {c : V → V → ℕ} {S : Finset ℕ}

theorem fee_eq (B : Mat V) (m : ℕ) :
    fee B m = ∑ i, (B^2) i i * (B^m) i i := by
  simp [fee,trace,diag_apply,diagonal_mul]

theorem fee_nonneg (hB : NonnegEntries B) (m : ℕ) : 0 ≤ fee B m := by
  rw [fee_eq]
  exact sum_nonneg fun i _ => mul_nonneg (hB.pow _ i i) (hB.pow _ i i)

theorem fee_le (hB : NonnegEntries B) (m : ℕ) {u : ℝ} (hd : ∀ i, (B^2) i i ≤ u) :
    fee B m ≤ u * (B^m).trace := by
  simp only [fee_eq,trace,diag_apply,Finset.mul_sum]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hd i) (hB.pow _ i i)

theorem Paint.edge_total (h : Paint B L c S) (m : ℕ) :
    ∑ t ∈ S, ins B (edgePart B c t) 0 m = fee B m := by
  simp only [ins,pow_zero,Matrix.mul_one]
  rw [← trace_sum, ← Finset.sum_mul, h.sum_edge]
  rfl

theorem Paint.symbol_total (h : Paint B L c S) (m : ℕ) :
    ∑ t ∈ S, ins B (symbol L t) 2 m = 2 * fee B m := by
  simp only [ins]
  rw [← trace_sum,← Finset.sum_mul,h.sum_symbol,Matrix.smul_mul,trace_smul,smul_eq_mul]
  rfl

theorem Paint.edge_conflict (h : Paint B L c S) {a b : ℕ} (he : Even (a+b)) :
    ∑ t ∈ S, ins B (edgePart B c t) a b ≤ fee B (a+b) := by
  rw [← h.edge_total]
  exact sum_le_sum fun t _ => ins_interpolate (r:=0) h.sym (h.edge_sym t)
    (Nat.zero_le _) (Nat.zero_le _) he

theorem Paint.symbol_conflict (h : Paint B L c S) {a b : ℕ} (he : Even (a+b)) :
    ∑ t ∈ S, ins B (symbol L t) (a+1) (b+1) ≤ 2 * fee B (a+b) := by
  have hn : 0 ≤ 2 * fee B (a+b) := mul_nonneg (by norm_num) (fee_nonneg h.nn _)
  by_cases ha : a = 0
  · refine le_trans (le_of_eq ?_) hn
    apply sum_eq_zero
    intro t _
    rw [ha,zero_add,ins,pow_one,h.symbol_zero,zero_mul,trace_zero]
  by_cases hb : b = 0
  · refine le_trans (le_of_eq ?_) hn
    apply sum_eq_zero
    intro t _
    rw [hb,zero_add,ins_comm,ins,pow_one,h.symbol_zero,zero_mul,trace_zero]
  rw [← h.symbol_total]
  apply sum_le_sum
  intro t _
  have hev : Even (a+1+(b+1)) := by
    obtain ⟨j,hj⟩ := he
    exact ⟨j+1,by omega⟩
  have hh := ins_interpolate (r:=1) h.sym (symbol_sym L t)
    (show 2*1 ≤ a+1 by omega) (show 2*1 ≤ b+1 by omega) hev
  rw [show a+1+(b+1)-2*1 = a+b by omega] at hh
  exact hh

#print axioms fee_eq
#print axioms fee_nonneg
#print axioms fee_le
#print axioms Paint.edge_total
#print axioms Paint.symbol_total
#print axioms Paint.edge_conflict
#print axioms Paint.symbol_conflict
end Erdos688.Cycle
