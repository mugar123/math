import TupleWindow
import TupleMoments

/-!
# Erdős 688 · Una cota uniforme en los divisores del cofactor

La inducción exterior añade un primo permitido. La inducción interior
aumenta el divisor ya retirado hasta que la minoración es automática.
-/

namespace Erdos688.Tuple
open Finset Filter

def Bound (M x t : ℕ) (S : Finset ℕ) : Prop :=
  999/1000 * M * barrier M t S ≤
    (t:ℝ) * (Real.log M)^3 * retain S * (block M x t S).card

theorem bound_large {M x t : ℕ} {S : Finset ℕ}
    (hm : 1 ≤ M) (hs : S ⊆ small M) (ht : M ≤ t) : Bound M x t S := by
  have hp : ∀ p ∈ S, p.Prime := fun p h => (mem_small.mp (hs h)).2
  have hM : (0:ℝ) < M := Nat.cast_pos.mpr hm
  have hl := Real.log_natCast_nonneg M
  have htl : 2/5 * Real.log M ≤ Real.log t := by
    have H := Real.log_le_log hM (Nat.cast_le.mpr ht)
    linarith
  have hr := retain_nonneg S hp
  exact le_trans (mul_nonpos_of_nonneg_of_nonpos (by positivity)
    (barrier_nonpos M hp htl)) (by positivity)

theorem retain_step {S : Finset ℕ} {p : ℕ} (hp : p.Prime) (hn : p ∉ S) :
    (p:ℝ) * retain (insert p S) = ((p:ℝ)-1) * retain S := by
  have hp0 : (0:ℝ) < p := Nat.cast_pos.mpr hp.pos
  unfold retain
  rw [prod_insert hn]
  field_simp

theorem bound_step {M x t p : ℕ} {S : Finset ℕ}
    (hm : 1 ≤ M) (ht : 0 < t) (hn : p ∉ S)
    (hs : insert p S ⊆ small M) (h1 : Bound M x t S)
    (h2 : Bound M x (t*p) (insert p S)) : Bound M x t (insert p S) := by
  have hp := hs (mem_insert_self p S)
  have hp' := (mem_small.mp hp).2
  have hp0 : (0:ℝ) < p := Nat.cast_pos.mpr hp'.pos
  have hp1 : (1:ℝ) < p := by exact_mod_cast hp'.one_lt
  have hr := retain_nonneg _ (fun q h => (mem_small.mp (hs h)).2)
  have hl := Real.log_natCast_nonneg M
  have hc : ((block M x t S).card:ℝ) + (block M x (t*p) (insert p S)).card ≤
      (block M x t (insert p S)).card := by exact_mod_cast split_block ht hp hn hm
  unfold Bound at *
  rw [Nat.cast_mul] at h2
  apply le_of_mul_le_mul_left _ hp0
  calc
    _ = 999/1000 * M * ((p:ℝ) * barrier M t (insert p S)) := by ring
    _ = ((p:ℝ)-1) * (999/1000 * M * barrier M t S) +
        999/1000 * M * barrier M (t*p) (insert p S) := by
          rw [barrier_identity M ht hp' hn]
          ring
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr hp1.le)) h2
    _ = (t:ℝ) * (Real.log M)^3 * ((p:ℝ)*retain (insert p S)) *
        (((block M x t S).card:ℝ) + (block M x (t*p) (insert p S)).card) := by
          rw [mul_add]
          conv_rhs => lhs; rw [retain_step hp' hn]
          ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hc (by positivity)
    _ = _ := by ring

theorem all_bound :
    ∀ᶠ M : ℕ in atTop, ∀ x ≤ M, ∀ S ⊆ small M, ∀ t : ℕ, 0 < t → Bound M x t S := by
  filter_upwards [eventually_ge_atTop 1, empty_bound] with M hm hw x hx S
  induction S using Finset.induction_on with
  | empty =>
    intro _ t ht
    simpa [Bound,retain] using hw x hx t ht
  | @insert p S hn ih =>
    intro hs
    have hp := (mem_small.mp (hs (mem_insert_self p S))).2
    have hs' : S ⊆ small M := fun _ h => hs (mem_insert_of_mem h)
    suffices h : ∀ N t : ℕ, M-t ≤ N → 0 < t → Bound M x t (insert p S) by
      exact fun t ht => h M t (by omega) ht
    intro N
    induction N with
    | zero =>
      intro t h _
      exact bound_large hm hs (by omega)
    | succ N step =>
      intro t h ht
      by_cases hg : M ≤ t
      · exact bound_large hm hs hg
      have htp : t < t*p := lt_mul_of_one_lt_right ht hp.one_lt
      exact bound_step hm ht hn hs (ih hs' t ht) (step (t*p) (by omega) (by omega))

theorem one_bound :
    ∀ᶠ M : ℕ in atTop, ∀ x ≤ M,
      (1021/1000:ℝ) * M ≤ retain (small M) * Real.log M * (block M x 1 (small M)).card := by
  have H := Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [all_bound, eventually_gt_atTop 1,
    H.eventually (eventually_ge_atTop 100000)] with M h hm hL x hx
  have hl := Real.log_pos (show (1:ℝ) < M by exact_mod_cast hm)
  have hc := h x hx (small M) (by exact subset_rfl) 1 (by decide)
  unfold Bound at hc
  rw [Nat.cast_one, one_mul] at hc
  have he := mul_le_mul_of_nonneg_right (barrier_floor hm.le hL) (Nat.cast_nonneg (α := ℝ) M)
  apply le_of_mul_le_mul_right _ (pow_pos hl 2)
  linarith only [he,hc]

#print axioms bound_large
#print axioms retain_step
#print axioms bound_step
#print axioms all_bound
#print axioms one_bound
end Erdos688.Tuple
