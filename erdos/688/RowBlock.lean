import Steps
import SmallWindow

/-!
# Erdős 688 · Incidencias en un bloque de una fila

En una clase de paso q, cada primo p distinto de q selecciona una clase
de paso p*q. Una diferencia positiva de tamaño a lo sumo n divisible por q
puede ser divisible por un solo primo admisible adicional.
-/
namespace Erdos688.AP

open PrimeBridge Window Finset

private theorem residue_bound (A : Finset ℕ) (b L t a : ℕ)
    (hA : A ⊆ Ico b (b+L)) :
    (A.filter fun m => a % t = m % t).card ≤ L/t + 1 := by
  rw [← card_range (L/t + 1)]
  refine card_le_card_of_injOn (fun m => (m-b)/t) ?_ ?_
  · intro m hm
    have hh := mem_Ico.mp (hA (mem_filter.mp hm).1)
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (by omega)))
  · intro m hm k hk he
    obtain ⟨hma,hme⟩ := mem_filter.mp hm
    obtain ⟨hka,hke⟩ := mem_filter.mp hk
    have hbm := (mem_Ico.mp (hA hma)).1
    have hbk := (mem_Ico.mp (hA hka)).1
    have hr : (m-b) % t = (k-b) % t :=
      Nat.ModEq.sub_right hbm hbk (show m ≡ k [MOD t] from hme.symm.trans hke)
    change (m-b)/t = (k-b)/t at he
    have he' := congrArg (fun u => t*u) he
    have := Nat.mod_add_div (m-b) t
    have := Nat.mod_add_div (k-b) t
    omega

private theorem lower_adm {n p : ℕ} (hp : p ∈ (lower n).toFinset) :
    Admissible n p :=
  (mem_primes n p).mp (List.mem_filter.mp (List.mem_filter.mp (List.mem_toFinset.mp hp)).1).1

private theorem row_sum (n q : ℕ) (a : ℕ → ℕ) (A : Finset ℕ) :
    (∑ m ∈ A, (j n a m - 1)) ≤
      ∑ p ∈ (lower n).toFinset.erase q, (A.filter fun m => a p % p = m % p).card := by
  simp only [card_filter]
  rw [sum_comm]
  apply sum_le_sum
  intro m _
  rw [← card_filter, filter_erase, j, ← Energy.degree_hits a m (lower_nodup n), Energy.degree]
  by_cases h : q ∈ (lower n).toFinset.filter fun p => a p % p = m % p
  · rw [card_erase_of_mem h]
  · rw [erase_eq_of_notMem h]
    exact Nat.sub_le _ _

private theorem one_factor {n q d : ℕ} (hq : Admissible n q) (hd : 0 < d) (hdn : d ≤ n) :
    (((lower n).toFinset.erase q).filter fun p => p*q ∣ d).card ≤ 1 := by
  let S := ((lower n).toFinset.erase q).filter fun p => p*q ∣ d
  change S.card ≤ 1
  by_cases h : S.Nonempty
  · obtain ⟨p,hp⟩ := h
    have hqd : q ∣ d := dvd_trans (Nat.dvd_mul_left q p) (mem_filter.mp hp).2
    have hc : (insert q S).card ≤ 2 := by
      apply Centers.one_center (Nat.zero_le n) hdn (Nat.ne_of_gt hd)
      intro r hr
      rcases mem_insert.mp hr with rfl | hr
      · exact ⟨hq, by simp [Nat.mod_eq_zero_of_dvd hqd]⟩
      obtain ⟨hr',hrd⟩ := mem_filter.mp hr
      have hrd' : r ∣ d := dvd_trans (Nat.dvd_mul_right r q) hrd
      exact ⟨lower_adm (mem_erase.mp hr').2, by simp [Nat.mod_eq_zero_of_dvd hrd']⟩
    rw [card_insert_of_notMem (show q ∉ S by simp [S])] at hc
    omega
  · simp [not_nonempty_iff_eq_empty.mp h]

private theorem factor_sum (n q : ℕ) (E : Finset ℕ) (hq : Admissible n q)
    (he : ∀ d ∈ E, 0 < d ∧ d ≤ n) :
    (∑ p ∈ (lower n).toFinset.erase q, (E.filter fun d => p*q ∣ d).card) ≤ E.card := by
  simp only [card_filter]
  rw [sum_comm]
  calc
    _ ≤ ∑ _d ∈ E, 1 := by
      apply sum_le_sum
      intro d hd
      rw [← card_filter]
      exact one_factor hq (he d hd).1 (he d hd).2
    _ = _ := by simp

