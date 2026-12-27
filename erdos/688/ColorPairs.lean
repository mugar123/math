import MassLower

/-!
# Erdős 688 · Pares de primos pequeños del mismo color

Se aplica el recuento por congruencias en cada uno de k colores.
La desigualdad de Cauchy permite sumar las cotas independientemente
de la distribución de los primos entre los colores.
-/

namespace Erdos688.Color

open PrimeBridge Filter

variable {k : ℕ}

def colorHits (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) (i : Fin k) :=
  (smallHits n a m).filter (fun p => decide (χ p = i))

def same (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) :=
  ((List.range' 1 n).map (fun m => ∑ i : Fin k, pairs (colorHits n a χ m i).length)).sum

private def group (n : ℕ) (χ : ℕ → Fin k) (i : Fin k) :=
  (smallPrimes n).filter (fun p => decide (χ p = i))

private def mass (n : ℕ) (χ : ℕ → Fin k) (i : Fin k) :=
  ((group n χ i).map (fun p => n/p)).sum

private theorem color_sum (ps : List ℕ) (χ : ℕ → Fin k) (f : ℕ → ℕ) :
    (∑ i : Fin k, ((ps.filter (fun p => decide (χ p = i))).map f).sum) =
      (ps.map f).sum := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    have h (i : Fin k) :
        (((p :: ps).filter (fun q => decide (χ q = i))).map f).sum =
          (if χ p = i then f p else 0) +
            ((ps.filter (fun q => decide (χ q = i))).map f).sum := by
      by_cases he : χ p = i <;> simp [he]
    simp only [h, Finset.sum_add_distrib, ih, List.map_cons, List.sum_cons]
    simp

theorem colorHits_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (m : ℕ) :
    (∑ i : Fin k, (colorHits n a χ m i).length) = (smallHits n a m).length := by
  simpa [colorHits] using color_sum (smallHits n a m) χ (fun _ => 1)

private theorem mass_sum (n : ℕ) (χ : ℕ → Fin k) :
    (∑ i : Fin k, mass n χ i) = simpleSum n :=
  color_sum (smallPrimes n) χ (fun p => n / p)

private theorem group_sub (n : ℕ) (χ : ℕ → Fin k) (i : Fin k) :
    group n χ i ⊆ smallPrimes n := List.filter_sublist.subset

private theorem group_nd (n : ℕ) (χ : ℕ → Fin k) (i : Fin k) :
    (group n χ i).Nodup := List.Nodup.sublist List.filter_sublist (smallPrimes_nodup n)

private theorem same_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) :
    same n a χ = ∑ i : Fin k, jointCount n a (offDiag (group n χ i)) := by
  have he (m : ℕ) (i : Fin k) :
      ((offDiag (group n χ i)).filter (pairHit a m)).length =
        pairs (colorHits n a χ m i).length := by
    have hh : hits (group n χ i) a m = colorHits n a χ m i := by
      simp only [colorHits, smallHits_eq, hits, group, List.filter_filter, Bool.and_comm]
    unfold offDiag
    rw [filter_offDiag_aux, ← hh]
    exact offDiag_length _ (List.Nodup.sublist List.filter_sublist (group_nd n χ i))
  unfold same jointCount
  induction List.range' 1 n with
  | nil => simp
  | cons m ms ih =>
    simp only [List.map_cons, List.sum_cons, Finset.sum_add_distrib, he, ih]

private theorem group_primes (n : ℕ) (χ : ℕ → Fin k) (i : Fin k) :
    ∀ t ∈ offDiag (group n χ i), primePair t := by
  intro t ht
  obtain ⟨p, hp, hmap⟩ := List.mem_flatMap.mp ht
  obtain ⟨q, hfilter, rfl⟩ := List.mem_map.mp hmap
  obtain ⟨hq, hne⟩ := List.mem_filter.mp hfilter
  apply primePair_square n
  exact List.mem_flatMap.mpr ⟨p, group_sub n χ i hp, List.mem_map.mpr
    ⟨q, List.mem_filter.mpr ⟨group_sub n χ i hq, hne⟩, rfl⟩⟩

private theorem group_bound (n L : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k) (i : Fin k)
    (hL : ∀ p ∈ smallPrimes n, n / p ≤ L) :
    (mass n χ i)^2 ≤ n * jointCount n a (offDiag (group n χ i)) +
      (n * pairs (smallPrimes n).length + L * simpleSum n) := by
  have hpos : ∀ p ∈ group n χ i, 0 < p := by
    intro p hp
    have := ((mem_primes n p).mp (List.mem_filter.mp (group_sub n χ i hp)).1).1.1
    omega
  have hm : mass n χ i ≤ simpleSum n := by
    rw [← mass_sum n χ]
    exact Finset.single_le_sum (f := mass n χ) (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)
  have hl : (group n χ i).length ≤ (smallPrimes n).length := List.length_filter_le _ _
  have hp : (offDiag (group n χ i)).length ≤ pairs (smallPrimes n).length := by
    rw [offDiag_length _ (group_nd n χ i)]
    exact Nat.mul_le_mul hl (Nat.sub_le_sub_right hl 1)
  have hj := (joint_bounds n a _ (group_primes n χ i)).1
  rw [pow_two, ← Nat.add_assoc, ← Nat.mul_add]
  exact Nat.le_trans (rows_bound n L _ _ (group_nd n χ i) (fun _ h => h) hpos
      (fun p h => hL p (group_sub n χ i h)))
    (Nat.add_le_add (Nat.mul_le_mul_left n (Nat.add_le_add hj hp)) (Nat.mul_le_mul_left L hm))

/-- En cada uno de los k colores se permite todo el error de redondeo
    y de la diagonal. La desigualdad es uniforme en los residuos y colores. -/
theorem same_bound (n L : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin k)
    (hL : ∀ p ∈ smallPrimes n, n / p ≤ L) :
    (simpleSum n)^2 ≤ k * (n * same n a χ +
      k * (n * pairs (smallPrimes n).length + L * simpleSum n)) := by
  have hc := sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := mass n χ)
  rw [mass_sum, Finset.card_univ, Fintype.card_fin, Nat.cast_id] at hc
  refine Nat.le_trans hc (Nat.mul_le_mul_left k ?_)
  have hu := Finset.sum_le_sum (s := Finset.univ) (fun i _ => group_bound n L a χ i hL)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← same_sum, Finset.sum_const,
    Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hu
  exact hu

