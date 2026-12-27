import BandLimit

/-!
# Reducir una lista de posiciones mediante una clase por primo

Cada paso conserva los representantes elegidos en los pasos anteriores.
La cota exponencial usa la suma de recíprocos de los módulos.
-/

namespace Erdos688.Repair
open Finset

def Hit (P : Finset ℕ) (g : ℕ → ℕ) (i : ℕ) : Prop :=
  ∃ p ∈ P, g p % p = i % p

noncomputable def missed (X P : Finset ℕ) (g : ℕ → ℕ) := by
  classical
  exact X.filter fun i => ¬ Hit P g i

theorem mem_missed {X P : Finset ℕ} {g : ℕ → ℕ} {i : ℕ} :
    i ∈ missed X P g ↔ i ∈ X ∧ ¬ Hit P g i := by
  classical
  exact mem_filter

noncomputable def rate (P : Finset ℕ) := Real.exp (-(∑ p ∈ P, (p:ℝ)⁻¹))

theorem rate_pos (P : Finset ℕ) : 0 < rate P := Real.exp_pos _

theorem one_step (X : Finset ℕ) {p : ℕ} (hp : 0 < p) :
    ∃ r : ℕ, r < p ∧
      ((X \ (X.filter fun i => i % p = r)).card:ℝ) ≤
        Real.exp (-(p:ℝ)⁻¹) * X.card := by
  have hp' : 0 < (p:ℝ) := Nat.cast_pos.mpr hp
  have hmap : ∀ i ∈ X, i % p ∈ range p := fun i _ => mem_range.mpr (Nat.mod_lt i hp)
  have ht : (range p).Nonempty := ⟨0,mem_range.mpr hp⟩
  have hn : (range p).card • ((p:ℝ)⁻¹ * X.card) ≤ (X.card:ℝ) := by
    rw [card_range, nsmul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hp'.ne', one_mul]
  have hh : (∑ _r ∈ range p, (p:ℝ)⁻¹ * X.card) ≤
      ∑ r ∈ range p, ((X.filter fun i => i % p = r).card:ℝ) := by
    rw [sum_const,← Nat.cast_sum,sum_card_fiberwise_eq_card_filter,filter_true_of_mem]
    · exact hn
    · exact hmap
  obtain ⟨r,hr,h⟩ := exists_le_of_sum_le ht hh
  refine ⟨r,mem_range.mp hr,?_⟩
  have hs := filter_subset (fun i : ℕ => i % p = r) X
  rw [card_sdiff_of_subset hs,Nat.cast_sub (card_le_card hs)]
  have he := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (-(p:ℝ)⁻¹))
    (show (0:ℝ) ≤ X.card by positivity)
  linarith only [h,he]

/-- Las clases se eligen de manera sucesiva. El conjunto de entrada puede ser arbitrario. -/
theorem greedy (X P : Finset ℕ) (hp : ∀ p ∈ P, 0 < p) :
    ∃ g : ℕ → ℕ, ((missed X P g).card:ℝ) ≤ rate P * X.card := by
  classical
  induction P using Finset.induction_on generalizing X with
  | empty =>
    refine ⟨fun _ => 0,?_⟩
    simp [missed, Hit, rate]
  | @insert p P hnot ih =>
    obtain ⟨r,hr,hstep⟩ := one_step X (hp p (mem_insert_self p P))
    let Y := X \ (X.filter fun i => i % p = r)
    obtain ⟨g,hg⟩ := ih Y (fun q hq => hp q (mem_insert_of_mem hq))
    let f := fun q => if q = p then r else g q
    have hs : missed X (insert p P) f ⊆ missed Y P g := by
      intro i hi
      obtain ⟨hx,hn⟩ := mem_missed.mp hi
      refine mem_missed.mpr ⟨mem_sdiff.mpr ⟨hx,?_⟩,?_⟩
      · intro hc
        apply hn
        refine ⟨p,mem_insert_self p P,?_⟩
        simp only [f,ite_true,Nat.mod_eq_of_lt hr]
        exact (mem_filter.mp hc).2.symm
      · rintro ⟨q,hq,he⟩
        have hne : q ≠ p := fun heq => hnot (heq ▸ hq)
        exact hn ⟨q,mem_insert_of_mem hq,by simpa only [f,ite_eq_right hne] using he⟩
    refine ⟨f,?_⟩
    calc
      _ ≤ ((missed Y P g).card:ℝ) := by exact_mod_cast card_le_card hs
      _ ≤ rate P * Y.card := hg
      _ ≤ rate P * (Real.exp (-(p:ℝ)⁻¹) * X.card) :=
        mul_le_mul_of_nonneg_left hstep (rate_pos P).le
      _ = rate (insert p P) * X.card := by
        rw [rate, rate, sum_insert hnot, neg_add_rev, Real.exp_add, mul_assoc]

end Erdos688.Repair

