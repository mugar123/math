import LocalReduction

/-!
# Erdős 688 · Un umbral enorme en la primera pregunta local

Cuando p es mayor que L/2, todas las clases pueden pasar por el único
punto ⌊L/2⌋+1. La cota elemental de Chebyshev garantiza que algunos
intervalos de esta forma tienen demasiados primos para la desigualdad
finita, aun por encima de 2^110000. La afirmación eventual sigue abierta.
-/

namespace Erdos688.Local
open Finset

theorem central_union {L p : ℕ} (h : L/2 ≤ p) :
    (covered L p (fun _ => L/2+1)).card ≤ 1 := by
  have hs : covered L p (fun _ => L/2+1) ⊆ {L/2+1} := by
    intro x hx
    obtain ⟨hx,q,hq,he⟩ := mem_filter.mp hx
    obtain ⟨hxl,hxu⟩ := mem_Icc.mp hx
    have hpq := (mem_Ioc.mp (mem_filter.mp hq).1).1
    have he' : L/2+1 ≡ x [MOD q] := he
    exact mem_singleton.mpr (le_antisymm (he'.symm.le_of_lt_add (by omega))
      (he'.le_of_lt_add (by omega)))
  simpa only [card_singleton] using card_le_card hs

theorem central_floors {L p : ℕ} (h : L/2 ≤ p) :
    floorSum L p = (mods L p).card := by
  unfold floorSum
  rw [← Nat.mul_one (mods L p).card, ← sum_const_nat (s := mods L p) (m := 1) (f := fun q => L/q)]
  · intro q hq
    have hq' := mem_Ioc.mp (mem_filter.mp hq).1
    have hpos := (mem_filter.mp hq).2.pos
    exact le_antisymm (Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega)))
      ((Nat.le_div_iff_mul_le hpos).mpr (by omega))

theorem central_parameters {L p : ℕ} (hL : 65536 ≤ L) (hp : L/2 < p) :
    L^9 < p^16 := by
  have ht := Nat.pow_lt_pow_left (show L < 2*p by omega) (by decide : 16 ≠ 0)
  rw [mul_pow] at ht
  have hs : 2^16 ≤ L^7 := hL.trans (Nat.le_self_pow (by decide) _)
  apply lt_of_mul_lt_mul_left _ (Nat.zero_le (2^16))
  exact (Nat.mul_le_mul_right (L^9) hs).trans_lt
    (by rw [← pow_add]; exact ht)

private theorem dyadic_count {L : ℕ} (hL : 65536 ≤ L)
    (h : ∀ p : ℕ, p.Prime → L/2 < p → p ≤ L → L^9 < p^16 → ¬ Fails L p) :
    221000 * L.primeCounting ≤ 221000 * (L/2).primeCounting + L + 1221000 := by
  let D := mods L (L/2)
  have hs : L.primesLE ⊆ (L/2).primesLE ∪ D := by
    intro p hp
    obtain ⟨hle,hp⟩ := Nat.mem_primesLE.mp hp
    by_cases h : p ≤ L/2
    · exact mem_union.mpr (.inl (Nat.mem_primesLE.mpr ⟨h,hp⟩))
    exact mem_union.mpr (.inr (mem_filter.mpr ⟨mem_Ioc.mpr ⟨lt_of_not_ge h,hle⟩,hp⟩))
  have hc := (card_le_card hs).trans (card_union_le _ _)
  rw [Nat.primesLE_card_eq_primeCounting, Nat.primesLE_card_eq_primeCounting] at hc
  by_cases hd : D.Nonempty
  · let p := D.min' hd
    have hp : p ∈ D := min'_mem _ _
    obtain ⟨hp',hpr⟩ := mem_filter.mp hp
    obtain ⟨hpl,hpu⟩ := mem_Ioc.mp hp'
    have hsub : D ⊆ insert p (mods L p) := by
      intro q hq
      have hle : p ≤ q := min'_le _ _ hq
      by_cases he : q = p
      · exact mem_insert.mpr (.inl he)
      obtain ⟨hi,hpr'⟩ := mem_filter.mp hq
      exact mem_insert.mpr (.inr (mem_filter.mpr
        ⟨mem_Ioc.mpr ⟨by omega,(mem_Ioc.mp hi).2⟩,hpr'⟩))
    have hc' := (card_le_card hsub).trans (card_insert_le _ _)
    have hrow : 221000 * floorSum L p ≤
        1000000 * (covered L p (fun _ => L/2+1)).card + L :=
      le_of_not_gt fun hlt => h p hpr hpl hpu (central_parameters hL hpl)
        ⟨fun _ => L/2+1,hlt⟩
    rw [central_floors hpl.le] at hrow
    have hv := central_union hpl.le
    omega
  · rw [not_nonempty_iff_eq_empty.mp hd, card_empty] at hc
    omega

private theorem many_primes {d : ℕ} (hd : 7 ≤ 2^d) :
    2^d ≤ d * (2^d).primeCounting := by
  have h := (Chebyshev.psi_ge_of_seven_le hd).trans
    (Chebyshev.psi_le_primeCounting_mul_log (2^d))
  have hpos := Real.log_pos (by norm_num : (1:ℝ) < 2)
  have he : Real.log (((2:ℕ)^d:ℕ):ℝ) = d * Real.log 2 := by
    rw [Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
  rw [he, ← mul_assoc, mul_comm _ (d:ℝ)] at h
  exact_mod_cast (le_of_mul_le_mul_right h hpos)

private theorem combine (L a b d T : ℕ)
    (hstep : 221000*a ≤ 221000*b + L + 1221000)
    (hh : 221000*b ≤ 2*(L/2) + 221000*(T+1) + 1221000*d) :
    221000*a ≤ 2*L + 221000*(T+1) + 1221000*(d+1) := by
  have hL : 2*(L/2) ≤ L := by omega
  rw [Nat.mul_succ]
  linarith only [hL, hstep, hh]

private theorem chain {T N : ℕ} (ht : 65536 ≤ T)
    (h : ∀ L : ℕ, T ≤ L → L ≤ N → ∀ p : ℕ, p.Prime → L/2 < p → p ≤ L →
      L^9 < p^16 → ¬ Fails L p) (d : ℕ) :
    ∀ L : ℕ, L ≤ N → L ≤ 2^d*T →
      221000 * L.primeCounting ≤ 2*L + 221000*(T+1) + 1221000*d := by
  have base (L : ℕ) : L.primeCounting ≤ L + 1 := Nat.count_le Nat.Prime
  induction d with
  | zero =>
    intro L _ hl
    have := base L
    rw [pow_zero, one_mul] at hl
    omega
  | succ d ih =>
    intro L hn hl
    by_cases htl : T ≤ L
    · have hstep := dyadic_count (ht.trans htl) (h L htl hn)
      rw [pow_succ, Nat.mul_right_comm] at hl
      have hh := ih (L/2) (by omega) (by omega)
      exact combine _ _ _ _ _ hstep hh
    · have := base L
      omega

private theorem fail_between {T N : ℕ} (ht : 65536 ≤ T) (hn : N = 2^32*T)
    (hm : N ≤ 110032 * N.primeCounting) :
    ∃ L p : ℕ, T ≤ L ∧ L ≤ N ∧ p.Prime ∧ L/2 < p ∧ p ≤ L ∧ L^9 < p^16 ∧ Fails L p := by
  by_contra! h
  have h' := chain (N:=N) ht (fun L hl hu p => h L p hl hu) 32 N le_rfl hn.le
  norm_num only [show (2:ℕ)^32 = 4294967296 by decide] at hn
  omega

-- Trabajar con exponentes simbólicos mantiene el cálculo en potencias de tamaño fijo.
private theorem lower_pow {d : ℕ} (h : 16 ≤ d) : 65536 ≤ (2:ℕ)^d :=
  (show 65536 ≤ (2:ℕ)^16 by decide).trans (Nat.pow_le_pow_right (by decide) h)

private theorem symbolic_failure (d : ℕ) (hl : 16 ≤ d) (hu : 32+d ≤ 110032) :
    ∃ L p : ℕ, 2^d ≤ L ∧ L ≤ 2^(32+d) ∧ p.Prime ∧ L/2 < p ∧ p ≤ L ∧
      L^9 < p^16 ∧ Fails L p := by
  have hm := many_primes (d:=32+d)
    ((show 7 ≤ 65536 by decide).trans (lower_pow (by omega)))
  exact fail_between (lower_pow hl) (pow_add (2:ℕ) 32 d)
    (hm.trans (Nat.mul_le_mul_right _ hu))

/-- El enunciado eventual LocalUnion solo sería posible tras un umbral muy grande. -/
theorem finite_failure :
    ∃ L p : ℕ, 2^110000 ≤ L ∧ L ≤ 2^(32+110000) ∧ p.Prime ∧ L/2 < p ∧ p ≤ L ∧
      L^9 < p^16 ∧ Fails L p :=
  symbolic_failure 110000 (by decide) (by decide)

#print axioms central_union
#print axioms central_floors
#print axioms central_parameters
#print axioms finite_failure
end Erdos688.Local
