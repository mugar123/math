import ArcCounts

/-!
## Un modelo simultáneo sobre cuerpos finitos

La tabla contiene los puntos de los planos. Añadir posiciones sin incidencias
no altera los recuentos por etiqueta, pareja o terna, ni la suma de excesos.
El último teorema es un enunciado sobre esta tabla, sin clases de enteros.
-/

open Finset
open scoped Classical
noncomputable section
namespace Erdos688.Arc
variable {F E : Type} [Field F] [Field E] [Algebra F E] [Fintype F] [Fintype E]

def loss (K : Finset F) (T : Finset E) : ℕ := ∑ z ∈ sites F T, (degree K z - 1)

omit [Algebra F E] [Fintype F] [Field F] in
theorem blocks_card (T : Finset E) :
    #(blocks T) = #T * ((Fintype.card E - 1)*Fintype.card E) := by
  simp [blocks, card_erase_of_mem]

omit [Algebra F E] in
theorem sites_card (F : Type) [Field F] [Fintype F] (T : Finset E) :
    #(sites F T) = #(blocks T) * (Fintype.card F * Fintype.card F) := by
  simp [sites, Fintype.card_prod]

theorem loss_formula (K : Finset F) {T : Finset E} (hT : Suitable F T) :
    loss K T = #(blocks T) * (#K - 1) := by
  rw [loss, sites, sum_product]
  have hs : ∀ B ∈ blocks T, ∑ z : F × F, (degree K (B,z) - 1) = #K - 1 := by
    intro B hB
    have hv : Valid T B := by simpa [blocks,Valid] using hB
    rw [sum_eq_single (0,0)]
    · exact congrArg (fun m => m - 1) (degree_center K hT hv)
    · intro z _ hz
      exact Nat.sub_eq_zero_of_le (degree_other K (z := (B,z)) hz)
    · simp
  rw [sum_congr rfl hs,sum_const,smul_eq_mul]

theorem loss_bound (K : Finset F) {T : Finset E} (hT : Suitable F T) :
    Fintype.card F * loss K T ≤ #(sites F T) := by
  rw [loss_formula K hT, sites_card, mul_left_comm]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ((Nat.sub_le _ _).trans (card_le_univ K)))

theorem degree_law (K : Finset F) {T : Finset E} (hT : Suitable F T)
    {z : Site F E} (hz : z ∈ sites F T) : degree K z ≤ 1 ∨ degree K z = #K := by
  by_cases h : z.2 = (0,0)
  · have he : z = center F z.1 := Prod.ext rfl h
    exact .inr ((congrArg (degree K) he).trans (degree_center K hT (mem_sites.mp hz)))
  · exact .inl (degree_other K h)

/-- Las condiciones se exigen sobre un único conjunto de parámetros. -/
def Laws (q k : ℕ) (K : Finset F) (T : Finset E) : Prop :=
  #K = k ∧ #T = q^3 ∧ Suitable F T ∧
  #(sites F T) = q^3 * ((q^7-1)*q^7) * (q*q) ∧
  (∀ i : E, #(singles K T i) = q^3 * ((q^7-1)*(k*q))) ∧
  (∀ i j : E, i ≠ j → #(pairs K T i j) = q^3 * (k*(k-1))) ∧
  (∀ i j l : E, i ≠ j → i ≠ l → j ≠ l → #(triples K T i j l) ≤ 1) ∧
  (∀ z ∈ sites F T, degree K z ≤ 1 ∨ degree K z = k) ∧
  loss K T = q^3 * ((q^7-1)*q^7) * (k-1) ∧
  q * loss K T ≤ #(sites F T)

theorem laws_of_parameters {q : ℕ} (K : Finset F) {T : Finset E}
    (hf : Fintype.card F = q) (he : Fintype.card E = q^7)
    (ht : #T = q^3) (hT : Suitable F T) (hodd : (2 : F) ≠ 0) :
    Laws q (#K) K T := by
  refine ⟨rfl,ht,hT,?_,?_,?_,?_,?_,?_,?_⟩
  · rw [sites_card,blocks_card,ht,he,hf]
  · intro i
    rw [singles_card K hT,ht,he,hf]
  · intro i j hij
    rw [pairs_card K hT hij,ht]
  · intro i j l hij hil hjl
    exact triples_card K hT hodd hij hil hjl
  · intro z hz
    exact degree_law K hT hz
  · rw [loss_formula K hT,blocks_card,ht,he]
  · simpa only [hf] using loss_bound K hT

local instance representation (q : ℕ) [Fact (Nat.Prime q)] :
    Fintype (GaloisField q 7) := Fintype.ofFinite _

/-- Para cada primo impar un solo T sirve simultáneamente para todo K. -/
theorem finite_table (q : ℕ) [Fact (Nat.Prime q)] (hq : 3 ≤ q) :
    ∃ T : Finset (GaloisField q 7), ∀ K : Finset (ZMod q), Laws q (#K) K T := by
  have he : Fintype.card (GaloisField q 7) = q^7 := by
    rw [← Nat.card_eq_fintype_card]
    exact GaloisField.card q 7 (by decide)
  have ho : (2 : ZMod q) ≠ 0 := by
    have hn : ¬ (q ∣ 2) := Nat.not_dvd_of_pos_of_lt (by decide) hq
    simpa using mt (ZMod.natCast_eq_zero_iff 2 q).mp hn
  obtain ⟨T,ht,hT⟩ := exists_parameters (ZMod q) (GaloisField q 7) (ZMod.card q) he hq
  exact ⟨T,fun K => laws_of_parameters K (ZMod.card q) he ht hT ho⟩

theorem finite_table_size (q : ℕ) [Fact (Nat.Prime q)] (hq : 3 ≤ q)
    (k : ℕ) (hk : k ≤ q) :
    ∃ (K : Finset (ZMod q)) (T : Finset (GaloisField q 7)), Laws q k K T := by
  obtain ⟨T,hT⟩ := finite_table q hq
  have hl : k ≤ #(univ : Finset (ZMod q)) := by rwa [card_univ,ZMod.card]
  obtain ⟨K,_,hK⟩ := exists_subset_card_eq hl
  exact ⟨K,T,hK ▸ hT K⟩

end Erdos688.Arc
end