/-- La clase simultánea de p y q se obtiene mediante el teorema chino del resto. -/
private theorem combine (n : ℕ) (a : ℕ → ℕ) (q : ℕ) (A : Finset ℕ)
    (had : Admissible n q) (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (p : ℕ) (hp : p ∈ (lower n).toFinset.erase q) :
    ∃ r : ℕ, (A.filter fun m => a p % p = m % p) =
      (A.filter fun m => r % (p*q) = m % (p*q)) := by
  obtain ⟨hne,hp'⟩ := mem_erase.mp hp
  have hc := coprime_of_distinct_primes (lower_adm hp').1 had.1 hne
  obtain ⟨r,hrp,hrq⟩ := Nat.chineseRemainder hc (a p) (a q)
  refine ⟨r, filter_congr ?_⟩
  intro m hma
  change a p ≡ m [MOD p] ↔ r ≡ m [MOD p*q]
  rw [← Nat.modEq_and_modEq_iff_modEq_mul hc]
  exact ⟨fun h => ⟨hrp.trans h, hrq.trans (hm m hma).2⟩, fun h => hrp.symm.trans h.1⟩

theorem row_aux (D C n : ℕ) (a : ℕ → ℕ) (R q : ℕ) (A E : Finset ℕ)
    (had : Admissible n q) (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hs : ((lower n).map (fun p => R / p)).sum ≤ R)
    (he : ∀ d ∈ E, 0 < d ∧ d ≤ n)
    (hap : ∀ t r : ℕ, 0 < t →
      D * (A.filter fun m => r % t = m % t).card ≤
        (R*q)/t + C * (1 + (E.filter fun d => t ∣ d).card)) :
    D * (∑ m ∈ A, (j n a m - 1)) ≤ R + C * ((lower n).length + E.card) := by
  let S := (lower n).toFinset.erase q
  have hq : 0 < q := lt_of_lt_of_le (by decide : 0 < 2) had.1.1
  have hdiv : (∑ p ∈ S, R/p) ≤ R := by
    refine (sum_le_sum_of_subset (erase_subset q (lower n).toFinset)).trans ?_
    rw [List.sum_toFinset _ (lower_nodup n)]
    exact hs
  have hcard : S.card ≤ (lower n).length := by
    exact card_erase_le.trans (List.toFinset_card_of_nodup (lower_nodup n)).le
  refine (Nat.mul_le_mul_left D (row_sum n q a A)).trans ?_
  rw [mul_sum]
  calc
    _ ≤ ∑ p ∈ S, (R/p + C * (1 + (E.filter fun d => p*q ∣ d).card)) := by
      apply sum_le_sum
      intro p hp
      obtain ⟨r,hr⟩ := combine n a q A had hm p hp
      have hp0 : 0 < p :=
        lt_of_lt_of_le (by decide : 0 < 2) (lower_adm (mem_erase.mp hp).2).1.1
      have hx := hap (p*q) r (Nat.mul_pos hp0 hq)
      rw [Nat.mul_div_mul_right _ _ hq] at hx
      rw [hr]
      exact hx
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, sum_add_distrib, sum_const, smul_eq_mul, Nat.mul_one]
      exact Nat.add_le_add hdiv (Nat.mul_le_mul_left _
        (Nat.add_le_add hcard (factor_sum n q E had he)))

/-- Cota de incidencias por las diferencias de progresiones de longitud tres. -/
theorem row_block (D C : ℕ)
    (hap : ∀ (A : Finset ℕ) (b L t a : ℕ), 0 < t → A ⊆ Ico b (b+L) →
      D * (A.filter fun m => a % t = m % t).card ≤
        L/t + C * (1 + ((steps A).filter fun s => t ∣ s).card))
    (n : ℕ) (a : ℕ → ℕ) (R b q : ℕ) (A : Finset ℕ)
    (had : Admissible n q) (hA : A ⊆ Ico b (b+R*q))
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hs : ((lower n).map (fun p => R / p)).sum ≤ R) :
    D * (∑ m ∈ A, (j n a m - 1)) ≤ R + C * ((lower n).length + (steps A).card) := by
  refine row_aux D C n a R q A (steps A) had hm hs ?_
    (fun t r ht => hap A b (R*q) t r ht hA)
  intro d hd
  obtain ⟨hpos,x,_,hx,_⟩ := (mem_steps A d).mp hd
  exact ⟨hpos,(Nat.le_add_left d x).trans (hm _ hx).1⟩

/-- Sin usar progresiones basta contar los miembros de cada clase en el bloque. -/
theorem row_block_trivial (n : ℕ) (a : ℕ → ℕ) (R b q : ℕ) (A : Finset ℕ)
    (had : Admissible n q) (hA : A ⊆ Ico b (b+R*q))
    (hm : ∀ m ∈ A, m ≤ n ∧ a q % q = m % q)
    (hs : ((lower n).map (fun p => R / p)).sum ≤ R) :
    (∑ m ∈ A, (j n a m - 1)) ≤ R + (lower n).length := by
  have hh := row_aux 1 1 n a R q A ∅ had hm hs (by simp)
    (fun t r _ => by simpa using residue_bound A b (R*q) t r hA)
  simpa using hh

#print axioms row_block
#print axioms row_block_trivial
end Erdos688.AP
