import Eleven
import StairEnergy

/-!
# Erdős 688 · Pares de socios en una fila

Cada fila está indexada por un primo pequeño p y una posición m. Si p
incide en m, se cuentan los demás primos incidentes q > p que son
pequeños o forman con p un par del recuento por bloques. Dos socios
distintos de una misma fila forman una terna con p como primo menor.
-/

namespace Erdos688.Rows

open PrimeBridge Peak Stair Filter Finset

noncomputable def followers (n : ℕ) (a : ℕ → ℕ) (p m : ℕ) :=
  if p ∈ smallHits n a m then
    (hits (primes n) a m).toFinset.filter fun q =>
      p < q ∧ (q*q ≤ n ∨ (p,q) ∈ stair (1/2) n 128)
  else ∅

noncomputable def w (n : ℕ) (a : ℕ → ℕ) (p m : ℕ) := (followers n a p m).card

theorem mem_followers (n : ℕ) (a : ℕ → ℕ) (p m q : ℕ) :
    q ∈ followers n a p m ↔ p ∈ smallHits n a m ∧ q ∈ hits (primes n) a m ∧
      p < q ∧ (q*q ≤ n ∨ (p,q) ∈ stair (1/2) n 128) := by
  by_cases hp : p ∈ smallHits n a m <;> simp [followers, hp]

theorem w_zero {n p m : ℕ} {a : ℕ → ℕ} (h : p ∉ smallHits n a m) :
    w n a p m = 0 := by simp [w, followers, h]

def rowSum (n : ℕ) (f : ℕ → ℕ → ℕ) :=
  ∑ m ∈ (List.range' 1 n).toFinset, ∑ p ∈ (smallPrimes n).toFinset, f p m

noncomputable def active (n : ℕ) (a : ℕ → ℕ) :=
  rowSum n (fun p m => if 0 < w n a p m then 1 else 0)

noncomputable def wedges (n : ℕ) (a : ℕ → ℕ) :=
  rowSum n (fun p m => (w n a p m).choose 2)

private noncomputable def edges (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((stair (1/2) n 128).filter (pairHit a m)).toFinset

private theorem edge_hits {n m : ℕ} {a : ℕ → ℕ} {u : ℕ × ℕ} (hn : 1 < n)
    (hu : u ∈ edges n a m) :
    u.1 ∈ smallHits n a m ∧ u.2 ∈ hits (primes n) a m ∧
      u.1 < u.2 ∧ ¬ u.2*u.2 ≤ n ∧ u ∈ stair (1/2) n 128 := by
  obtain ⟨hst,hboth⟩ := List.mem_filter.mp (List.mem_toFinset.mp hu)
  obtain ⟨hp,hq,hpl,hql,_⟩ := stair_cut (by norm_num) (le_refl _) (by decide) hn hst
  simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hboth
  have he (r : ℕ) : (r : ℝ) ≤ (n : ℝ)^((1 : ℝ)/2) ↔ r*r ≤ n := by
    rw [← Real.sqrt_eq_rpow, Real.le_sqrt (Nat.cast_nonneg _) (Nat.cast_nonneg _), pow_two]
    exact_mod_cast Iff.rfl
  exact ⟨(mem_smallHits n a m _).mpr ⟨⟨hp,hboth.1⟩,(he _).mp hpl⟩,
    (mem_hits n a m _).mpr ⟨hq,hboth.2⟩, Nat.cast_lt.mp (hpl.trans_lt hql),
    fun h => hql.not_ge ((he _).mpr h), hst⟩

private theorem w_split {n : ℕ} (a : ℕ → ℕ) (m p : ℕ) (hn : 1 < n)
    (hp : p ∈ smallHits n a m) :
    w n a p m = ((smallHits n a m).toFinset.filter (fun q => p < q)).card +
      ((edges n a m).filter (fun u => u.1 = p)).card := by
  let A := (smallHits n a m).toFinset.filter (fun q => p < q)
  let B := (edges n a m).filter (fun u => u.1 = p)
  have he : followers n a p m = A ∪ B.image Prod.snd := by
    ext q
    rw [mem_followers, mem_union, mem_image]
    constructor
    · rintro ⟨_,hq,hlt,hsmall | hst⟩
      · exact Or.inl (mem_filter.mpr ⟨List.mem_toFinset.mpr (List.mem_filter.mpr
          ⟨hq,decide_eq_true hsmall⟩), hlt⟩)
      · have ha := ((mem_smallHits n a m p).mp hp).1.2
        have hb := ((mem_hits n a m q).mp hq).2
        have hpair : pairHit a m (p,q) = true := by simp [pairHit, ha, hb]
        exact Or.inr ⟨(p,q), mem_filter.mpr ⟨List.mem_toFinset.mpr
          (List.mem_filter.mpr ⟨hst,hpair⟩), rfl⟩, rfl⟩
    · rintro (ha | ⟨⟨x,y⟩,hb,rfl⟩)
      · obtain ⟨h,hlt⟩ := mem_filter.mp ha
        obtain ⟨hq,hs⟩ := List.mem_filter.mp (List.mem_toFinset.mp h)
        exact ⟨hp,hq,hlt,Or.inl (of_decide_eq_true hs)⟩
      · obtain ⟨he,hx⟩ := mem_filter.mp hb
        change x = p at hx
        subst x
        obtain ⟨_,hq,hlt,_,hst⟩ := edge_hits hn he
        exact ⟨hp,hq,hlt,Or.inr hst⟩
  have hd : Disjoint A (B.image Prod.snd) := by
    apply Finset.disjoint_left.mpr
    intro q ha hb
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hb
    have hs := (List.mem_filter.mp (List.mem_toFinset.mp (mem_filter.mp ha).1)).2
    exact (edge_hits hn (mem_filter.mp hu).1).2.2.2.1 (of_decide_eq_true hs)
  have hi : Set.InjOn Prod.snd (B : Set (ℕ × ℕ)) := by
    intro x hx y hy he'
    exact Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) he'
  rw [w, he, card_union_of_disjoint hd, card_image_of_injOn hi]

private theorem oriented (S : Finset ℕ) :
    2 * (∑ p ∈ S, (S.filter fun q => p < q).card) = pairs S.card := by
  have swap : (∑ p ∈ S, (S.filter fun q => p < q).card) =
      ∑ p ∈ S, (S.filter fun q => q < p).card := by
    simp only [card_filter]
    exact sum_comm
  have split (p : ℕ) (hp : p ∈ S) :
      (S.filter fun q => p < q).card + (S.filter fun q => q < p).card = S.card - 1 := by
    have hu : (S.filter fun q => p < q) ∪ (S.filter fun q => q < p) = S.erase p := by
      ext q
      simp only [mem_union, mem_filter, mem_erase]
      grind
    have hd : Disjoint (S.filter fun q => p < q) (S.filter fun q => q < p) :=
      Finset.disjoint_left.mpr fun _ h h' => (mem_filter.mp h).2.asymm (mem_filter.mp h').2
    rw [← card_union_of_disjoint hd, hu, card_erase_of_mem hp]
  rw [two_mul, show (∑ p ∈ S, (S.filter fun q => p < q).card) +
      (∑ p ∈ S, (S.filter fun q => p < q).card) =
      (∑ p ∈ S, (S.filter fun q => p < q).card) + (∑ p ∈ S, (S.filter fun q => q < p).card)
      from congrArg (_ + ·) swap, ← sum_add_distrib, sum_congr rfl split,
      sum_const, smul_eq_mul, pairs]

