import CenterDistribution

/-!
# Huecos del centro medio y números lisos

Las dos posiciones a una distancia positiva d del centro redondeado
dependen solo de los factores primos de d. Al recortar a un radio t
pueden cambiar los extremos y el propio centro. Estimamos esos errores
uniformemente antes de pasar al límite.
-/
open Filter Topology
namespace Erdos688.Center
open Finset

def mid (n : ℕ) := (n+1)/2

def midDist (n m : ℕ) := (m-mid n) + (mid n-m)

def Smooth (y : ℝ) (d : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ d → (p:ℝ) ≤ y

noncomputable def smoothUpTo (y : ℝ) (N : ℕ) : Finset ℕ := by
  classical
  exact (Icc 1 N).filter (Smooth y)

private theorem dist_mod (n m p : ℕ) :
    mid n % p = m % p ↔ p ∣ midDist n m := by
  unfold midDist
  rcases le_total (mid n) m with h|h
  · rw [Nat.sub_eq_zero_of_le h,add_zero]
    exact Nat.modEq_iff_dvd' h
  · rw [Nat.sub_eq_zero_of_le h,zero_add,eq_comm]
    exact Nat.modEq_iff_dvd' h

theorem mem_gap_off_mid {n m : ℕ} {y : ℝ}
    (hm : m ∈ Icc 1 n) (hne : m ≠ mid n) :
    m ∈ gaps n (mid n) y ↔ Smooth y (midDist n m) := by
  classical
  unfold gaps
  rw [mem_filter, and_iff_right hm]
  constructor
  · intro hg p hp hd
    by_contra! h
    obtain ⟨hl,hu⟩ := mem_Icc.mp hm
    have hpos : 0 < midDist n m := by unfold midDist; omega
    have hdist : midDist n m ≤ n/2 := by unfold midDist mid; omega
    exact hg ⟨p,hp,h,(Nat.le_of_dvd hpos hd).trans hdist,(dist_mod n m p).mpr hd⟩
  · rintro hs ⟨p,hp,hy,_,he⟩
    exact hy.not_ge (hs p hp ((dist_mod n m p).mp he))

/-- El centro se cubre en cuanto hay un primo disponible para la primera fase. -/
theorem mem_gap_mid {n m : ℕ} {y : ℝ}
    (hm : m ∈ Icc 1 n) (hp : ∃ p : ℕ, p.Prime ∧ y < p ∧ p ≤ n/2) :
    m ∈ gaps n (mid n) y ↔ m ≠ mid n ∧ Smooth y (midDist n m) := by
  classical
  by_cases he : m = mid n
  · subst m
    obtain ⟨p,hpr,hl,hu⟩ := hp
    simp only [ne_eq, not_true_eq_false, false_and, iff_false]
    exact fun hg => (mem_filter.mp hg).2 ⟨p,hpr,hl,hu,rfl⟩
  rw [and_iff_right he, mem_gap_off_mid hm he]

private theorem radius_iff {n m : ℕ} (hn : 0 < n) (t : ℝ) :
    radius n m ≤ t ↔ |2*(m:ℝ)-n| ≤ t*n := by
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  unfold radius location
  rw [← mul_div_assoc, div_sub_one hn'.ne', abs_div, abs_of_pos hn', div_le_iff₀ hn']

private theorem dist_error (n m : ℕ) :
    2*(midDist n m : ℝ) ≤ |2*(m:ℝ)-n| + 1 ∧ |2*(m:ℝ)-n| ≤ 2*(midDist n m : ℝ)+1 := by
  have hu : 2*m ≤ 2*midDist n m + 1 + n := by unfold midDist mid; omega
  have hl : n ≤ 2*midDist n m + 1 + 2*m := by unfold midDist mid; omega
  have hug : 2*(m:ℝ) ≤ 2*midDist n m + 1 + n := by exact_mod_cast hu
  have hlg : (n:ℝ) ≤ 2*midDist n m + 1 + 2*m := by exact_mod_cast hl
  refine ⟨?_,abs_le.mpr ⟨by linarith, by linarith⟩⟩
  rcases le_total (mid n) m with h|h
  · have hb : 2*midDist n m + n ≤ 2*m+1 := by unfold midDist mid; unfold mid at h; omega
    have hb' : 2*(midDist n m : ℝ) + n ≤ 2*m+1 := by exact_mod_cast hb
    linarith [le_abs_self (2*(m:ℝ)-n)]
  · have hb : 2*midDist n m + 2*m ≤ n+1 := by unfold midDist mid; unfold mid at h; omega
    have hb' : 2*(midDist n m : ℝ) + 2*m ≤ n+1 := by exact_mod_cast hb
    linarith [neg_le_abs (2*(m:ℝ)-n)]

/-- Dos copias de los lisos, con error absoluto a lo sumo tres, incluso
cuando el centro mismo queda sin cubrir. -/
theorem smooth_gap_count {n : ℕ} (hn : 0 < n) (y : ℝ)
    {t : ℝ} (ht : t ∈ Set.Icc (0:ℝ) 1) :
    let S := smoothUpTo y ⌊t*n/2⌋₊
    let G := (gaps n (mid n) y).filter fun m => radius n m ≤ t
    2*S.card ≤ G.card+2 ∧ G.card ≤ 2*S.card+3 := by
  classical
  let T := ⌊t*n/2⌋₊
  let S := smoothUpTo y T
  let G := (gaps n (mid n) y).filter fun m => radius n m ≤ t
  let L : ℕ → ℕ := fun d => mid n-d
  let R : ℕ → ℕ := fun d => mid n+d
  have ht0 : 0 ≤ t := ht.1
  have hf : (T:ℝ) ≤ t*n/2 := Nat.floor_le (by positivity)
  have hu : 2*T ≤ n := by
    have hu' : 2*(T:ℝ) ≤ n := by
      linarith [mul_le_mul_of_nonneg_right ht.2 (Nat.cast_nonneg n : (0:ℝ) ≤ n)]
    exact_mod_cast hu'
  constructor
  · let A := S.erase T
    have ha {d : ℕ} (hd : d ∈ A) : 0 < d ∧ d < T ∧ Smooth y d := by
      obtain ⟨hne,hs⟩ := mem_erase.mp hd
      obtain ⟨h,hh⟩ := mem_filter.mp hs
      obtain ⟨h₁,h₂⟩ := mem_Icc.mp h
      exact ⟨h₁,lt_of_le_of_ne h₂ hne,hh⟩
    have hmem {d m : ℕ} (hd : d ∈ A) (he : midDist n m = d) : m ∈ G := by
      obtain ⟨h₁,h₂,hs⟩ := ha hd
      have hm : m ∈ Icc 1 n := by rw [mem_Icc]; unfold midDist mid at he; omega
      have hne : m ≠ mid n := by unfold midDist at he; omega
      refine mem_filter.mpr ⟨(mem_gap_off_mid hm hne).mpr (by rwa [he]),?_⟩
      rw [radius_iff hn]
      have h₃ : (d:ℝ)+1 ≤ T := by exact_mod_cast h₂
      have hb := (dist_error n m).2
      rw [he] at hb
      linarith
    have hsub : A.image L ∪ A.image R ⊆ G := by
      intro m hm
      rcases mem_union.mp hm with hm|hm
      · obtain ⟨d,hd,rfl⟩ := mem_image.mp hm
        have := (ha hd).2.1
        apply hmem hd
        unfold midDist L mid
        omega
      · obtain ⟨d,hd,rfl⟩ := mem_image.mp hm
        apply hmem hd
        unfold midDist R
        omega
    have hdis : Disjoint (A.image L) (A.image R) := by
      refine disjoint_left.mpr ?_
      intro m hm hm'
      obtain ⟨d,_,he⟩ := mem_image.mp hm
      obtain ⟨e,he',heq⟩ := mem_image.mp hm'
      have := (ha he').1
      unfold L at he
      unfold R at heq
      omega
    have hl : (A.image L).card = A.card := by
      refine card_image_of_injOn ?_
      intro d hd e he hx
      have hd' := (ha hd).2.1
      have he' := (ha he).2.1
      unfold L mid at hx
      omega
    have hr : (A.image R).card = A.card :=
      card_image_of_injective _ (fun _ _ h => Nat.add_left_cancel h)
    have hc := card_le_card hsub
    rw [card_union_of_disjoint hdis, hl, hr] at hc
    have he : S.card ≤ A.card + 1 := by
      by_cases h : T ∈ S
      · exact le_of_eq (card_erase_add_one h).symm
      · simp [A,h]
    change 2*S.card ≤ G.card+2
    omega
  · let B := insert (T+1) S
    have hsub : G ⊆ insert (mid n) (B.image L ∪ B.image R) := by
      intro m hm
      obtain ⟨hg,hr⟩ := mem_filter.mp hm
      have hi : m ∈ Icc 1 n := (mem_filter.mp hg).1
      by_cases he : m = mid n
      · exact mem_insert.mpr (.inl he)
      have hs := (mem_gap_off_mid hi he).mp hg
      have hu' : midDist n m ≤ T+1 := by
        have hh : (midDist n m : ℝ) < (T:ℝ)+2 := by
          have ht' : t*n/2 < (T:ℝ)+1 := Nat.lt_floor_add_one _
          linarith [(dist_error n m).1,(radius_iff hn t).mp hr]
        have : midDist n m < T+2 := by exact_mod_cast hh
        omega
      have hd : midDist n m ∈ B := by
        refine mem_insert.mpr ?_
        rcases hu'.eq_or_lt with h|h
        · exact Or.inl h
        · exact Or.inr (mem_filter.mpr ⟨mem_Icc.mpr
            ⟨by unfold midDist; omega,by omega⟩,hs⟩)
      refine mem_insert.mpr (.inr (mem_union.mpr ?_))
      rcases le_total m (mid n) with h|h
      · exact Or.inl (mem_image.mpr ⟨_,hd,by unfold midDist L; omega⟩)
      · exact Or.inr (mem_image.mpr ⟨_,hd,by unfold midDist R; omega⟩)
    have hb : B.card ≤ S.card+1 := card_insert_le _ _
    have hl : (B.image L).card ≤ S.card+1 := card_image_le.trans hb
    have hr : (B.image R).card ≤ S.card+1 := card_image_le.trans hb
    have hu' := (card_le_card hsub).trans (card_insert_le _ _)
    have := card_union_le (B.image L) (B.image R)
    change G.card ≤ 2*S.card+3
    omega

/-- La ley de recuento en los prefijos de la media fila. -/
def SmoothLaw (y : ℕ → ℝ) (κ : ℝ) : Prop :=
  ∀ t ∈ Set.Icc (0:ℝ) 1, Tendsto
    (fun n : ℕ => normFactor n * (smoothUpTo (y n) ⌊t*n/2⌋₊).card)
    atTop (𝓝 (κ*t/2))

theorem smooth_central {y : ℕ → ℝ} {κ : ℝ} (h : SmoothLaw y κ) :
    CentralLaw (fun n => gaps n (mid n) (y n)) κ := by
  intro t ht
  have hf : Tendsto normFactor atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have hl := ((h t ht).const_mul 2).sub (hf.const_mul 2)
  have hu := ((h t ht).const_mul 2).add (hf.const_mul 3)
  rw [show 2*(κ*t/2)-2*0 = κ*t by ring] at hl
  rw [show 2*(κ*t/2)+3*0 = κ*t by ring] at hu
  have hb : ∀ᶠ n : ℕ in atTop,
      2*(normFactor n * (smoothUpTo (y n) ⌊t*n/2⌋₊).card) - 2*normFactor n ≤
        cumulative (fun i => gaps i (mid i) (y i)) radius n t ∧
      cumulative (fun i => gaps i (mid i) (y i)) radius n t ≤
        2*(normFactor n * (smoothUpTo (y n) ⌊t*n/2⌋₊).card) + 3*normFactor n := by
    filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
    have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
    have hw : 0 ≤ normFactor n := div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
    let S := smoothUpTo (y n) ⌊t*n/2⌋₊
    let G := (gaps n (mid n) (y n)).filter fun m => radius n m ≤ t
    obtain ⟨hl',hu'⟩ := smooth_gap_count (show 0 < n by omega) (y n) ht
    have h₁ : 2*(S.card:ℝ) ≤ G.card+2 := by exact_mod_cast hl'
    have h₂ : (G.card:ℝ) ≤ 2*S.card+3 := by exact_mod_cast hu'
    change 2*(normFactor n*S.card)-2*normFactor n ≤ normFactor n*G.card ∧
      normFactor n*G.card ≤ 2*(normFactor n*S.card)+3*normFactor n
    exact ⟨by linarith only [mul_le_mul_of_nonneg_left h₁ hw],
      by linarith only [mul_le_mul_of_nonneg_left h₂ hw]⟩
  exact hl.squeeze' hu (hb.mono fun _ hx => hx.1) (hb.mono fun _ hx => hx.2)

#print axioms mem_gap_off_mid
#print axioms mem_gap_mid
#print axioms smooth_gap_count
#print axioms smooth_central
end Erdos688.Center
