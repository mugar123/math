import Energy
import ThreeCenters
import BandProducts

/-!
# Erdős 688 · Muchos puntos con al menos siete incidencias pequeñas

Dos puntos distintos comparten a lo sumo dos primos admisibles. Ello impide
que los pares de primos pequeños o los de cualquiera de los dos rectángulos
concentren una fracción positiva de n incidencias en O(√n) puntos.
-/

namespace Erdos688.Energy

open PrimeBridge Peak Bands Filter Finset

def seven (n : ℕ) (a : ℕ → ℕ) :=
  (List.range' 1 n).toFinset.filter fun m => 7 ≤ (smallHits n a m).length

theorem mem_seven (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    m ∈ seven n a ↔ 1 ≤ m ∧ m ≤ n ∧ 7 ≤ (smallHits n a m).length := by
  simp only [seven, mem_filter, List.mem_toFinset, List.mem_range'_1]
  omega

/-- El producto de los tamaños de las bandas ha de ser menor que n
    dividido por esta constante para acotar la contribución por n/D. -/
def factor (D K : ℕ) := D * (1 + (2 + 6 * (K * K)) * D)

private theorem quadratic_bound {s t h K D X n : ℕ}
    (hs : s*s ≤ n) (hh : h*h ≤ K*K*n) (hst : factor D K * s * t ≤ n)
    (hx : X^2 ≤ t * (s * X + 2*h * (s * (s + 2*h)))) :
    D * X ≤ n := by
  have hhs : h*s ≤ n + K*K*n := by
    rcases Nat.le_total h s with hle | hle
    · exact (Nat.mul_le_mul_right s hle).trans (hs.trans (Nat.le_add_right _ _))
    · exact (Nat.mul_le_mul_left h hle).trans (hh.trans (Nat.le_add_left _ _))
  have hb : 2*h * (s + 2*h) ≤ (2 + 6 * (K * K)) * n := by
    calc
      _ = 2 * (h*s) + 4 * (h*h) := by ring
      _ ≤ 2 * (n + K*K*n) + 4 * (K*K*n) :=
        Nat.add_le_add (Nat.mul_le_mul_left _ hhs) (Nat.mul_le_mul_left _ hh)
      _ = _ := by ring
  by_contra! hlarge
  have hX : 0 < X := Nat.pos_of_ne_zero fun he => by simp [he] at hlarge
  have he : X * X ≤ ((1 + (2 + 6 * (K * K)) * D) * s * t) * X := by
    calc
      _ = X^2 := (pow_two _).symm
      _ ≤ _ := hx
      _ = (s*t) * (X + 2*h * (s + 2*h)) := by ring
      _ ≤ (s*t) * (X + (2 + 6 * (K*K)) * (D*X)) :=
        Nat.mul_le_mul_left _ (Nat.add_le_add_left
          (hb.trans (Nat.mul_le_mul_left _ hlarge.le)) _)
      _ = _ := by ring
  apply Nat.not_le_of_lt hlarge
  refine (Nat.mul_le_mul_left D (Nat.le_of_mul_le_mul_right he hX)).trans ?_
  simpa only [factor, Nat.mul_assoc] using hst

theorem degree_hits {ps : List ℕ} (a : ℕ → ℕ) (m : ℕ) (hnd : ps.Nodup) :
    degree ps.toFinset a m = (hits ps a m).length := by
  have hn : (hits ps a m).Nodup := List.Nodup.sublist List.filter_sublist hnd
  rw [← List.toFinset_card_of_nodup hn]
  unfold degree
  congr 1
  ext p
  simp [hits]

/-- Las dos bandas pueden coincidir. -/
theorem local_cross_bound {n K D : ℕ} {S T H : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (ht : ∀ p ∈ T, Admissible n p)
    (hh : ∀ m ∈ H, m ≤ n) (hsize : H.card * H.card ≤ K*K*n)
    (hsq : S.card * S.card ≤ n)
    (hst : factor D K * S.card * T.card ≤ n) :
    D * (∑ m ∈ H, degree S a m * degree T a m) ≤ n := by
  apply quadratic_bound hsq hsize hst
  exact (cross_bound S a ht hh).trans (Nat.mul_le_mul_left _
    (Nat.add_le_add_left (Nat.mul_le_mul_left _ (energy_bound a hs hh)) _))

theorem local_cross_list {n K D : ℕ} {S T : List ℕ} {H : Finset ℕ} (a : ℕ → ℕ)
    (hs : S.Sublist (smallPrimes n)) (ht : T.Sublist (primes n))
    (hh : ∀ m ∈ H, m ≤ n) (hsize : H.card * H.card ≤ K*K*n)
    (hsq : (smallPrimes n).length * (smallPrimes n).length ≤ n)
    (hst : factor D K * S.length * T.length ≤ n) :
    D * (∑ m ∈ H, (hits S a m).length * (hits T a m).length) ≤ n := by
  have hsnd := (smallPrimes_nodup n).sublist hs
  have htnd := (primes_nodup n).sublist ht
  have hS : ∀ p ∈ S.toFinset, Admissible n p := fun p hp =>
    (mem_primes n p).mp (List.mem_filter.mp (hs.subset (List.mem_toFinset.mp hp))).1
  have hT : ∀ p ∈ T.toFinset, Admissible n p :=
    fun p hp => (mem_primes n p).mp (ht.subset (List.mem_toFinset.mp hp))
  have hs' : S.toFinset.card * S.toFinset.card ≤ n := by
    rw [List.toFinset_card_of_nodup hsnd]
    exact (Nat.mul_le_mul hs.length_le hs.length_le).trans hsq
  have hst' : factor D K * S.toFinset.card * T.toFinset.card ≤ n := by
    rwa [List.toFinset_card_of_nodup hsnd, List.toFinset_card_of_nodup htnd]
  simpa only [degree_hits a _ hsnd, degree_hits a _ htnd] using
    local_cross_bound a hS hT hh hsize hs' hst'

def charge (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  pairs (smallHits n a m).length + ((crosses n).filter (pairHit a m)).length

/-- Sobre los puntos de multiplicidad a lo sumo seis se aplica la cota local
    de tres centros. En los demás se conserva el coste exacto. -/
theorem sum_charge (n : ℕ) (a : ℕ → ℕ) :
    pairCount n a + jointCount n a (crosses n) + 6*n ≤
      6 * capacity n + (∑ m ∈ seven n a, charge n a m) + 6 * (holes n a).length := by
  let f := fun m => if 7 ≤ (smallHits n a m).length then 0 else charge n a m
  have hlow : ((List.range' 1 n).map f).sum + 6*n ≤
      6 * capacity n + 6 * (holes n a).length := by
    have hu : ∀ m, f m ≤ pairs (smallPrimes n).length + (crosses n).length := by
      intro m
      unfold f
      split
      · exact Nat.zero_le _
      · exact Nat.add_le_add (nsmall_le n a m) (List.length_filter_le _ _)
    have h := sum_outside n a f ∅ 6 _ hu
    simp only [card_empty, Nat.mul_zero, Nat.add_zero] at h
    apply h
    intro m _ _
    unfold f
    split
    · exact Nat.zero_le _
    · rename_i hnot
      have hd : (smallHits n a m).length ≤ 6 := by omega
      have ht := split_large n a m
      apply (Nat.add_le_add_left (crosses_local n a m) (pairs (smallHits n a m).length)).trans
      unfold pairs
      rw [← Nat.mul_add]
      by_cases hh : (smallHits n a m).length = 0
      · simp [hh]
      · exact Nat.mul_le_mul hd (by omega)
  have he : pairCount n a + jointCount n a (crosses n) =
      ((List.range' 1 n).map f).sum + ∑ m ∈ seven n a, charge n a m := by
    unfold pairCount jointCount seven
    rw [← List.sum_map_add, sum_filter, List.sum_toFinset _ (List.nodup_range' 1),
      ← List.sum_map_add]
    apply congrArg List.sum
    apply List.map_congr_left
    intro m _
    by_cases h : 7 ≤ (smallHits n a m).length <;> simp [f, charge, h]
  omega

/-- Sobre cualquier familia de a lo sumo K√n puntos, el coste conjunto
    de los tres recuentos es o(n), uniformemente en los residuos. -/
theorem eventually_charge (K D : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (H : Finset ℕ), (∀ m ∈ H, m ≤ n) →
      H.card * H.card ≤ K*K*n → D * (∑ m ∈ H, charge n a m) ≤ 3*n := by
  filter_upwards [eventually_small_product 1, eventually_small_product (factor D K),
    eventually_rect_product (factor D K), eventually_extra_rect_product (factor D K)]
    with n hsq hq hr he a H hh hsize
  rw [Nat.one_mul] at hsq
  have hb := local_cross_list a (List.Sublist.refl _) List.filter_sublist hh hsize hsq hq
  have hb' : D * (∑ m ∈ H, pairs (smallHits n a m).length) ≤ n := by
    refine le_trans (Nat.mul_le_mul_left D (sum_le_sum ?_)) hb
    intro m _
    rw [smallHits_eq]
    exact Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have hc := local_cross_list a List.filter_sublist List.filter_sublist hh hsize hsq hr
  have hd := local_cross_list a List.filter_sublist List.filter_sublist hh hsize hsq he
  simp only [charge, crosses_hits, sum_add_distrib, Nat.mul_add]
  exact (Nat.add_le_add hb' (Nat.add_le_add hc hd)).trans (by omega)

/-- El recuento obliga a una proporción de huecos de al menos 0,1047 %
    si el conjunto de multiplicidad pequeña ≥ 7 tiene tamaño O(√n). -/
theorem eventually_seven_strong (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 1047*n ≤ 1000000 * (holes n a).length ∨
      K*K*n < (seven n a).card * (seven n a).card := by
  filter_upwards [eventually_charge K 1000000, eventually_pairCount_lower,
    eventually_cross, eventually_capacity_le] with n hc hp hr hcap a
  apply or_iff_not_imp_right.mpr
  intro hnot
  have hh := hc a (seven n a) (fun m hm => ((mem_seven n a m).mp hm).2.1)
    (Nat.le_of_not_gt hnot)
  have h := sum_charge n a
  have h₁ := hp a
  have h₂ := hr a
  omega

theorem eventually_seven (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, n ≤ 1000 * (holes n a).length ∨
      K*K*n < (seven n a).card * (seven n a).card := by
  filter_upwards [eventually_seven_strong K] with n h a
  exact (h a).imp_left fun _ => by omega

theorem eventually_cover_seven (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      K*K*n < (seven n a).card * (seven n a).card := by
  filter_upwards [eventually_seven K, eventually_gt_atTop (0 : ℕ)] with n h hn a hc
  have hz : holes n a = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro m hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
    have := (covers_iff_total n a).mp hc m hl (by omega)
    simp [Nat.ne_of_gt this]
  exact (h a).resolve_left (by simp [hz, Nat.ne_of_gt hn])

#print axioms local_cross_bound
#print axioms sum_charge
#print axioms eventually_charge
#print axioms eventually_seven_strong
#print axioms eventually_seven
#print axioms eventually_cover_seven
end Erdos688.Energy