theorem row_identity {n : ℕ} (a : ℕ → ℕ) (m : ℕ) (hn : 1 < n) :
    2 * (∑ p ∈ (smallPrimes n).toFinset, w n a p m) =
      pairs (smallHits n a m).length + 2 * atPoint (1/2) n 128 a m := by
  let S := (smallHits n a m).toFinset
  have hs : S ⊆ (smallPrimes n).toFinset := by
    intro p hp
    have h := List.mem_toFinset.mp hp
    rw [smallHits_eq] at h
    exact List.mem_toFinset.mpr (List.mem_filter.mp h).1
  have hex : ∀ u ∈ edges n a m, u.1 ∈ S :=
    fun u hu => List.mem_toFinset.mpr (edge_hits hn hu).1
  have he : (edges n a m).card = atPoint (1/2) n 128 a m :=
    List.toFinset_card_of_nodup ((stair_nodup (le_refl _) (by decide) hn).filter _)
  have heq : S.card = (smallHits n a m).length :=
    List.toFinset_card_of_nodup (smallHits_nodup n a m)
  rw [← sum_subset hs (fun p _ h => w_zero (fun hp => h (List.mem_toFinset.mpr hp))),
    sum_congr rfl (fun p hp => w_split a m p hn (List.mem_toFinset.mp hp)),
    sum_add_distrib, Nat.mul_add, sum_card_fiberwise_eq_card_filter _ _ Prod.fst,
    filter_true_of_mem hex, he, ← heq]
  exact congrArg (· + 2 * atPoint (1/2) n 128 a m) (oriented S)

theorem rows_identity {n : ℕ} (a : ℕ → ℕ) (hn : 1 < n) :
    2 * rowSum n (w n a) = pairCount n a + 2 * jointCount n a (stair (1/2) n 128) := by
  rw [rowSum, mul_sum, sum_congr rfl (fun m _ => row_identity a m hn), sum_add_distrib,
    ← mul_sum, List.sum_toFinset _ (List.nodup_range' 1), List.sum_toFinset _ (List.nodup_range' 1)]
  rfl

