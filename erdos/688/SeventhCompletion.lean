import LocalProblem
import RepairGreedy

/-!
# Erdős 688 · Completar una unión sin tapar demasiados huecos

En cada nuevo módulo elegimos una clase que quite a lo sumo la media
de las posiciones libres. El factor inverso queda acotado por exp(1/(p−1)).
Esto permite retirar los primos pequeños de una hipótesis de densidad.
-/

namespace Erdos688.Seventh
open Finset Repair Local

noncomputable def toll (P : Finset ℕ) : ℝ := ∑ p ∈ P, ((p : ℝ) - 1)⁻¹

private theorem spare_step (X : Finset ℕ) {p : ℕ} (hp : 1 < p) :
    ∃ r : ℕ, r < p ∧ (X.card : ℝ) ≤
      Real.exp (((p : ℝ) - 1)⁻¹) * ((X \ (X.filter fun i => i % p = r)).card : ℝ) := by
  have hp0 : 0 < p := by omega
  have hp1 : 1 < (p : ℝ) := by exact_mod_cast hp
  have hx := sub_pos.mpr hp1
  have hmap : ∀ i ∈ X, i % p ∈ range p := fun i _ => mem_range.mpr (Nat.mod_lt i hp0)
  have ht : (range p).Nonempty := ⟨0,mem_range.mpr hp0⟩
  have hh : (∑ r ∈ range p, ((X.filter fun i => i % p = r).card : ℝ)) ≤
      ∑ _r ∈ range p, (X.card : ℝ) / p := by
    rw [← Nat.cast_sum, sum_card_fiberwise_eq_card_filter, filter_true_of_mem hmap,
        sum_const, card_range, nsmul_eq_mul, mul_div_cancel₀ _ (by positivity : (p : ℝ) ≠ 0)]
  obtain ⟨r, hr, h⟩ := exists_le_of_sum_le ht hh
  refine ⟨r, mem_range.mp hr, ?_⟩
  let Y := X.filter fun i => i % p = r
  have hs : Y ⊆ X := filter_subset _ _
  have hb : (X.card : ℝ) ≤ (((p : ℝ) - 1)⁻¹ + 1) * ((X \ Y).card : ℝ) := by
    rw [card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs),
        show ((p:ℝ)-1)⁻¹+1 = p / ((p:ℝ)-1) by field_simp; ring,
        div_mul_eq_mul_div, le_div_iff₀ hx]
    have hl : (Y.card : ℝ) * p ≤ X.card := (le_div_iff₀ (by positivity)).mp h
    linarith only [hl]
  exact hb.trans (mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) (Nat.cast_nonneg _))

/-- Las clases nuevas dejan suficientes huecos para una cota por el otro lado. -/
theorem conserve (X P : Finset ℕ) (hp : ∀ p ∈ P, 1 < p) :
    ∃ g : ℕ → ℕ, (X.card : ℝ) ≤ Real.exp (toll P) * (missed X P g).card := by
  classical
  induction P using Finset.induction_on generalizing X with
  | empty =>
    exact ⟨fun _ => 0, by simp [missed, Hit, toll]⟩
  | @insert p P hnot ih =>
    obtain ⟨r, hr, hs⟩ := spare_step X (hp p (mem_insert_self p P))
    let Y := X \ (X.filter fun i => i % p = r)
    obtain ⟨g, hg⟩ := ih Y (fun q hq => hp q (mem_insert_of_mem hq))
    let f := fun q => if q = p then r else g q
    have hu : missed Y P g ⊆ missed X (insert p P) f := by
      intro i hi
      obtain ⟨hy, hn⟩ := mem_missed.mp hi
      obtain ⟨hx, hnr⟩ := mem_sdiff.mp hy
      refine mem_missed.mpr ⟨hx, ?_⟩
      rintro ⟨q,hq,he⟩
      rcases mem_insert.mp hq with hq | hq
      · subst q
        apply hnr
        exact mem_filter.mpr ⟨hx, by simpa only [f, ite_true, Nat.mod_eq_of_lt hr] using he.symm⟩
      · have hne : q ≠ p := fun e => hnot (e ▸ hq)
        exact hn ⟨q,hq,by simpa only [f,ite_eq_right hne] using he⟩
    refine ⟨f,hs.trans ?_⟩
    rw [toll, sum_insert hnot, Real.exp_add, mul_assoc]
    exact mul_le_mul_of_nonneg_left (hg.trans (mul_le_mul_of_nonneg_left
      (Nat.cast_le.mpr (card_le_card hu)) (Real.exp_pos _).le)) (Real.exp_pos _).le

theorem missed_card (M k : ℕ) (b : ℕ → ℕ) :
    (covered M k b).card + (missed (Icc 1 M) (mods M k) b).card = M := by
  classical
  have h := card_filter_add_card_filter_not (s:=Icc 1 M)
    (fun i => ∃ q ∈ mods M k, b q % q = i % q)
  simpa [covered, missed, Hit, Nat.card_Icc] using h

/-- El único supuesto es sobre todas las elecciones a partir del corte k.
    No se necesita que p sea primo ni que p supere a k. -/
theorem complete {M k : ℕ} {d : ℝ}
    (h : ∀ g, d * M ≤ ((covered M k g).card : ℝ)) (p : ℕ) (b : ℕ → ℕ) :
    (1 - (1-d) * Real.exp (toll (mods p k))) * M ≤ ((covered M p b).card : ℝ) := by
  classical
  let X := missed (Icc 1 M) (mods M p) b
  let P := mods p k
  obtain ⟨g,hg⟩ := conserve X P (fun _ hq => (mem_filter.mp hq).2.one_lt)
  let f := fun q => if q ≤ p then g q else b q
  have hs : missed X P g ⊆ missed (Icc 1 M) (mods M k) f := by
    intro i hi
    obtain ⟨hx, hu⟩ := mem_missed.mp hi
    obtain ⟨hm, hv⟩ := mem_missed.mp hx
    refine mem_missed.mpr ⟨hm, ?_⟩
    rintro ⟨q, hq, he⟩
    obtain ⟨hr, hpr⟩ := mem_filter.mp hq
    obtain ⟨hlo, hhi⟩ := mem_Ioc.mp hr
    by_cases hqp : q ≤ p
    · exact hu ⟨q,mem_filter.mpr ⟨mem_Ioc.mpr ⟨hlo,hqp⟩,hpr⟩,
        by simpa only [f, ite_eq_left hqp] using he⟩
    · exact hv ⟨q,mem_filter.mpr ⟨mem_Ioc.mpr ⟨lt_of_not_ge hqp,hhi⟩,hpr⟩,
        by simpa only [f, ite_eq_right hqp] using he⟩
  have hx : ((covered M p b).card : ℝ) + X.card = M := by
    exact_mod_cast missed_card M p b
  have hy : ((covered M k f).card : ℝ) + (missed (Icc 1 M) (mods M k) f).card = M := by
    exact_mod_cast missed_card M k f
  have hb : ((missed X P g).card : ℝ) ≤ (1-d)*M := by
    have hc : ((missed X P g).card : ℝ) ≤ (missed (Icc 1 M) (mods M k) f).card :=
      Nat.cast_le.mpr (card_le_card hs)
    linarith only [h f, hy, hc]
  have hu := hg.trans (mul_le_mul_of_nonneg_left hb (Real.exp_pos _).le)
  change (1 - (1-d) * Real.exp (toll P)) * M ≤ ((covered M p b).card : ℝ)
  linarith only [hu, hx]

#print axioms conserve
#print axioms missed_card
#print axioms complete
end Erdos688.Seventh
