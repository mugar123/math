import EightAfter

/-!
# Selección de una coincidencia sin usar las posiciones ni los primos previos
-/
open Filter Topology
namespace Erdos688.Eight
open Finset Energy Window PrimeBridge Bands Stair Sync Peak

noncomputable def target (n : ℕ) : ℝ := (n:ℝ)^(0.36007:ℝ)/2000000

theorem union_weight (S T : Finset ℕ) : weight (S ∪ T) ≤ weight S + weight T := by
  have he : weight (S ∪ T)+weight (S ∩ T) = weight S+weight T := sum_union_inter
  exact (le_add_of_nonneg_right (weight_nonneg _)).trans he.le

theorem reserved_mass :
    ∀ᶠ n : ℕ in atTop, ∀ P : Finset ℕ, (P.card:ℝ) ≤ 8*target n →
      (∀ p ∈ P, (n:ℝ)^(0.36007:ℝ) < p) →
      weight (band n (9/25) 0.36007 ∪ P) ≤ 1/5000 := by
  have hl : Real.log (0.36007/(9/25)) < 195/1000000 := by
    refine lt_of_le_of_lt (Real.log_le_sub_one_of_pos (by norm_num)) ?_
    norm_num
  filter_upwards [eventually_gt_atTop (0:ℕ),
    eventually_band_mass_lt (by norm_num) (by norm_num) hl] with n hn hm P hc hp
  let t := (n:ℝ)^(0.36007:ℝ)
  have ht : 0 < t := by unfold t;positivity
  have hw : weight P ≤ 5/1000000 := by
    calc
      _ ≤ ∑ _p ∈ P, 1/t := by
        refine sum_le_sum fun p h => ?_
        rw [← one_div]
        exact one_div_le_one_div_of_le ht (hp p h).le
      _ = (P.card:ℝ)/t := by rw [sum_const,nsmul_eq_mul,← mul_div_assoc,mul_one]
      _ ≤ _ := by
        apply (div_le_iff₀ ht).mpr
        change (P.card:ℝ) ≤ 8*(t/2000000) at hc
        linarith
  refine (union_weight _ _).trans ?_
  unfold weight at hw ⊢
  linarith only [hm,hw]

theorem target_square {n k : ℕ} (hn : 1 < n) (h : (k:ℝ) ≤ target n) : k*k ≤ n := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have ht : target n ≤ (n:ℝ)^(0.36007:ℝ) := by
    unfold target
    exact div_le_self (by positivity) (by norm_num)
  have he := mul_self_le_mul_self (Nat.cast_nonneg _) (h.trans ht)
  rw [← Real.rpow_add (zero_lt_one.trans_le hn')] at he
  have hf := he.trans (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num :
    (0.36007:ℝ)+0.36007 ≤ 1))
  rw [Real.rpow_one] at hf
  exact_mod_cast hf

theorem next_eight :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (P Z : Finset ℕ),
      50000*(holes n a).length ≤ n → (Z.card:ℝ) ≤ target n → Z ⊆ interval n →
      (P.card:ℝ) ≤ 8*target n → (∀ p ∈ P, (n:ℝ)^(0.36007:ℝ) < p) →
      ∃ (m : ℕ) (S : Finset ℕ), m ∈ interval n \ Z ∧ S.card = 8 ∧
        S ⊆ labels n a m ∧ Disjoint S P ∧ ∀ p ∈ S, (n:ℝ)^(0.36007:ℝ) < p := by
  filter_upwards [eventually_gt_atTop (1:ℕ),reserved_mass,robust_eight 1]
    with n hn he hr a P Z hu hz hz' hp hp'
  have hc : Z.card*Z.card ≤ 1*1*n := by simpa using target_square hn hz
  obtain ⟨m,hm,hf⟩ := hr a _ Z hu (he P hp hp') hz' hc
  obtain ⟨S,hS,h8⟩ := exists_subset_card_eq hf
  have hs : S ⊆ labels n a m := hS.trans sdiff_subset
  have hdis : Disjoint S P := disjoint_left.mpr fun _ h h' =>
    (mem_sdiff.mp (hS h)).2 (mem_union_right _ h')
  refine ⟨m,S,hm,h8,hs,hdis,?_⟩
  intro p h
  have hb : p ∈ band n (9/25) 1 := by
    rw [← primes_eq_band n hn,List.mem_toFinset,mem_primes]
    exact (mem_labels.mp (hs h)).1.1
  obtain ⟨⟨hl,_⟩,hpr⟩ := (mem_band ..).mp hb
  by_contra! hle
  exact (mem_sdiff.mp (hS h)).2 (mem_union_left _ ((mem_band ..).mpr ⟨⟨hl,hle⟩,hpr⟩))

#print axioms union_weight
#print axioms reserved_mass
#print axioms target_square
#print axioms next_eight
end Erdos688.Eight
