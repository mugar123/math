import LocalProblem

/-!
# Erdős 688 · Pasar de una unión local a una fila de la cobertura

Sea r el primer entero positivo de la clase de p. Los primeros ⌊n/p⌋
representantes r + (i−1)p contienen una copia de la unión local tras
elegir las clases de los índices por el teorema chino del resto.
Cada posición m aporta a lo sumo su multiplicidad menos uno al total
de filas activas, pues el primo incidente mayor no tiene socio mayor.
-/

namespace Erdos688.Local
open PrimeBridge Finset

private theorem residue_succ (x t : ℕ) (ht : 0 < t) :
    ((x + (t-1)) % t + 1) % t = x % t := by
  rw [Nat.mod_add_mod, show x + (t-1) + 1 = x+t by omega, Nat.add_mod_right]

/-- El desplazamiento por una unidad permite obtener un índice positivo
    también cuando el representante suministrado por CRT es cero. -/
private theorem index_exists {p q : ℕ} (a : ℕ → ℕ) (hp : Blueprint.IsPrime p)
    (hq : q.Prime) (hlt : p < q) :
    ∃ b : ℕ, ∀ i : ℕ, 1 ≤ i → b % q = i % q →
      a q % q = ((a p + (p-1)) % p + 1 + p*(i-1)) % q := by
  have hc := coprime_of_distinct_primes hp ((prime_iff_isPrime q).mp hq) hlt.ne
  obtain ⟨x,hx,hx'⟩ := crt_exists hc hq.pos (a p + (p-1)) (a q + (q-1))
  refine ⟨x/p + 1, ?_⟩
  intro i hi he
  have h : x/p + 1 - 1 ≡ i - 1 [MOD q] :=
    Nat.ModEq.sub_right (Nat.le_add_left _ _) hi he
  rw [Nat.add_sub_cancel] at h
  have hm : a q % q = (x+1) % q := by
    rw [← Nat.mod_add_mod x q 1, hx', residue_succ _ _ hq.pos]
  rw [hm, ← hx]
  have hr := Nat.ModEq.add_left (x % p + 1) (Nat.ModEq.mul_left p h)
  rw [show x % p + 1 + p*(x/p) = x+1 by have := Nat.mod_add_div x p; omega] at hr
  exact hr

theorem transfer (n p : ℕ) (a : ℕ → ℕ) (hp : p ∈ (smallPrimes n).toFinset) :
    ∃ b : ℕ → ℕ, (covered (n/p) p b).card ≤ rowActive n a p := by
  have had := (mem_primes n p).mp (List.mem_filter.mp (List.mem_toFinset.mp hp)).1
  have hpos : 0 < p := lt_of_lt_of_le (by decide : 0 < 2) had.1.1
  let r := (a p + (p-1)) % p + 1
  let f := fun i : ℕ => r + p*(i-1)
  have he (q : ℕ) : ∃ v : ℕ, q ∈ mods (n/p) p →
      ∀ i : ℕ, 1 ≤ i → v % q = i % q → a q % q = f i % q := by
    by_cases h : q ∈ mods (n/p) p
    · obtain ⟨hq,hprime⟩ := mem_filter.mp h
      obtain ⟨v,hv⟩ := index_exists a had.1 hprime (mem_Ioc.mp hq).1
      exact ⟨v,fun _ => hv⟩
    · exact ⟨0,fun h' => (h h').elim⟩
  choose b hb using he
  refine ⟨b,card_le_card_of_injOn f ?_ ?_⟩
  · intro i hi
    obtain ⟨hi',q,hq,hbq⟩ := mem_filter.mp hi
    obtain ⟨hl,hu⟩ := mem_Icc.mp hi'
    refine mem_filter.mpr ⟨List.mem_toFinset.mpr (List.mem_range'_1.mpr ?_), ?_,
      q,hq,hb q hq i hl hbq⟩
    · have h₁ := (Nat.mul_le_mul_left p hu).trans (Nat.mul_div_le n p)
      have h₂ : p*(i-1)+p = p*i := by rw [← Nat.mul_succ, show (i-1).succ = i by omega]
      have h₃ := Nat.mod_lt (a p + (p-1)) hpos
      unfold f r
      omega
    · unfold f r
      rw [Nat.add_mul_mod_self_left, residue_succ _ _ hpos]
  · intro i hi j hj hij
    have hl := (mem_Icc.mp (mem_filter.mp hi).1).1
    have hl' := (mem_Icc.mp (mem_filter.mp hj).1).1
    have he : i-1 = j-1 := Nat.eq_of_mul_eq_mul_left hpos (Nat.add_left_cancel hij)
    omega

theorem active_at (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    ((smallPrimes n).toFinset.filter fun p =>
      a p % p = m % p ∧ ∃ q ∈ mods (n/p) p, a q % q = m % q).card ≤
        total (primes n) a m - 1 := by
  let T := (hits (primes n) a m).toFinset
  let U := (smallPrimes n).toFinset.filter fun p =>
    a p % p = m % p ∧ ∃ q ∈ mods (n/p) p, a q % q = m % q
  have he : T.card = total (primes n) a m :=
    List.toFinset_card_of_nodup (hits_nodup n a m)
  have hu : ∀ p ∈ U, p ∈ T ∧ ∃ q ∈ T, p < q := by
    intro p hp
    obtain ⟨hp',hpm,q,hq,hqm⟩ := mem_filter.mp hp
    have had := (mem_primes n p).mp (List.mem_filter.mp (List.mem_toFinset.mp hp')).1
    obtain ⟨hq',hprime⟩ := mem_filter.mp hq
    obtain ⟨hlt,hle⟩ := mem_Ioc.mp hq'
    have hqu : Admissible n q :=
      ⟨(prime_iff_isPrime q).mp hprime, had.2.1.trans_le (Nat.pow_le_pow_left hlt.le 25),
        hle.trans (Nat.div_le_self n p)⟩
    exact ⟨List.mem_toFinset.mpr ((mem_hits n a m p).mpr ⟨had,hpm⟩),
      q,List.mem_toFinset.mpr ((mem_hits n a m q).mpr ⟨hqu,hqm⟩), hlt⟩
  rw [← he]
  change U.card ≤ T.card - 1
  rcases T.eq_empty_or_nonempty with ht | ht
  · have h := card_le_card (show U ⊆ T from fun p hp => (hu p hp).1)
    simp [ht] at h
    simp [h]
  · have hsub : U ⊆ T.erase (T.max' ht) := by
      intro p hp
      obtain ⟨hpt,q,hq,hlt⟩ := hu p hp
      exact mem_erase.mpr ⟨(hlt.trans_le (T.le_max' q hq)).ne,hpt⟩
    rw [← card_erase_of_mem (T.max'_mem ht)]
    exact card_le_card hsub

theorem sum_active (n : ℕ) (a : ℕ → ℕ) :
    (∑ p ∈ (smallPrimes n).toFinset, rowActive n a p) ≤ Rows.redundancy n a := by
  simp only [rowActive, card_filter, Rows.redundancy]
  rw [sum_comm]
  apply sum_le_sum
  intro m _
  rw [← card_filter]
  exact active_at n a m

#print axioms transfer
#print axioms active_at
#print axioms sum_active
end Erdos688.Local