theorem active_point_le (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    (∑ p ∈ (smallPrimes n).toFinset, if 0 < w n a p m then 1 else 0) ≤
      total (primes n) a m - 1 := by
  let T := (hits (primes n) a m).toFinset
  let U := (smallPrimes n).toFinset.filter fun p => 0 < w n a p m
  have he : T.card = total (primes n) a m :=
    List.toFinset_card_of_nodup (hits_nodup n a m)
  have hu : ∀ p ∈ U, p ∈ T ∧ ∃ q ∈ T, p < q := by
    intro p hp
    obtain ⟨q,hq⟩ := card_pos.mp (mem_filter.mp hp).2
    obtain ⟨ha,hb,hlt,_⟩ := (mem_followers n a p m q).mp hq
    exact ⟨List.mem_toFinset.mpr (List.mem_filter.mp ha).1, q, List.mem_toFinset.mpr hb,hlt⟩
  rw [← card_filter, ← he]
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

def redundancy (n : ℕ) (a : ℕ → ℕ) :=
  ∑ m ∈ (List.range' 1 n).toFinset, (total (primes n) a m - 1)

theorem active_le (n : ℕ) (a : ℕ → ℕ) : active n a ≤ redundancy n a := by
  unfold active rowSum redundancy
  exact sum_le_sum fun m _ => active_point_le n a m

theorem redundancy_le (n : ℕ) (a : ℕ → ℕ) :
    redundancy n a + n ≤ capacity n + (holes n a).length := by
  let I := (List.range' 1 n).toFinset
  let t := total (primes n) a
  have hi : I.card = n := by
    rw [List.toFinset_card_of_nodup (List.nodup_range' 1), List.length_range']
  have ht : (∑ m ∈ I, t m) ≤ capacity n := by
    rw [List.sum_toFinset _ (List.nodup_range' 1)]
    exact incidences_le_capacity n a
  have hz : (∑ m ∈ I, if t m = 0 then 1 else 0) = (holes n a).length := by
    rw [← card_filter, holes, ← List.toFinset_card_of_nodup ((List.nodup_range' 1).filter _)]
    congr 1
    ext m
    simp [I, t]
  have e := sum_congr (s₁ := I) rfl (fun (m : ℕ) _ => show
    t m - 1 + 1 = t m + (if t m = 0 then 1 else 0) by split <;> omega)
  rw [sum_add_distrib, sum_const, smul_eq_mul, Nat.mul_one, hi, sum_add_distrib, hz] at e
  exact e.le.trans (Nat.add_le_add_right ht _)

theorem choose_cost (x : ℕ) :
    4*x ≤ x.choose 2 + 10 * (if 0 < x then 1 else 0) := by
  by_cases hx : x ≤ 4
  · interval_cases x <;> decide
  have he : x * (x-1) = x*x - x := by rw [Nat.mul_sub, Nat.mul_one]
  have hu : 9*x ≤ x*x + 20 := by
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show 5 ≤ x by omega)
    rw [hk]
    nlinarith
  rw [Nat.choose_two_right, he, ite_eq_left (show 0 < x by omega)]
  omega

theorem wedge_bound (n : ℕ) (a : ℕ → ℕ) :
    4 * rowSum n (w n a) ≤ wedges n a + 10 * active n a := by
  unfold wedges active rowSum
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro m _
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  exact sum_le_sum fun p _ => choose_cost (w n a p m)

theorem eventual_wedges_with_holes :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      1754*n ≤ 10000 * (wedges n a + 10 * (holes n a).length) := by
  filter_upwards [eventually_pairCount_lower, half_joint, eventually_capacity_le,
    eventually_gt_atTop (1 : ℕ)] with n hp hr hc hn a
  have h₁ := hp a
  have h₂ := hr a
  have h₃ := rows_identity a hn
  have h₄ := active_le n a
  have h₅ := redundancy_le n a
  have h₆ := wedge_bound n a
  omega

theorem eventually_wedges :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a → 1754*n ≤ 10000 * wedges n a := by
  filter_upwards [eventual_wedges_with_holes] with n h a hc
  simpa only [zero_holes hc, List.length_nil, Nat.mul_zero, Nat.add_zero] using h a

#print axioms mem_followers
#print axioms rows_identity
#print axioms active_le
#print axioms redundancy_le
#print axioms choose_cost
#print axioms wedge_bound
#print axioms eventual_wedges_with_holes
#print axioms eventually_wedges
end Erdos688.Rows
