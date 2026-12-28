import TupleStep

/-!
# Erdős 688 · Una traslación común para todo el conjunto libre

Se suman las estimaciones puntuales, se invierte el orden y se conserva
una traslación. Solo después se quita una clase por cada primo pequeño.
-/

namespace Erdos688.Tuple
open Finset Filter

noncomputable def hits (M h : ℕ) (R : Finset ℕ) : Finset ℕ := by
  classical
  exact R.filter fun x => h ∈ block M x 1 (small M)

theorem mem_hits {M h x : ℕ} {R : Finset ℕ} :
    x ∈ hits M h R ↔ x ∈ R ∧ h ∈ block M x 1 (small M) := by
  classical
  exact mem_filter

theorem hits_total (M : ℕ) (R : Finset ℕ) :
    (∑ h ∈ Icc 1 M, ((hits M h R).card:ℝ)) =
    ∑ x ∈ R, ((block M x 1 (small M)).card:ℝ) := by
  classical
  simp only [hits, card_filter, Nat.cast_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  have he : ((Icc 1 M).filter fun h => h ∈ block M x 1 (small M)) =
      block M x 1 (small M) := by
    ext h
    exact mem_filter.trans (and_iff_right_of_imp fun h' => (mem_block.mp h').1)
  rw [← Nat.cast_sum, ← card_filter, he]

theorem shift :
    ∀ᶠ M : ℕ in atTop, ∀ R : Finset ℕ, R ⊆ Icc 1 M →
      ∃ h ∈ Icc 1 M, (1021/1000:ℝ) * R.card ≤
        retain (small M) * Real.log M * (hits M h R).card := by
  filter_upwards [eventually_ge_atTop 1, one_bound] with M hm h R hR
  apply exists_le_of_sum_le (show (Icc 1 M).Nonempty from ⟨1,mem_Icc.mpr ⟨le_rfl,hm⟩⟩)
  rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel, ← mul_sum, hits_total, mul_sum]
  have he := sum_le_sum (s := R) (fun x hx => h x (mem_Icc.mp (hR hx)).2)
  rw [sum_const, nsmul_eq_mul] at he
  exact le_trans (le_of_eq (by ring)) he

theorem omits_middle {M h p : ℕ} (R : Finset ℕ) (hp : p.Prime)
    (hlo : p ∉ small M) (hhi : (p:ℝ) ≤ (M:ℝ) ^ (3/5:ℝ)) :
    Omits (hits M h R) p := by
  refine ⟨((M+h)*(p-1)) % p, Nat.mod_lt _ hp.pos, ?_⟩
  intro x hx he
  obtain ⟨k,hk,hA⟩ := (mem_block.mp (mem_hits.mp hx).2).2
  rw [one_mul, add_assoc] at hk
  have he' : Nat.ModEq p x ((M+h)*(p-1)) := he
  have hm : (x+(M+h)) % p = ((M+h)*(p-1)+(M+h)) % p := Nat.ModEq.add_right _ he'
  have hid : (M+h)*(p-1)+(M+h) = (M+h)*p := by
    conv_lhs => rhs; rw [← mul_one (M+h)]
    have heq : p-1+1 = p := Nat.sub_add_cancel (show 1 ≤ p from hp.pos)
    rw [← mul_add, heq]
  rw [hk, hid, Nat.mul_mod_left] at hm
  exact hlo (hA p hp hhi (Nat.dvd_iff_mod_eq_zero.mpr hm))

theorem sift :
    ∀ᶠ M : ℕ in atTop, ∀ R : Finset ℕ, R ⊆ Icc 1 M →
      ∃ A : Finset ℕ, A ⊆ R ∧
        (∀ p : ℕ, p.Prime → (p:ℝ) ≤ (M:ℝ) ^ (3/5:ℝ) → Omits A p) ∧
        (1021/1000:ℝ)*R.card ≤ (A.card:ℝ) * Real.log M := by
  filter_upwards [shift] with M h R hR
  obtain ⟨u,_,hu⟩ := h R hR
  obtain ⟨A,hA,hp,hc⟩ := keep (small M) (hits M u R) (fun _ hp => (mem_small.mp hp).2)
  refine ⟨A, fun _ hx => (mem_hits.mp (hA hx)).1, ?_, ?_⟩
  · intro p hq hh
    by_cases hm : p ∈ small M
    · exact hp p hm
    · exact omits_subset hA (omits_middle R hq hm hh)
  · apply hu.trans
    rw [mul_right_comm]
    exact mul_le_mul_of_nonneg_right hc (Real.log_natCast_nonneg M)

#print axioms mem_hits
#print axioms hits_total
#print axioms shift
#print axioms omits_middle
#print axioms sift
end Erdos688.Tuple
