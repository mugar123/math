import FanDefinitions

/-!
# Proyecciones en las fibras de un tercer primo

Cada paso es múltiplo del primo de fila q y del primo p del patrón.
Dado el tercer primo r, el paso recupera p y el origen en las tres clases.
Los índices estrictamente positivos permiten aplicar las seis proyecciones
a una unión de fibras, sin incluir por obligación la clase del origen.
-/
namespace Erdos688.AP
open Finset PrimeBridge

noncomputable def fanCount (A S : Finset ℕ) (a : ℕ → ℕ) (M r b : ℕ) :=
  ∑ m ∈ A with a r % r = m % r,
    ∑ p ∈ S.erase r with a p % p = m % p,
      ((fanSteps A m p M).filter fun d => d % r = b).card

private def bundle (A : Finset ℕ) (M r u b : ℕ) :=
  (Icc 1 M).biUnion fun i => A.filter fun y => y % r = (u+i*b) % r

private theorem bundle_le (A : Finset ℕ) (M r u b : ℕ) :
    (bundle A M r u b).card ≤ fanSize A M r u b :=
  card_biUnion_le

private abbrev ShapeF := ℕ × ℕ × ℕ

private def formsF (M : ℕ) :=
  (Icc 1 M ×ˢ Icc 1 M ×ˢ Icc 1 M).filter fun z =>
    z.1 < z.2.1 ∧ z.1+z.2.2 = 2*z.2.1

private noncomputable def projectedF (U : Finset ℕ) (n : ℕ) (z : ShapeF) := by
  classical
  exact (Icc 1 n).filter fun d => SixAt U z.1 z.2.1 z.2.2 d

private theorem count_forms (U : Finset ℕ) (n M : ℕ) :
    ((formsF M).biUnion (projectedF U n)).card ^ 4 ≤ (formsF M).card ^ 4 * U.card ^ 7 := by
  classical
  by_cases hs : (formsF M).Nonempty
  · obtain ⟨z,hz,hmax⟩ := exists_max_image (formsF M) (fun z => (projectedF U n z).card) hs
    obtain ⟨ha,hk,hl⟩ := mem_filter.mp hz
    have hh := (mem_Icc.mp (mem_product.mp ha).1).1
    have hp : (projectedF U n z).card ^ 4 ≤ U.card ^ 7 := by
      apply projection_six U _ hh hk hl
      intro d hd
      exact (mem_filter.mp hd).2
    have hb : ((formsF M).biUnion (projectedF U n)).card ≤
        (formsF M).card * (projectedF U n z).card := by
      refine card_biUnion_le.trans ?_
      rw [← smul_eq_mul, ← sum_const]
      exact sum_le_sum hmax
    exact (Nat.pow_le_pow_left hb 4).trans
      ((mul_pow _ _ _).le.trans (Nat.mul_le_mul_left _ hp))
  · simp [not_nonempty_iff_eq_empty.mp hs]

private theorem fan_shape {A : Finset ℕ} {n m M p r b d u : ℕ}
    (ha : ∀ x ∈ A, x ≤ n) (hr : u % r = m % r)
    (hs : d ∈ fanSteps A m p M) (hb : d % r = b) :
    d ∈ (formsF M).biUnion (projectedF (bundle A M r u b) n) := by
  classical
  obtain ⟨hd,_,i,h,k,l,hi,hh,hk,hl,hM,hiA,hhA,hh'A,hkA,hk'A,hlA⟩ := mem_fanSteps.mp hs
  have hn := ha _ hiA
  have := Nat.le_mul_of_pos_left d hi
  have hin (t : ℕ) (ht : 0 < t) (htM : t ≤ M) (hm : m+t*d ∈ A) :
      m+t*d ∈ bundle A M r u b := by
    refine mem_biUnion.mpr ⟨t,mem_Icc.mpr ⟨ht,htM⟩,mem_filter.mpr ⟨hm,?_⟩⟩
    have hdb : d ≡ b [MOD r] := by
      show d % r = b % r
      rw [← hb, Nat.mod_mod]
    exact Nat.ModEq.add (show m ≡ u [MOD r] from hr.symm) (hdb.mul_left t)
  refine mem_biUnion.mpr ⟨(h,k,l),mem_filter.mpr ⟨?_,hk,hl⟩,?_⟩
  · simp only [mem_product, mem_Icc]
    omega
  · refine mem_filter.mpr ⟨mem_Icc.mpr ⟨hd,by omega⟩,?_⟩
    refine ⟨m+i*d, hin i hi (by omega) hiA, ?_, ?_, ?_, ?_, ?_⟩
    all_goals rw [Nat.add_assoc, ← Nat.add_mul]
    · exact hin _ (by omega) (by omega) hhA
    · exact hin _ (by omega) (by omega) hh'A
    · exact hin (i+k) (by omega) (by omega) hkA
    · exact hin _ (by omega) (by omega) hk'A
    · exact hin (i+l) (by omega) (by omega) hlA

