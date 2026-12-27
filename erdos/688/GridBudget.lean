import GridMass

/-!
# Pérdida por cuadrículas en el conjunto de parejas

La estimación sirve para cualquier subfamilia que quede después de
las eliminaciones por columnas. Los pasos largos pueden variar con
la pareja de primos.
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

noncomputable def rule (A B : ℕ) (R : Pair → ℕ) : Rule :=
  fun e => kept (period e) A (R e) B

theorem piece_cost {n D A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    (hn : 1 < n) (ha : RothBlock D A) (hb : RothBlock (A*D) B)
    {e : Pair} (he : e ∈ pool n a) {R : Pair → ℕ} (hr : 0 < R e)
    {S : Finset ℕ} (hs : S ⊆ fibre n a E Z e) :
    D*S.card ≤ D*(rule A B R e S).card + (n/period e + A + (n/period e + R e*B)) := by
  have hx (x : ℕ) (h : x ∈ S) : x ≤ n ∧ e ∈ links n a x := by
    obtain ⟨hi,hl⟩ := mem_filter.mp (hs h)
    exact ⟨(Return.point_bounds (site_in hi)).2,(mem_filter.mp hl).1⟩
  have ht := discarded_grid ha hb (n:=n) (fun x h => (hx x h).1)
    (period_info hn he).1 hr (fun x h y k => link_class hn (hx x h).2 (hx y k).2)
  change D*(S \ rule A B R e S).card ≤ _ at ht
  have hh : (S \ rule A B R e S).card + (rule A B R e S).card = S.card :=
    card_sdiff_add_card_eq_card (kept_sub ..)
  calc
    _ = D*(S \ rule A B R e S).card + D*(rule A B R e S).card := by rw [← mul_add,hh]
    _ ≤ _ := by omega

theorem grid_cost {n D A B : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    (hn : 1 < n) (ha : RothBlock D A) (hb : RothBlock (A*D) B)
    (hp : A*(pool n a).card ≤ n) (hl : (∑ e ∈ pool n a, n / period e) ≤ n)
    {R : Pair → ℕ} (hr : Scale n B a R) {I : Family} (hi : ∀ e, I e ⊆ fibre n a E Z e) :
    D*(∑ e ∈ pool n a, (I e).card) ≤
      D*(∑ e ∈ pool n a, (active (rule A B R) I e).card) + 5*n := by
  have hh := sum_le_sum (s:=pool n a) (fun e he =>
    piece_cost hn ha hb he (R:=R) (hr.1 e he) (hi e))
  simp only [← mul_sum,sum_add_distrib,sum_const,smul_eq_mul] at hh
  rw [mul_comm _ A] at hh
  unfold active
  have := hr.2
  omega

theorem grid_peel {n A B : ℕ} {a : ℕ → ℕ} (E Z : Finset ℕ) (R : Pair → ℕ) :
    ∃ I : Family, (∀ e, I e ⊆ fibre n a E Z e) ∧
      (∀ x ∈ sites n a E Z, (available n a E x).card ≤ (col (pool n a) I x).card + fee n a x) ∧
      ∀ x ∈ interval n, (col (pool n a) (active (rule A B R) I) x).Nonempty →
        fee n a x < (col (pool n a) (active (rule A B R) I) x).card := by
  obtain ⟨I,hi,hb,hl⟩ := peel (interval n) (pool n a) (rule A B R) (fibre n a E Z)
    (fee n a) (fun _ _ => kept_sub ..) (fun _ _ _ h => kept_mono _ _ _ _ h)
  refine ⟨I,hi,fun x hx => ?_,hl⟩
  rw [← col_fibre hx]
  exact (hb x (site_in hx)).1

#print axioms piece_cost
#print axioms grid_cost
#print axioms grid_peel
end Erdos688.Grid
