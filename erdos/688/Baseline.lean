import BandLimit

/-!
# Erdős 688 · Cota clásica del exponente

Una clase de residuos módulo p ocupa a lo sumo ⌈n/p⌉ posiciones en [1,n].
Al sumar estas capacidades para n^c < p ≤ n y dividir por n, el límite
es log(1/c). Para c > 1/e esto excluye la cobertura cuando n es grande.
El argumento proporciona el valor de referencia para H-01.
-/

namespace Erdos688.Baseline

open PrimeBridge Bands Filter

/-- La unión de las clases tiene cardinal a lo sumo la suma de sus capacidades. -/
theorem capacity_of_cover {n : ℕ} {c : ℝ} (hc : Erdos688Prop n c) :
    n ≤ ((band n c 1).toList.map (fun p => (n+p-1)/p)).sum := by
  obtain ⟨a,ha⟩ := hc
  let ps := (band n c 1).toList
  let A := fun p => classMembers n p (a p)
  have hsub : List.range' 1 n ⊆ ps.flatMap A := by
    intro m hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
    have hu' : m ≤ n := by omega
    obtain ⟨p,hp,hcut,hpn,hmod⟩ := ha m hl hu'
    have hmem : p ∈ ps := by
      unfold ps
      rw [Finset.mem_toList, mem_band, Real.rpow_one]
      exact ⟨⟨hcut,Nat.cast_le.mpr hpn⟩,hp⟩
    exact List.mem_flatMap.mpr ⟨p,hmem,(mem_classMembers n p (a p) m).mpr
      ⟨⟨hl,hu'⟩,hmod⟩⟩
  have hle := (List.nodup_range' 1).length_le_of_subset hsub
  rw [List.length_range', List.length_flatMap] at hle
  refine hle.trans (List.sum_le_sum ?_)
  intro p hp
  exact class_upper n p (a p) ((mem_band _ _ _ _).mp (Finset.mem_toList.mp hp)).2.pos

/-- Para cada exponente fijo superior a 1/e, las clases son insuficientes
    para todo n suficientemente grande. -/
theorem eventual_no_cover {c : ℝ} (hc : Real.exp (-1) < c) :
    ∀ᶠ n : ℕ in atTop, ¬ Erdos688Prop n c := by
  rcases le_or_gt 1 c with hc1 | hc1
  · filter_upwards [eventually_ge_atTop (1 : ℕ)] with n hn h
    obtain ⟨a,ha⟩ := cover_of_exponent_le hn hc1 h
    obtain ⟨p,_,hlt,hpn,_⟩ := ha 1 le_rfl hn
    rw [Real.rpow_one] at hlt
    exact hlt.not_ge (Nat.cast_le.mpr hpn)
  have hc0 := (Real.exp_pos _).trans hc
  have hlog : Real.log (1 / c) < 1 := by
    have h := Real.log_lt_log (Real.exp_pos _) hc
    rw [Real.log_exp] at h
    rw [Real.log_div one_ne_zero hc0.ne', Real.log_one]
    linarith
  have ht := tendsto_band_ceil (P := fun n => (band n c 1).toList)
    (fun _ => Finset.nodup_toList _) (fun _ _ => Finset.toList_toFinset _) hc0 hc1 le_rfl
  filter_upwards [eventually_gt_atTop (0 : ℕ), ht.eventually_lt_const hlog] with n hn hu h
  have hlt := (div_lt_one (Nat.cast_pos.mpr hn)).mp hu
  exact hlt.not_ge (Nat.cast_le.mpr (capacity_of_cover h))

theorem eventual_sup_le {c : ℝ} (hc : Real.exp (-1) < c) :
    ∀ᶠ n : ℕ in atTop, epsilonFunction n ≤ c := by
  filter_upwards [eventually_ge_atTop (1 : ℕ), eventual_no_cover hc] with n hn hno
  exact sup_le_of_no_cover hn ((Real.exp_pos _).trans hc).le hno

/-- Cota clásica incondicional. -/
theorem limsup_le_exp_neg_one :
    Filter.limsup epsilonFunction Filter.atTop ≤ Real.exp (-1) := by
  by_contra! h
  obtain ⟨c,hc,hlt⟩ := exists_between h
  apply hlt.not_ge
  refine limsup_le_of_le ?_ (eventual_sup_le hc)
  refine ⟨0, fun x hx => ?_⟩
  have hnn : ∀ᶠ n : ℕ in atTop, 0 ≤ epsilonFunction n :=
    (eventually_ge_atTop (1 : ℕ)).mono fun _ hn => sup_nonneg hn
  obtain ⟨_,hn,hnx⟩ := (hnn.and hx).exists
  exact hn.trans hnx

#print axioms capacity_of_cover
#print axioms eventual_no_cover
#print axioms eventual_sup_le
#print axioms limsup_le_exp_neg_one

end Erdos688.Baseline
