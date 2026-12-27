import ElevenNumber

/-!
# Localización de los productos y de las clases en la escalera

Las aristas entre bandas no se repiten y cada extremo menor
tiene producto admisible con su pareja en la misma arista.
-/
namespace Erdos688.Prefix
open Finset Energy Window PrimeBridge Bands Peak Stair

theorem stair_product {n N : ℕ} (hn : 1 < n) {b : ℝ} {e : ℕ × ℕ}
    (he : e ∈ stair b n N) : e.1*e.2 ≤ n := by
  obtain ⟨i,_,ht⟩ := List.mem_flatMap.mp he
  obtain ⟨p,hp,ht'⟩ := List.mem_flatMap.mp ht
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp ht'
  have hn' : 0 < (n:ℝ) := by exact_mod_cast zero_lt_one.trans hn
  let v := edge b N (i+1)
  have hp' : (p:ℝ) ≤ (n:ℝ)^(1-v) := (((mem_band ..).mp (mem_toList.mp hp)).1.2).trans
    (Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) (min_le_right _ _))
  have hq' : (q:ℝ) ≤ (n:ℝ)^v := ((mem_band ..).mp (mem_toList.mp hq)).1.2
  have hh := mul_le_mul hp' hq' (Nat.cast_nonneg _) (by positivity)
  rw [← Real.rpow_add hn',sub_add_cancel,Real.rpow_one] at hh
  change p*q ≤ n
  exact_mod_cast hh

theorem band_sub {n : ℕ} {u v w : ℝ} (hn : 1 < n) (h : v ≤ w) :
    band n u v ⊆ band n u w := by
  intro p hp
  obtain ⟨⟨hl,hu⟩,hp'⟩ := (mem_band ..).mp hp
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans (Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le) h)⟩,hp'⟩

theorem band_primes {n : ℕ} {v : ℝ} (hn : 1 < n) (h : v ≤ 1) :
    band n (9/25) v ⊆ (primes n).toFinset := by
  rw [primes_eq_band n hn]
  exact band_sub hn h

noncomputable def targets (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  Ten.incident (band n (9/25) (16/25)) a m

variable (c : Parameters)

noncomputable def crossing (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :=
  ((stair c.b n 128).filter (pairHit a m)).toFinset

theorem crossing_size {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    (crossing c n a m).card = atPoint c.b n 128 a m :=
  List.toFinset_card_of_nodup ((stair_nodup c.stop (by decide) hn).filter _)

theorem low_sub {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ) :
    Ten.incident (lowBand c n) a m ⊆ targets n a m :=
  filter_subset_filter _ (band_sub hn (c.stop.trans (by norm_num)))

theorem upper_links {n : ℕ} (hn : 1 < n) (a : ℕ → ℕ) (m : ℕ)
    (e : ℕ × ℕ) (he : e ∈ crossing c n a m) :
    e.1 ∈ Ten.incident (lowBand c n) a m ∧ e.2 ∈ targets n a m ∧
    e.2 ∉ Ten.incident (lowBand c n) a m ∧ e.1 < e.2 ∧ e.1*e.2 ≤ n := by
  obtain ⟨hl,hh⟩ := List.mem_filter.mp (List.mem_toFinset.mp he)
  obtain ⟨hp,hq,hpl,hql,hqu⟩ := stair_cut c.start c.stop (by decide) hn hl
  simp only [pairHit, Bool.and_eq_true, beq_iff_eq] at hh
  have hp' := List.mem_toFinset.mpr ((mem_primes ..).mpr hp)
  have hq' := List.mem_toFinset.mpr ((mem_primes ..).mpr hq)
  rw [primes_eq_band n hn, mem_band] at hp' hq'
  refine ⟨mem_filter.mpr ⟨(mem_band ..).mpr ⟨⟨hp'.1.1,hpl⟩,hp'.2⟩,hh.1⟩,
    mem_filter.mpr ⟨(mem_band ..).mpr ⟨⟨hq'.1.1,hqu⟩,hq'.2⟩,hh.2⟩,
    ?_,?_,stair_product hn hl⟩
  · intro hm
    exact hql.not_ge ((mem_band ..).mp (mem_filter.mp hm).1).1.2
  · exact_mod_cast lt_of_le_of_lt hpl hql

#print axioms stair_product
#print axioms band_sub
#print axioms band_primes
#print axioms crossing_size
#print axioms low_sub
#print axioms upper_links
end Erdos688.Prefix
