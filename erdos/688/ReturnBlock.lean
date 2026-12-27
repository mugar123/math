import EightMatching
import Mathlib.Combinatorics.Additive.Corner.Roth

/-!
# Progresiones cortas en una clase

El multiplicador R permite dilatar la diferencia básica de una clase.
La cota de Roth se usa una sola vez, en un bloque de tamaño fijo.
-/
namespace Erdos688.Return
open Finset

def Step (S : Finset ℕ) (Q B x : ℕ) : Prop :=
  ∃ k : ℕ, 0 < k ∧ k ≤ B ∧ x+k*Q ∈ S ∧ x+k*Q+k*Q ∈ S

def RothBlock (D B : ℕ) : Prop :=
  0 < B ∧ ∀ T : Finset ℕ, T ⊆ range B → ThreeAPFree (T : Set ℕ) → D*T.card ≤ B

theorem block_exists (D : ℕ) (hd : 0 < D) : ∃ B, RothBlock D B := by
  let δ : ℝ := 1 / D
  obtain ⟨B,hB⟩ := exists_gt (cornersTheoremBound (δ/3))
  refine ⟨B, lt_of_le_of_lt (Nat.zero_le _) hB, ?_⟩
  intro T ht hf
  by_contra! h
  have hd' : 0 < (D:ℝ) := by exact_mod_cast hd
  refine roth_3ap_theorem_nat δ (by unfold δ; positivity) hB.le T ht ?_ hf
  rw [show δ = 1/(D:ℝ) from rfl,one_div,inv_mul_le_iff₀ hd']
  exact_mod_cast h.le

theorem offset_free {S : Finset ℕ} {Q B : ℕ} (h : ∀ x ∈ S, ¬Step S Q B x)
    {T : Finset ℕ} (ht : T ⊆ range B) (v : ℕ)
    (hv : ∀ i ∈ T, v+i*Q ∈ S) : ThreeAPFree (T : Set ℕ) := by
  have he (i j k : ℕ) (hi : i ∈ T) (hj : j ∈ T) (hk : k ∈ T)
      (hm : i+k = j+j) (hl : i < k) : False := by
    have hj' := mem_range.mp (ht hj)
    let t := j-i
    have hj0 : i+t = j := by unfold t; omega
    have hk0 : i+t+t = k := by unfold t; omega
    refine h _ (hv i hi) ⟨t,by unfold t; omega,by unfold t; omega,?_,?_⟩
    · rw [add_assoc, ← add_mul, hj0]
      exact hv j hj
    · rw [add_assoc v, ← add_mul, add_assoc v, ← add_mul, hk0]
      exact hv k hk
  apply threeAPFree_iff_eq_right.mpr
  intro i hi j hj k hk heq
  rcases lt_trichotomy i k with hl|hl|hl
  · exact (he i j k hi hj hk heq hl).elim
  · exact hl
  · exact (he k j i hk hj hi (by omega) hl).elim

theorem one_block {S : Finset ℕ} {Q B D : ℕ} (hb : RothBlock D B)
    (h : ∀ x ∈ S, ¬Step S Q B x)
    {F : Finset ℕ} (hf : F ⊆ S) (v : ℕ) (g : ℕ → ℕ)
    (hg : ∀ x ∈ F, g x < B ∧ v+g x*Q = x) : D*F.card ≤ B := by
  let T := F.image g
  have ht : T ⊆ range B := by
    intro i hi
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
    exact mem_range.mpr (hg x hx).1
  have hv : ∀ i ∈ T, v+i*Q ∈ S := by
    intro i hi
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
    rw [(hg x hx).2]
    exact hf hx
  have hi : Set.InjOn g F := by
    intro x hx y hy he
    exact (hg x hx).2.symm.trans ((congrArg (fun z => v+z*Q) he).trans (hg y hy).2)
  have he : T.card = F.card := card_image_of_injOn hi
  rw [← he]
  exact hb.2 T ht (offset_free h ht v hv)

#print axioms block_exists
#print axioms offset_free
#print axioms one_block
end Erdos688.Return
