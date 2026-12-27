import CoverCut
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
# Certificados de precios · Aritmética posicional

La cifra i corresponde al sitio i+1. La base de 32 bits permite usar
las operaciones de naturales del núcleo en todas las comprobaciones.
-/

namespace Erdos688.Price
open Finset

def B : ℕ := 2^32
def guard : ℕ := 2^31
def limit : ℕ := 2^20

theorem base_one : 1 < B := by decide
theorem base_pos : 0 < B := Nat.zero_lt_of_lt base_one
theorem power_pos (n : ℕ) : 0 < B^n := pow_pos base_pos _

def pack (n : ℕ) (u : ℕ → ℕ) : ℕ := ∑ i ∈ range n, B^i * u i
def dig (z i : ℕ) : ℕ := z / B^i % B
def ones (n : ℕ) : ℕ := (B^n-1)/(B-1)

theorem pack_next (n : ℕ) (u : ℕ → ℕ) :
    pack (n+1) u = pack n u + B^n * u n :=
  sum_range_succ _ _

theorem pack_lt {n : ℕ} {u : ℕ → ℕ} (h : ∀ i < n, u i < B) :
    pack n u < B^n := by
  induction n with
  | zero => simp [pack]
  | succ n ih =>
    rw [pack_next, pow_succ]
    have hn := ih (fun i hi => h i (by omega))
    calc
      _ < B^n + B^n*u n := Nat.add_lt_add_right hn _
      _ = B^n*(u n+1) := by rw [Nat.mul_succ, Nat.add_comm]
      _ ≤ _ := Nat.mul_le_mul_left _ (h n (by omega))

theorem unpack (n z : ℕ) : pack n (dig z) = z % B^n := by
  induction n with
  | zero => simp [pack, Nat.mod_one]
  | succ n ih => rw [pack_next, ih, Nat.mod_pow_succ]; rfl

theorem pack_mod {m : ℕ} {u : ℕ → ℕ} (h : ∀ i < m, u i < B)
    {k : ℕ} (hk : k ≤ m) : pack m u % B^k = pack k u := by
  induction m, hk using Nat.le_induction with
  | base => exact Nat.mod_eq_of_lt (pack_lt h)
  | succ m hm ih =>
    have hd : B^k ∣ B^m * u m := dvd_mul_of_dvd_left (pow_dvd_pow _ hm) _
    rw [pack_next, Nat.add_mod, Nat.mod_eq_zero_of_dvd hd, Nat.add_zero, Nat.mod_mod]
    exact ih fun i hi => h i (by omega)

theorem dig_pack {m : ℕ} {u : ℕ → ℕ} (h : ∀ i < m, u i < B) {i : ℕ}
    (hi : i < m) : dig (pack m u) i = u i := by
  have he := Nat.mod_pow_succ (x := pack m u) (b := B) (k := i)
  rw [pack_mod h hi, pack_mod h hi.le, pack_next] at he
  exact Nat.mul_left_cancel (power_pos _) (Nat.add_left_cancel he.symm)

theorem dig_and (x y i : ℕ) :
    dig (x &&& y) i = (dig x i &&& dig y i) := by
  simp only [dig, B, ← Nat.pow_mul, Nat.and_div_two_pow, Nat.and_mod_two_pow]

theorem ones_pow (m : ℕ) :
    (B-1)*pack m (fun _ => 1) + 1 = B^m := by
  induction m with
  | zero => simp [pack]
  | succ m ih =>
    rw [pack_next, Nat.mul_one, pow_succ, Nat.mul_add, add_right_comm, ih]
    have he : B-1+1 = B := Nat.sub_add_cancel base_one.le
    calc
      _ = B^m * (B-1+1) := by ring
      _ = _ := by rw [he]

theorem ones_pack (m : ℕ) : ones m = pack m (fun _ => 1) := by
  unfold ones
  rw [← ones_pow m, Nat.add_sub_cancel, Nat.mul_div_cancel_left _ (by have := base_one; omega)]

theorem ones_mul (m : ℕ) : (B-1)*ones m = B^m-1 := by
  rw [ones_pack, ← ones_pow m, Nat.add_sub_cancel]

theorem const_pack (m c : ℕ) : c * ones m = pack m (fun _ => c) := by
  rw [ones_pack]
  simp only [pack, mul_sum, Nat.mul_one]
  exact sum_congr rfl fun i _ => mul_comm _ _

theorem dig_const {m i c : ℕ} (hc : c < B) (hi : i < m) :
    dig (c * ones m) i = c := by
  rw [const_pack]
  exact dig_pack (fun _ _ => hc) hi

/-- El propio cálculo recorta cada cifra a 20 bits. -/
def masked (m x : ℕ) : ℕ := x &&& ((limit-1) * ones m)

theorem masked_eq (m x : ℕ) : pack m (dig (masked m x)) = masked m x := by
  rw [unpack]
  have h : (limit-1) * ones m < B^m := by
    rw [const_pack]
    exact pack_lt (fun _ _ => by decide)
  exact Nat.mod_eq_of_lt (lt_of_le_of_lt Nat.and_le_right h)

theorem dig_masked {m i : ℕ} (x : ℕ) (hi : i < m) :
    dig (masked m x) i < limit := by
  rw [masked, dig_and, dig_const (by decide : limit-1 < B) hi]
  exact lt_of_le_of_lt Nat.and_le_right (by decide)

theorem total_small {m : ℕ} (x : ℕ) (hm : m < 2048) :
    ∑ i ∈ range m, dig (masked m x) i < guard := by
  have he : ∑ i ∈ range m, dig (masked m x) i ≤ ∑ _i ∈ range m, limit :=
    sum_le_sum fun i hi => (dig_masked x (mem_range.mp hi)).le
  simp only [sum_const, card_range, smul_eq_mul] at he
  have h := Nat.mul_le_mul_right limit (show m ≤ 2047 by omega)
  exact lt_of_le_of_lt (he.trans h) (by decide)

end Erdos688.Price
