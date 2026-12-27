import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Interpolación de dos inserciones simétricas

Se evita la diagonalización. Separar el paseo en dos mitades lleva
a un producto de matrices para la forma de Frobenius. El cuadrado
de la diferencia controla la posición de las dos inserciones.
-/
namespace Erdos688.Cycle
open Matrix
variable {V : Type} [Fintype V] [DecidableEq V]

abbrev Mat (V : Type) := Matrix V V ℝ

noncomputable def ins (B M : Mat V) (a b : ℕ) : ℝ :=
  (M * B^a * M * B^b).trace

theorem ins_comm (B M : Mat V) (a b : ℕ) : ins B M a b = ins B M b a := by
  unfold ins
  rw [Matrix.mul_assoc (M * B^a), trace_mul_comm, ← Matrix.mul_assoc]

omit [DecidableEq V] in
theorem trace_squares (X : Mat V) : 0 ≤ (Xᵀ * X).trace := by
  apply Finset.sum_nonneg
  intro i _
  rw [diag_apply, Matrix.mul_apply]
  apply Finset.sum_nonneg
  intro j _
  rw [transpose_apply]
  exact mul_self_nonneg _

omit [DecidableEq V] in
theorem trace_mid (X Y : Mat V) :
    2 * (Xᵀ * Y).trace ≤ (Xᵀ * X).trace + (Yᵀ * Y).trace := by
  have h := trace_squares (X-Y)
  have he : (Yᵀ * X).trace = (Xᵀ * Y).trace := by
    rw [← trace_transpose (Yᵀ * X), transpose_mul, transpose_transpose]
  rw [transpose_sub, sub_mul, mul_sub, mul_sub, trace_sub, trace_sub, trace_sub, he] at h
  linarith

theorem ins_frob {B M : Mat V} (hB : Bᵀ = B) (hM : Mᵀ = M) (a b c d : ℕ) :
    ins B M (a+c) (b+d) =
      ((B^a * M * B^b)ᵀ * (B^c * M * B^d)).trace := by
  rw [transpose_mul, transpose_mul, transpose_pow, transpose_pow, hB, hM]
  unfold ins
  rw [Nat.add_comm b d, pow_add, pow_add]
  simp only [Matrix.mul_assoc]
  rw [trace_mul_comm (B^b)]
  simp only [Matrix.mul_assoc]

theorem ins_mid {B M : Mat V} (hB : Bᵀ = B) (hM : Mᵀ = M) (a b c d : ℕ) :
    2 * ins B M (a+c) (b+d) ≤
      ins B M (a+a) (b+b) + ins B M (c+c) (d+d) := by
  rw [ins_frob hB hM a b c d, ins_frob hB hM a b a b, ins_frob hB hM c d c d]
  exact trace_mid _ _

theorem convex_end (f : ℕ → ℕ → ℝ) (hs : ∀ i j, f i j = f j i)
    (hm : ∀ i j, 2*f (i+1) (j+1) ≤ f i (j+2) + f (i+2) j)
    (a b : ℕ) : f a b ≤ f 0 (a+b) := by
  have up : ∀ j i : ℕ, f i (j+1) ≤ f (i+1) j → f (i+1) j ≤ f 0 (i+1+j) := by
    intro j
    induction j with
    | zero =>
      intro i _
      exact (hs (i+1) 0).le
    | succ j ih =>
      intro i hi
      have hh := hm i j
      have h : f (i+1) (j+1) ≤ f (i+2) j := by linarith
      rw [show i+1+(j+1) = i+2+j by omega]
      exact h.trans (ih (i+1) h)
  cases a with
  | zero => simp
  | succ a =>
    cases b with
    | zero => exact (hs _ _).le
    | succ b =>
      by_cases h : f a (b+2) ≤ f (a+1) (b+1)
      · exact up (b+1) a h
      · have h' := (lt_of_not_ge h).le
        refine h'.trans ?_
        rw [hs a (b+2), show a+1+(b+1) = b+1+1+a by omega]
        apply up a (b+1)
        rw [hs (b+1) (a+1), hs (b+1+1) a]
        exact h'

theorem ins_even {B M : Mat V} (hB : Bᵀ = B) (hM : Mᵀ = M) (r i j : ℕ) :
    ins B M (2*(r+i)) (2*(r+j)) ≤ ins B M (2*r) (2*(r+(i+j))) := by
  let f := fun a b => ins B M (2*(r+a)) (2*(r+b))
  have hs : ∀ a b, f a b = f b a := fun _ _ => ins_comm _ _ _ _
  have hm : ∀ a b, 2*f (a+1) (b+1) ≤ f a (b+2) + f (a+2) b := by
    intro a b
    dsimp [f]
    convert ins_mid hB hM (r+a) (r+(b+2)) (r+(a+2)) (r+b) using 2 <;>
      congr 1 <;> omega
  exact convex_end f hs hm i j

theorem ins_interpolate {B M : Mat V} (hB : Bᵀ = B) (hM : Mᵀ = M)
    {r a b : ℕ} (ha : 2*r ≤ a) (hb : 2*r ≤ b) (he : Even (a+b)) :
    ins B M a b ≤ ins B M (2*r) (a+b-2*r) := by
  obtain ⟨s,hs⟩ := he
  let i := a/2-r
  let j := b/2-r
  by_cases h : a % 2 = 0
  · have ea : a = 2*(r+i) := by dsimp [i]; omega
    have eb : b = 2*(r+j) := by dsimp [j]; omega
    rw [show a+b-2*r=2*(r+(i+j)) by omega,ea,eb]
    exact ins_even hB hM r i j
  · have ea : a = (r+i)+(r+(i+1)) := by dsimp [i]; omega
    have eb : b = (r+(j+1))+(r+j) := by dsimp [j]; omega
    have h₁ := ins_even hB hM r i (j+1)
    have h₂ := ins_even hB hM r (i+1) j
    have h₃ := ins_mid hB hM (r+i) (r+(j+1)) (r+(i+1)) (r+j)
    rw [← ea, ← eb, ← two_mul, ← two_mul, ← two_mul, ← two_mul] at h₃
    rw [show 2*(r+(i+(j+1))) = a+b-2*r by omega] at h₁
    rw [show 2*(r+(i+1+j)) = a+b-2*r by omega] at h₂
    linarith

#print axioms convex_end
#print axioms ins_even
#print axioms ins_interpolate
#print axioms ins_comm
#print axioms trace_squares
#print axioms trace_mid
#print axioms ins_frob
#print axioms ins_mid
end Erdos688.Cycle
