import OverlapLimit

/-!
# Rigidez de los solapamientos al acercarse a 1/e

En una sucesión de coberturas salvo o(n) huecos, para cualesquiera dos
grupos de primos de hasta la raíz cuyas masas no se anulen, las redundancias
divididas por sus masas coinciden en media cuadrática. Las clases y los
grupos pueden elegirse de nuevo en cada longitud.
-/

open Filter Topology
namespace Erdos688.Sync
open Finset Window Energy Redundancy Bands

noncomputable def mismatch (n : ℕ) (S T : Finset ℕ) (a : ℕ → ℕ) : ℝ :=
  (∑ m ∈ interval n, (charge S a m/weight S - charge T a m/weight T)^2) / n

theorem mismatch_le {n : ℕ} (hn : 1 ≤ n) {c δ : ℝ} (hc : 0 ≤ c) (hd : 0 < δ)
    {S T : Finset ℕ} (a : ℕ → ℕ) (hs : S ⊆ band n c (1/2)) (ht : T ⊆ band n c (1/2))
    (hS : δ ≤ weight S) (hT : δ ≤ weight T) :
    mismatch n S T a ≤
    (4*(((band n 0 (1/2)).card:ℝ)^2/n) + 2*((lost n (band n c 1) a:ℝ)/n))/δ^2 := by
  let B := band n 0 (1/2)
  let P := band n c 1
  have hp (p) (h : p ∈ P) := ((mem_band ..).mp h).2
  have hsub : band n c (1/2) ⊆ P := band_inside hn le_rfl (by norm_num)
  have hsub' : band n c (1/2) ⊆ B := band_inside hn hc le_rfl
  have h1 := normalized_sync n a hp (hs.trans hsub) (ht.trans hsub) (hd.trans_le hS)
    (hd.trans_le hT)
  have h2 : (S.card:ℝ)/weight S + (T.card:ℝ)/weight T ≤ (B.card:ℝ)/δ + (B.card:ℝ)/δ := by
    have hf {U : Finset ℕ} (h : U ⊆ B) (hU : δ ≤ weight U) :
        (U.card:ℝ)/weight U ≤ (B.card:ℝ)/δ :=
      (div_le_div_of_nonneg_left (Nat.cast_nonneg _) hd hU).trans
        (div_le_div_of_nonneg_right (Nat.cast_le.mpr (card_le_card h)) hd.le)
    exact add_le_add (hf (hs.trans hsub') hS) (hf (ht.trans hsub') hT)
  have h3 : 2*(lost n P a:ℝ)/(weight S*weight T) ≤ 2*(lost n P a:ℝ)/δ^2 := by
    refine div_le_div_of_nonneg_left (by positivity) (by positivity) ?_
    rw [sq]
    exact mul_le_mul hS hT hd.le (hd.le.trans hS)
  unfold mismatch
  refine (div_le_div_of_nonneg_right (h1.trans (add_le_add
    (pow_le_pow_left₀ (by
      have := hd.trans_le hS
      have := hd.trans_le hT
      positivity) h2 2) h3)) (Nat.cast_nonneg n)).trans ?_
  unfold B P
  exact le_of_eq (by ring)

theorem redundancy_agreement {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {S T : ι → Finset ℕ} {δ : ℝ}
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hd : 0 < δ)
    (hs : ∀ᶠ i in l, S i ⊆ band (N i) (c i) (1/2) ∧ δ ≤ weight (S i))
    (ht : ∀ᶠ i in l, T i ⊆ band (N i) (c i) (1/2) ∧ δ ≤ weight (T i)) :
    Tendsto (fun i => mismatch (N i) (S i) (T i) (a i)) l (𝓝 0) := by
  have h := ((((small_card_sq.comp hN).const_mul 4).add
    ((loss_tends_zero hN hc hu).const_mul 2)).div_const (δ^2))
  rw [show ((4:ℝ)*0+2*0)/δ^2 = 0 by simp] at h
  refine tendsto_const_nhds.squeeze' h (Eventually.of_forall fun _ => ?_) ?_
  · unfold mismatch
    exact div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)
  filter_upwards [hN.eventually (eventually_ge_atTop (1:ℕ)),
    hc.eventually_const_lt (Real.exp_pos _),hs,ht] with i hn hci hs' ht'
  exact mismatch_le hn hci.le hd (a i) hs'.1 ht'.1 hs'.2 ht'.2

#print axioms mismatch_le
#print axioms redundancy_agreement
end Erdos688.Sync
