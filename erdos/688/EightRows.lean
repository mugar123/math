import EightLinks

/-!
# Descuento de las filas que empiezan en una etiqueta prohibida
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair Sync

noncomputable def fan (n : ℕ) (a : ℕ → ℕ) (m p : ℕ) :=
  ((links n a m).filter (fun e => e.1 = p)).card

noncomputable def bill (n : ℕ) (a : ℕ → ℕ) (E : Finset ℕ) (m : ℕ) :=
  ∑ p ∈ E, fan n a m p

theorem fan_bound {n : ℕ} (a : ℕ → ℕ) (m p : ℕ) (hn : 1 < n) :
    fan n a m p ≤ total (primes n) a m - 1 := by
  let F := (links n a m).filter (fun e => e.1 = p)
  by_cases hp : p ∈ labels n a m
  · have hf : F.image Prod.snd ⊆ (hits (primes n) a m).toFinset.erase p := by
      intro q hq
      obtain ⟨e,he,rfl⟩ := mem_image.mp hq
      obtain ⟨h,h'⟩ := mem_filter.mp he
      obtain ⟨_,hq,hne,_⟩ := link_info hn h
      exact mem_erase.mpr ⟨h' ▸ hne.symm,List.mem_toFinset.mpr hq⟩
    have hi : Set.InjOn Prod.snd (F : Set (ℕ × ℕ)) :=
      fun _ hx _ hy h => Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) h
    have hp' := (mem_hits ..).mpr (mem_labels.mp hp).1
    have h := card_le_card hf
    rw [card_image_of_injOn hi,card_erase_of_mem (List.mem_toFinset.mpr hp'),
      List.toFinset_card_of_nodup (hits_nodup n a m)] at h
    exact h
  · have he : F = ∅ := by
      refine eq_empty_of_forall_notMem fun e h => ?_
      obtain ⟨hl,he⟩ := mem_filter.mp h
      exact hp (he ▸ (link_info hn hl).1)
    change F.card ≤ _
    rw [he,card_empty]
    omega

theorem links_split {n : ℕ} (a : ℕ → ℕ) (E : Finset ℕ) (m : ℕ) (hn : 1 < n) :
    (links n a m).card ≤ (labels n a m \ E).card * (total (primes n) a m - 1) +
      bill n a E m := by
  let S := labels n a m
  have hh : ∑ p ∈ S, fan n a m p = (links n a m).card := by
    unfold fan
    rw [sum_card_fiberwise_eq_card_filter _ _ Prod.fst,
      filter_true_of_mem (fun _ he => (link_info hn he).1)]
  have he : ∑ p ∈ S ∩ E, fan n a m p ≤ bill n a E m :=
    sum_le_sum_of_subset inter_subset_right
  rw [← hh,← sum_inter_add_sum_sdiff S E (fan n a m),add_comm (∑ p ∈ S ∩ E, fan n a m p)]
  refine Nat.add_le_add ?_ he
  exact (sum_le_sum (s:=S \ E) (fun p _ => fan_bound a m p hn)).trans
    (by rw [sum_const,smul_eq_mul])

noncomputable def mates (n p : ℕ) :=
  (band n (9/25) (16/25)).filter fun q => p*q ≤ n

theorem link_mate {n m : ℕ} {a : ℕ → ℕ} {e : ℕ × ℕ} (hn : 1 < n)
    (h : e ∈ links n a m) : e.2 ∈ mates n e.1 := by
  obtain ⟨hp,hq,_,hl⟩ := link_info hn h
  have h1 (p : ℕ) (h : Admissible n p) : p ∈ band n (9/25) 1 := by
    rw [← primes_eq_band n hn,List.mem_toFinset,mem_primes]
    exact h
  have hp' := ((mem_band ..).mp (h1 _ (mem_labels.mp hp).1.1)).1.1
  obtain ⟨⟨hq',_⟩,hq''⟩ := (mem_band ..).mp (h1 _ ((mem_hits ..).mp hq).1)
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr (by omega)
  refine mem_filter.mpr ⟨(mem_band ..).mpr ⟨⟨hq',?_⟩,hq''⟩,hl⟩
  apply (mul_le_mul_iff_right₀ (Real.rpow_pos_of_pos hn' (9/25))).mp
  rw [← Real.rpow_add hn',show (9:ℝ)/25+16/25=1 by norm_num,Real.rpow_one]
  exact (mul_le_mul_of_nonneg_right hp'.le (Nat.cast_nonneg _)).trans (by exact_mod_cast hl)

theorem fan_off {n : ℕ} (a : ℕ → ℕ) (m p : ℕ) (hn : 1 < n) :
    (fan n a m p:ℝ) ≤ ∑ q ∈ mates n p, off (hit a m) p q := by
  let F := (links n a m).filter (fun e => e.1 = p)
  have hi : Set.InjOn Prod.snd (F : Set (ℕ × ℕ)) :=
    fun _ hx _ hy h => Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) h
  have hf : F.image Prod.snd ⊆ mates n p := by
    intro q hq
    obtain ⟨e,he,rfl⟩ := mem_image.mp hq
    obtain ⟨h,h'⟩ := mem_filter.mp he
    exact h' ▸ link_mate hn h
  calc
    _ = ∑ _q ∈ F.image Prod.snd, (1:ℝ) := by
      rw [sum_const,card_image_of_injOn hi,nsmul_eq_mul,mul_one]
      rfl
    _ = ∑ q ∈ F.image Prod.snd, off (hit a m) p q := by
      refine sum_congr rfl fun q hq => ?_
      obtain ⟨e,he,rfl⟩ := mem_image.mp hq
      obtain ⟨h,rfl⟩ := mem_filter.mp he
      obtain ⟨hp,hq,hne,_⟩ := link_info hn h
      simp only [off,hne,ite_false,hit,(mem_labels.mp hp).1.2,((mem_hits ..).mp hq).2,
        ite_true,mul_one]
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg hf (fun q _ _ => by
      unfold off hit
      split_ifs <;> norm_num)

#print axioms fan_bound
#print axioms links_split
#print axioms link_mate
#print axioms fan_off
end Erdos688.Eight
