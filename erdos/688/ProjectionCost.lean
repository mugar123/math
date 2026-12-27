import RowBlock
import Varnavides
import RowPartition

/-!
# Erdős 688 · De las proyecciones al recuento en todos los bloques

Si A reúne las posiciones de un bloque de longitud Rq, el término de
diferencias se puede truncar en O(R). Al interpolar con el exponente
11/6 de las proyecciones, la pérdida queda en O(R^(5/11) |A|).
-/

namespace Erdos688.AP
open Window PrimeBridge Bands Finset

def factor (D C P : ℕ) := (2*D)^5 * C^6 * P + 1

theorem interpolate (D C P R B z u v : ℕ) (hb : R^5 ≤ B^11)
    (hu : u^6 ≤ P * v^11) (hz : z ≤ 2*D*R) (hz' : z ≤ C*u) :
    z ≤ factor D C P * B * v := by
  let L := (2*D)^5 * C^6 * P
  have hL : L ≤ (factor D C P)^11 := by
    exact (Nat.le_succ L).trans (Nat.le_self_pow (by decide) _)
  apply (Nat.pow_le_pow_iff_left (by decide : 11 ≠ 0)).mp
  calc
    z^11 = z^5 * z^6 := by ring
    _ ≤ (2*D*R)^5 * (C*u)^6 :=
      Nat.mul_le_mul (Nat.pow_le_pow_left hz _) (Nat.pow_le_pow_left hz' _)
    _ = ((2*D)^5 * C^6) * (R^5 * u^6) := by ring
    _ ≤ ((2*D)^5 * C^6) * (B^11 * (P * v^11)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul hb hu)
    _ = L * (B*v)^11 := by unfold L; ring
    _ ≤ (factor D C P)^11 * (B*v)^11 := Nat.mul_le_mul_right _ hL
    _ = _ := by ring

/-- La implicación se formula primero para cualquier constante de proyección P. -/
theorem projection_block (D C P : ℕ)
    (hap : ∀ (A : Finset ℕ) (b L t a : ℕ), 0 < t → A ⊆ Ico b (b+L) →
      D * (A.filter fun m => a % t = m % t).card ≤
        L/t + C * (1 + ((steps A).filter fun s => t ∣ s).card))
    (hproj : ∀ A : Finset ℕ, (steps A).card^6 ≤ P * A.card^11)
    (n : ℕ) (a : ℕ → ℕ) (R B b q : ℕ) (A : Finset ℕ) (hpow : R^5 ≤ B^11)
    (hl : (lower n).length ≤ R) (hcl : C * (lower n).length ≤ R)
    (had : Admissible n q) (hA : A ⊆ Ico b (b+R*q))
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hs : ((lower n).map (fun p => R / p)).sum ≤ R) :
    D * (∑ m ∈ A, (j n a m - 1)) ≤ 2*R + factor D C P * B * A.card := by
  let X := ∑ m ∈ A, (j n a m - 1)
  have he : D * X ≤ R + C * ((lower n).length + (steps A).card) :=
    row_block D C hap n a R b q A had hA hm hs
  have ht : X ≤ R + (lower n).length :=
    row_block_trivial n a R b q A had hA hm hs
  rw [Nat.mul_add] at he
  have h₁ : D*X ≤ 2*D*R := (Nat.mul_le_mul_left D (show X ≤ 2*R by omega)).trans
    (le_of_eq (by ring))
  have h := interpolate D C P R B (D*X-2*R) _ _ hpow (hproj A) (by omega) (by omega)
  change D * X ≤ _
  omega

theorem projection_bound (D P : ℕ) (hproj : ∀ A : Finset ℕ, (steps A).card^6 ≤ P * A.card^11) :
    ∃ C : ℕ, ∀ (n R B : ℕ) (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      0 < R → R^5 ≤ B^11 → C * (lower n).length ≤ R → (lower n).length ≤ R →
      ((lower n).map (fun p => R/p)).sum ≤ R → simpleSum n ≤ n →
      (smallPrimes n).length * R ≤ n →
      D * (∑ m ∈ H, d n a m * (j n a m - 1)) ≤
        4*n + factor D C P * B * (∑ m ∈ H, d n a m) := by
  obtain ⟨C,hap⟩ := ap_count D
  refine ⟨C,?_⟩
  intro n R B a H hh hR hpow hcl hl hs hsum ht
  apply all_rows_bound a R D (factor D C P * B) (fun m => j n a m - 1) hh hsum ht
  intro q hq i
  have had := (mem_primes n q).mp (List.mem_filter.mp (List.mem_toFinset.mp hq)).1
  exact projection_block D C P hap hproj n a R B (i*(R*q)) q _ hpow hl hcl had
    (chunk_inside a H q R i (Nat.mul_pos hR ((prime_iff_isPrime q).mpr had.1).pos))
    (chunk_property a q R i hh) hs

#print axioms interpolate
#print axioms projection_block
#print axioms projection_bound
end Erdos688.AP
