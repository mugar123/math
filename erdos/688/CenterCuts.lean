import CenterExample

/-!
# Barrera de paridad con un corte fijo n/J

Para cada primo móvil p, sea i = ⌊n/(2p)⌋. Cada clase cubre a lo sumo
i+1 puntos de paridad opuesta a la del centro. La clase original ya cubría
las dos copias de cada múltiplo impar hasta i·p, salvo el borde. Queda una
unidad de capacidad adicional exactamente en las franjas con i par.
-/
open Filter Topology
namespace Erdos688.Center
open Finset PrimeBridge

private def depth (n p : ℕ) := n/2/p

def cutDen (J i : ℕ) := min J (max 1 (2*i))

private def cutBand (n J i : ℕ) :=
  (n / cutDen J i).primesLE \ (n / cutDen J (i+1)).primesLE

def cutBudget (n J : ℕ) :=
  ∑ i ∈ range J, if i%2 = 0 then (cutBand n J i).card else 0

noncomputable def cutBound (J : ℕ) : ℝ :=
  2*∑ i ∈ range J, if i%2 = 0 then (1:ℝ) / cutDen J i - 1 / cutDen J (i+1) else 0

private theorem depth_lt {n J p : ℕ} (hJ : 0 < J)
    (hl : n/J < p) : 2*depth n p < J := by
  apply Nat.lt_of_mul_lt_mul_right (a := p)
  unfold depth
  have hh := (Nat.div_lt_iff_lt_mul hJ).mp hl
  have hm := Nat.mul_le_of_le_div p _ _ (le_refl (n/2/p))
  rw [mul_assoc, mul_comm J]
  omega

