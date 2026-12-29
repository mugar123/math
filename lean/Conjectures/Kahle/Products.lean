import Conjectures.Kahle.Deletion

/-! The singleton and pair factors in the manuscript's deletion products. -/

namespace Kahle
open Finset

variable {k : ℕ} {μ : Finset (Fin k) → ℝ} {C : Finset (Fin k)} {i : Fin k}

/-- Deleting a vertex removes its singleton and exactly the pairs incident to it. -/
theorem Z_explicit (hμ : Admissible 2 μ) (hi : i ∈ C) :
    Z μ C i = 1 / (μ {i} * ∏ j ∈ C.erase i, μ {i, j}) := by
  have hs : {i} ∈ (factors 2 C).filter (i ∈ ·) := by
    simp [mem_factors, hi]
  rw [Z_factors hμ, ← mul_prod_erase _ μ hs]
  apply congrArg (fun x => 1 / (μ {i} * x))
  symm
  refine prod_bij (fun j _ => ({i, j} : Finset (Fin k))) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro j hj
    obtain ⟨hne, hjC⟩ := mem_erase.mp hj
    have hc : ({i, j} : Finset (Fin k)).card = 2 := card_pair_eq_two_iff.mpr hne.symm
    refine mem_erase.mpr ⟨?_, mem_filter.mpr ⟨mem_factors.mpr ?_, by simp⟩⟩
    · intro he
      simp [he] at hc
    · exact ⟨insert_subset hi (singleton_subset_iff.mpr hjC), by simp, hc.le⟩
  · intro j hj l _ he
    have hmem : j ∈ ({i, l} : Finset (Fin k)) := by rw [← he]; simp
    simpa [(mem_erase.mp hj).1] using hmem
  · intro B hB
    obtain ⟨hne, hb⟩ := mem_erase.mp hB
    obtain ⟨hf, hiB⟩ := mem_filter.mp hb
    obtain ⟨hBC, _, h2⟩ := mem_factors.mp hf
    have hp : (B.erase i).card ≠ 0 := by
      intro h
      have he := card_eq_zero.mp h
      apply hne
      rw [← insert_erase hiB, he, insert_empty_eq]
    obtain ⟨j, hj⟩ := card_eq_one.mp (show (B.erase i).card = 1 by
      rw [card_erase_of_mem hiB] at hp ⊢
      omega)
    have hmem : j ∈ B.erase i := by rw [hj]; simp
    obtain ⟨hji, hjB⟩ := mem_erase.mp hmem
    exact ⟨j, mem_erase.mpr ⟨hji, hBC hjB⟩, by rw [← hj, insert_erase hiB]⟩

/-- An index of size j survives exactly the deletions outside that index. -/
theorem deletion_products (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) (j : ℕ) :
    (∏ i ∈ C, ∏ B ∈ (C.erase i).powersetCard j, μ B) =
      (∏ B ∈ C.powersetCard j, μ B) ^ (C.card - j) := by
  calc
    _ = ∏ B ∈ C.powersetCard j, ∏ _i ∈ C \ B, μ B := by
      apply prod_comm'
      intro i B
      simp only [mem_sdiff, mem_powersetCard, subset_erase]
      tauto
    _ = _ := by
      rw [← prod_pow]
      refine prod_congr rfl fun B hB => ?_
      obtain ⟨hb, hc⟩ := mem_powersetCard.mp hB
      rw [prod_const, card_sdiff_of_subset hb, hc]

/-- Multiplicities of the two layers in the product of all deletions. -/
theorem prod_P_erase (μ : Finset (Fin k) → ℝ) (C : Finset (Fin k)) :
    (∏ i ∈ C, P 2 μ (C.erase i)) =
      (∏ i ∈ C, μ {i}) ^ (C.card - 1) * (∏ B ∈ C.powersetCard 2, μ B) ^ (C.card - 2) := by
  have hs := deletion_products μ C 1
  simp only [powersetCard_one, prod_map, Function.Embedding.coeFn_mk] at hs
  simp_rw [P_two]
  rw [prod_mul_distrib, hs, deletion_products μ C 2]

/-- Each pair factor is at most one, so counting it once more can only
decrease the product. -/
theorem P_pow_le_prod_erase (hμ : Admissible 2 μ) (C : Finset (Fin k)) :
    P 2 μ C ^ (C.card - 1) ≤ ∏ i ∈ C, P 2 μ (C.erase i) := by
  have hp (B) (hb : B ∈ C.powersetCard 2) : 0 < μ B ∧ μ B ≤ 1 := by
    have hc := (mem_powersetCard.mp hb).2
    exact hμ B (card_pos.mp (by omega)) hc.le
  rw [prod_P_erase, P_two, mul_pow]
  apply mul_le_mul_of_nonneg_left
  · exact pow_le_pow_of_le_one (prod_pos fun B hb => (hp B hb).1).le
      (prod_le_one₀ (fun B hb => (hp B hb).1.le) (fun B hb => (hp B hb).2)) (by omega)
  · exact pow_nonneg (prod_pos fun i _ =>
      (hμ {i} (singleton_nonempty i) (by simp)).1).le _

end Kahle
