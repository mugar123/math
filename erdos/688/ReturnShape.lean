import ReturnSix

/-!
# Dos progresiones desde el mismo origen

La separación corta es un múltiplo acotado de pq. La larga es
macroscópica y puede superar a la corta por cualquier factor fijo.
Dos posiciones diferentes no pueden compartir una tercera etiqueta.
-/
open Filter Topology
namespace Erdos688.Return
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak

def distant (n B T : ℕ) (e : ℕ × ℕ) := spread n B e + (T+2)*B

noncomputable def both (n B T : ℕ) : Finset (ℕ × ℕ → ℕ) := by
  classical
  exact {fun _ => 1,distant n B T}

theorem both_card (n B T : ℕ) : (both n B T).card ≤ 2 := by
  classical
  exact card_le_two

theorem both_scale (B T : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (R : ℕ × ℕ → ℕ), R ∈ both n B T → Scale n B a R := by
  classical
  filter_upwards [scales B,pool_length,few_pairs ((1+(T+2)*B)*B)] with n ht hl hc a R hr
  rcases mem_insert.mp hr with rfl | hr
  · exact (ht a).1
  obtain rfl := mem_singleton.mp hr
  refine ⟨fun e _ => Nat.add_pos_left (Nat.succ_pos _) _,?_⟩
  have hp : (∑ _e ∈ pool n a, (1+(T+2)*B)*B) ≤ n := by
    rw [sum_const,smul_eq_mul,mul_comm]
    exact hc a
  calc
    _ ≤ ∑ e ∈ pool n a, (n/period e + (1+(T+2)*B)*B) := by
      refine sum_le_sum fun e _ => ?_
      rw [distant,spread,add_assoc,add_mul]
      exact Nat.add_le_add_right (Nat.div_mul_le_self _ _) _
    _ ≤ 2*n := by rw [sum_add_distrib]; have := hl a; omega

theorem fibre_data {n x : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {e : ℕ × ℕ} (hn : 1 < n) (h : x ∈ fibre n a E Z e) :
    x ∈ interval n \ Z ∧ 8 ≤ (labels n a x \ E).card ∧
    e.1 ∈ labels n a x \ E ∧ e.2 ∈ hits (primes n) a x ∧ e.1 ≠ e.2 := by
  obtain ⟨hs,he⟩ := mem_filter.mp h
  obtain ⟨hl,hp⟩ := mem_filter.mp he
  obtain ⟨hf,hz⟩ := mem_sdiff.mp hs
  obtain ⟨hi,h8⟩ := mem_filter.mp hf
  obtain ⟨h1,h2,hne,_⟩ := link_info hn hl
  exact ⟨mem_sdiff.mpr ⟨hi,hz⟩,h8,mem_sdiff.mpr ⟨h1,hp⟩,h2,hne⟩

theorem only_pair {n x y : ℕ} {a : ℕ → ℕ} {E Z : Finset ℕ}
    {e : ℕ × ℕ} (hn : 1 < n) (hx : x ∈ fibre n a E Z e)
    (hy : y ∈ fibre n a E Z e) (hne : x ≠ y) :
    (hits (primes n) a x).toFinset ∩ (hits (primes n) a y).toFinset = {e.1,e.2} := by
  have info (z) (hz : z ∈ fibre n a E Z e) :
      z ≤ n ∧ e.1 ∈ (hits (primes n) a z).toFinset ∧
        e.2 ∈ (hits (primes n) a z).toFinset ∧ e.1 ≠ e.2 := by
    obtain ⟨hi,_,hp,hq,hnq⟩ := fibre_data hn hz
    exact ⟨(point_bounds (mem_sdiff.mp hi).1).2,List.mem_toFinset.mpr
      ((mem_hits ..).mpr (mem_labels.mp (mem_sdiff.mp hp).1).1),List.mem_toFinset.mpr hq,hnq⟩
  obtain ⟨hxn,hxp,hxq,hpq⟩ := info x hx
  obtain ⟨hyn,hyp,hyq,_⟩ := info y hy
  symm
  apply eq_of_subset_of_card_le
  · exact insert_subset (mem_inter.mpr ⟨hxp,hyp⟩)
      (singleton_subset_iff.mpr (mem_inter.mpr ⟨hxq,hyq⟩))
  · rw [card_pair hpq]
    apply Centers.one_center hxn hyn hne.symm
    intro p hp
    obtain ⟨hpx,hpy⟩ := mem_inter.mp hp
    obtain ⟨ha,hx'⟩ := (mem_hits ..).mp (List.mem_toFinset.mp hpx)
    exact ⟨ha,hx'.symm.trans ((mem_hits ..).mp (List.mem_toFinset.mp hpy)).2⟩

#print axioms both_card
#print axioms both_scale
#print axioms fibre_data
#print axioms only_pair
end Erdos688.Return
