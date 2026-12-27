import MixSupport

/-!
# Un solo traslado para el cruce entre dos franjas disjuntas

Se cuenta sobre el índice del traslado antes de sumarlo contra el peso.
-/

namespace Erdos688.Mix
open Finset Energy Sync

private theorem swap {S : Finset ℕ} (a : ℕ → ℕ) (i j : ℕ)
    (hs : ∀ p ∈ S, p.Prime) :
    degree S (fun p => (p-1) * a p + i) j = degree S (fun p => a p + j) i := by
  apply congrArg Finset.card
  refine filter_congr fun p hp => ?_
  have he : a p + ((p - 1) * a p + i) ≡ i [MOD p] := by
    rw [← Nat.add_assoc, Nat.add_comm (a p), ← Nat.succ_mul, Nat.succ_eq_add_one,
      Nat.sub_add_cancel (hs p hp).pos]
    exact Nat.ModEq.modulus_mul_add
  change (p - 1) * a p + i ≡ j [MOD p] ↔ a p + j ≡ i [MOD p]
  exact ⟨fun h => (h.symm.add_left (a p)).trans he,
    fun h => Nat.ModEq.add_left_cancel' (a p) (he.trans h.symm)⟩

theorem at_site {h : ℕ} {S T : Finset ℕ} (a : ℕ → ℕ) (i : ℕ) {κ : ℝ}
    (hs : ∀ p ∈ S, p.Prime) (ht : ∀ p ∈ T, p.Prime) (hd : Disjoint S T)
    (hk : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - κ)) :
    h * κ ≤ ∑ j ∈ Icc 1 h, (degree S (fun p => a p + j) i:ℝ) *
      degree T (fun p => a p + j) i := by
  have hr := (abs_le.mp (together_round h S T (fun p => (p-1)*a p+i) hs ht)).1
  have hz : ∀ z : ℕ → ℕ, ∀ t, degree ∅ z t = 0 := by simp [degree]
  have hw : Sync.diag ∅ = 0 := by simp [Sync.diag]
  simp only [together, disjoint_iff_inter_eq_empty.mp hd, positions,
    hw, hz, Nat.cast_zero, sub_zero, swap a i _ hs, swap a i _ ht] at hr
  linarith only [hr,hk]

theorem pick {n h : ℕ} {S T : Finset ℕ} (a : ℕ → ℕ) {w : ℕ → ℝ} {κ : ℝ}
    (hh : 1 ≤ h) (hs : ∀ p ∈ S, p.Prime) (ht : ∀ p ∈ T, p.Prime)
    (hd : Disjoint S T) (hw : ∀ i ∈ Icc 1 n, 0 ≤ w i) (hm : ∑ i ∈ Icc 1 n, w i = 1)
    (hk : (S.card:ℝ) * T.card ≤ h * (weight S * weight T - κ)) :
    ∃ j ∈ Icc 1 h, κ ≤ ∑ i ∈ Icc 1 n, w i *
      ((degree S (fun p => a p + j) i:ℝ) * degree T (fun p => a p + j) i) := by
  apply exists_le_of_sum_le (show (Icc 1 h).Nonempty from ⟨1, mem_Icc.mpr ⟨le_rfl,hh⟩⟩)
  rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel, sum_comm]
  calc
    _ = ∑ i ∈ Icc 1 n, w i * (h * κ) := by rw [← sum_mul, hm, one_mul]
    _ ≤ _ := by
      refine sum_le_sum fun i hi => ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (at_site a i hs ht hd hk) (hw i hi)

#print axioms at_site
#print axioms pick

end Erdos688.Mix
