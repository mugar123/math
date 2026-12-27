import UpperWitnessGain

/-!
# Criterio finito para todos los subconjuntos de la última banda

Los representantes a y el reparto f son arbitrarios. Los extremos de
todas las parejas se obtienen antes de variar T, w, M o m.
-/

namespace Erdos688.Witness
open Finset Center Redundancy

noncomputable def covered (n : ℕ) (P T : Finset ℕ) (a : ℕ → ℕ) :=
  holes n P T a \ finalHoles n P a

variable {n : ℕ} {P U T F : Finset ℕ} {a f : ℕ → ℕ} {w M : ℕ → ℝ} {m : ℝ}

theorem covered_subset : covered n P T a ⊆ Icc 1 n :=
  Subset.trans sdiff_subset holes_subset

theorem covered_mono (ht : T ⊆ U) : covered n P T a ⊆ covered n P U a := by
  intro i hi
  obtain ⟨hm,hn⟩ := mem_sdiff.mp hi
  exact mem_sdiff.mpr ⟨holes_mono ht hm,hn⟩

theorem exists_full_deal (n : ℕ) (P U : Finset ℕ) (a : ℕ → ℕ) :
    ∃ f, Dealt (covered n P U a) U a f :=
  exists_deal U (Subset.refl _)

/-- Incluso con omisiones voluntarias, solo se pagan las que pertenecen a los huecos. -/
theorem finite_gain (hf : Dealt (holes n P T a \ F) T a f)
    (h : Prices n (P \ T) w M m) :
    saving n P T w M + m * lost n (P \ T) a +
      (unused (holes n P T a \ F) T f).card ≤
    gain (holes n P T a \ F) T f w + (holes n P T a ∩ F).card := by
  have hh := before a h
  rw [← sum_inter_add_sum_sdiff (holes n P T a) F w] at hh
  have hc : ∑ i ∈ holes n P T a ∩ F, w i ≤ ((holes n P T a ∩ F).card:ℝ) :=
    weight_le_card (Subset.trans inter_subset_left holes_subset) fun i hi => (h.bounds i hi).2
  linarith only [hh,hc,dealt_weight hf w]

/-- Para el reparto completo, los huecos finales son idénticos en toda restricción. -/
theorem full_gain (hf : Dealt (covered n P T a) T a f)
    (h : Prices n (P \ T) w M m) :
    saving n P T w M + m * lost n (P \ T) a +
      (unused (covered n P T a) T f).card ≤
    gain (covered n P T a) T f w + (finalHoles n P a).card := by
  have hh := finite_gain (F := finalHoles n P a) hf h
  rwa [inter_eq_right.mpr final_subset] at hh

theorem simultaneous (hu : U ⊆ P) (hu' : U ⊆ freePrimes n)
    (hf : Dealt (covered n P U a) U a f) :
    ∃ x, Matching (covered n P U a) U f x ∧
      ∀ T ⊆ U, ∀ w M m, Prices n (P \ T) w M m →
        let D := covered n P T a
        let b := saving n P T w M + m * lost n (P \ T) a
        Dealt D T a f ∧
        (T.card : ℝ) + b ≤ (holes n P T a).card ∧
        b + (unused D T f).card ≤ gain D T f w + (finalHoles n P a).card ∧
        gain D T f w ≤ (positive D T f w).card ∧
        ∀ p ∈ positive D T f w, p ∈ doubles (covered n P U a) U f ∧
          fiber D f p = {x p, x p+p} ∧ 1 < w (x p) + w (x p+p) := by
  obtain ⟨x,hx⟩ := exists_matching covered_subset hu' hf
  refine ⟨x,hx,?_⟩
  intro T ht w M m h
  have hg : Dealt (covered n P T a) T a f := restrict_deal hu hf ht
  have hw (i : ℕ) (hi : i ∈ Icc 1 n) := (h.bounds i hi).2
  refine ⟨hg,?_,full_gain hg h,gain_le_card covered_subset (Subset.trans ht hu') hg hw,?_⟩
  · rw [← add_assoc]
    exact before_card a h
  · exact fun _ hp => positive_pair covered_subset hu' hf hx (covered_mono ht) ht hg hw hp

#print axioms covered_subset
#print axioms covered_mono
#print axioms exists_full_deal
#print axioms finite_gain
#print axioms full_gain
#print axioms simultaneous
end Erdos688.Witness