private theorem fan_row_dvd {A : Finset ℕ} {n q m p d M : ℕ}
    (hq : Admissible n q) (hM : M < q)
    (ha : ∀ x ∈ A, x ≤ n ∧ m % q = x % q) (hs : d ∈ fanSteps A m p M) :
    q ∣ d ∧ d ≤ n := by
  obtain ⟨_,_,i,h,k,l,hi,_,_,_,hc,hx,_⟩ := mem_fanSteps.mp hs
  obtain ⟨hn,he⟩ := ha _ hx
  have hd : q ∣ i*d := by
    have h := (Nat.modEq_iff_dvd' (Nat.le_add_right m (i*d))).mp he
    rwa [Nat.add_sub_cancel_left] at h
  have hp := (prime_iff_isPrime q).mpr hq.1
  have := Nat.le_mul_of_pos_left d hi
  exact ⟨(hp.dvd_mul.mp hd).resolve_left (fun h => by have := Nat.le_of_dvd hi h; omega),
    by omega⟩

private theorem no_threeF {n p q r x y : ℕ}
    (hp : Admissible n p) (hq : Admissible n q) (hr : Admissible n r)
    (hpq : p ≠ q) (hpr : p ≠ r) (hqr : q ≠ r)
    (hx : x ≤ n) (hy : y ≤ n)
    (h₁ : x % p = y % p) (h₂ : x % q = y % q) (h₃ : x % r = y % r) :
    x = y := by
  by_contra hne
  have hc : ({p,q,r} : Finset ℕ).card ≤ 2 := by
    apply Centers.one_center hx hy (Ne.symm hne)
    intro s hs
    simp only [mem_insert, mem_singleton] at hs
    rcases hs with rfl|rfl|rfl
    · exact ⟨hp,h₁⟩
    · exact ⟨hq,h₂⟩
    · exact ⟨hr,h₃⟩
  rw [card_insert_of_notMem (by simp [hpq,hpr]), card_insert_of_notMem (by simp [hqr]),
    card_singleton] at hc
  omega

theorem fan_fiber (M : ℕ) :
    ∃ C : ℕ, ∀ {n q r b : ℕ} (a : ℕ → ℕ) (A S : Finset ℕ),
      Admissible n q → M < q → (∀ p ∈ S, Admissible n p) → r ∈ S → q ∉ S →
      (∀ m ∈ A, m ≤ n ∧ a q % q = m % q) →
      (fanCount A S a M r b)^4 ≤ C^4 * (fanSize A M r (a r) b)^7 := by
  refine ⟨(formsF M).card,?_⟩
  intro n q r b a A S hq hM hS hr hqS ha
  let U := bundle A M r (a r) b
  let F := (A.filter fun m => a r % r = m % r).sigma fun m =>
    ((S.erase r).filter fun p => a p % p = m % p).sigma fun p =>
      (fanSteps A m p M).filter fun d => d % r = b
  have hf : F.card = fanCount A S a M r b := by simp only [F, card_sigma, fanCount]
  have hc : F.card ≤ ((formsF M).biUnion (projectedF U n)).card := by
    refine card_le_card_of_injOn (fun z => z.2.2) ?_ ?_
    · rintro ⟨m,p,d⟩ h
      obtain ⟨hm,hp⟩ := mem_sigma.mp h
      obtain ⟨hs,hb⟩ := mem_filter.mp (mem_sigma.mp hp).2
      exact fan_shape (fun x hx => (ha x hx).1) (mem_filter.mp hm).2 hs hb
    · rintro ⟨m,p,d⟩ h ⟨m',p',d'⟩ h' (he : d = d')
      subst d'
      simp only [F, mem_coe, mem_sigma, mem_filter, mem_erase] at h h'
      obtain ⟨⟨hm,hmr⟩,⟨⟨hpr,hp⟩,hmp⟩,hs,_⟩ := h
      obtain ⟨⟨hm',hmr'⟩,⟨⟨_,hp'⟩,hmp'⟩,hs',_⟩ := h'
      have hn := ha m hm
      have hn' := ha m' hm'
      have hqp : q ≠ p := fun e => hqS (e.symm ▸ hp)
      have hqp' : q ≠ p' := fun e => hqS (e.symm ▸ hp')
      have hqr : q ≠ r := fun e => hqS (e.symm ▸ hr)
      obtain ⟨hqd,hdn⟩ := fan_row_dvd hq hM (fun x hx =>
        ⟨(ha x hx).1,hn.2.symm.trans (ha x hx).2⟩) hs
      have he : p = p' := by
        by_contra hne
        have h0 := no_threeF hq (hS p hp) (hS p' hp') hqp hqp' hne hdn (Nat.zero_le n)
          (by rw [Nat.mod_eq_zero_of_dvd hqd, Nat.zero_mod])
          (by rw [Nat.mod_eq_zero_of_dvd (mem_fanSteps.mp hs).2.1, Nat.zero_mod])
          (by rw [Nat.mod_eq_zero_of_dvd (mem_fanSteps.mp hs').2.1, Nat.zero_mod])
        exact (Nat.ne_of_gt (mem_fanSteps.mp hs).1) h0
      subst p'
      have he := no_threeF hq (hS p hp) (hS r hr) hqp hqr hpr hn.1 hn'.1
        (hn.2.symm.trans hn'.2) (hmp.symm.trans hmp') (hmr.symm.trans hmr')
      subst m'
      rfl
  rw [← hf]
  exact (Nat.pow_le_pow_left hc 4).trans ((count_forms U n M).trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (bundle_le A M r (a r) b) 7)))

#print axioms fan_fiber
end Erdos688.AP