private theorem in_band {n J p : ℕ} (hJ : 0 < J) (hp : p.Prime)
    (hl : n/J < p) (hu : p ≤ n) : p ∈ cutBand n J (depth n p) := by
  let i := depth n p
  have hd : 2*i < J := depth_lt hJ hl
  have hd' : ∀ j, 0 < cutDen J j := fun j => by unfold cutDen; omega
  apply Finset.mem_sdiff.mpr
  constructor
  · apply Nat.mem_primesLE.mpr
    refine ⟨(Nat.le_div_iff_mul_le (hd' i)).mpr ?_,hp⟩
    by_cases hz : i = 0
    · rw [show cutDen J i = 1 by unfold cutDen; omega, mul_one]
      exact hu
    rw [show cutDen J i = 2*i by unfold cutDen; omega]
    have h : p * i ≤ n/2 := Nat.mul_div_le (n/2) p
    rw [mul_left_comm]
    omega
  · intro hm
    have hm' : p ≤ n / cutDen J (i+1) := (Nat.mem_primesLE.mp hm).1
    have he := (Nat.le_div_iff_mul_le (hd' (i+1))).mp hm'
    by_cases h : J ≤ 2*(i+1)
    · rw [show cutDen J (i+1) = J by unfold cutDen; omega] at he
      exact ((Nat.div_lt_iff_lt_mul hJ).mp hl).not_ge he
    rw [show cutDen J (i+1) = 2*(i+1) by unfold cutDen; omega, mul_left_comm] at he
    have hh : n/2 < p * (i+1) := Nat.lt_mul_div_succ (n/2) hp.pos
    omega

private theorem sum_surplus {n J : ℕ} (hJ : 0 < J) (P : Finset ℕ)
    (hP : ∀ p ∈ P, p.Prime ∧ n/J < p ∧ p ≤ n) :
    (∑ p ∈ P, if depth n p%2 = 0 then 1 else 0) ≤ cutBudget n J := by
  let f (i p : ℕ) : ℕ := if i = depth n p then (if i%2 = 0 then 1 else 0) else 0
  calc
    _ = ∑ p ∈ P, ∑ i ∈ range J, f i p := by
      apply sum_congr rfl
      intro p hp
      obtain ⟨_,hl,_⟩ := hP p hp
      have := depth_lt hJ hl
      have hm : depth n p ∈ range J := mem_range.mpr (by omega)
      unfold f
      rw [sum_ite_eq', ite_eq_left hm]
    _ ≤ _ := by
      rw [sum_comm]
      apply sum_le_sum
      intro i _
      unfold f
      by_cases hi : i%2 = 0
      · simp only [hi,ite_true, sum_boole,Nat.cast_id]
        apply card_le_card
        intro p hp
        obtain ⟨hp₀,rfl⟩ := mem_filter.mp hp
        obtain ⟨hpr,hl,hu⟩ := hP p hp₀
        exact in_band hJ hpr hl hu
      · simp [hi]

private theorem parity_capacity {n p : ℕ} (a : ℕ) (H : Finset ℕ)
    (hH : H ⊆ Icc 1 n) (ho : ∀ m ∈ H, m % 2 = (mid n + 1) % 2)
    (hp : p.Prime) (hp' : 2 < p) :
    (H.filter fun m => a % p = m % p).card ≤ depth n p + 1 := by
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
    unfold depth
    rw [Nat.div_div_eq_div_mul]
    apply Nat.le_of_lt_succ
    rw [Nat.div_lt_iff_lt_mul hpos, show (n/(2*p)+1).succ*(2*p)=n/(2*p)*(2*p)+2*(2*p) by rw [Nat.succ_eq_add_one]; ring]
    have := Nat.lt_div_mul_add (a := n) hpos
    omega
  · simp [not_nonempty_iff_eq_empty.mp hs]

private def oddValues (n p : ℕ) :=
  (range ((depth n p+1)/2)).image fun i => (2*i+1)*p

private theorem oddValues_count (n p : ℕ) (hp : 0 < p) :
    (oddValues n p).card = (depth n p+1)/2 := by
  unfold oddValues
  rw [card_image_iff.mpr,card_range]
  intro i _ j _ he
  have hh : 2*i+1 = 2*j+1 := Nat.mul_right_cancel hp he
  omega

private theorem oddValues_spec {n p x : ℕ} (hx : x ∈ oddValues n p) :
    ∃ j : ℕ, 1 ≤ j ∧ j ≤ depth n p ∧ j%2 = 1 ∧ x = j*p := by
  obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
  have := mem_range.mp hi
  exact ⟨2*i+1,by omega,by omega,by omega,rfl⟩

private noncomputable def surplus (n J : ℕ) (y : ℝ) :=
  ∑ p ∈ (eligible n ⌊y⌋₊).filter (fun p => n/J < p), if depth n p%2 = 0 then 1 else 0

private theorem parity_count {n J : ℕ} {y : ℝ} (hJ : 0 < J)
    (hn : max J 2 ≤ max (n/J) ⌊y⌋₊)
    (hySmall : ∀ j : ℕ, 2*j < J → j%2 = 1 → j = 1 ∨ (j:ℝ) ≤ y)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/J)) :
    2*((smoothUpTo y (n/2)).filter fun d => d%2 = 1).card ≤
      surplus n J y + 1 := by
  classical
  obtain ⟨a,ha⟩ := hf
  let S := (smoothUpTo y (n/2)).filter fun d => d%2 = 1
  let P := (eligible n ⌊y⌋₊).filter fun p => n/J < p
  let D := S ∪ P.biUnion (oddValues n)
  have hP {p : ℕ} (hp : p ∈ P) : p.Prime ∧ n/J < p ∧ p ≤ n ∧ y < p := by
    obtain ⟨hp,hl⟩ := mem_filter.mp hp
    obtain ⟨hp,hpr⟩ := mem_filter.mp hp
    obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hp
    exact ⟨hpr,hl,h₂,Nat.lt_of_floor_lt h₁⟩
  have hlarge {p : ℕ} (hp : p ∈ P) : max J 2 < p := by
    obtain ⟨hp,hl⟩ := mem_filter.mp hp
    have := (mem_Ioc.mp (mem_filter.mp hp).1).1
    omega
  have hS {d : ℕ} (hd : d ∈ S) : (1 ≤ d ∧ d ≤ n/2) ∧ Smooth y d ∧ d%2 = 1 := by
    obtain ⟨hd,ho⟩ := mem_filter.mp hd
    exact ⟨mem_Icc.mp (mem_filter.mp hd).1,(mem_filter.mp hd).2,ho⟩
  have hD {d : ℕ} (hd : d ∈ D) : 1 ≤ d ∧ d ≤ n/2 ∧ d%2 = 1 := by
    rcases mem_union.mp hd with hd|hd
    · obtain ⟨⟨hl,hu⟩,_,ho⟩ := hS hd
      exact ⟨hl,hu,ho⟩
    obtain ⟨p,hp,hx⟩ := mem_biUnion.mp hd
    obtain ⟨j,hj,hj',ho,rfl⟩ := oddValues_spec hx
    obtain ⟨hpr,hl,_,_⟩ := hP hp
    have := hlarge hp
    have hop := Nat.odd_iff.mp (hpr.odd_of_ne_two (by omega))
    exact ⟨Nat.mul_pos hj hpr.pos,Nat.mul_le_of_le_div p _ _ hj',
      by rw [Nat.mul_mod,ho,hop]⟩
  have hDP : D.card = S.card + ∑ p ∈ P, (depth n p+1)/2 := by
    have hb : (↑P : Set ℕ).PairwiseDisjoint (oddValues n) := by
      intro p hp q hq hne
      apply disjoint_left.mpr
      intro x hx hx'
      obtain ⟨i,_,_,_,rfl⟩ := oddValues_spec hx
      obtain ⟨j,hj,hj',_,he⟩ := oddValues_spec hx'
      obtain ⟨hpr,hl,_,_⟩ := hP hp
      obtain ⟨hqr,hl',_,_⟩ := hP hq
      have hd : p ∣ j*q := he ▸ dvd_mul_left p i
      rcases hpr.dvd_mul.mp hd with hd|hd
      · have := Nat.le_of_dvd hj hd
        have := hlarge hp
        have := depth_lt hJ hl'
        omega
      exact hne ((Nat.prime_dvd_prime_iff_eq hpr hqr).mp hd)
    have hs : Disjoint S (P.biUnion (oddValues n)) := by
      apply disjoint_left.mpr
      intro x hs hp
      obtain ⟨p,hp₀,hx⟩ := mem_biUnion.mp hp
      obtain ⟨i,_,_,_,rfl⟩ := oddValues_spec hx
      obtain ⟨hpr,_,_,hy⟩ := hP hp₀
      exact hy.not_ge ((hS hs).2.1 p hpr (dvd_mul_left _ _))
    unfold D
    rw [card_union_of_disjoint hs,card_biUnion hb]
    exact congrArg (S.card + ·) (sum_congr rfl fun p hp => oddValues_count n p (hP hp).1.pos)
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
  have hs : H ⊆ P.biUnion row := by
    intro m hm
    obtain ⟨hi,_,hd⟩ := hH hm
    obtain ⟨p,hp,he⟩ := ha m hi
    obtain ⟨hpp,hpr⟩ := mem_filter.mp hp
    obtain ⟨hy,hu⟩ := mem_Ioc.mp hpp
    have hl : ¬p ≤ n/J := by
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
      · obtain ⟨q,hq,hx⟩ := mem_biUnion.mp hd
        obtain ⟨j,hj,hj',ho,heq⟩ := oddValues_spec hx
        obtain ⟨hqr,hl',_,_⟩ := hP hq
        rw [heq] at hdiv
        rcases hpr.dvd_mul.mp hdiv with hdiv|hdiv
        · have hd' := depth_lt hJ hl'
          have hpj := Nat.le_of_dvd hj hdiv
          rcases hySmall j (by omega) ho with hj|hj
          · have := hpr.two_le
            omega
          have hp' : (p:ℝ) ≤ j := by exact_mod_cast hpj
          exact (Nat.lt_of_floor_lt hy).not_ge (hp'.trans hj)
        · have := (Nat.prime_dvd_prime_iff_eq hpr hqr).mp hdiv
          omega
    rw [ite_eq_right hl] at he
    exact mem_biUnion.mpr ⟨p,mem_filter.mpr ⟨hp,lt_of_not_ge hl⟩,
      mem_filter.mpr ⟨hm,he⟩⟩
  have hc (p : ℕ) (hp : p ∈ P) : (row p).card ≤
      2*((depth n p+1)/2) + (if depth n p%2 = 0 then 1 else 0) := by
    obtain ⟨hpr,hl,_,_⟩ := hP hp
    have := hlarge hp
    apply (parity_capacity (a p) H (fun _ hm => (hH hm).1)
      (fun _ hm => (hH hm).2.1) hpr (by omega)).trans
    split <;> omega
  have ht := (card_le_card hs).trans (card_biUnion_le.trans (sum_le_sum hc))
  rw [sum_add_distrib,← mul_sum] at ht
  change 2*S.card ≤ (∑ p ∈ P, if depth n p%2 = 0 then 1 else 0) + 1
  omega

/-- La mitad de cada liso par es lisa. Basta esta dirección, aun si y < 2. -/
private theorem surplus_necessary {n J : ℕ} {y : ℝ} (hJ : 0 < J)
    (hn : max J 2 ≤ max (n/J) ⌊y⌋₊)
    (hy : ∀ j : ℕ, 2*j < J → j%2 = 1 → j = 1 ∨ (j:ℝ) ≤ y)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/J)) :
    2*(smoothUpTo y (n/2)).card ≤ 2*(smoothUpTo y (n/4)).card +
      surplus n J y + 1 := by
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
  have hc := parity_count hJ hn hy hf
  have hh := card_filter_add_card_filter_not (s := S) (fun d => d%2 = 1)
  unfold E S at *
  omega

theorem cut_necessary {n J : ℕ} {y : ℝ} (hJ : 0 < J)
    (hn : max J 2 ≤ max (n/J) ⌊y⌋₊)
    (hy : ∀ j : ℕ, 2*j < J → j%2 = 1 → j = 1 ∨ (j:ℝ) ≤ y)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/J)) :
    2*(smoothUpTo y (n/2)).card ≤ 2*(smoothUpTo y (n/4)).card +
      cutBudget n J + 1 := by
  apply (surplus_necessary hJ hn hy hf).trans
  refine Nat.add_le_add_right (Nat.add_le_add_left ?_ _) _
  apply sum_surplus hJ
  intro p hp
  obtain ⟨hp,hl⟩ := mem_filter.mp hp
  obtain ⟨hp,hpr⟩ := mem_filter.mp hp
  exact ⟨hpr,hl,(mem_Ioc.mp hp).2⟩

theorem cut_tail_necessary {K : ℕ} (hK : 0 < K) {n J : ℕ} {y : ℝ} (hJ : 0 < J)
    (hn : max J 2 ≤ max (n/J) ⌊y⌋₊)
    (hy : ∀ j : ℕ, 2*j < J → j%2 = 1 → j = 1 ∨ (j:ℝ) ≤ y)
    (hf : FixedThrough n (mid n) ⌊y⌋₊ (n/J)) :
    2*(smoothUpTo y (n/2)).card ≤ 2*(smoothUpTo y (n/4)).card +
      (cutBudget n K + (n/K).primesLE.card) + 1 := by
  apply (surplus_necessary hJ hn hy hf).trans
  refine Nat.add_le_add_right (Nat.add_le_add_left ?_ _) _
  let P := (eligible n ⌊y⌋₊).filter fun p => n/J < p
  let f (p : ℕ) := if depth n p%2 = 0 then 1 else 0
  change (∑ p ∈ P, f p) ≤ _
  rw [← sum_filter_add_sum_filter_not P (fun p => n/K < p) f]
  apply Nat.add_le_add
  · apply sum_surplus hK
    intro p hp
    obtain ⟨hp,hl⟩ := mem_filter.mp hp
    obtain ⟨hp,hpr⟩ := mem_filter.mp (mem_filter.mp hp).1
    exact ⟨hpr,hl,(mem_Ioc.mp hp).2⟩
  · let Q := P.filter fun p => ¬n/K < p
    have hs : Q ⊆ (n/K).primesLE := by
      intro p hp
      obtain ⟨hp,hl⟩ := mem_filter.mp hp
      exact Nat.mem_primesLE.mpr ⟨le_of_not_gt hl,(mem_filter.mp (mem_filter.mp hp).1).2⟩
    exact (sum_le_sum (s := Q) (g := fun _ => 1) (fun _ _ => by unfold f; split <;> omega)).trans
      (by simpa using card_le_card hs)

private theorem cutPrimeCount {J : ℕ} (hJ : 0 < J) (i : ℕ) :
    Tendsto (fun n => normFactor n * ((n / cutDen J i).primesLE.card:ℝ))
      atTop (𝓝 (1 / (cutDen J i:ℝ))) := by
  have hd : 0 < cutDen J i := by unfold cutDen; omega
  have ht : 0 < 1 / (cutDen J i:ℝ) := by positivity
  refine (prime_fraction ht).congr ?_
  intro n
  rw [one_div, inv_mul_eq_div,Nat.floor_div_eq_div,Nat.primesLE_card_eq_primeCounting]

private theorem cutBand_limit {J : ℕ} (hJ : 0 < J) (i : ℕ) :
    Tendsto (fun n => normFactor n * (cutBand n J i).card) atTop
      (𝓝 (1/(cutDen J i:ℝ) - 1/(cutDen J (i+1):ℝ))) := by
  refine ((cutPrimeCount hJ i).sub (cutPrimeCount hJ (i+1))).congr ?_
  intro n
  have hd : cutDen J i ≤ cutDen J (i+1) := by unfold cutDen; omega
  have hs : (n / cutDen J (i+1)).primesLE ⊆ (n / cutDen J i).primesLE := by
    intro p hp
    obtain ⟨hl,hu⟩ := Nat.mem_primesLE.mp hp
    exact Nat.mem_primesLE.mpr ⟨hl.trans (Nat.div_le_div_left hd (by unfold cutDen; omega)),hu⟩
  rw [cutBand,card_sdiff_of_subset hs,Nat.cast_sub (card_le_card hs),mul_sub]

theorem cutBudget_limit {J : ℕ} (hJ : 0 < J) :
    Tendsto (fun n => normFactor n * cutBudget n J) atTop (𝓝 (cutBound J/2)) := by
  unfold cutBound
  rw [mul_div_cancel_left₀ _ (show (2:ℝ) ≠ 0 by norm_num)]
  simp only [cutBudget,Nat.cast_sum,mul_sum]
  apply tendsto_finsetSum
  intro i _
  by_cases h : i%2 = 0
  · simpa only [h,ite_true] using cutBand_limit hJ i
  · simp [h]


/-- Para cada impar j con 2j < J debe estar cubierto el caso j=1 o bien j ≤ y.
Esto es automático para cualquier corte J fijo si y tiende a infinito. -/
theorem cut_obstruction {κ : ℝ} {y : ℕ → ℝ} {J : ℕ} (hJ : 0 < J)
    (hk : cutBound J < κ) (h : SmoothLaw y κ)
    (hy : ∀ᶠ n : ℕ in atTop, ∀ j : ℕ, 2*j < J → j%2 = 1 → j = 1 ∨ (j:ℝ) ≤ y n) :
    ∀ᶠ n : ℕ in atTop, ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/J) := by
  have hh (n : ℕ) : ⌊(1:ℝ)*n/2⌋₊ = n/2 := by
    simpa only [one_mul,Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 2
  have hq (n : ℕ) : ⌊(1/2:ℝ)*n/2⌋₊ = n/4 := by
    rw [show (1/2:ℝ)*n/2 = n/4 by ring]
    simpa only [Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 4
  have hl := (h 1 (by constructor <;> norm_num)).const_mul 2
  have hf : Tendsto normFactor atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have hu := (((h (1/2) (by constructor <;> norm_num)).const_mul 2).add (cutBudget_limit hJ)).add hf
  have hlt : 2*(κ*(1/2)/2)+cutBound J/2+0 < 2*(κ*1/2) := by linarith
  obtain ⟨z,hz,hz'⟩ := exists_between hlt
  filter_upwards [eventually_ge_atTop (max J 2 * J),hy,hu.eventually_lt_const hz,
    hl.eventually_const_lt hz'] with n hn hy' hu' hl' ha
  have hn' : 1 < (n:ℝ) := by exact_mod_cast (show 1 < n by have := Nat.le_mul_of_pos_right (max J 2) hJ; omega)
  have hw : 0 ≤ normFactor n := div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
  have hb : 2*((smoothUpTo (y n) (n/2)).card:ℝ) ≤
      2*(smoothUpTo (y n) (n/4)).card + cutBudget n J + 1 := by
    exact_mod_cast cut_necessary hJ (le_max_of_le_left ((Nat.le_div_iff_mul_le hJ).mpr hn)) hy' ha
  rw [hh] at hl'
  rw [hq] at hu'
  linarith only [hu',hl',mul_le_mul_of_nonneg_left hb hw]

theorem cut_obstruction_of_tendsto {κ : ℝ} {y : ℕ → ℝ} {J : ℕ} (hJ : 0 < J)
    (hk : cutBound J < κ) (h : SmoothLaw y κ) (hy : Tendsto y atTop atTop) :
    ∀ᶠ n : ℕ in atTop, ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/J) := by
  apply cut_obstruction hJ hk h
  filter_upwards [hy.eventually (eventually_ge_atTop (J:ℝ))] with n hn j hj _
  exact Or.inr (le_trans (by exact_mod_cast (show j ≤ J by omega)) hn)

theorem cutBound_six : cutBound 6 = 7/6 := by
  norm_num [cutBound,cutDen,sum_range_succ]

theorem sixth_obstruction {κ : ℝ} {y : ℕ → ℝ} (hk : 7/6 < κ)
    (h : SmoothLaw y κ) :
    ∀ᶠ n : ℕ in atTop, ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/6) := by
  apply cut_obstruction (by decide) (by rwa [cutBound_six]) h
  exact Eventually.of_forall fun _ _ _ _ => Or.inl (by omega)

#print axioms cut_tail_necessary
#print axioms cut_necessary
#print axioms cutBudget_limit
#print axioms cut_obstruction
#print axioms cut_obstruction_of_tendsto
#print axioms cutBound_six
#print axioms sixth_obstruction
end Erdos688.Center
