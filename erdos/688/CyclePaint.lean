import CycleMoment

/-!
# Etiquetas de vértices y colores de aristas

Suponemos que una etiqueta nunca aparece en dos vecinos de un mismo
vértice y que tampoco se comparte a lo largo de una arista. El cuadrado
de la matriz de cada color es diagonal. Lo mismo ocurre al comprimir el
cuadrado de la adyacencia a los vértices que llevan una etiqueta dada.
-/
namespace Erdos688.Cycle
open Matrix Finset
variable {V : Type} [Fintype V] [DecidableEq V]

def NonnegEntries (B : Mat V) : Prop := ∀ i j, 0 ≤ B i j

omit [DecidableEq V] in
theorem NonnegEntries.mul {B M : Mat V} (h : NonnegEntries B) (h' : NonnegEntries M) :
    NonnegEntries (B * M) := by
  intro i j
  rw [Matrix.mul_apply]
  exact sum_nonneg fun k _ => mul_nonneg (h i k) (h' k j)

theorem NonnegEntries.pow {B : Mat V} (h : NonnegEntries B) (m : ℕ) :
    NonnegEntries (B^m) := by
  induction m with
  | zero =>
    intro i j
    rw [pow_zero, Matrix.one_apply]
    split <;> norm_num
  | succ m ih => rw [pow_succ]; exact ih.mul h

/-- Hipótesis locales. La paleta es un conjunto finito de códigos y
puede contener los mismos números para aristas y para símbolos. -/
structure Paint (B : Mat V) (L : V → Finset ℕ) (c : V → V → ℕ) (S : Finset ℕ) : Prop where
  sym : Bᵀ = B
  nn : NonnegEntries B
  size : ∀ i, (L i).card = 2
  labels : ∀ i, L i ⊆ S
  colors : ∀ i j, c i j ∈ S
  rev : ∀ i j, c i j = c j i
  neighbors : ∀ i j, B i j ≠ 0 → Disjoint (L i) (L j)
  separate : ∀ i j k, B i k ≠ 0 → B k j ≠ 0 → i ≠ j → Disjoint (L i) (L j)
  proper : ∀ i j k, B i k ≠ 0 → B k j ≠ 0 → c i k = c k j → i = j

noncomputable def edgePart (B : Mat V) (c : V → V → ℕ) (t : ℕ) : Mat V :=
  Matrix.of fun i j => if c i j = t then B i j else 0

noncomputable def symbol (L : V → Finset ℕ) (t : ℕ) : Mat V :=
  Matrix.diagonal fun i => if t ∈ L i then 1 else 0

variable {B : Mat V} {L : V → Finset ℕ} {c : V → V → ℕ} {S : Finset ℕ}

omit [Fintype V] [DecidableEq V] in
theorem Paint.edge_sym (h : Paint B L c S) (t : ℕ) : (edgePart B c t)ᵀ = edgePart B c t := by
  ext i j
  have he : B j i = B i j := congrArg (fun M => M i j) h.sym
  simp [edgePart,h.rev j i,he]

omit [Fintype V] in
theorem symbol_sym (L : V → Finset ℕ) (t : ℕ) : (symbol L t)ᵀ = symbol L t :=
  diagonal_transpose _

omit [Fintype V] [DecidableEq V] in
theorem Paint.edge_nn (h : Paint B L c S) (t : ℕ) : NonnegEntries (edgePart B c t) := by
  intro i j
  simp only [edgePart,of_apply]
  split
  · exact h.nn i j
  · exact le_rfl

omit [Fintype V] in
theorem symbol_nn (L : V → Finset ℕ) (t : ℕ) : NonnegEntries (symbol L t) := by
  intro i j
  simp only [symbol, diagonal_apply]
  split_ifs <;> norm_num

omit [DecidableEq V] in
theorem Paint.edge_off (h : Paint B L c S) (t : ℕ) {i j : V} (hij : i ≠ j) :
    (edgePart B c t * edgePart B c t) i j = 0 := by
  rw [Matrix.mul_apply]
  apply sum_eq_zero
  intro k _
  by_cases hi : B i k = 0
  · simp [edgePart,hi]
  by_cases hj : B k j = 0
  · simp [edgePart,hj]
  have hne : c i k ≠ c k j := fun eq => hij (h.proper i j k hi hj eq)
  simp only [edgePart,of_apply]
  split_ifs with h₁ h₂ <;> first | exact (hne (h₁.trans h₂.symm)).elim | simp

theorem Paint.sum_edge (h : Paint B L c S) :
    ∑ t ∈ S, edgePart B c t * edgePart B c t =
      diagonal (fun i => (B^2) i i) := by
  ext i j
  rw [Matrix.sum_apply]
  by_cases hij : i = j
  · subst j
    rw [diagonal_apply_eq,pow_two,Matrix.mul_apply]
    simp only [Matrix.mul_apply]
    rw [sum_comm]
    apply sum_congr rfl
    intro k _
    rw [sum_eq_single_of_mem (c i k) (h.colors i k)]
    · simp [edgePart,h.rev k i]
    · intro t _ hne
      simp [edgePart,Ne.symm hne]
  · rw [diagonal_apply_ne _ hij]
    exact sum_eq_zero fun t _ => h.edge_off t hij

theorem Paint.symbol_zero (h : Paint B L c S) (t : ℕ) :
    symbol L t * B * symbol L t = 0 := by
  ext i j
  simp only [symbol, mul_diagonal, diagonal_mul, Matrix.zero_apply]
  by_cases hb : B i j = 0
  · simp [hb]
  by_cases hi : t ∈ L i
  · have hj := disjoint_left.mp (h.neighbors i j hb) hi
    simp [hj]
  · simp [hi]

theorem Paint.symbol_off (h : Paint B L c S) (t : ℕ) {i j : V} (hij : i ≠ j) :
    (symbol L t * B^2 * symbol L t) i j = 0 := by
  simp only [symbol,mul_diagonal,diagonal_mul]
  by_cases hi : t ∈ L i
  · by_cases hj : t ∈ L j
    · simp only [ite_eq_left hi,ite_eq_left hj,one_mul,mul_one,pow_two,Matrix.mul_apply]
      apply sum_eq_zero
      intro k _
      by_contra hb
      obtain ⟨hl,hr⟩ := mul_ne_zero_iff.mp hb
      exact disjoint_left.mp (h.separate i j k hl hr hij) hi hj
    · simp [hj]
  · simp [hi]

theorem Paint.sum_symbol (h : Paint B L c S) :
    ∑ t ∈ S, symbol L t * B^2 * symbol L t =
      (2 : ℝ) • diagonal (fun i => (B^2) i i) := by
  ext i j
  rw [Matrix.sum_apply,Matrix.smul_apply]
  by_cases hij : i = j
  · subst j
    rw [diagonal_apply_eq,smul_eq_mul]
    rw [← sum_subset (h.labels i)]
    · simp [symbol, mul_diagonal, diagonal_mul, h.size]
    · intro t _ ht
      simp [symbol,mul_diagonal,diagonal_mul,ht]
  · rw [diagonal_apply_ne _ hij,smul_zero]
    exact sum_eq_zero fun t _ => h.symbol_off t hij

#print axioms NonnegEntries.mul
#print axioms NonnegEntries.pow
#print axioms Paint.edge_sym
#print axioms symbol_sym
#print axioms Paint.edge_nn
#print axioms symbol_nn
#print axioms Paint.edge_off
#print axioms Paint.sum_edge
#print axioms Paint.symbol_zero
#print axioms Paint.symbol_off
#print axioms Paint.sum_symbol
end Erdos688.Cycle
