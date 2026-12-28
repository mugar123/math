import RowFractionRows
import SeventhCubes

/-!
# Erdős 688 · Una sola franja en longitudes geométricas

El límite inferior de la ocupación mínima se conserva al restringir las
longitudes a potencias de una base entera B > 1. Concretamente, Cubes
equivale a la cota 1/7 para todas las longitudes en el límite inferior.
-/

namespace Erdos688.RowFraction
open Bands Finset Filter Redundancy

/-- El coste de suprimir (m^a,m^t] no supera su capacidad redondeada. -/
theorem trim (a t b : ℝ) (m : ℕ) (z : ℕ → ℕ) :
    (sites a b m z).card ≤ nominal m (band m a t) + (sites t b m z).card := by
  have hd : Disjoint (sites a t m z) (missing m (band m a t) z) := by
    refine disjoint_left.mpr fun i hi hu => ?_
    obtain ⟨_,q,hq,hz⟩ := mem_filter.mp hi
    have hh : 0 < Energy.degree (band m a t) z i :=
      card_pos.mpr ⟨q,mem_filter.mpr ⟨hq,hz⟩⟩
    exact hh.ne' (mem_filter.mp hu).2
  have hs : sites a t m z ∪ missing m (band m a t) z ⊆ Icc 1 m := by
    refine union_subset (filter_subset _ _) ?_
    intro i hi
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp (mem_filter.mp hi).1)
    exact mem_Icc.mpr ⟨hl,by omega⟩
  have hc := card_le_card hs
  rw [card_union_of_disjoint hd,Nat.card_Icc] at hc
  have hl := lost_le (n:=m) (P:=band m a t) z (fun _ hp => ((mem_band ..).mp hp).2.pos)
  have hu : sites a b m z ⊆ sites a t m z ∪ sites t b m z := by
    intro i hi
    obtain ⟨hi,q,hq,hz⟩ := mem_filter.mp hi
    obtain ⟨⟨h₁,h₂⟩,hp⟩ := (mem_band ..).mp hq
    rcases le_or_gt (q:ℝ) ((m:ℝ)^t) with h|h
    · exact mem_union_left _ (mem_filter.mpr ⟨hi,q,(mem_band ..).mpr ⟨⟨h₁,h⟩,hp⟩,hz⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨hi,q,(mem_band ..).mpr ⟨⟨h,h₂⟩,hp⟩,hz⟩)
  exact ((card_le_card hu).trans (card_union_le _ _)).trans (Nat.add_le_add_right (by omega) _)

/-- Trasladar las clases fijadas a cada uno de w bloques disjuntos. -/
theorem blocks {a b t d : ℝ} {M m w : ℕ} (hw : w*m ≤ M)
    (hs : band m t b ⊆ band M a b)
    (h : ∀ y, d*m ≤ ((sites t b m y).card : ℝ)) (z : ℕ → ℕ) :
    (w:ℝ) * (d*m) ≤ ((sites a b M z).card : ℝ) := by
  let U := fun x => (sites a b M z).filter fun i => i ≤ x
  suffices hh : (w:ℝ) * (d*m) ≤ ((U (w*m)).card : ℝ) from
    hh.trans (Nat.cast_le.mpr (card_le_card (filter_subset _ _)))
  induction w with
  | zero => simp
  | succ w ih =>
    rw [Nat.succ_mul] at hw ⊢
    let x := w*m
    let y := fun q => z q + q - x%q
    let V := (sites t b m y).image (fun i => x+i)
    have hv : V.card = (sites t b m y).card :=
      card_image_of_injective _ fun _ _ he => Nat.add_left_cancel he
    have hd : Disjoint (U x) V := by
      refine disjoint_left.mpr fun i hi hu => ?_
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hu
      have hl := (mem_Icc.mp (mem_filter.mp hj).1).1
      have hu := (mem_filter.mp hi).2
      omega
    have hu : U x ∪ V ⊆ U (x+m) := by
      refine union_subset ?_ ?_
      · intro i hi
        obtain ⟨hi,hx⟩ := mem_filter.mp hi
        exact mem_filter.mpr ⟨hi,hx.trans (Nat.le_add_right _ _)⟩
      intro i hi
      obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
      obtain ⟨hj,q,hq,hz⟩ := mem_filter.mp hj
      obtain ⟨hl,hr⟩ := mem_Icc.mp hj
      have he : (x+y q)%q = z q%q := by
        have hq' := Nat.mod_lt x ((mem_band ..).mp hq).2.pos
        rw [← Nat.mod_add_mod, show x%q + y q = z q + q by unfold y; omega,
          Nat.add_mod_right]
      have htop : x+j ≤ x+m := Nat.add_le_add_left hr _
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega,htop.trans hw⟩,
        q,hs hq,he.symm.trans (Nat.ModEq.add_left x (show y q ≡ j [MOD q] from hz))⟩,htop⟩
    have hc := Nat.cast_le (α:=ℝ) |>.mpr (card_le_card hu)
    rw [card_union_of_disjoint hd,hv,Nat.cast_add] at hc
    rw [Nat.cast_succ,add_mul,one_mul]
    exact (add_le_add (ih (by omega)) (h y)).trans hc

