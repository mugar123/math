import UpperWitnessPairs
import UpperWitnessPrice

/-!
# Ganancia sobre el primer punto de cada primo

La ganancia es la suma de las partes positivas. Solo contribuyen fibras
de tamaño dos. Una fibra vacía devuelve la unidad entera de presupuesto.
-/

namespace Erdos688.Witness
open Finset Center

def unused (D T : Finset ℕ) (f : ℕ → ℕ) :=
  T.filter fun p => fiber D f p = ∅

noncomputable def score (D : Finset ℕ) (f : ℕ → ℕ) (w : ℕ → ℝ) (p : ℕ) :=
  ∑ i ∈ fiber D f p, w i

noncomputable def positive (D T : Finset ℕ) (f : ℕ → ℕ) (w : ℕ → ℝ) :=
  T.filter fun p => 1 < score D f w p

noncomputable def gain (D T : Finset ℕ) (f : ℕ → ℕ) (w : ℕ → ℝ) :=
  ∑ p ∈ T, max (score D f w p - 1) 0

variable {n p : ℕ} {D E T U : Finset ℕ} {a f x : ℕ → ℕ} {w : ℕ → ℝ}

theorem gain_eq (D T : Finset ℕ) (f : ℕ → ℕ) (w : ℕ → ℝ) :
    gain D T f w = ∑ p ∈ positive D T f w, (score D f w p - 1) := by
  rw [gain,positive,sum_filter]
  refine sum_congr rfl fun p _ => ?_
  split
  · exact max_eq_left (sub_nonneg.mpr (by assumption : 1 < score D f w p).le)
  · exact max_eq_right (sub_nonpos.mpr (le_of_not_gt (by assumption)))

theorem dealt_weight (hf : Dealt D T a f) (w : ℕ → ℝ) :
    (∑ i ∈ D, w i) + (unused D T f).card ≤ (T.card : ℝ) + gain D T f w := by
  have hh : (∑ p ∈ T, score D f w p) = ∑ i ∈ D, w i :=
    sum_fiberwise_of_maps_to (g := f) (fun i hi => (hf i hi).1) w
  have ht : (T.card : ℝ) = ∑ _p ∈ T, (1:ℝ) := by simp
  rw [← hh, unused, card_filter, Nat.cast_sum, ht, gain, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun p _ => ?_
  by_cases he : fiber D f p = ∅
  · simp [score, he]
  · rw [ite_eq_right he, Nat.cast_zero]
    linarith only [le_max_left (score D f w p - 1) 0]

theorem gain_le_card (hd : D ⊆ Icc 1 n) (ht : T ⊆ freePrimes n)
    (hf : Dealt D T a f) (hw : ∀ i ∈ Icc 1 n, w i ≤ 1) :
    gain D T f w ≤ (positive D T f w).card := by
  rw [gain_eq]
  calc
    _ ≤ ∑ _p ∈ positive D T f w, (1:ℝ) := by
      refine sum_le_sum fun p hp => ?_
      have hc : ((fiber D f p).card:ℝ) ≤ 2 := by
        exact_mod_cast fiber_card hd hf (ht (mem_filter.mp hp).1)
      have hs : score D f w p ≤ 2 :=
        (weight_le_card (Subset.trans fiber_subset hd) hw).trans hc
      linarith only [hs]
    _ = _ := by simp

theorem positive_double (hd : D ⊆ Icc 1 n) (ht : T ⊆ freePrimes n)
    (hf : Dealt D T a f) (hw : ∀ i ∈ Icc 1 n, w i ≤ 1) :
    positive D T f w ⊆ doubles D T f := by
  intro p hp
  obtain ⟨htp,hp⟩ := mem_filter.mp hp
  have hm : 1 < ((fiber D f p).card:ℝ) :=
    hp.trans_le (weight_le_card (Subset.trans fiber_subset hd) hw)
  have hc : 1 < (fiber D f p).card := by exact_mod_cast hm
  exact mem_filter.mpr ⟨htp,le_antisymm (fiber_card hd hf (ht htp)) hc⟩

/-- El testigo restringido sigue siendo la misma pareja global. -/
theorem positive_pair (hd : D ⊆ Icc 1 n) (hu : U ⊆ freePrimes n)
    (hf : Dealt D U a f) (hx : Matching D U f x) (he : E ⊆ D) (ht : T ⊆ U)
    (hg : Dealt E T a f) (hw : ∀ i ∈ Icc 1 n, w i ≤ 1) (hp : p ∈ positive E T f w) :
    p ∈ doubles D U f ∧ fiber E f p = {x p, x p+p} ∧ 1 < w (x p) + w (x p+p) := by
  have hc := positive_double (Subset.trans he hd) (Subset.trans ht hu) hg hw hp
  obtain ⟨hdp,heq⟩ := doubles_restrict hd hu hf he ht hc
  have hs := heq.trans (hx.shape p hdp)
  refine ⟨hdp,hs,?_⟩
  have hh := (mem_filter.mp hp).2
  have hpos := (mem_filter.mp (hu (mem_filter.mp hdp).1)).2.pos
  have hn : x p ∉ ({x p+p} : Finset ℕ) := by rw [mem_singleton]; omega
  rwa [score,hs,sum_insert hn,sum_singleton] at hh

#print axioms gain_eq
#print axioms dealt_weight
#print axioms gain_le_card
#print axioms positive_double
#print axioms positive_pair
end Erdos688.Witness
