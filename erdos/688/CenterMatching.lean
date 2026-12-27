import CenterWeights

/-!
# Emparejamientos exactos para la fase de los primos libres

Un primo p > n/2 puede cubrir dos huecos si distan p. Cada pareja disjunta
ahorra un primo frente a la asignación individual. Se prueba el criterio en
ambos sentidos, sin hipótesis analíticas sobre los huecos.
-/

namespace Erdos688.Center
open Finset

/-- El conjunto P etiqueta las parejas con primos distintos. -/
def Paired (n : ℕ) (H : Finset ℕ) : Prop :=
  ∃ P ⊆ freePrimes n, ∃ x : ℕ → ℕ,
    (∀ p ∈ P, x p ∈ H ∧ x p + p ∈ H) ∧
    (P : Set ℕ).PairwiseDisjoint (fun p => ({x p,x p+p} : Finset ℕ)) ∧
    H.card ≤ (freePrimes n).card + P.card

/-- Un primo diferente por cada hueco no emparejado, incluso si no queda ninguno. -/
private theorem singles {U Q : Finset ℕ} (h : U.card ≤ Q.card) :
    ∃ a : ℕ → ℕ, ∀ m ∈ U, ∃ p ∈ Q, a p = m := by
  obtain ⟨f⟩ : Nonempty (↥U ↪ ↥Q) := Function.Embedding.nonempty_of_card_le
    (by simpa only [Fintype.card_coe] using h)
  let g : ↥U → ℕ := fun u => f u
  have hg : Function.Injective g := fun _ _ he => f.injective (Subtype.ext he)
  refine ⟨Function.extend g Subtype.val (fun _ => 0),?_⟩
  intro m hm
  exact ⟨g ⟨m,hm⟩,(f ⟨m,hm⟩).property,hg.extend_apply _ _ ⟨m,hm⟩⟩

theorem paired_assignable {n : ℕ} {H : Finset ℕ} (h : Paired n H) : Assignable n H := by
  obtain ⟨P,hP,x,hx,hd,hc⟩ := h
  let B := P.biUnion fun p => ({x p,x p+p} : Finset ℕ)
  have hB : B ⊆ H := by
    intro m hm
    obtain ⟨p,hp,hm⟩ := mem_biUnion.mp hm
    simp only [mem_insert, mem_singleton] at hm
    rcases hm with rfl|rfl
    · exact (hx p hp).1
    · exact (hx p hp).2
  have hb : B.card = P.card * 2 := by
    unfold B
    rw [card_biUnion hd]
    calc
      _ = ∑ _p ∈ P, 2 := by
        apply sum_congr rfl
        intro p hp
        have hpos := (mem_filter.mp (hP hp)).2.pos
        exact card_eq_two.mpr ⟨x p,x p+p,by omega,rfl⟩
      _ = _ := by simp
  have hle : (H \ B).card ≤ (freePrimes n \ P).card := by
    rw [card_sdiff_of_subset hB, card_sdiff_of_subset hP, hb]
    omega
  obtain ⟨a,ha⟩ := singles hle
  refine ⟨fun p => if p ∈ P then x p else a p,?_⟩
  intro m hm
  by_cases hmb : m ∈ B
  · obtain ⟨p,hp,he⟩ := mem_biUnion.mp hmb
    refine ⟨p,hP hp,?_⟩
    simp only [ite_eq_left hp]
    simp only [mem_insert, mem_singleton] at he
    rcases he with rfl|rfl
    · rfl
    · rw [Nat.add_mod_right]
  obtain ⟨p,hp,he⟩ := ha m (mem_sdiff.mpr ⟨hm,hmb⟩)
  exact ⟨p,(mem_sdiff.mp hp).1,by simp only [ite_eq_right (mem_sdiff.mp hp).2,he]⟩

