import RecyclePlay
import RepairScale

/-!
# Cambiar las clases liberadas sin perder puntos antiguos

Se puede elegir cualquier subfamilia T de los primos antiguos para intentar
liberarlos. Los puntos antiguos de cada fila se comprueban todos, incluso
cuando varios primos los cubren.
-/

namespace Erdos688.Repair
open Finset Bands

def cells (X : Finset ℕ) (f : ℕ → ℕ) (q : ℕ) := X.filter fun i => f q % q = i % q

theorem single_map {U Q : Finset ℕ} (h : U.card ≤ Q.card) :
    ∃ a : ℕ → ℕ, ∀ i ∈ U, Hit Q a i := by
  obtain ⟨f⟩ : Nonempty (↥U ↪ ↥Q) := Function.Embedding.nonempty_of_card_le
    (by simpa only [Fintype.card_coe] using h)
  let g : ↥U → ℕ := fun u => f u
  have hg : Function.Injective g := fun _ _ he => f.injective (Subtype.ext he)
  refine ⟨Function.extend g Subtype.val (fun _ => 0),?_⟩
  intro i hi
  refine ⟨g ⟨i,hi⟩,(f ⟨i,hi⟩).property,?_⟩
  rw [hg.extend_apply _ _ ⟨i,hi⟩]

theorem reassign {X B P T : Finset ℕ} (hT : T ⊆ B) (hd : Disjoint P B) (f g : ℕ → ℕ)
    (h : (missed (missed X B f) P g).card ≤ (released T P g (cells X f)).card) :
    ∃ a : ℕ → ℕ, ∀ i ∈ X, Hit (B ∪ P) a i := by
  let R := released T P g (cells X f)
  have hs : R ⊆ B := fun _ hq => hT (mem_filter.mp hq).1
  obtain ⟨a,ha⟩ := single_map h
  let k := fun q => if q ∈ P then g q else if q ∈ R then a q else f q
  refine ⟨k,?_⟩
  intro i hi
  by_cases hn : Hit P g i
  · obtain ⟨p,hp,he⟩ := hn
    exact ⟨p,mem_union_right _ hp,by simpa only [k,ite_eq_left hp] using he⟩
  by_cases hb : Hit B f i
  · obtain ⟨p,hp,he⟩ := hb
    have hnp : p ∉ P := fun hm => disjoint_left.mp hd hm hp
    have hnr : p ∉ R := by
      intro hm
      have hfree := (mem_filter.mp hm).2
      have hm' : i ∈ missed (cells X f p) P g :=
        mem_missed.mpr ⟨mem_filter.mpr ⟨hi,he⟩,hn⟩
      rw [hfree] at hm'
      exact notMem_empty _ hm'
    exact ⟨p,mem_union_left _ hp,by simpa only [k,ite_eq_right hnp,ite_eq_right hnr] using he⟩
  obtain ⟨p,hp,he⟩ := ha i (mem_missed.mpr ⟨mem_missed.mpr ⟨hi,hb⟩,hn⟩)
  have hp' := hs hp
  have hnp : p ∉ P := fun hm => disjoint_left.mp hd hm hp'
  exact ⟨p,mem_union_left _ hp',by simpa only [k,ite_eq_right hnp,ite_eq_left (show p ∈ R from hp)] using he⟩

theorem recover {X B P T : Finset ℕ} (hT : T ⊆ B) (hd : Disjoint P B)
    (hp : ∀ p ∈ P, 0 < p) (f : ℕ → ℕ)
    (h : rate P * (missed X B f).card ≤ ∑ q ∈ T, gain P (cells X f q)) :
    ∃ a : ℕ → ℕ, ∀ i ∈ X, Hit (B ∪ P) a i := by
  have hh : score T P (missed X B f) (cells X f) ≤ 0 := sub_nonpos.mpr h
  obtain ⟨g,hg⟩ := play_of_nonpos hp hh
  exact reassign hT hd f g hg

theorem recover_band {a b : ℝ} (hba : b < a) (ha : a < 1)
    {n : ℕ} (hn : 1 < n) {T : Finset ℕ} (hT : T ⊆ band n a 1) (f : ℕ → ℕ)
    (h : rate (band n b a) * (missed (Icc 1 n) (band n a 1) f).card ≤
      ∑ q ∈ T, gain (band n b a) (cells (Icc 1 n) f q)) :
    Erdos688Prop n b := by
  have hp : ∀ p ∈ band n b a, 0 < p := fun p h => ((mem_band ..).mp h).2.pos
  have hd : Disjoint (band n b a) (band n a 1) :=
    disjoint_left.mpr fun _ h h' => ((mem_band ..).mp h').1.1.not_ge ((mem_band ..).mp h).1.2
  obtain ⟨g,hg⟩ := recover hT hd hp f h
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  refine ⟨g,fun i hi hi' => ?_⟩
  obtain ⟨p,hp',he⟩ := hg i (mem_Icc.mpr ⟨hi,hi'⟩)
  rcases mem_union.mp hp' with h|h
  · obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp h
    rw [Real.rpow_one] at hu
    exact ⟨p,hpr,(Real.rpow_le_rpow_of_exponent_le hn' hba.le).trans_lt hl,Nat.cast_le.mp hu,he⟩
  · obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp h
    have hu' := hu.trans (Real.rpow_le_rpow_of_exponent_le hn' ha.le)
    rw [Real.rpow_one] at hu'
    exact ⟨p,hpr,hl,Nat.cast_le.mp hu',he⟩

end Erdos688.Repair

