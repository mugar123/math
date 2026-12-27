import CenterExample

/-!
# Barrera de paridad con centro fijado hasta n/4

Cada primo entre n/4 y n/2 alcanza como máximo dos puntos de paridad
opuesta al centro. Se le cargan los dos puntos que dejaría sin cubrir
al moverse. Solo queda un posible error de borde.
-/

open Filter Topology
namespace Erdos688.Center
open Finset PrimeBridge

private theorem parity_capacity {n p : ℕ} (a : ℕ) (H : Finset ℕ)
    (hH : H ⊆ Icc 1 n) (ho : ∀ m ∈ H, m % 2 = (mid n + 1) % 2)
    (hp : p.Prime) (hp' : 2 < p) (h : n/4 < p) :
    (H.filter fun m => a % p = m % p).card ≤ if p ≤ n/2 then 2 else 1 := by
  let S := H.filter fun m => a % p = m % p
  change S.card ≤ _
  by_cases hs : S.Nonempty
  · obtain ⟨x,hx⟩ := hs
    have hc : Nat.Coprime 2 p := (hp.coprime_iff_not_dvd.mpr
      fun hd => hp'.not_ge (Nat.le_of_dvd (by decide) hd)).symm
    have hsub : S ⊆ (classMembers n (2*p) x).toFinset := by
      intro m hm
      obtain ⟨hm,he⟩ := mem_filter.mp hm
      obtain ⟨hx,he'⟩ := mem_filter.mp hx
      exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp (hH hm),
        (Nat.modEq_and_modEq_iff_modEq_mul hc).mp
          ⟨(ho _ hx).trans (ho _ hm).symm, he'.symm.trans he⟩⟩)
    have hpos : 0 < 2*p := by omega
    refine (card_le_card hsub).trans ((List.toFinset_card_le _).trans
      ((class_upper _ _ _ hpos).trans ?_))
    split <;> exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpos).mpr (by omega))
  · simp [not_nonempty_iff_eq_empty.mp hs]

