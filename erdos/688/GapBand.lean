import GapTail
import PairLimit

/-!
# Franja fija para el recuento de pares y ternas

El peso de los pares ordenados se calcula sin diagonal. El recuento
de primos de la franja se puede mayorar por el de todos los enteros.
-/

open Filter Topology
namespace Erdos688.Gap
open Bands Fractional Sync Finset

theorem band_admissible {n : ℕ} (hn : 1 ≤ n) {u v : ℝ} (hu : 9/25 ≤ u)
    (hv : v ≤ 1) : ∀ p ∈ band n u v, PrimeBridge.Admissible n p := by
  intro p hp
  obtain ⟨⟨hc,hnp⟩,hp'⟩ := (mem_primes n p _).mp (band_inside hn hu hv hp)
  have he : (n:ℝ)^((9:ℝ)/25) < (p:ℝ) ↔ n^9 < p^25 := by
    simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
  exact ⟨(prime_iff_isPrime p).mp hp',he.mp hc,hnp⟩

theorem band_max (n : ℕ) (u v : ℝ) : ((band n u v).card:ℝ) ≤ (n:ℝ)^v := by
  have hc := card_filter_le (Ioc ⌊(n:ℝ)^u⌋₊ ⌊(n:ℝ)^v⌋₊) Nat.Prime
  rw [Nat.card_Ioc] at hc
  exact (Nat.cast_le.mpr (hc.trans (Nat.sub_le _ _))).trans
    (Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg n) _))

theorem pairs_limit {u v : ℝ} (hu : 0 < u) (huv : u < v) :
    Tendsto (fun n : ℕ => weight (band n u v) * weight (band n u v) -
      Sync.diag (band n u v)) atTop (𝓝 (Real.log (v/u)^2)) := by
  have ht := tendsto_pairMass_offDiag (P := fun n => (band n u v).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hu huv
  refine ht.congr (fun n => ?_)
  rw [pairMass_offDiag _ (nodup_toList _),toList_toFinset,sq]
  rfl

theorem room_pairs {u v : ℝ} (hu : 0 < u) (huv : u < v) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ᶠ n : ℕ in atTop,
      κ ≤ weight (band n u v) * weight (band n u v) - Sync.diag (band n u v) - κ := by
  have hl := Real.log_pos ((one_lt_div hu).mpr huv)
  have hs : 0 < Real.log (v/u)^2 := by positivity
  refine ⟨Real.log (v/u)^2/4,by positivity,?_⟩
  filter_upwards [(pairs_limit hu huv).eventually_const_lt (half_lt_self hs)] with n hn
  linarith only [hn]

#print axioms band_admissible
#print axioms band_max
#print axioms pairs_limit
#print axioms room_pairs

end Erdos688.Gap
