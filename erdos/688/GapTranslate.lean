import OverlapKernel

/-!
# Erdős 688 · Pares ponderados tras un traslado común

Se fija el sitio m y se cuentan los desplazamientos j. La clase de j se
escribe como (p−1) a(p) + m para admitir cualquier representante de a(p).
-/

namespace Erdos688.GapTranslate
open Finset Energy Sync

private theorem degree_swap {S : Finset ℕ} (a : ℕ → ℕ) (m j : ℕ)
    (hs : ∀ p ∈ S, p.Prime) :
    degree S (fun p => (p - 1) * a p + m) j = degree S (fun p => a p + j) m := by
  apply congrArg Finset.card
  refine filter_congr fun p hp => ?_
  have he : a p + ((p - 1) * a p + m) ≡ m [MOD p] := by
    rw [← Nat.add_assoc, Nat.add_comm (a p), ← Nat.succ_mul, Nat.succ_eq_add_one,
      Nat.sub_add_cancel (hs p hp).pos]
    exact Nat.ModEq.modulus_mul_add
  change (p - 1) * a p + m ≡ j [MOD p] ↔ a p + j ≡ m [MOD p]
  exact ⟨fun h => (h.symm.add_left (a p)).trans he,
    fun h => Nat.ModEq.add_left_cancel' (a p) (he.trans h.symm)⟩

private theorem pair_real (d : ℕ) : (d : ℝ) * d - d = (pairs d : ℝ) := by
  cases d with
  | zero => simp [pairs]
  | succ d => simp [pairs, Nat.cast_add]; ring

/-- A sitio fijo, el error de redondeo se paga una vez por pareja. -/
private theorem at_site {h : ℕ} {S : Finset ℕ} (a : ℕ → ℕ) (m : ℕ) {κ : ℝ}
    (hs : ∀ p ∈ S, p.Prime)
    (hk : (S.card : ℝ)^2 ≤ h * (weight S * weight S - Sync.diag S - κ)) :
    h * κ ≤ ∑ j ∈ Icc 1 h, (pairs (degree S (fun p => a p + j) m) : ℝ) := by
  have hi : Window.interval h = Icc 1 h := by
    ext x
    simp only [Window.interval, List.mem_toFinset, List.mem_range'_1, mem_Icc]
    omega
  have hr := (abs_le.mp (together_round h S S (fun p => (p - 1) * a p + m) hs hs)).1
  simp only [together, inter_self, hi, pair_real, degree_swap a m _ hs] at hr
  linarith only [hr, hk]

/-- Un mismo traslado alcanza la cota para la suma ponderada de pares ordenados. -/
theorem pick {n h : ℕ} {S : Finset ℕ} (a : ℕ → ℕ) {w : ℕ → ℝ} {κ : ℝ}
    (hh : 1 ≤ h) (hs : ∀ p ∈ S, p.Prime)
    (hw : ∀ m ∈ Icc 1 n, 0 ≤ w m) (hm : ∑ m ∈ Icc 1 n, w m = 1)
    (hk : (S.card : ℝ)^2 ≤ h * (weight S * weight S - Sync.diag S - κ)) :
    ∃ j ∈ Icc 1 h, κ ≤ ∑ m ∈ Icc 1 n, w m * (pairs (degree S (fun p => a p + j) m) : ℝ) := by
  apply exists_le_of_sum_le (show (Icc 1 h).Nonempty from ⟨1, mem_Icc.mpr ⟨le_rfl, hh⟩⟩)
  rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel, sum_comm]
  calc
    _ = ∑ m ∈ Icc 1 n, w m * (h * κ) := by rw [← sum_mul, hm, one_mul]
    _ ≤ _ := by
      refine sum_le_sum fun m hm' => ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (at_site a m hs hk) (hw m hm')

#print axioms pick

end Erdos688.GapTranslate
