import GridStar

/-!
# Condición necesaria de cobertura en el corte 9/25

Las cuatro cuadrículas pueden elegirse de nuevo en cada posición
de su unión y todas pertenecen al mismo núcleo.
-/
open Filter Topology
namespace Erdos688.Grid
open Finset Energy Window PrimeBridge Bands Stair Eight Sync Peak Return

def Rich (n A B D T : ℕ) (a : ℕ → ℕ) (E Z : Finset ℕ) (I : Family) : Prop :=
  Network n a E Z A B (long n A B T) I ∧
  n ≤ D*(AP.steps (points n a I)).card ∧ n^4 ≤ D*(points n a I).card^7 ∧
  (∀ z ∈ points n a I, z ∈ interval n \ Z ∧ 8 ≤ (labels n a z \ E).card ∧
    Star n A B T a I z) ∧
  (∀ e ∈ pool n a, ∀ z ∈ I e, Shape n A B T e (I e) z ∧
    e.1 ∈ labels n a z \ E ∧ e.2 ∈ hits (primes n) a z ∧ e.1 ≠ e.2 ∧
    ∀ w ∈ I e, z ≠ w →
      (hits (primes n) a z).toFinset ∩ (hits (primes n) a w).toFinset = tags e)

theorem rich_network (K : ℕ) : ∃ A B D : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (E Z : Finset ℕ),
      50000*(holes n a).length ≤ n → weight E ≤ 1/5000 →
      Z ⊆ interval n → Z.card*Z.card ≤ K*K*n →
      ∃ I : Family, Rich n A B D T a E Z I := by
  obtain ⟨A,B,ha,hb,h⟩ := long_network K
  obtain ⟨D,hd⟩ := points_bound
  refine ⟨A,B,D,ha,hb,fun T => ?_⟩
  filter_upwards [h T,hd,eventually_gt_atTop (1:ℕ)] with n hh hp hn a E Z hu he hz hs
  obtain ⟨I,hi⟩ := hh a E Z hu he hz hs
  obtain ⟨hl,hm⟩ := hp a E Z A B _ I hi
  refine ⟨I,hi,hl,hm,?_,?_⟩
  · intro z hw
    obtain ⟨hf,hz'⟩ := mem_sdiff.mp (points_in hi hw)
    obtain ⟨hx,h8⟩ := mem_filter.mp hf
    exact ⟨mem_sdiff.mpr ⟨hx,hz'⟩,h8,four_grids hn hb hi hw⟩
  · intro e he z hw
    obtain ⟨_,_,h₁,h₂,hne⟩ := fibre_data hn (hi.1 e hw)
    exact ⟨shape hn hb hi he hw,h₁,h₂,hne,fun _ hv => common hn hi hw hv⟩

theorem rich_cover : ∃ A B D : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      ∃ I : Family, Rich n A B D T a ∅ ∅ I := by
  obtain ⟨A,B,D,ha,hb,h⟩ := rich_network 0
  refine ⟨A,B,D,ha,hb,fun T => ?_⟩
  filter_upwards [h T] with n hh a hu
  exact hh a ∅ ∅ (by rw [zero_holes hu]; simp) (by norm_num [weight]) (empty_subset _) (by simp)

theorem without_core {γ : ℝ} (hg : γ < 4/7) : ∃ A B D : ℕ, 0 < A ∧ 0 < B ∧
    ∀ T : ℕ, ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
    (∀ I : Family, Rich n A B D T a ∅ ∅ I → ((points n a I).card:ℝ) ≤ (n:ℝ)^γ) →
      n < 50000*(holes n a).length := by
  obtain ⟨A,B,D,ha,hb,h⟩ := rich_network 0
  refine ⟨A,B,D,ha,hb,fun T => ?_⟩
  filter_upwards [h T,power_four_seven D hg] with n hh hp a hc
  by_contra! hu
  obtain ⟨I,hi⟩ := hh a ∅ ∅ hu (by norm_num [weight]) (empty_subset _) (by simp)
  exact (hp _ hi.2.2.1).not_ge (hc I hi)

#print axioms rich_network
#print axioms rich_cover
#print axioms without_core
end Erdos688.Grid
