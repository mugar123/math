import CycleFind
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
# Adyacencia normalizada

Con grado mínimo positivo, la raíz del grado es un vector fijo no
nulo. Cauchy por filas da la cota inferior de todos los momentos.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]

theorem moment_one {B : Mat V} (hs : Bᵀ = B) {z : V → ℝ}
    (hz : 0 < ∑ i, (z i)^2) (he : B *ᵥ z = z) (k : ℕ) :
    1 ≤ moment B k := by
  have hp : (B^k) *ᵥ z = z := by
    induction k with
    | zero => rw [pow_zero, one_mulVec]
    | succ k ih => rw [pow_succ', ← mulVec_mulVec, ih, he]
  have hsq : moment B k = ∑ i, ∑ j, ((B^k) i j)^2 := by
    rw [moment_gram hs, trace_mul_comm]
    simp only [trace, diag_apply, Matrix.mul_apply, transpose_apply, sq]
  apply le_of_mul_le_mul_right _ hz
  rw [hsq, one_mul, sum_mul]
  refine sum_le_sum fun i _ => ?_
  have hi : ∑ j, (B^k) i j * z j = z i := congrFun hp i
  have hc := sum_mul_sq_le_sq_mul_sq univ (fun j => (B^k) i j) z
  rw [hi] at hc
  exact hc

noncomputable def deg (R : V → Finset V) (i : V) : ℝ := (R i).card
noncomputable def rootD (R : V → Finset V) (i : V) : ℝ := √(deg R i)
noncomputable def adj (R : V → Finset V) : Mat V :=
  Matrix.of fun i j => if j ∈ R i then (rootD R i)⁻¹ * (rootD R j)⁻¹ else 0

variable {R : V → Finset V} {d : ℝ}

omit [Fintype V] in
theorem adj_sym (hs : ∀ i j, j ∈ R i ↔ i ∈ R j) : (adj R)ᵀ = adj R := by
  ext i j
  simp only [transpose_apply,adj,of_apply,hs i j,mul_comm (rootD R i)⁻¹]

omit [Fintype V] in
theorem adj_nn (R : V → Finset V) : NonnegEntries (adj R) := by
  intro i j
  simp only [adj,of_apply,rootD]
  split
  · exact mul_nonneg (inv_nonneg.mpr (Real.sqrt_nonneg _))
      (inv_nonneg.mpr (Real.sqrt_nonneg _))
  · exact le_rfl

omit [Fintype V] in
theorem adj_mem {i j : V} (h : adj R i j ≠ 0) : j ∈ R i := by
  by_contra hn
  exact h (by simp [adj,hn])

theorem adj_fixed (hp : ∀ i, 0 < deg R i) : adj R *ᵥ rootD R = rootD R := by
  funext i
  change ∑ j, adj R i j * rootD R j = rootD R i
  have hr : ∀ j, 0 < rootD R j := fun j => Real.sqrt_pos.mpr (hp j)
  calc
    _ = ∑ j ∈ R i, adj R i j * rootD R j := by
      symm
      exact sum_subset (subset_univ _) fun j _ hj => by simp [adj,hj]
    _ = ∑ _j ∈ R i, (rootD R i)⁻¹ := by
      refine sum_congr rfl fun j hj => ?_
      simp only [adj,of_apply,ite_eq_left hj,mul_assoc,inv_mul_cancel₀ (hr j).ne',mul_one]
    _ = rootD R i := by
      rw [sum_const,nsmul_eq_mul]
      change deg R i * (rootD R i)⁻¹ = _
      have h : (rootD R i)^2 = deg R i := Real.sq_sqrt (hp i).le
      rw [← h,sq,mul_assoc,mul_inv_cancel₀ (hr i).ne',mul_one]

theorem adj_diag (hs : ∀ i j, j ∈ R i ↔ i ∈ R j)
    (hd : 0 < d) (hg : ∀ i, d ≤ deg R i) (i : V) : (adj R ^ 2) i i ≤ d⁻¹ := by
  have hp : ∀ j, 0 < deg R j := fun j => hd.trans_le (hg j)
  have he : ∀ j, (rootD R j)^2 = deg R j := fun j => Real.sq_sqrt (hp j).le
  rw [sq,Matrix.mul_apply]
  calc
    _ = ∑ j ∈ R i, adj R i j * adj R j i := by
      symm
      exact sum_subset (subset_univ _) fun j _ hj => by simp [adj,hj]
    _ ≤ ∑ _j ∈ R i, (deg R i)⁻¹ * d⁻¹ := by
      refine sum_le_sum fun j hj => ?_
      have hr : adj R j i = adj R i j := congrArg (fun M => M i j) (adj_sym hs)
      rw [hr, ← sq, adj, of_apply, ite_eq_left hj, mul_pow, inv_pow, inv_pow, he i, he j]
      exact mul_le_mul_of_nonneg_left ((inv_le_inv₀ (hp j) hd).mpr (hg j))
        (inv_nonneg.mpr (hp i).le)
    _ = d⁻¹ := by
      rw [sum_const,nsmul_eq_mul]
      change deg R i * ((deg R i)⁻¹ * d⁻¹) = _
      rw [← mul_assoc, mul_inv_cancel₀ (hp i).ne',one_mul]

theorem adj_moment [Nonempty V] (hs : ∀ i j, j ∈ R i ↔ i ∈ R j)
    (hp : ∀ i, 0 < deg R i) (k : ℕ) : 1 ≤ moment (adj R) k := by
  refine moment_one (adj_sym hs) ?_ (adj_fixed hp) k
  exact sum_pos (fun i _ => pow_pos (Real.sqrt_pos.mpr (hp i)) 2) univ_nonempty

#print axioms moment_one
#print axioms adj_sym
#print axioms adj_nn
#print axioms adj_mem
#print axioms adj_fixed
#print axioms adj_diag
#print axioms adj_moment
end Erdos688.Cycle