theorem same_lower (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 4)
    (hn : 1000000 ^ 25 ≤ n ^ 9)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hcap : 100000 * capacity n ≤ 102166 * n)
    (hs : 3285 * n ≤ 10000 * simpleSum n) :
    269 * n ≤ 10000 * same n a χ := by
  have hpos : 0 < n := by
    by_cases hz : n = 0
    · subst n
      simp at hn
    · exact Nat.pos_of_ne_zero hz
  have hsq := Nat.mul_le_mul hs hs
  rw [Nat.mul_mul_mul_comm 3285, Nat.mul_mul_mul_comm 10000] at hsq
  have hb := same_bound n _ a χ (small_quotient_bound n hn)
  rw [pow_two] at hb
  have he := errorTerm_bound n hlen hcap
  apply Nat.le_of_mul_le_mul_left _ hpos
  rw [Nat.mul_left_comm n 269, Nat.mul_left_comm n 10000]
  omega

/-- Al menos 0,0269 n pares ordenados de primos pequeños del mismo color
    inciden en un punto común, contados con su multiplicidad. -/
theorem eventually_same :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 4), 269 * n ≤ 10000 * same n a χ := by
  filter_upwards [eventually_ge_atTop (1000000 ^ 25 : ℕ), eventually_smallPrimes_length_sq,
    eventually_capacity_le, eventually_simpleSum_lower] with n hn hl hc hs a χ
  exact same_lower n a χ (hn.trans (Nat.le_self_pow (by decide) n)) hl hc hs

theorem same_lower_six (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6)
    (hn : 1000000 ^ 25 ≤ n ^ 9)
    (hlen : 1000000 * (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hcap : 100000 * capacity n ≤ 102166 * n)
    (hs : 3285 * n ≤ 10000 * simpleSum n) :
    179 * n ≤ 10000 * same n a χ := by
  have hpos : 0 < n := by
    by_cases hz : n = 0
    · subst n
      simp at hn
    · exact Nat.pos_of_ne_zero hz
  have hsq := Nat.mul_le_mul hs hs
  rw [Nat.mul_mul_mul_comm 3285, Nat.mul_mul_mul_comm 10000] at hsq
  have hb := same_bound n _ a χ (small_quotient_bound n hn)
  rw [pow_two] at hb
  have he := errorTerm_bound n hlen hcap
  apply Nat.le_of_mul_le_mul_left _ hpos
  rw [Nat.mul_left_comm n 179, Nat.mul_left_comm n 10000]
  omega

/-- Al menos 0,0179 n pares ordenados de primos pequeños del mismo color
    inciden en un punto común, contados con su multiplicidad. -/
theorem eventually_same_six :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (χ : ℕ → Fin 6), 179 * n ≤ 10000 * same n a χ := by
  filter_upwards [eventually_ge_atTop (1000000 ^ 25 : ℕ), eventually_smallPrimes_length_sq,
    eventually_capacity_le, eventually_simpleSum_lower] with n hn hl hc hs a χ
  exact same_lower_six n a χ (hn.trans (Nat.le_self_pow (by decide) n)) hl hc hs

#print axioms same_lower_six
#print axioms eventually_same_six
#print axioms colorHits_sum
#print axioms same_bound
#print axioms same_lower
#print axioms eventually_same
end Erdos688.Color
