import Peak

/-!
# Erdős 688 · Estabilidad bajo cambios de residuos

Al cambiar algunas clases de una cobertura, cualquier hueco nuevo pertenecía
a una de las clases que se cambiaron. La pérdida se controla por la suma de
sus capacidades, incluso si la lista de posibles excepciones tiene repeticiones.
-/

namespace Erdos688.Peak

open PrimeBridge

def exceptionCost (n : ℕ) (ps : List ℕ) : ℕ :=
  (ps.map (fun p => (n + p - 1) / p)).sum

private def affected (n : ℕ) (a : ℕ → ℕ) (p : ℕ) : List ℕ :=
  if 0 < p then classMembers n p (a p) else []

private theorem affected_le (n : ℕ) (a : ℕ → ℕ) (ps : List ℕ) :
    (ps.flatMap (affected n a)).length ≤ exceptionCost n ps := by
  induction ps with
  | nil => simp [exceptionCost]
  | cons p ps ih =>
    rw [List.flatMap_cons, List.length_append, exceptionCost, List.map_cons, List.sum_cons]
    refine Nat.add_le_add ?_ ih
    unfold affected
    split
    · exact class_upper n p _ (by assumption)
    · exact Nat.zero_le _

/-- Solo hay que controlar los cambios en los primos admisibles. -/
theorem holes_le_exceptionCost {n : ℕ} {a a' : ℕ → ℕ} {ps : List ℕ}
    (hcov : Covers n a)
    (hchange : ∀ p : ℕ, Admissible n p → a' p % p ≠ a p % p → p ∈ ps) :
    (holes n a').length ≤ exceptionCost n ps := by
  have hn : (holes n a').Nodup := List.Nodup.sublist List.filter_sublist (List.nodup_range' 1)
  have hsub : holes n a' ⊆ ps.flatMap (affected n a) := by
    intro m hm
    obtain ⟨hmem, hzero⟩ := List.mem_filter.mp hm
    obtain ⟨hl, hu⟩ := List.mem_range'_1.mp hmem
    have hu' : m ≤ n := by omega
    obtain ⟨p, hp, he⟩ := hcov m hl hu'
    have hpos : 0 < p := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp.1.1
    have hne : a' p % p ≠ a p % p := by
      intro heq
      have hhit := (mem_hits n a' m p).mpr ⟨hp, heq.trans he⟩
      have hlen : 0 < total (primes n) a' m :=
        List.length_pos_iff_exists_mem.mpr ⟨p, hhit⟩
      exact Nat.ne_of_gt hlen (beq_iff_eq.mp hzero)
    refine List.mem_flatMap.mpr ⟨p, hchange p hp hne, ?_⟩
    rw [affected, ite_eq_left hpos]
    exact (mem_classMembers n p (a p) m).mpr ⟨⟨hl, hu'⟩, he⟩
  exact Nat.le_trans (hn.length_le_of_subset hsub) (affected_le n a ps)

/-- Se conservan las clases de los primos grandes y las de los primos pequeños
    que ya pasan por alguno de los dos centros. -/
theorem perturb_two_centers {n b c : ℕ} {a : ℕ → ℕ} {ps : List ℕ}
    (hcov : Covers n a)
    (hex : ∀ p : ℕ, Admissible n p → p*p ≤ n →
      a p % p ≠ b % p → a p % p ≠ c % p → p ∈ ps) :
    ∃ a' : ℕ → ℕ, (∀ p : ℕ, Admissible n p → p*p ≤ n →
      a' p % p = b % p ∨ a' p % p = c % p) ∧ (holes n a').length ≤ exceptionCost n ps := by
  let a' := fun p : ℕ =>
    if p ∈ smallPrimes n ∧ a p % p ≠ b % p ∧ a p % p ≠ c % p then b else a p
  refine ⟨a', ?_, holes_le_exceptionCost hcov ?_⟩
  · intro p hp hsmall
    have hmem : p ∈ smallPrimes n :=
      List.mem_filter.mpr ⟨(mem_primes n p).mpr hp, decide_eq_true hsmall⟩
    unfold a'
    split
    · exact Or.inl rfl
    · rename_i hnot
      by_cases hb : a p % p = b % p
      · exact Or.inl hb
      · exact Or.inr (Classical.byContradiction fun hc => hnot ⟨hmem, hb, hc⟩)
  · intro p hp hne
    unfold a' at hne
    split at hne
    · rename_i h
      exact hex p hp (of_decide_eq_true (List.mem_filter.mp h.1).2) h.2.1 h.2.2
    · exact False.elim (hne rfl)

#print axioms holes_le_exceptionCost
#print axioms perturb_two_centers

end Erdos688.Peak
