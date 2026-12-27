import ElevenPrefix

/-!
# Una sola columna excepcional

De la duodécima posición en adelante se dispone de al menos siete
elecciones de los seis primos libres cuando hay cuatro vecinos.
La columna de rango once se compensa con la holgura del prefijo.
-/
namespace Erdos688.Prefix
open Finset

theorem late_one {n q : ℕ} {A T : Finset ℕ} (hA : A ⊆ T)
    (hq : q ∈ T \ early T) :
    (adjacent n A q).card ≤ 3 +
      3*((groups n A T).filter fun P => P.sup id = q).card +
      (if Ten.rank T q = 11 then (A ∩ early T).card - 6 else 0) := by
  by_cases hd : 4 ≤ (adjacent n A q).card
  · have ht := (mem_sdiff.mp hq).1
    have hu := six_free hA ht hd
    have hr := rank_prior ht
    have hb : 10 ≤ (prior T q).card := before_ten hq
    split
    next he =>
      have hc : (prior T q).card = 10 := by omega
      rw [hc,show Nat.choose (10-4) 6 = 1 by decide] at hu
      have hi : adjacent n A q ⊆ A ∩ early T := by
        intro p hp
        obtain ⟨h,hlt,_⟩ := mem_filter.mp hp
        have h₁ := Ten.rank_lt ht hlt
        exact mem_inter.mpr ⟨h,mem_filter.mpr ⟨hA h,by omega⟩⟩
      have := card_le_card hi
      omega
    next he =>
      have hh := (choose_growth (show 7 ≤ (prior T q).card-4 by omega)).trans hu
      have hs := card_le_card (adjacent_prior (n:=n) (q:=q) hA)
      omega
  omega

theorem correction (T : Finset ℕ) (k : ℕ) :
    (∑ q ∈ T \ early T, if Ten.rank T q = 11 then k else 0) ≤ k := by
  let V := (T \ early T).filter fun q => Ten.rank T q = 11
  have hh : V.card ≤ 1 := by
    refine card_le_one.mpr ?_
    intro p hp q hq
    obtain ⟨hp',he⟩ := mem_filter.mp hp
    obtain ⟨hq',he'⟩ := mem_filter.mp hq
    exact Ten.rank_inj T (mem_sdiff.mp hp').1 (mem_sdiff.mp hq').1 (he.trans he'.symm)
  rw [← sum_filter,sum_const,smul_eq_mul]
  exact (Nat.mul_le_mul_right k hh).trans_eq (one_mul k)

theorem late_sum (n : ℕ) {A T : Finset ℕ} (hA : A ⊆ T) :
    (∑ q ∈ T \ early T, (adjacent n A q).card) ≤
      3*(T \ early T).card + 3*(groups n A T).card + ((A ∩ early T).card - 6) := by
  have h := sum_le_sum (s:=T \ early T) fun q hq => late_one (n:=n) hA hq
  rw [sum_add_distrib,sum_add_distrib,sum_const,smul_eq_mul,mul_comm _ 3,← mul_sum,
    sum_card_fiberwise_eq_card_filter] at h
  exact h.trans (Nat.add_le_add (Nat.add_le_add_left
    (Nat.mul_le_mul_left _ (card_filter_le _ _)) _) (correction T _))

#print axioms late_one
#print axioms correction
#print axioms late_sum
end Erdos688.Prefix
