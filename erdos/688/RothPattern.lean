import RothTwice

/-!
# Pasos efectivos del patrón de seis índices

Agrupamos los pasos por patrón. La longitud elegida por Roth depende solo de D.
Para el recuento en una clase se usa el paso efectivo h*d, una diferencia de A.
-/
namespace Erdos688.AP
open Finset

private abbrev Shape := ℕ × ℕ × ℕ
private def shapes (M : ℕ) :=
  (range M ×ˢ range M ×ˢ range M).filter fun z =>
    0 < z.1 ∧ z.1 < z.2.1 ∧ z.1+z.2.2 = 2*z.2.1

private noncomputable def effective (A : Finset ℕ) (z : Shape) : Finset ℕ := by
  classical
  exact (steps A).filter fun s => z.1 ∣ s ∧ SixAt A z.1 z.2.1 z.2.2 (s/z.1)

private noncomputable def allSteps (A : Finset ℕ) (M : ℕ) :=
  (shapes M).biUnion (effective A)

private theorem projected (A : Finset ℕ) (M : ℕ) :
    (allSteps A M).card ^ 4 ≤ (shapes M).card ^ 4 * A.card ^ 7 := by
  classical
  by_cases hs : (shapes M).Nonempty
  · obtain ⟨z,hz,hmax⟩ := exists_max_image (shapes M) (fun z => (effective A z).card) hs
    obtain ⟨_,hh,hk,hl⟩ := mem_filter.mp hz
    let D := (effective A z).image (fun s => s/z.1)
    have hc : D.card = (effective A z).card := by
      refine card_image_of_injOn ?_
      intro a ha b hb he
      exact (Nat.mul_div_cancel' (mem_filter.mp ha).2.1).symm.trans
        ((congrArg (fun t => z.1*t) he).trans (Nat.mul_div_cancel' (mem_filter.mp hb).2.1))
    have hd : D.card ^ 4 ≤ A.card ^ 7 := by
      apply projection_six A D hh hk hl
      intro d hd
      obtain ⟨s,h,rfl⟩ := mem_image.mp hd
      exact (mem_filter.mp h).2.2
    have hu : (allSteps A M).card ≤ (shapes M).card * D.card := by
      refine card_biUnion_le.trans ?_
      rw [hc, ← smul_eq_mul, ← sum_const]
      exact sum_le_sum hmax
    exact (Nat.pow_le_pow_left hu 4).trans ((mul_pow _ _ _).le.trans (Nat.mul_le_mul_left _ hd))
  · simp [allSteps, not_nonempty_iff_eq_empty.mp hs]

private theorem pattern_mem {M h k l u : ℕ} {A : Finset ℕ}
    (hu : 0 < u) (hh : 0 < h) (hk : h < k) (hl : h+l = 2*k) (hm : l < M)
    (ha : SixAt A h k l u) : h*u ∈ allSteps A M := by
  classical
  have hs : h*u ∈ steps A := by
    obtain ⟨x,hx,hy,hz,_⟩ := ha
    exact (mem_steps _ _).mpr ⟨Nat.mul_pos hh hu,x,hx,hy,by rwa [← mul_assoc]⟩
  refine mem_biUnion.mpr ⟨(h,k,l), mem_filter.mpr ⟨mem_product.mpr
    ⟨mem_range.mpr (by dsimp; omega),mem_product.mpr
      ⟨mem_range.mpr (by dsimp; omega),mem_range.mpr hm⟩⟩,hh,hk,hl⟩,?_⟩
  refine mem_filter.mpr ⟨hs,dvd_mul_right _ _,?_⟩
  change SixAt A h k l (h*u/h)
  rwa [Nat.mul_div_cancel_left _ hh]

private theorem from_window {M h k l u y : ℕ} {A B : Finset ℕ}
    (hb : B ⊆ A)
    (hs : SixAt ((window B M u y).image fun i => M-1-i) h k l 1) :
    SixAt A h k l u := by
  obtain ⟨a,ha,hh,hh',hk,hk',hl⟩ := hs
  simp only [mul_one] at hh hh' hk hk' hl
  obtain ⟨i,hi,hai⟩ := mem_image.mp ha
  obtain ⟨hiM,hx⟩ := mem_filter.mp hi
  obtain ⟨x,hx,hxy⟩ := mem_image.mp hx
  have hi' := mem_range.mp hiM
  have hit (j : ℕ) (hj : a+j ∈ (window B M u y).image (fun i => M-1-i)) :
      x+j*u ∈ A := by
    obtain ⟨k,hk,hak⟩ := mem_image.mp hj
    obtain ⟨hkM,hz⟩ := mem_filter.mp hk
    obtain ⟨z,hz,hzy⟩ := mem_image.mp hz
    have hk' := mem_range.mp hkM
    have he : i = k+j := by omega
    rw [he,add_mul] at hxy
    rw [show x+j*u = z by omega]
    exact hb hz
  exact ⟨x,hb hx,hit _ hh,hit _ hh',hit _ hk,hit _ hk',hit _ hl⟩

/-- Cada paso conocido excluye a lo sumo M enteros r. -/
private theorem good_pattern (A : Finset ℕ) (M t : ℕ) (ht : 0 < t) :
    ∃ r : ℕ, 0 < r ∧ r ≤ M * ((allSteps A M).filter fun s => t ∣ s).card + 1 ∧
      ∀ i : ℕ, 0 < i → i ≤ M → i * (r*t) ∉ allSteps A M := by
  let P := (allSteps A M).filter fun s => t ∣ s
  let B := (Icc 1 M ×ˢ P).image fun u => u.2 / (u.1*t)
  have hc : B.card ≤ M * P.card := by
    refine card_image_le.trans ?_
    rw [card_product, Nat.card_Icc, Nat.add_sub_cancel]
  have hex : ∃ r ∈ Icc 1 (M * P.card + 1), r ∉ B := by
    by_contra! h
    have := card_le_card (show Icc 1 (M * P.card + 1) ⊆ B from fun r hr => h r hr)
    rw [Nat.card_Icc] at this
    omega
  obtain ⟨r, hr, hnot⟩ := hex
  obtain ⟨hl,hu⟩ := mem_Icc.mp hr
  refine ⟨r,hl,hu,?_⟩
  intro i hi hM hs
  have hp : i * (r*t) ∈ P :=
    mem_filter.mpr ⟨hs, dvd_mul_of_dvd_right (dvd_mul_left _ _) i⟩
  apply hnot
  refine mem_image.mpr ⟨(i, i * (r*t)), mem_product.mpr ⟨mem_Icc.mpr ⟨hi,hM⟩,hp⟩, ?_⟩
  change i*(r*t)/(i*t) = r
  rw [Nat.mul_left_comm, Nat.mul_div_cancel _ (Nat.mul_pos hi ht)]

theorem pattern_count (D : ℕ) :
    ∃ C P : ℕ, ∀ A : Finset ℕ, ∃ E : Finset ℕ, E ⊆ steps A ∧
      E.card ^ 4 ≤ P * A.card ^ 7 ∧ ∀ (b L t a : ℕ), 0 < t → A ⊆ Ico b (b+L) →
      D * (A.filter fun m => a % t = m % t).card ≤
        L/t + C * (1 + (E.filter fun s => t ∣ s).card) := by
  classical
  obtain ⟨M,hM,hfree⟩ := six_length D
  refine ⟨M*M+M+1,(shapes M).card ^ 4,fun A =>
    ⟨allSteps A M,?_,projected A M,?_⟩⟩
  · intro s hs
    obtain ⟨z,_,hz⟩ := mem_biUnion.mp hs
    exact (mem_filter.mp hz).1
  intro b L t a ht ha
  obtain ⟨r, hr, hsize, hgood⟩ := good_pattern A M t ht
  let B := A.filter fun m => a % t = m % t
  let Y := (Ico b (b + (L + M*r*t))).filter fun m => a % t = m % t
  have hy : ∀ i ∈ range M, ∀ x ∈ B, x+i*(r*t) ∈ Y := by
    intro i hi x hx
    obtain ⟨hx',he⟩ := mem_filter.mp hx
    obtain ⟨hl,hu⟩ := mem_Ico.mp (ha hx')
    have hle := Nat.mul_le_mul_right (r*t) (mem_range.mp hi).le
    rw [← Nat.mul_assoc M r t] at hle
    refine mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega,by omega⟩, ?_⟩
    rwa [← Nat.mul_assoc, Nat.add_mul_mod_self_right]
  have hB : B ⊆ A := filter_subset _ _
  have hw (y : ℕ) (_ : y ∈ Y) : D * (window B M (r*t) y).card ≤ M := by
    let W := window B M (r*t) y
    let F := W.image (fun i => M-1-i)
    have hW : W ⊆ range M := filter_subset _ _
    have hc : F.card = W.card := by
      refine card_image_of_injOn ?_
      intro i hi j hj he
      have := mem_range.mp (hW hi)
      have := mem_range.mp (hW hj)
      change M-1-i = M-1-j at he
      omega
    change D * W.card ≤ M
    rw [← hc]
    apply hfree
    · intro i hi
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
      exact mem_range.mpr (by omega)
    intro h k l hh hk hl hm hs
    exact hgood h hh (by omega)
      (pattern_mem (Nat.mul_pos hr ht) hh hk hl hm (from_window hB hs))
  have h := Finset.sum_le_sum hw
  rw [← mul_sum, double_windows B Y M (r*t) hy, sum_const, smul_eq_mul,
    Nat.mul_left_comm D M, Nat.mul_comm Y.card M] at h
  have hb : D * B.card ≤ Y.card := Nat.le_of_mul_le_mul_left h hM
  have hc : Y.card ≤ L/t + M*r + 1 := by
    rw [← Nat.add_mul_div_right L (M*r) ht]
    exact class_card b _ t a
  refine (hb.trans hc).trans ?_
  have hmr := Nat.mul_le_mul_left M hsize
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc] at hmr
  rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.one_mul]
  omega

#print axioms pattern_count
end Erdos688.AP
