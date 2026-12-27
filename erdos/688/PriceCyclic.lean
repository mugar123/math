import PricePack

/-!
# Certificados de precios · Sumas de todos los residuos de un primo

El argumento es válido para cualquier módulo positivo. La igualdad
comprobada es una igualdad de naturales, una vez acotadas las cifras.
-/

namespace Erdos688.Price
open Finset

/-- Suma sobre los índices que dan el resto j al dividir por p. -/
def load (m : ℕ) (u : ℕ → ℕ) (p j : ℕ) : ℕ :=
  ∑ i ∈ range m, if i % p = j then u i else 0

def cyc (z p : ℕ) : ℕ := z % (B^p-1)

theorem load_le (m : ℕ) (u : ℕ → ℕ) (p j : ℕ) :
    load m u p j ≤ ∑ i ∈ range m, u i := by
  apply sum_le_sum
  intro i _
  split <;> simp

theorem load_pack (m : ℕ) (u : ℕ → ℕ) {p : ℕ} (hp : 0 < p) :
    pack p (load m u p) = ∑ i ∈ range m, B^(i%p)*u i := by
  simp only [pack, load, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_eq_single_of_mem (i%p) (mem_range.mpr (Nat.mod_lt i hp))]
  · simp
  · intro j _ hj
    simp [Ne.symm hj]

theorem pow_mod (i p : ℕ) : B^i ≡ B^(i%p) [MOD B^p-1] := by
  have he : B^p ≡ 1 [MOD B^p-1] := by
    have hu : B^p-1+1 ≡ 1 [MOD B^p-1] := by simp [Nat.ModEq]
    rwa [Nat.sub_add_cancel (power_pos p)] at hu
  have hw := (he.pow (i/p)).mul_left (B^(i%p))
  rwa [← pow_mul, ← pow_add, Nat.mod_add_div, one_pow, mul_one] at hw

theorem pack_modEq (m p : ℕ) (u : ℕ → ℕ) :
    pack m u ≡ ∑ i ∈ range m, B^(i%p)*u i [MOD B^p-1] := by
  induction m with
  | zero => simp [pack, Nat.ModEq]
  | succ m ih =>
    rw [pack_next, sum_range_succ]
    exact ih.add ((pow_mod m p).mul_right _)

theorem strong_pack_bound {p : ℕ} (hp : 0 < p)
    {v : ℕ → ℕ} (h : ∀ i < p, v i < guard) :
    pack p v < B^p-1 := by
  rw [← ones_mul, const_pack]
  apply sum_lt_sum
  · intro i hi
    have hv := h i (mem_range.mp hi)
    exact Nat.mul_le_mul_left _ (hv.le.trans (by decide : guard ≤ B-1))
  · have hv := h 0 hp
    exact ⟨0,mem_range.mpr hp,Nat.mul_lt_mul_of_pos_left
      (hv.trans_le (by decide : guard ≤ B-1)) (power_pos 0)⟩

theorem cyc_eq {m p : ℕ} {u : ℕ → ℕ} (hu : ∑ i ∈ range m, u i < guard)
    (hp : 0 < p) : cyc (pack m u) p = pack p (load m u p) := by
  have h := pack_modEq m p u
  rw [← load_pack m u hp] at h
  have hlt : pack p (load m u p) < B^p-1 :=
    strong_pack_bound hp fun j _ => (load_le m u p j).trans_lt hu
  exact Eq.trans h (Nat.mod_eq_of_lt hlt)

theorem cyc_digit {m p : ℕ} {u : ℕ → ℕ} (hu : ∑ i ∈ range m, u i < guard)
    {j : ℕ} (hj : j < p) : dig (cyc (pack m u) p) j = load m u p j := by
  rw [cyc_eq hu (Nat.zero_lt_of_lt hj)]
  exact dig_pack (fun i _ =>
    ((load_le _ _ _ i).trans_lt hu).trans_le (by decide : guard ≤ B)) hj

theorem cyc_total {m : ℕ} {u : ℕ → ℕ} (hu : ∑ i ∈ range m, u i < guard) :
    cyc (pack m u) 1 = ∑ i ∈ range m, u i := by
  rw [cyc_eq hu (by decide)]
  simp [pack, load, Nat.mod_one]

end Erdos688.Price
