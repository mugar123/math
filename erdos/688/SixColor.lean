import ColorPairs
import StairLocal
import concentracion.Centers

/-!
# Erdős 688 · Seis centros hasta el exponente 16/25

Las clases de cada centro dan a lo sumo dos incidencias fuera de él.
Como dos primos mayores que √n ya tienen producto mayor que n, a lo
sumo una de esas dos incidencias puede proceder de un primo grande.
-/

namespace Erdos688.Color
open PrimeBridge Finset

private theorem large_one {n b m : ℕ} {S : Finset ℕ}
    (hb : b ≤ n) (hm : m ≤ n) (hmb : m ≠ b)
    (hs : ∀ p ∈ S, Admissible n p ∧ b % p = m % p ∧ n < p*p) : S.card ≤ 1 := by
  refine Finset.card_le_one.mpr ?_
  intro p hp q hq
  by_contra hne
  obtain ⟨had,he,hp2⟩ := hs p hp
  obtain ⟨had',he',hq2⟩ := hs q hq
  have hc := coprime_of_distinct_primes had.1 had'.1 hne
  have hdiff : ∀ s : ℕ, b % s = m % s → s ∣ (m-b)+(b-m) := by
    intro s h
    rcases Nat.le_total b m with hh | hh
    · rw [Nat.sub_eq_zero_of_le hh, Nat.add_zero]
      exact (Nat.modEq_iff_dvd' hh).mp h
    · rw [Nat.sub_eq_zero_of_le hh, Nat.zero_add]
      exact (Nat.modEq_iff_dvd' hh).mp h.symm
  have hd := hc.mul_dvd_of_dvd_of_dvd (hdiff p he) (hdiff q he')
  have hlo := Nat.le_of_dvd (by omega : 0 < (m-b)+(b-m)) hd
  have hhi : n < p*q := by
    rcases Nat.le_total p q with h | h
    · exact hp2.trans_le (Nat.mul_le_mul_left p h)
    · exact hq2.trans_le (Nat.mul_le_mul_right q h)
  omega

private theorem small_in_band {n p : ℕ} (h : Admissible n p) (hp : p*p ≤ n) :
    p ^ 25 ≤ n ^ 16 := by
  have hn : 0 < n := (show 0 < p by have := h.1.1; omega).trans_le h.2.2
  have hb := Nat.pow_le_pow_left hp 12
  rw [← pow_two, ← pow_mul] at hb
  exact (Nat.mul_le_mul hb h.2.2).trans (Nat.pow_le_pow_right hn (by decide : 13 ≤ 16))

private theorem pick_six {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hc : B.card ≤ 6) (hb : ∀ b ∈ B, b ≤ n)
    (ha : ∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
      ∃ b ∈ B, a p % p = b % p) :
    ∃ χ : ℕ → Fin 6, ∀ m ≤ n, m ∉ B → ∀ i, ∀ S : Finset ℕ,
      (∀ p ∈ S, Admissible n p ∧ (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) ∧
        a p % p = m % p ∧ χ p = i) →
      S.card ≤ 2 ∧ (S.filter fun p => n < p*p).card ≤ 1 := by
  obtain ⟨f⟩ : Nonempty (↥B ↪ Fin 6) :=
    Function.Embedding.nonempty_of_card_le (by simpa using hc)
  have pick : ∀ p : ℕ, ∃ i : Fin 6, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
      ∃ b : ↥B, f b = i ∧ a p % p = b.val % p := by
    intro p
    by_cases h : Admissible n p ∧ (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25)
    · obtain ⟨b,hb',he⟩ := ha p h.1 h.2
      exact ⟨f ⟨b,hb'⟩,fun _ _ => ⟨⟨b,hb'⟩,rfl,he⟩⟩
    · exact ⟨0,fun h' h'' => (h ⟨h',h''⟩).elim⟩
  choose χ hχ using pick
  refine ⟨χ,?_⟩
  intro m hm hz i S hS
  rcases S.eq_empty_or_nonempty with h | ⟨p,hp⟩
  · simp [h]
  obtain ⟨hp',hp'',_,hpi⟩ := hS p hp
  obtain ⟨b,hf,_⟩ := hχ p hp' hp''
  have hmb : m ≠ b.val := fun e => hz (e.symm ▸ b.property)
  have hcenter : ∀ q ∈ S, Admissible n q ∧ b.val % q = m % q := by
    intro q hq
    obtain ⟨had,hl,he,hqi⟩ := hS q hq
    obtain ⟨c,hc',he'⟩ := hχ q had hl
    have eq := f.injective ((hc'.trans hqi).trans (hf.trans hpi).symm)
    exact ⟨had,eq ▸ (he'.symm.trans he)⟩
  refine ⟨Centers.one_center (hb b b.property) hm hmb hcenter,
    large_one (hb b b.property) hm hmb ?_⟩
  intro q hq
  obtain ⟨hmem,hq2⟩ := mem_filter.mp hq
  exact ⟨(hcenter q hmem).1, (hcenter q hmem).2, hq2⟩

private noncomputable def shortSet (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  (hits (primes n) a m).toFinset.filter fun p : ℕ => (p : ℝ) ≤ (n : ℝ)^((16 : ℝ)/25)

private noncomputable def medium (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  (shortSet n a m).filter fun p => n < p*p

private noncomputable def mediumColor (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) (i : Fin 6) :=
  (medium n a m).filter fun p => χ p = i

private theorem color_split (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) (i : Fin 6) :
    let S := (shortSet n a m).filter fun p => χ p = i
    (S.filter fun p => n < p*p) = mediumColor n a χ m i ∧
    (S.filter fun p => ¬n < p*p) = (colorHits n a χ m i).toFinset := by
  dsimp only
  constructor
  · ext p
    simp only [mediumColor, medium, mem_filter]
    tauto
  · ext p
    have hc : (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) ↔ p^25 ≤ n^16 := by
      simpa only [Nat.cast_ofNat, not_lt] using
        not_congr (rational_cut_iff n p 16 (k := 25) (by decide))
    simp only [shortSet, mem_filter, List.mem_toFinset, mem_hits, hc, not_lt, colorHits,
      List.mem_filter, mem_smallHits, decide_eq_true_eq]
    exact ⟨fun ⟨⟨⟨h,_⟩, hχ⟩, he⟩ => ⟨⟨h,he⟩,hχ⟩,
      fun ⟨⟨h,he⟩,hχ⟩ => ⟨⟨⟨h,small_in_band h.1 he⟩,hχ⟩,he⟩⟩

private theorem per_color {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hc : B.card ≤ 6) (hb : ∀ b ∈ B, b ≤ n)
    (ha : ∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
      ∃ b ∈ B, a p % p = b % p) :
    ∃ χ : ℕ → Fin 6, ∀ m ≤ n, m ∉ B → ∀ i,
      (colorHits n a χ m i).length + (mediumColor n a χ m i).card ≤ 2 ∧
      (mediumColor n a χ m i).card ≤ 1 := by
  obtain ⟨χ,hχ⟩ := pick_six hc hb ha
  refine ⟨χ,?_⟩
  intro m hm hz i
  let S := (shortSet n a m).filter fun p => χ p = i
  have hh := hχ m hm hz i S (by
    intro p hp
    obtain ⟨hp',hi⟩ := mem_filter.mp hp
    obtain ⟨hp'',hle⟩ := mem_filter.mp hp'
    obtain ⟨had,he⟩ := (mem_hits n a m p).mp (List.mem_toFinset.mp hp'')
    exact ⟨had,hle,he,hi⟩)
  have he := card_filter_add_card_filter_not (s := S) (fun p => n < p*p)
  obtain ⟨h₁,h₂⟩ := color_split n a χ m i
  change (S.filter fun p => n < p*p) = _ at h₁
  change (S.filter fun p => ¬n < p*p) = _ at h₂
  rw [h₁,h₂,List.toFinset_card_of_nodup (show (colorHits n a χ m i).Nodup from (smallHits_nodup n a m).filter _)] at he
  rw [h₁] at hh
  omega

private theorem split_sum (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) :
    (smallHits n a m).length + (∑ i, (mediumColor n a χ m i).card) =
      Stair.shortCount n a m := by
  rw [← colorHits_sum n a χ m, ← Finset.sum_add_distrib]
  have h (i : Fin 6) : (colorHits n a χ m i).length + (mediumColor n a χ m i).card =
      ((shortSet n a m).filter fun p => χ p = i).card := by
    obtain ⟨h₁,h₂⟩ := color_split n a χ m i
    rw [← List.toFinset_card_of_nodup (show (colorHits n a χ m i).Nodup from (smallHits_nodup n a m).filter _),
      ← h₂, ← h₁, add_comm, card_filter_add_card_filter_not]
  simp only [h, sum_card_fiberwise_eq_card_filter, mem_univ, filter_true]
  rfl

def sixSameAt (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) :=
  ∑ i : Fin 6, pairs (colorHits n a χ m i).length

theorem sixSameAt_le (n : ℕ) (a : ℕ → ℕ) (χ : ℕ → Fin 6) (m : ℕ) :
    sixSameAt n a χ m ≤ pairs (smallHits n a m).length := by
  unfold sixSameAt
  have h : ∀ i : Fin 6, (colorHits n a χ m i).length ≤ (smallHits n a m).length :=
    fun i => List.length_filter_le _ _
  apply le_trans (b := ∑ i : Fin 6, (colorHits n a χ m i).length *
    ((smallHits n a m).length - 1))
  · exact sum_le_sum fun i _ => Nat.mul_le_mul_left _ (Nat.sub_le_sub_right (h i) 1)
  · rw [← Finset.sum_mul, colorHits_sum]
    exact le_rfl

private theorem color_cost_six {d e : ℕ} (h : d + e ≤ 2) (he : e ≤ 1) :
    pairs d ≤ d ∧ pairs d + 2 * e ≤ 2 := by
  have hd : d ≤ 2 := by omega
  unfold pairs
  interval_cases d <;> omega

/-- El corte superior limita solo las clases que han de estar centradas.
    Todos los primos mayores conservan libertad completa. -/
theorem color_centers_six {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hc : B.card ≤ 6) (hb : ∀ b ∈ B, b ≤ n)
    (ha : ∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
      ∃ b ∈ B, a p % p = b % p) :
    ∃ χ : ℕ → Fin 6, ∀ m ≤ n, m ∉ B →
      let j := (smallHits n a m).length
      let k := Stair.shortCount n a m - j
      let s := sixSameAt n a χ m
      j + k ≤ 12 ∧ s ≤ j ∧ s + 2*k ≤ 12 ∧ j ≤ Stair.shortCount n a m ∧ ∃ r : ℕ, s = 2*r := by
  obtain ⟨χ,hχ⟩ := per_color hc hb ha
  refine ⟨χ,?_⟩
  intro m hm hz
  have h := hχ m hm hz
  have hc' (i : Fin 6) := color_cost_six (h i).1 (h i).2
  have h₁ := Finset.sum_le_sum (s := Finset.univ) (fun i _ => (h i).1)
  have h₂ := Finset.sum_le_sum (s := Finset.univ) (fun i _ => (hc' i).1)
  have h₃ := Finset.sum_le_sum (s := Finset.univ) (fun i _ => (hc' i).2)
  rw [Finset.sum_add_distrib, colorHits_sum, Finset.sum_const, card_univ,
    Fintype.card_fin, smul_eq_mul] at h₁
  rw [colorHits_sum] at h₂
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, card_univ,
    Fintype.card_fin, smul_eq_mul] at h₃
  have hk := split_sum n a χ m
  dsimp only [sixSameAt]
  refine ⟨by omega, h₂, by omega, by omega, ?_⟩
  apply Finset.dvd_sum
  intro i _
  exact even_iff_two_dvd.mp (Nat.even_mul_pred_self _)

#print axioms sixSameAt_le
#print axioms color_centers_six
end Erdos688.Color
