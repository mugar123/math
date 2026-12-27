import Peak

/-! Erdős 688. Fuera de cada centro inciden a lo sumo dos de sus primos.
    La diferencia entre dos posiciones distintas es no nula y mide a lo sumo n. -/
namespace Erdos688.Centers

open PrimeBridge Finset

/-- El corte p > n^(9/25) hace que tres módulos tengan producto > n. -/
theorem triple_gt {n p q r : ℕ} (hp : Admissible n p) (hq : Admissible n q)
    (hr : Admissible n r) : n < p*q*r := by
  have hn : 0 < n := lt_of_lt_of_le (lt_of_lt_of_le (by decide : 0 < 2) hp.1.1) hp.2.2
  have h := Nat.mul_lt_mul_of_lt_of_lt
    (Nat.mul_lt_mul_of_lt_of_lt hp.2.1 hq.2.1) hr.2.1
  rw [← Nat.pow_add, ← Nat.pow_add, ← Nat.mul_pow, ← Nat.mul_pow] at h
  have h' := lt_of_le_of_lt (Nat.pow_le_pow_right hn (by decide : 25 ≤ 9+9+9)) h
  exact lt_of_not_ge (fun hle => (not_le_of_gt h') (Nat.pow_le_pow_left hle 25))

theorem one_center {n b m : ℕ} {S : Finset ℕ}
    (hb : b ≤ n) (hm : m ≤ n) (hmb : m ≠ b)
    (hs : ∀ p ∈ S, Admissible n p ∧ b % p = m % p) :
    S.card ≤ 2 := by
  apply le_of_not_gt
  intro hcard
  obtain ⟨p,hp,q,hq,r,hr,hpq,hpr,hqr⟩ := two_lt_card.mp hcard
  obtain ⟨hp',hpb⟩ := hs p hp
  obtain ⟨hq',hqb⟩ := hs q hq
  obtain ⟨hr',hrb⟩ := hs r hr
  have hdiff : ∀ s : ℕ, b % s = m % s → s ∣ (m-b)+(b-m) := by
    intro s he
    rcases Nat.le_total b m with h | h
    · rw [Nat.sub_eq_zero_of_le h, Nat.add_zero]
      exact (Nat.modEq_iff_dvd' h).mp he
    · rw [Nat.sub_eq_zero_of_le h, Nat.zero_add]
      exact (Nat.modEq_iff_dvd' h).mp he.symm
  have h1 := coprime_of_distinct_primes hp'.1 hq'.1 hpq
  have h2 := coprime_of_distinct_primes hp'.1 hr'.1 hpr
  have h3 := coprime_of_distinct_primes hq'.1 hr'.1 hqr
  have hd := (h2.mul_left h3).mul_dvd_of_dvd_of_dvd
    (h1.mul_dvd_of_dvd_of_dvd (hdiff p hpb) (hdiff q hqb)) (hdiff r hrb)
  have hlo := Nat.le_of_dvd (by omega : 0 < (m-b)+(b-m)) hd
  have hhi := triple_gt hp' hq' hr'
  omega

/-- Las clases proceden de dos centros. Los centros pueden coincidir. -/
theorem two_centers {n b c m : ℕ} {a : ℕ → ℕ} (hb : b ≤ n) (hc : c ≤ n)
    (hres : ∀ p : ℕ, Admissible n p → p*p ≤ n → a p % p = b % p ∨ a p % p = c % p)
    (hm : m ≤ n) (hmb : m ≠ b) (hmc : m ≠ c) :
    (smallHits n a m).length ≤ 4 := by
  let S := (smallHits n a m).toFinset
  let f := fun p : ℕ => b % p = m % p
  have hS : ∀ p ∈ S, (Admissible n p ∧ a p % p = m % p) ∧ p*p ≤ n :=
    fun p hp => (mem_smallHits n a m p).mp (List.mem_toFinset.mp hp)
  have h1 : (S.filter f).card ≤ 2 := by
    apply one_center hb hm hmb
    intro p hp
    obtain ⟨hp',hf⟩ := mem_filter.mp hp
    exact ⟨(hS p hp').1.1,hf⟩
  have h2 : (S.filter (fun p => ¬f p)).card ≤ 2 := by
    apply one_center hc hm hmc
    intro p hp
    obtain ⟨hp',hf⟩ := mem_filter.mp hp
    obtain ⟨⟨had,he⟩,hle⟩ := hS p hp'
    refine ⟨had, ?_⟩
    rcases hres p had hle with h | h
    · exact (hf (h.symm.trans he)).elim
    · exact h.symm.trans he
  rw [← List.toFinset_card_of_nodup (smallHits_nodup n a m)]
  change S.card ≤ 4
  rw [← card_filter_add_card_filter_not f]
  exact Nat.add_le_add h1 h2

#print axioms two_centers

end Erdos688.Centers