private theorem at_most_two {n p : ℕ} {S : Finset ℕ}
    (hp : n < 2*p) (hS : S ⊆ Icc 1 n)
    (he : ∀ x ∈ S, ∀ y ∈ S, x % p = y % p) :
    S.card ≤ 1 ∨ ∃ x : ℕ, S = {x,x+p} := by
  by_cases h : S.card ≤ 1
  · exact Or.inl h
  right
  have hne : S.Nonempty := card_pos.mp (by omega)
  let x := S.min' hne
  have hx : x ∈ S := min'_mem S hne
  have hsub : S ⊆ {x,x+p} := by
    intro m hm
    have hle : x ≤ m := min'_le S m hm
    rcases hle.eq_or_lt with rfl | hlt
    · exact mem_insert_self _ _
    have hd := (Nat.modEq_iff_dvd' hlt.le).mp (he x hx m hm)
    have hu := (mem_Icc.mp (hS hm)).2
    have := Nat.eq_of_dvd_of_lt_two_mul (by omega) hd (by omega)
    exact mem_insert.mpr (.inr (mem_singleton.mpr (by omega)))
  exact ⟨x,eq_of_subset_of_card_le hsub (card_le_two.trans (by omega))⟩

/-- Elegimos un solo primo por hueco antes de extraer las parejas, para
que las coincidencias entre clases no dupliquen un hueco. -/
theorem assignable_paired {n : ℕ} {H : Finset ℕ}
    (hH : H ⊆ Icc 1 n) (h : Assignable n H) : Paired n H := by
  obtain ⟨a,ha⟩ := h
  choose! f hf using ha
  let S := fun p => H.filter fun m => f m = p
  let P := (freePrimes n).filter fun p => 1 < (S p).card
  have hh (p : ℕ) (hp : p ∈ P) : ∃ x : ℕ, S p = {x,x+p} := by
    obtain ⟨hq,hc⟩ := mem_filter.mp hp
    have hu := (mem_Ioc.mp (mem_filter.mp hq).1).1
    apply Or.resolve_left (at_most_two (n := n) (p := p) (S := S p) (by omega)
      (Subset.trans (filter_subset _ _) hH) ?_) (not_le_of_gt hc)
    intro x hx y hy
    obtain ⟨hx',hxp⟩ := mem_filter.mp hx
    obtain ⟨hy',hyp⟩ := mem_filter.mp hy
    have h₁ := (hf x hx').2
    have h₂ := (hf y hy').2
    rw [hxp] at h₁
    rw [hyp] at h₂
    exact h₁.symm.trans h₂
  choose! x hx using hh
  refine ⟨P,filter_subset _ _,x,?_,?_,?_⟩
  · intro p hp
    have hs : ({x p,x p+p} : Finset ℕ) ⊆ H := by
      rw [← hx p hp]
      exact filter_subset _ _
    exact ⟨hs (mem_insert_self _ _),hs (mem_insert_of_mem (mem_singleton_self _))⟩
  · intro p hp q hq hne
    apply disjoint_left.mpr
    intro m hm hm'
    dsimp only at hm hm'
    rw [← hx p hp] at hm
    rw [← hx q hq] at hm'
    exact hne ((mem_filter.mp hm).2.symm.trans (mem_filter.mp hm').2)
  calc
    _ = ∑ p ∈ freePrimes n, (S p).card := by
      unfold S
      rw [sum_card_fiberwise_eq_card_filter, filter_true_of_mem]
      exact fun m hm => (hf m hm).1
    _ ≤ ∑ p ∈ freePrimes n, (1 + if 1 < (S p).card then 1 else 0) := by
      refine sum_le_sum fun p hp => ?_
      split
      · rename_i h
        rw [hx p (mem_filter.mpr ⟨hp,h⟩)]
        exact card_le_two
      · omega
    _ = _ := by rw [sum_add_distrib, ← card_filter]; simp [P]

theorem assignable_iff_paired {n : ℕ} {H : Finset ℕ} (hH : H ⊆ Icc 1 n) :
    Assignable n H ↔ Paired n H := ⟨assignable_paired hH,paired_assignable⟩

theorem centered_iff_paired {n b : ℕ} {y : ℝ} (hy : y ≤ (n:ℝ)/2) :
    Centered n b y ↔ Paired n (gaps n b y) := by
  classical
  constructor
  · intro h
    exact assignable_paired (by unfold gaps; exact filter_subset _ _) (centered_assignable h)
  intro h
  obtain ⟨a,ha⟩ := paired_assignable h
  refine ⟨a,?_⟩
  intro m hm
  by_cases hsmall : ∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n/2 ∧ b % p = m % p
  · obtain ⟨p,hp,hyp,hu,he⟩ := hsmall
    exact ⟨p,hp,hyp,by omega,by rwa [ite_eq_left hu]⟩
  have hg : m ∈ gaps n b y := by unfold gaps; exact mem_filter.mpr ⟨hm,hsmall⟩
  obtain ⟨p,hp,he⟩ := ha m hg
  obtain ⟨hu,hprime⟩ := mem_filter.mp hp
  obtain ⟨hl,hu'⟩ := mem_Ioc.mp hu
  have hn : (n:ℝ) < 2*(p:ℝ) := by exact_mod_cast (show n < 2*p by omega)
  exact ⟨p,hprime,by linarith,hu',by rwa [ite_eq_right (not_le_of_gt hl)]⟩

theorem paired_cover {n b : ℕ} {c : ℝ} (hy : (n:ℝ)^c ≤ (n:ℝ)/2)
    (h : Paired n (gaps n b ((n:ℝ)^c))) : Erdos688Prop n c :=
  centered_cover ((centered_iff_paired hy).mpr h)

theorem paired_exponent {n b : ℕ} {c : ℝ} (hn : 1 ≤ n) (hy : (n:ℝ)^c ≤ (n:ℝ)/2)
    (h : Paired n (gaps n b ((n:ℝ)^c))) : c ≤ epsilonFunction n :=
  exponent_le_sup hn (paired_cover hy h)

theorem paired_exponent_strict {n b : ℕ} {c : ℝ} (hn : 1 < n) (hy : (n:ℝ)^c ≤ (n:ℝ)/2)
    (h : Paired n (gaps n b ((n:ℝ)^c))) : c < epsilonFunction n :=
  admissible_lt_sup hn (paired_cover hy h)

#print axioms paired_exponent_strict
#print axioms paired_assignable
#print axioms assignable_paired
#print axioms assignable_iff_paired
#print axioms centered_iff_paired
#print axioms paired_cover
#print axioms paired_exponent
end Erdos688.Center