private theorem parity_count {n : ℕ} {y : ℝ} (hn : 8 ≤ n)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/4)) :
    2*((smoothUpTo y (n/2)).filter fun d => d%2 = 1).card ≤
      (freePrimes n).card + 1 := by
  classical
  obtain ⟨a,ha⟩ := hf
  let S := (smoothUpTo y (n/2)).filter fun d => d%2 = 1
  let P := (eligible n ⌊y⌋₊).filter fun p => n/4 < p ∧ p ≤ n/2
  let D := S ∪ P
  have hP {p : ℕ} (hp : p ∈ P) : n/4 < p ∧ p ≤ n/2 ∧ p.Prime ∧ y < p := by
    obtain ⟨hp,hl,hu⟩ := mem_filter.mp hp
    obtain ⟨hp,hpr⟩ := mem_filter.mp hp
    exact ⟨hl,hu,hpr,Nat.lt_of_floor_lt (mem_Ioc.mp hp).1⟩
  have hS {d : ℕ} (hd : d ∈ S) : (1 ≤ d ∧ d ≤ n/2) ∧ Smooth y d ∧ d%2 = 1 := by
    obtain ⟨hd,ho⟩ := mem_filter.mp hd
    exact ⟨mem_Icc.mp (mem_filter.mp hd).1,(mem_filter.mp hd).2,ho⟩
  have hD {d : ℕ} (hd : d ∈ D) : 1 ≤ d ∧ d ≤ n/2 ∧ d%2 = 1 := by
    rcases mem_union.mp hd with hd|hd
    · obtain ⟨⟨hl,hu⟩,_,ho⟩ := hS hd
      exact ⟨hl,hu,ho⟩
    · obtain ⟨hl,hu,hpr,_⟩ := hP hd
      obtain ⟨k,hk⟩ := hpr.odd_of_ne_two (by omega)
      omega
  have hDP : D.card = S.card + P.card := by
    apply card_union_of_disjoint
    refine disjoint_left.mpr fun p hs hp => ?_
    obtain ⟨_,_,hpr,hy⟩ := hP hp
    exact hy.not_ge ((hS hs).2.1 p hpr (dvd_refl _))
  let L := fun d => mid n - d
  let R := fun d => mid n + d
  let H := ((D.image L) ∪ (D.image R)).erase 0
  have hcard : 2*D.card ≤ H.card + 1 := by
    have hl : (D.image L).card = D.card := by
      apply card_image_iff.mpr
      intro x hx z hz he
      have := (hD hx).2.1
      have := (hD hz).2.1
      unfold L mid at he
      omega
    have hr : (D.image R).card = D.card := by
      apply card_image_iff.mpr
      intro x _ z _ he
      exact Nat.add_left_cancel he
    have hd : Disjoint (D.image L) (D.image R) := by
      apply disjoint_left.mpr
      intro x hx hz
      obtain ⟨d,_,rfl⟩ := mem_image.mp hx
      obtain ⟨z,hz,he⟩ := mem_image.mp hz
      have := (hD hz).1
      unfold R L at he
      omega
    have he := card_union_of_disjoint hd
    have hs : (D.image L ∪ D.image R) ⊆ insert 0 H := by
      intro x hx
      by_cases h : x = 0
      · simp [h]
      · exact mem_insert_of_mem (mem_erase.mpr ⟨h,hx⟩)
    have := (card_le_card hs).trans (card_insert_le _ _)
    omega
  have hH {m : ℕ} (hm : m ∈ H) :
      m ∈ Icc 1 n ∧ m%2 = (mid n+1)%2 ∧ midDist n m ∈ D := by
    obtain ⟨hne,hm⟩ := mem_erase.mp hm
    rw [mem_Icc]
    rcases mem_union.mp hm with hm|hm
    · obtain ⟨d,hd,rfl⟩ := mem_image.mp hm
      obtain ⟨hl,hu,ho⟩ := hD hd
      have he : midDist n (L d) = d := by unfold midDist L mid; omega
      rw [he]
      exact ⟨by unfold L mid at hne ⊢; omega, by unfold L mid; omega,hd⟩
    · obtain ⟨d,hd,rfl⟩ := mem_image.mp hm
      obtain ⟨hl,hu,ho⟩ := hD hd
      have he : midDist n (R d) = d := by unfold midDist R; omega
      rw [he]
      exact ⟨by unfold R mid; omega, by unfold R; omega,hd⟩
  let row := fun p => H.filter fun m => a p % p = m % p
  have hs : H ⊆ (P.biUnion row ∪ (freePrimes n).biUnion row) := by
    intro m hm
    obtain ⟨hi,_,hd⟩ := hH hm
    obtain ⟨p,hp,he⟩ := ha m hi
    obtain ⟨hpp,hpr⟩ := mem_filter.mp hp
    obtain ⟨hy,hu⟩ := mem_Ioc.mp hpp
    have hl : ¬p ≤ n/4 := by
      intro hl
      rw [ite_eq_left hl] at he
      have hdiv : p ∣ midDist n m := by
        unfold midDist
        rcases le_total (mid n) m with h|h
        · rw [Nat.sub_eq_zero_of_le h,add_zero]
          exact (Nat.modEq_iff_dvd' h).mp he
        · rw [Nat.sub_eq_zero_of_le h,zero_add]
          exact (Nat.modEq_iff_dvd' h).mp he.symm
      rcases mem_union.mp hd with hd|hd
      · exact (Nat.lt_of_floor_lt hy).not_ge ((hS hd).2.1 p hpr hdiv)
      · obtain ⟨hl',_,hpr',_⟩ := hP hd
        have := (Nat.prime_dvd_prime_iff_eq hpr hpr').mp hdiv
        omega
    rw [ite_eq_right hl] at he
    have hm' : m ∈ row p := mem_filter.mpr ⟨hm,he⟩
    rcases le_or_gt p (n/2) with h|h
    · exact mem_union_left _ (mem_biUnion.mpr ⟨p,mem_filter.mpr
        ⟨hp,lt_of_not_ge hl,h⟩,hm'⟩)
    · exact mem_union_right _ (mem_biUnion.mpr ⟨p,mem_filter.mpr
        ⟨mem_Ioc.mpr ⟨h,hu⟩,hpr⟩,hm'⟩)
  have hc (p : ℕ) (hp : p.Prime) (hl : n/4 < p) :
      (row p).card ≤ if p ≤ n/2 then 2 else 1 :=
    parity_capacity _ H (fun _ hm => (hH hm).1) (fun _ hm => (hH hm).2.1)
      hp (by omega) hl
  have hj : (P.biUnion row).card ≤ P.card*2 := by
    apply card_biUnion_le.trans
    have h (p : ℕ) (hp : p ∈ P) : (row p).card ≤ 2 := by
      obtain ⟨hl,hu,hpr,_⟩ := hP hp
      simpa [hu] using hc p hpr hl
    simpa using sum_le_sum h
  have hk : ((freePrimes n).biUnion row).card ≤ (freePrimes n).card := by
    apply card_biUnion_le.trans
    have h (p : ℕ) (hp : p ∈ freePrimes n) : (row p).card ≤ 1 := by
      obtain ⟨hp,hpr⟩ := mem_filter.mp hp
      have := (mem_Ioc.mp hp).1
      simpa [not_le.mpr this] using hc p hpr (by omega)
    simpa using sum_le_sum h
  have := (card_le_card hs).trans (card_union_le _ _)
  change 2*S.card ≤ _
  omega

/-- La mitad de cada liso par es lisa. Basta esta dirección, aun si y < 2. -/
theorem parity_necessary {n : ℕ} {y : ℝ} (hn : 8 ≤ n)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/4)) :
    2*(smoothUpTo y (n/2)).card ≤ 2*(smoothUpTo y (n/4)).card +
      (freePrimes n).card + 1 := by
  classical
  let S := smoothUpTo y (n/2)
  let E := S.filter fun d => ¬d%2 = 1
  have he : E.card ≤ (smoothUpTo y (n/4)).card := by
    apply card_le_card_of_injOn (fun d => d/2)
    · intro d hd
      obtain ⟨hd,ho⟩ := mem_filter.mp hd
      obtain ⟨hd,hs⟩ := mem_filter.mp hd
      obtain ⟨hl,hu⟩ := mem_Icc.mp hd
      apply mem_filter.mpr
      have hpos : 1 ≤ d/2 := by omega
      refine ⟨mem_Icc.mpr ⟨hpos,?_⟩,?_⟩
      · simpa only [Nat.div_div_eq_div_mul] using Nat.div_le_div_right (c := 2) hu
      intro p hp hdiv
      have hh : d/2 ∣ d := ⟨2,by omega⟩
      exact hs p hp (hdiv.trans hh)
    · intro d hd e he h
      have := (mem_filter.mp hd).2
      have := (mem_filter.mp he).2
      dsimp at h
      omega
  have hc := parity_count hn hf
  have hh := card_filter_add_card_filter_not (s := S) (fun d => d%2 = 1)
  unfold E S at *
  omega

/-- La ley de lisos excluye toda cobertura que mantenga el centro hasta n/4
cuando el coeficiente supera uno. -/
theorem parity_obstruction {κ : ℝ} {y : ℕ → ℝ} (hk : 1 < κ)
    (h : SmoothLaw y κ) :
    ∀ᶠ n : ℕ in atTop, ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/4) := by
  have hh (n : ℕ) : ⌊(1:ℝ)*n/2⌋₊ = n/2 := by
    simpa only [one_mul,Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 2
  have hq (n : ℕ) : ⌊(1/2:ℝ)*n/2⌋₊ = n/4 := by
    rw [show (1/2:ℝ)*n/2 = n/4 by ring]
    simpa only [Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 4
  have hl := (h 1 (by constructor <;> norm_num)).const_mul 2
  have hf : Tendsto normFactor atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have hu := (((h (1/2) (by constructor <;> norm_num)).const_mul 2).add free_count).add hf
  have hlt : 2*(κ*(1/2)/2)+1/2+0 < 2*(κ*1/2) := by linarith
  obtain ⟨z,hz,hz'⟩ := exists_between hlt
  filter_upwards [eventually_ge_atTop (8:ℕ),hu.eventually_lt_const hz,
    hl.eventually_const_lt hz'] with n hn hu' hl' ha
  have hn' : 1 < (n:ℝ) := by exact_mod_cast (show 1 < n by omega)
  have hw : 0 ≤ normFactor n := div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
  have hb : 2*((smoothUpTo (y n) (n/2)).card:ℝ) ≤
      2*(smoothUpTo (y n) (n/4)).card + (freePrimes n).card + 1 := by
    exact_mod_cast parity_necessary hn ha
  rw [hh] at hl'
  rw [hq] at hu'
  linarith only [hu',hl',mul_le_mul_of_nonneg_left hb hw]

#print axioms parity_necessary
#print axioms parity_obstruction
end Erdos688.Center
