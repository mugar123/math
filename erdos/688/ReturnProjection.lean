import ReturnSteps

/-!
# Dispersión de cualquier conjunto que recibe muchos enlaces

La cuenta de Varnavides y el límite de dos orientaciones fuerzan
linealmente muchas diferencias. La desigualdad de Katz y Tao da
la potencia exacta 6/11 para el número de posiciones.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

theorem flip_links {n : ℕ} (a : ℕ → ℕ) {S : Finset ℕ} (hs : S ⊆ interval n) :
    (∑ e ∈ pool n a, (S.filter fun x => e ∈ links n a x).card) =
      ∑ x ∈ S, (links n a x).card := by
  simp only [card_filter]
  rw [sum_comm]
  apply sum_congr rfl
  intro x hx
  have hh : links n a x ⊆ pool n a := fun e he => mem_biUnion.mpr ⟨x,hs hx,he⟩
  rw [← card_filter,filter_mem_eq_inter,inter_eq_right.mpr hh]

theorem links_to_steps (D : ℕ) : ∃ C : ℕ,
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (S : Finset ℕ), S ⊆ interval n →
      D*(∑ x ∈ S, (links n a x).card) ≤
        2*n + C*(AP.steps S).card := by
  obtain ⟨M,hM⟩ := AP.ap_count D
  refine ⟨M*2,?_⟩
  filter_upwards [eventually_gt_atTop (1:ℕ),few_pairs M,pool_length] with
    n hn hc hl a S hs
  have hi : S ⊆ Ico 1 (1+n) := by
    intro x hx
    have := point_bounds (hs hx)
    exact mem_Ico.mpr ⟨this.1,by omega⟩
  have he (e) (h : e ∈ pool n a) :
      D*(S.filter fun x => e ∈ links n a x).card ≤ n / period e +
        M*(1 + ((AP.steps S).filter fun t => period e ∣ t).card) := by
    obtain ⟨y,_,hy⟩ := mem_biUnion.mp h
    refine le_trans (Nat.mul_le_mul_left D (card_le_card ?_))
      (hM S 1 n (period e) y (period_info hn h).1 hi)
    intro x hx
    obtain ⟨hx',hx⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨hx',link_class hn hy hx⟩
  have ht := sum_le_sum he
  rw [← mul_sum,flip_links a hs,sum_add_distrib,← mul_sum,sum_add_distrib,
    sum_const,smul_eq_mul,mul_one,mul_add] at ht
  have hh := Nat.mul_le_mul_left M (charges a hn hs)
  rw [← mul_assoc] at hh
  have hp := hc a
  have hq := hl a
  omega

theorem project_mass (D : ℕ) : ∃ C : ℕ,
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (S : Finset ℕ), S ⊆ interval n →
      n ≤ D*(∑ x ∈ S, (links n a x).card) →
      n ≤ C*(AP.steps S).card ∧ n^6 ≤ C^6*S.card^11 := by
  obtain ⟨C,h⟩ := links_to_steps (3*D)
  refine ⟨C,?_⟩
  filter_upwards [h] with n hh a S hs hm
  have hp := hh a S hs
  rw [mul_assoc] at hp
  have hd : n ≤ C*(AP.steps S).card := by omega
  refine ⟨hd,(Nat.pow_le_pow_left hd 6).trans ?_⟩
  rw [mul_pow]
  exact Nat.mul_le_mul_left _ (AP.projection_exact S)

#print axioms flip_links
#print axioms links_to_steps
#print axioms project_mass
end Erdos688.Return
