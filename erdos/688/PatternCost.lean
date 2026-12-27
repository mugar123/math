import RowBlock
import RowPartition
import RothPattern
import APScales

/-!
# Erdős 688 · Control de las filas por dos aplicaciones de Roth

La misma familia de diferencias E sirve para todos los módulos de un
bloque. Interpolar con |E|⁴ ≤ P |A|⁷ introduce el patternFactor R^(3/7).
-/

open Filter
namespace Erdos688.AP
open Window PrimeBridge Bands Finset

def patternFactor (D C P : ℕ) := (2*D)^3 * C^4 * P + 1

theorem pattern_interpolate (D C P R B z u v : ℕ) (hb : R^3 ≤ B^7)
    (hu : u^4 ≤ P * v^7) (hz : z ≤ 2*D*R) (hz' : z ≤ C*u) :
    z ≤ patternFactor D C P * B * v := by
  let L := (2*D)^3 * C^4 * P
  have hL : L ≤ (patternFactor D C P)^7 := by
    exact (Nat.le_succ L).trans (Nat.le_self_pow (by decide) _)
  apply (Nat.pow_le_pow_iff_left (by decide : 7 ≠ 0)).mp
  calc
    z^7 = z^3 * z^4 := by ring
    _ ≤ (2*D*R)^3 * (C*u)^4 :=
      Nat.mul_le_mul (Nat.pow_le_pow_left hz _) (Nat.pow_le_pow_left hz' _)
    _ = ((2*D)^3 * C^4) * (R^3 * u^4) := by ring
    _ ≤ ((2*D)^3 * C^4) * (B^7 * (P * v^7)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul hb hu)
    _ = L * (B*v)^7 := by unfold L; ring
    _ ≤ (patternFactor D C P)^7 * (B*v)^7 := Nat.mul_le_mul_right _ hL
    _ = _ := by ring

/-- La implicación se formula primero para cualquier constante de proyección P. -/
theorem pattern_block (D C P : ℕ)
    (hpattern : ∀ A : Finset ℕ, ∃ E : Finset ℕ, E ⊆ steps A ∧
      E.card ^ 4 ≤ P * A.card ^ 7 ∧ ∀ (b L t a : ℕ), 0 < t → A ⊆ Ico b (b+L) →
      D * (A.filter fun m => a % t = m % t).card ≤
        L/t + C * (1 + (E.filter fun s => t ∣ s).card))
    (n : ℕ) (a : ℕ → ℕ) (R B b q : ℕ) (A : Finset ℕ) (hpow : R^3 ≤ B^7)
    (hl : (lower n).length ≤ R) (hcl : C * (lower n).length ≤ R)
    (had : Admissible n q) (hA : A ⊆ Ico b (b+R*q))
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hs : ((lower n).map (fun p => R / p)).sum ≤ R) :
    D * (∑ m ∈ A, (j n a m - 1)) ≤ 2*R + patternFactor D C P * B * A.card := by
  let X := ∑ m ∈ A, (j n a m - 1)
  obtain ⟨E,hE,hproj,hap⟩ := hpattern A
  have he : D * X ≤ R + C * ((lower n).length + E.card) := by
    refine row_aux D C n a R q A E had hm hs ?_
      (fun t r ht => hap b (R*q) t r ht hA)
    intro d hd
    obtain ⟨hpos,x,_,hx,_⟩ := (mem_steps A d).mp (hE hd)
    exact ⟨hpos,(Nat.le_add_left d x).trans (hm _ hx).1⟩
  have ht : X ≤ R + (lower n).length :=
    row_block_trivial n a R b q A had hA hm hs
  rw [Nat.mul_add] at he
  have h₁ : D*X ≤ 2*D*R := (Nat.mul_le_mul_left D (show X ≤ 2*R by omega)).trans
    (le_of_eq (by ring))
  have h := pattern_interpolate D C P R B (D*X-2*R) _ _ hpow hproj (by omega) (by omega)
  change D * X ≤ _
  omega

theorem pattern_bound (D : ℕ) :
    ∃ C P : ℕ, ∀ (n R B : ℕ) (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      0 < R → R^3 ≤ B^7 → C * (lower n).length ≤ R → (lower n).length ≤ R →
      ((lower n).map (fun p => R/p)).sum ≤ R → simpleSum n ≤ n →
      (smallPrimes n).length * R ≤ n →
      D * (∑ m ∈ H, d n a m * (j n a m - 1)) ≤
        4*n + patternFactor D C P * B * (∑ m ∈ H, d n a m) := by
  obtain ⟨C,P,hpattern⟩ := pattern_count D
  refine ⟨C,P,?_⟩
  intro n R B a H hh hR hpow hcl hl hs hsum ht
  apply all_rows_bound a R D (patternFactor D C P * B) (fun m => j n a m - 1) hh hsum ht
  intro q hq i
  have had := (mem_primes n q).mp (List.mem_filter.mp (List.mem_toFinset.mp hq)).1
  exact pattern_block D C P hpattern n a R B (i*(R*q)) q _ hpow hl hcl had
    (chunk_inside a H q R i (Nat.mul_pos hR ((prime_iff_isPrime q).mpr had.1).pos))
    (chunk_property a q R i hh) hs

/-- El término mixto d·j también incluye la diagonal. -/
theorem eventual_pattern_mixed (D : ℕ) {b : ℝ} (hb : b < 439/700) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), H ⊆ interval n →
      (H.card:ℝ) ≤ (n:ℝ)^b → D * (∑ m ∈ H, d n a m * j n a m) ≤ n := by
  obtain ⟨C,P,hc⟩ := pattern_bound (5*D)
  let F := patternFactor (5*D) C P
  filter_upwards [eventually_scale C, pattern_short_sum (F+5*D) hb]
    with n hs he a H hh hH
  obtain ⟨hpos,hcl,hl,hf,hq,ht⟩ := hs
  have hh' := hc n (scale n) (patternWeight n) a H hh hpos (pattern_scale_pow n) hcl hl hf hq ht
  have hx : (F * patternWeight n + 5*D) * (∑ m ∈ H, d n a m) ≤ n := by
    refine le_trans (Nat.mul_le_mul_right _ ?_) (he a H hh hH)
    rw [Nat.add_mul]
    omega
  rw [Nat.add_mul] at hx
  have ht' : (∑ m ∈ H, d n a m * j n a m) ≤
      (∑ m ∈ H, d n a m * (j n a m - 1)) + (∑ m ∈ H, d n a m) := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun m _ => ?_
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left _ (by omega)
  unfold F at hx
  have h5 := Nat.mul_le_mul_left (5*D) ht'
  rw [Nat.mul_add, Nat.mul_assoc 5 D] at h5
  omega

#print axioms eventual_pattern_mixed
#print axioms pattern_interpolate
#print axioms pattern_block
#print axioms pattern_bound
end Erdos688.AP