private theorem scale_block {B L : ℕ} (hB : 1 < B) (hL : 0 < L) (J : ℕ) :
    ∀ᶠ M : ℕ in atTop, ∃ j : ℕ, J ≤ j ∧ L * B^j ≤ M ∧ M < B^j * (B*L) := by
  filter_upwards [eventually_ge_atTop (L*B^J)] with M h
  have hm : B^J ≤ M / L := (Nat.le_div_iff_mul_le hL).mpr (by rwa [mul_comm])
  let j := Nat.log B (M/L)
  refine ⟨j,Nat.le_log_of_pow_le hB hm,?_,?_⟩
  · rw [mul_comm, ← Nat.le_div_iff_mul_le hL]
    exact Nat.pow_log_le_self _ (ne_of_gt (lt_of_lt_of_le (by positivity) hm))
  · rw [← mul_assoc, ← pow_succ]
    exact (Nat.div_lt_iff_lt_mul hL).mp (Nat.lt_pow_succ_log_self hB _)

/-- La base B se fija antes de tomar el límite. El umbral para j puede
    depender de d, pero es común a todas las elecciones de las clases. -/
theorem powers_iff {a b δ : ℝ} {B : ℕ} (hB : 1 < B)
    (ha : 0 < a) (hab : a < b) (hb : b ≤ 1) :
    δ ≤ density a b ↔ ∀ d : ℝ, d < δ → ∀ᶠ j : ℕ in atTop, ∀ z : ℕ → ℕ,
      d * ((B^j:ℕ) : ℝ) ≤ ((sites a b (B^j) z).card : ℝ) := by
  have hpow := tendsto_pow_atTop_atTop_of_one_lt hB
  refine ⟨fun h d hd => hpow.eventually (le_density_iff.mp h d hd),fun h => ?_⟩
  refine le_density_iff.mpr fun d hd => ?_
  rcases le_or_gt d 0 with hd0|hd0
  · exact Eventually.of_forall fun _ _ =>
      (mul_nonpos_of_nonpos_of_nonneg hd0 (Nat.cast_nonneg _)).trans (Nat.cast_nonneg _)
  obtain ⟨d',hd',h₀⟩ := exists_between hd
  obtain ⟨d'',hd'',h₁⟩ := exists_between h₀
  obtain ⟨L,hL⟩ := exists_nat_gt (d/(d'-d))
  have hL0 : 0 < L := Nat.cast_pos (α:=ℝ) |>.mp
    ((div_pos hd0 (sub_pos.mpr hd')).trans hL)
  have he := Real.one_lt_exp_iff.mpr (sub_pos.mpr hd'')
  obtain ⟨t,hat,h₂⟩ := exists_between (lt_min hab (lt_mul_of_one_lt_right ha he))
  obtain ⟨htb,ht⟩ := lt_min_iff.mp h₂
  have hlog : Real.log (t/a) < d''-d' := by
    rw [Real.log_lt_iff_lt_exp (div_pos (ha.trans hat) ha),div_lt_iff₀ ha,mul_comm]
    exact ht
  have hcap := tendsto_band_ceil (P:=fun m => (band m a t).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) ha hat (htb.le.trans hb)
  have hg := (tendsto_rpow_atTop (sub_pos.mpr hat)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  obtain ⟨J,hJ⟩ := eventually_atTop.1 ((h d'' h₁).and (hpow.eventually
    ((hcap.eventually_lt_const hlog).and (hg.eventually
      (eventually_ge_atTop (((B*L:ℕ):ℝ)^a))))))
  filter_upwards [scale_block hB hL0 J] with M hM z
  obtain ⟨j,hj,hlo,hhi⟩ := hM
  let m := B^j
  have hm : 0 < m := by unfold m; positivity
  have hm' : 0 < (m:ℝ) := Nat.cast_pos.mpr hm
  obtain ⟨hy,hc,hu⟩ := hJ j hj
  have hcost : (nominal m (band m a t) : ℝ) < (d''-d')*m := (div_lt_iff₀ hm').mp hc
  have htile : ∀ y, d'*m ≤ ((sites t b m y).card : ℝ) := by
    intro y
    have hh := Nat.cast_le (α:=ℝ) |>.mpr (trim a t b m y)
    rw [Nat.cast_add] at hh
    change ∀ y, d''*m ≤ ((sites a b m y).card : ℝ) at hy
    linarith only [hh,hcost,hy y]
  have hlow : (M:ℝ)^a ≤ (m:ℝ)^t := by
    have hh : (M:ℝ) ≤ (m:ℝ) * ((B*L:ℕ):ℝ) := by exact_mod_cast hhi.le
    refine (Real.rpow_le_rpow (by positivity) hh ha.le).trans ?_
    rw [Real.mul_rpow hm'.le (Nat.cast_nonneg _)]
    refine (mul_le_mul_of_nonneg_left hu (Real.rpow_nonneg hm'.le a)).trans_eq ?_
    change (m:ℝ)^a * (m:ℝ)^(t-a) = (m:ℝ)^t
    rw [← Real.rpow_add hm',add_sub_cancel]
  have hmM : m ≤ M := (Nat.le_mul_of_pos_left _ hL0).trans hlo
  have htop := Real.rpow_le_rpow (Nat.cast_nonneg _) (Nat.cast_le.mpr hmM) (ha.trans hab).le
  have hs : band m t b ⊆ band M a b := by
    intro q hq
    obtain ⟨⟨hl,hr⟩,hp⟩ := (mem_band ..).mp hq
    exact (mem_band ..).mpr ⟨⟨hlow.trans_lt hl,hr.trans htop⟩,hp⟩
  let w := M/m
  have hw : (L:ℝ) ≤ w := Nat.cast_le.mpr ((Nat.le_div_iff_mul_le hm).mpr hlo)
  have hh : (M:ℝ) ≤ ((w:ℝ)+1)*m := by
    have hlt : M < (w+1)*m := by rw [add_mul,one_mul]; exact Nat.lt_div_mul_add hm
    exact_mod_cast hlt.le
  have hmul := (div_lt_iff₀ (sub_pos.mpr hd')).mp (hL.trans_le hw)
  refine le_trans ?_ (blocks (Nat.div_mul_le_self M m) hs htile z)
  linarith only [mul_le_mul_of_nonneg_left hh hd0.le, mul_lt_mul_of_pos_right hmul hm']

private theorem cube_sites (j : ℕ) (z : ℕ → ℕ) :
    sites (2/3) 1 (8^j) z = Local.covered (8^j) (4^j) z := by
  have he : (((8^j:ℕ):ℝ))^((2:ℝ)/3) = ((4^j:ℕ):ℝ) := by
    rw [show (8:ℕ)^j = ((2:ℕ)^j)^3 by rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num,
      show (4:ℕ)^j = ((2:ℕ)^j)^2 by rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num,
      Nat.cast_pow ((2:ℕ)^j),Nat.cast_pow ((2:ℕ)^j),
      ← Real.rpow_natCast_mul (Nat.cast_nonneg _)]
    norm_num
  have hq : band (8^j) (2/3) 1 = Local.mods (8^j) (4^j) := by
    ext q
    rw [mem_band,he,Real.rpow_one,Nat.cast_lt,Nat.cast_le,Local.mods,mem_filter,mem_Ioc]
  simp only [sites,hq,Local.covered]

/-- Equivalencia con la hipótesis abierta de SeventhResult. -/
theorem cubes_iff : Seventh.Cubes ↔ 1/7 ≤ density (2/3) 1 := by
  rw [powers_iff (B:=8) (by decide) (by norm_num) (by norm_num) le_rfl]
  simp only [cube_sites,Seventh.Cubes]

#print axioms trim
#print axioms blocks
#print axioms powers_iff
#print axioms cubes_iff
end Erdos688.RowFraction
