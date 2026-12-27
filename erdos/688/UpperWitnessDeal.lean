import RepairReserve

/-!
# Un testigo por posición y su restricción a cualquier subfamilia

P contiene todos los módulos, U los que se retiran y F las posiciones
que se dejan sin testigo. Los representantes a no cambian al retirar
T ⊆ U. La función f va de posiciones a módulos, en la dirección opuesta.
-/

namespace Erdos688.Witness
open Finset Repair Center

noncomputable def holes (n : ℕ) (P T : Finset ℕ) (a : ℕ → ℕ) :=
  missed (Icc 1 n) (P \ T) a

noncomputable def finalHoles (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :=
  missed (Icc 1 n) P a

def Dealt (D T : Finset ℕ) (a f : ℕ → ℕ) : Prop :=
  ∀ i ∈ D, f i ∈ T ∧ a (f i) % f i = i % f i

def fiber (D : Finset ℕ) (f : ℕ → ℕ) (p : ℕ) := D.filter fun i => f i = p

variable {n i p : ℕ} {P U T F D : Finset ℕ} {a f : ℕ → ℕ}

theorem holes_subset : holes n P T a ⊆ Icc 1 n :=
  fun _ hi => (mem_missed.mp hi).1

theorem final_subset : finalHoles n P a ⊆ holes n P T a := by
  intro i hi
  obtain ⟨hm,h⟩ := mem_missed.mp hi
  refine mem_missed.mpr ⟨hm,?_⟩
  rintro ⟨p,hp,he⟩
  exact h ⟨p,(mem_sdiff.mp hp).1,he⟩

theorem holes_mono (h : T ⊆ U) : holes n P T a ⊆ holes n P U a := by
  intro i hi
  obtain ⟨hm,hn⟩ := mem_missed.mp hi
  refine mem_missed.mpr ⟨hm,?_⟩
  rintro ⟨p,hp,he⟩
  obtain ⟨hq,hq'⟩ := mem_sdiff.mp hp
  exact hn ⟨p,mem_sdiff.mpr ⟨hq,fun ht => hq' (h ht)⟩,he⟩

theorem witness_mem (hi : i ∈ holes n P T a) (hp : p ∈ P)
    (he : a p % p = i % p) : p ∈ T := by
  by_contra ht
  exact (mem_missed.mp hi).2 ⟨p,mem_sdiff.mpr ⟨hp,ht⟩,he⟩

/-- Se pueden omitir posiciones cubiertas si se incluyen en F. -/
theorem exists_deal (U : Finset ℕ) (h : finalHoles n P a ⊆ F) :
    ∃ f, Dealt (holes n P U a \ F) U a f := by
  have hh (i : ℕ) (hi : i ∈ holes n P U a \ F) : Hit P a i := by
    obtain ⟨hm,hf⟩ := mem_sdiff.mp hi
    by_contra hn
    exact hf (h (mem_missed.mpr ⟨holes_subset hm,hn⟩))
  choose! f hf using hh
  exact ⟨f,fun i hi => ⟨witness_mem (mem_sdiff.mp hi).1 (hf i hi).1 (hf i hi).2,
    (hf i hi).2⟩⟩

theorem restrict_deal (hu : U ⊆ P) (hf : Dealt (holes n P U a \ F) U a f)
    (ht : T ⊆ U) : Dealt (holes n P T a \ F) T a f := by
  intro i hi
  obtain ⟨hm,hn⟩ := mem_sdiff.mp hi
  obtain ⟨hp,he⟩ := hf i (mem_sdiff.mpr ⟨holes_mono ht hm,hn⟩)
  exact ⟨witness_mem hm (hu hp) he,he⟩

theorem fiber_subset : fiber D f p ⊆ D := filter_subset _ _

theorem fiber_congruent (hf : Dealt D T a f) (hi : i ∈ fiber D f p) :
    a p % p = i % p := by
  obtain ⟨hd,rfl⟩ := mem_filter.mp hi
  exact (hf i hd).2

theorem fiber_card (hd : D ⊆ Icc 1 n) (hf : Dealt D T a f)
    (hp : p ∈ freePrimes n) : (fiber D f p).card ≤ 2 := by
  apply le_trans _ (top_card (a p) hp)
  exact card_le_card fun _ hi => mem_filter.mpr ⟨hd (fiber_subset hi),fiber_congruent hf hi⟩

#print axioms holes_subset
#print axioms final_subset
#print axioms holes_mono
#print axioms witness_mem
#print axioms exists_deal
#print axioms restrict_deal
#print axioms fiber_subset
#print axioms fiber_congruent
#print axioms fiber_card
end Erdos688.Witness
