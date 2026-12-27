import PriceCyclic

/-!
# Certificados de precios · Comparar todas las cifras simultáneamente

En cada cifra se suma la guarda 2^31 antes de restar. Así la resta es
exacta cifra a cifra. Exigir que siga encendida la guarda equivale a
una cota superior para cada carga.
-/

namespace Erdos688.Price
open Finset

def permits (z p t : ℕ) : Bool :=
  decide (t < guard) &&
    ((((guard+t) * ones p - cyc z p) &&& (guard * ones p)) == guard * ones p)

def avoids (z p a : ℕ) : Bool :=
  dig (cyc z p) ((a+p-1)%p) == 0

theorem pack_complement {p c : ℕ} {u : ℕ → ℕ} (h : ∀ i < p, u i ≤ c) :
    c * ones p - pack p u = pack p (fun i => c-u i) := by
  have he : pack p (fun i => c-u i) + pack p u = c * ones p := by
    rw [const_pack]
    unfold pack
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i hi
    rw [← mul_add, Nat.sub_add_cancel (h i (mem_range.mp hi))]
  exact Nat.sub_eq_of_eq_add he.symm

theorem permits_ok {m p t : ℕ} {u : ℕ → ℕ} (hu : ∑ i ∈ range m, u i < guard)
    (ht : permits (pack m u) p t = true) {j : ℕ} (hj : j < p) :
    load m u p j ≤ t := by
  simp only [permits, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at ht
  have hb : guard+t < B :=
    lt_of_lt_of_le (Nat.add_lt_add_left ht.1 guard) (by decide : guard+guard ≤ B)
  have hc : ∀ i < p, load m u p i ≤ guard+t :=
    fun i _ => le_trans ((load_le _ _ _ i).trans_lt hu).le (Nat.le_add_right _ _)
  have he := congrArg (fun z => dig z j) ht.2
  simp only [dig_and, dig_const (by decide : guard < B) hj] at he
  rw [cyc_eq hu (Nat.zero_lt_of_lt hj), pack_complement hc,
    dig_pack (fun i _ => lt_of_le_of_lt (Nat.sub_le _ _) hb) hj] at he
  have hl : guard ≤ guard+t-load m u p j :=
    le_trans he.symm.le Nat.and_le_left
  omega

theorem avoids_ok {m p a : ℕ} {u : ℕ → ℕ} (hu : ∑ i ∈ range m, u i < guard)
    (hp : 0 < p) (ha : avoids (pack m u) p a = true)
    {i : ℕ} (hi : i < m) (hs : i+1 ≡ a [MOD p]) :
    u i = 0 := by
  have hx : i ≡ a+p-1 [MOD p] := by
    apply Nat.ModEq.add_right_cancel' 1
    rw [Nat.sub_add_cancel (by omega : 1 ≤ a+p)]
    exact hs.trans (by simp [Nat.ModEq])
  simp only [avoids, beq_iff_eq] at ha
  rw [cyc_digit hu (Nat.mod_lt _ hp)] at ha
  have h : u i ≤ load m u p ((a+p-1)%p) := by
    unfold load
    have hc : i % p = (a+p-1) % p := hx
    apply le_trans _ (single_le_sum (f := fun x => if x % p = (a+p-1)%p then u x else 0)
      (fun _ _ => Nat.zero_le _) (mem_range.mpr hi))
    simp [hc]
  exact Nat.eq_zero_of_le_zero (ha ▸ h)

end Erdos688.Price
