import PriceOrder
import Mathlib.Data.Nat.ChineseRemainder

/-!
# Certificados de precios · Integridad de los intervalos de primos

Para la exclusión basta que la lista admita todos los primos del tramo.
La suma puede cobrar capacidad de más. Al prefijo se le exige además
que todos los módulos sean primos para aplicar el teorema chino.
-/

namespace Erdos688.Price
open Finset CoverMask

theorem trial_prime {p : ℕ} (hp : p.Prime) {k : ℕ} (hk : k ≤ p-2) :
    trial p k = true := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have h := hp.two_le
    have nd := (Nat.prime_def_lt'.mp hp).2 (k+2) (by omega) (by omega)
    rw [trial, Bool.and_eq_true]
    refine ⟨?_,ih (by omega)⟩
    simp [Nat.dvd_iff_mod_eq_zero] at nd
    simp [nd]

def candidates (lo hi k : ℕ) : List ℕ :=
  (List.range (hi+1)).filter fun p =>
    decide (lo ≤ p) && trial p (min k (p-2))

theorem candidates_mem {p lo hi : ℕ} (hp : p.Prime)
    (hl : lo ≤ p) (hr : p ≤ hi) (k : ℕ) : p ∈ candidates lo hi k := by
  have ht := trial_prime hp (min_le_right k (p-2))
  simp [candidates, hl, hr, ht]

/-- Todas las familias de primos que aparecen a lo largo de un bloque. -/
def Complete (q r : ℕ) (ps : List ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → q ≤ p → p ≤ r → p ∈ ps

theorem complete_of_check {q r k : ℕ} {ps : List ℕ}
    (h : candidates q r k = ps) : Complete q r ps := by
  subst ps
  exact fun _ hp hl hr => candidates_mem hp hl hr k

def Prefix (S : ℕ) (ps : List ℕ) : Prop :=
  0 < S ∧ ∀ p ∈ ps, Nat.Prime p ∧ p ∣ S

theorem Prefix.phase {ps : List ℕ} {S : ℕ} (h : Prefix S ps) (a : ℕ → ℕ) :
    ∃ r : ℕ, r < S ∧ ∀ p ∈ ps, a p ≡ r [MOD p] := by
  let t := ps.toFinset
  have hp : ∀ p ∈ t, Nat.Prime p := fun p ht => (h.2 p (List.mem_toFinset.mp ht)).1
  have hn : ∀ p ∈ t, p ≠ 0 := fun p ht => (hp p ht).ne_zero
  have hpair : Set.Pairwise (t : Set ℕ) (fun x y => Nat.Coprime x y) :=
    fun p h1 q h2 hne => (Nat.coprime_primes (hp p h1) (hp q h2)).mpr hne
  obtain ⟨v,hv⟩ := Nat.chineseRemainderOfFinset a (fun x => x) t hn hpair
  refine ⟨v%S,Nat.mod_lt _ h.1,fun p ht => ?_⟩
  have he : v ≡ v%S [MOD S] := by simp [Nat.ModEq]
  exact (hv p (List.mem_toFinset.mpr ht)).symm.trans (he.of_dvd (h.2 p ht).2)

end Erdos688.Price
