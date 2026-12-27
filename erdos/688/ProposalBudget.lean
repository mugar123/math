import ProposalFirst

/-!
# Un presupuesto conjunto para coincidencias internas y externas

Las incidencias de la segunda familia dentro de la unión de la primera
son redundantes aun si un punto fue cubierto muchas veces por la primera.
La pérdida de la primera se cobra además de todas esas incidencias.
-/
namespace Erdos688.Proposal
open Finset

def outside (U : Pool) (R : Rows) : Rows := fun q => R q \ U
noncomputable def overlap (A B : Pool) (R : Rows) :=
  ∑ q ∈ B, (((R q ∩ A.biUnion R).card):ℝ)

theorem strip (A B : Pool) (R : Rows) :
    B.biUnion (outside (A.biUnion R) R) = (B.biUnion R) \ A.biUnion R := by
  ext x
  simp [outside]
  grind

theorem joint_identity {A B : Pool} (R : Rows) (h : Disjoint A B) :
    waste (A ∪ B) R =
    waste A R + overlap A B R + waste B (outside (A.biUnion R) R) := by
  have he : overlap A B R + ∑ q ∈ B, ((outside (A.biUnion R) R q).card:ℝ) =
      ∑ q ∈ B, ((R q).card:ℝ) := by
    rw [overlap,← sum_add_distrib]
    refine sum_congr rfl fun q _ => ?_
    rw [← Nat.cast_add]
    exact congrArg Nat.cast (card_inter_add_card_sdiff _ _)
  have hc : (((B.biUnion R) \ A.biUnion R).card:ℝ) + (A.biUnion R).card =
      (((A ∪ B).biUnion R).card:ℝ) := by
    rw [← Nat.cast_add,card_sdiff_add_card,union_biUnion,union_comm]
  unfold waste
  rw [sum_union h,strip]
  linarith only [he,hc]

theorem joint {A B : Pool} (R : Rows) (h : Disjoint A B) :
    waste A R + overlap A B R ≤ waste (A ∪ B) R := by
  rw [joint_identity R h]
  exact le_add_of_nonneg_right (waste_nonneg _ _)

noncomputable def measured (A : Pool) (R Z : Rows) (c : Weight) (p : ℕ) :=
  c p * ((fresh A R p ∩ Z p).card:ℝ)

theorem sample_sub {A F : Pool} (h : F ⊆ A) (R Z : Rows) {c : Weight}
    (hc : ∀ p ∈ A, 0 ≤ c p) :
    ∑ p ∈ F, measured A R Z c p ≤ ∑ p ∈ A, measured A R Z c p :=
  sum_le_sum_of_subset_of_nonneg h fun p hp _ =>
    mul_nonneg (hc p hp) (Nat.cast_nonneg _)

theorem budget {A B F : Pool} {R Z : Rows} {c : Weight} {e : ℝ} (h : F ⊆ A)
    (hd : Disjoint A B) (hc : ∀ p ∈ A, 0 ≤ c p)
    (hz : ∑ p ∈ A, measured A R Z c p ≤ overlap A B R + e) :
    (∑ p ∈ F, ((R p).card:ℝ)) - waste (A ∪ B) R - e ≤
      ∑ p ∈ F, (((fresh A R p).card:ℝ) - measured A R Z c p) := by
  rw [sum_sub_distrib]
  linarith only [joint R hd,fresh_lower h R,(sample_sub h R Z hc).trans hz]

#print axioms joint_identity
#print axioms budget
end Erdos688.Proposal
