module

public import Rainbow.Rectangle

/-!
The graph formulation. At X = Z = Fin n the two predicates below
expand to the cycle and colouring conditions of Formal Conjectures, Problem 810.
The palette can have any finite cardinality here.
-/
@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

variable {X Z : Type}

def Distinct {α : Type} (a b c d : α) : Prop :=
  a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d

/-- Edges are undirected. Values on non-edges play no role.
    No conditions on the diagonals of the four-cycle are imposed. -/
def RainbowC4 (G : SimpleGraph X) (f : X → X → Z) : Prop :=
  (∀ a b, G.Adj a b → f a b = f b a) ∧
  ∀ a b c d, (Distinct a b c d ∧ G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a) →
    Distinct (f a b) (f b c) (f c d) (f d a)

variable (G : SimpleGraph X) {f : X → X → Z}

def adjacency (h : RainbowC4 G f) : Table X Z where
  has := G.Adj
  color := f
  rainbow := by
    intro i j x y hij hxy hix hiy hjx hjy
    have d : Distinct i x j y := ⟨hix.ne, hij, hiy.ne, hjx.ne.symm, hxy, hjy.ne⟩
    have hc := h.2 i x j y ⟨d,hix,hjx.symm,hjy,hiy.symm⟩
    rw [h.1 x j hjx.symm, h.1 y i hiy.symm] at hc
    exact ⟨hc.2.2.1,hc.1,hc.2.1⟩

variable [Fintype X] [Fintype Z]

lemma all_pairs :
    count G.Adj univ univ = 2 * G.edgeSet.ncard := by
  rw [count, univ_product_univ, Set.ncard_eq_toFinset_card']
  exact G.two_mul_card_edgeFinset.symm

/-- Theorem 1 for arbitrary simple graphs. -/
theorem graph_bound {C K : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (large : threshold C K ≤ Fintype.card X) (h : RainbowC4 G f) :
    (∀ S U : Finset X, (count G.Adj S U : ℝ) <
        S.card * (U.card : ℝ) / 2 + 2 * (Fintype.card X : ℝ)^2/K) ∧
    (G.edgeSet.ncard : ℝ) < (1/4 + 1/(K:ℝ)) * (Fintype.card X : ℝ)^2 := by
  have hc := fun S U => (adjacency G h).local_bound S U hC hK pal large
  refine ⟨hc, ?_⟩
  have hn := hc univ univ
  simp only [adjacency, all_pairs, card_univ, Nat.cast_mul, Nat.cast_ofNat,
    div_eq_mul_inv] at hn
  simp only [div_eq_mul_inv]
  linarith only [hn]

/-- The special case with at most n colours on n vertices. -/
theorem erdos810_upper {n K : ℕ} (hK : 1 ≤ K) (hn : threshold 1 K ≤ n)
    (H : SimpleGraph (Fin n)) (col : Fin n → Fin n → Fin n) (h : RainbowC4 H col) :
    (H.edgeSet.ncard : ℝ) < (1/4 + 1/(K:ℝ)) * (n:ℝ)^2 := by
  simpa only [Fintype.card_fin] using
    (graph_bound H (C := 1) le_rfl hK (by simp) (by simpa) h).2

end
end Rainbow

end
