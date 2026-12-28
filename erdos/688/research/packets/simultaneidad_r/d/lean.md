# B-383 · Comprobación aislada de la dispersión de dos saltos

[D, §§1–3](informe.md). Para los núcleos del segundo salto, el primer lema suma las coincidencias sobre la diagonal y entre puntos intermedios distintos. El segundo absorbe el coste de la diagonal cuando hay bastantes puntos intermedios. El tercero suma las normas de los mensajes. El producto escalar que se supone en el primero se justifica en el informe por las intersecciones de progresiones. Las estimaciones de Fourier y la transferencia a (D4) quedan en la parte escrita.

Desde la raíz compilada, [el verificador](verificar_lean.py) extrae el bloque, lo compila con Lean 4.36.0 y reproduce los teoremas y sus axiomas. Véase [el registro](lean.log).

~~~lean
import OverlapSync

namespace Erdos688.TwoJumps
open Finset
noncomputable section

theorem jump_collision {α β : Type*} (I : Finset α) (J : Finset β)
    (f : β → α → ℝ) (b : ℝ)
    (diag : ∀ j ∈ J, (∑ i ∈ I, f j i * f j i) ≤ b)
    (off : ∀ j ∈ J, ∀ k ∈ J, j ≠ k →
        (∑ i ∈ I, f j i * f k i) ≤ b^2) :
    (∑ i ∈ I, (∑ j ∈ J, f j i)^2) ≤
      (J.card:ℝ) * ((J.card:ℝ) * b^2 + b) := by
  classical
  calc
    _ = ∑ j ∈ J, ∑ k ∈ J, ∑ i ∈ I, f j i * f k i := by
      simp_rw [sq, sum_mul, mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_comm
    _ ≤ ∑ j ∈ J, ∑ k ∈ J, (b^2 + if j = k then b else 0) := by
      refine sum_le_sum fun j hj => sum_le_sum fun k hk => ?_
      by_cases e : j = k
      · subst k
        simp only [ite_true]
        exact le_trans (diag j hj) (le_add_of_nonneg_left (sq_nonneg _))
      · simpa [e] using off j hj k hk e
    _ = _ := by
      simp [sum_add_distrib, sum_ite_eq, nsmul_eq_mul, mul_add]

theorem absorb_diagonal (m b : ℝ) (hb : 1 ≤ m*b) :
    m * (m*b^2 + b) ≤ 2*m^2*b^2 := by
  have hn := mul_nonneg (show 0 ≤ m*b by linarith) (sub_nonneg.mpr hb)
  nlinarith only [hn]

theorem sum_messages {α : Type*} (S : Finset α) (g : α → ℝ) :
    (∑ a ∈ S, g a)^2 ≤ (S.card:ℝ) * ∑ a ∈ S, (g a)^2 := by
  have h : (∑ a ∈ S, g a)^2 ≤
      (∑ _a ∈ S, (1:ℝ)) * (∑ a ∈ S, (g a)^2) := by
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul S (r := g) (f := fun _ => 1)
      (g := fun a => (g a)^2) (fun _ _ => by norm_num) (fun _ _ => sq_nonneg _) ?_
    intro a _
    rw [one_mul]
  simpa using h

#print axioms jump_collision
#print axioms absorb_diagonal
#print axioms sum_messages
end
end Erdos688.TwoJumps
~~~
