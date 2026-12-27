import LossEndpoint

/-!
# Energía que queda al recortar grados a la escala límite
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

theorem endpoint_high {n : ℕ} {S E : Finset ℕ} {c : ℝ} (a : ℕ → ℕ)
    (hn : 1 < n) (hc : 9/25 ≤ c) (hb : 256 ≤ (n:ℝ)^(1-2*c))
    (ha : 2*(n:ℝ)^(coefficientPower c) ≤ (n:ℝ)^c)
    (hS : S ⊆ band n c 1) (hs : (S.card:ℝ) ≤ (n:ℝ)^c) (hE : E ⊆ interval n)
    (hd : ∀ x ∈ E, 32768*(n:ℝ)^(1-lossPower c) ≤ degree S a x) :
    32*(∑ x ∈ E, (degree S a x:ℝ)^2) ≤ (S.card:ℝ)^2*(n:ℝ)^(1-2*c) := by
  let A := (n:ℝ)^(coefficientPower c)
  let t := (n:ℝ)^(1-lossPower c)
  let B := (n:ℝ)^(1-2*c)
  let U := ⌈A⌉₊
  let K := ⌈B⌉₊
  let T := ⌈32768*t⌉₊
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  obtain ⟨ht',he,_⟩ := endpoint_scale hc
  have ht : 1 ≤ t := Real.one_le_rpow hn' ht'.le
  have hA : 1 ≤ A := Real.one_le_rpow hn' he
  have hU : 1 ≤ U := by exact_mod_cast (hA.trans (Nat.le_ceil A))
  have hK : 1 ≤ K := by
    exact_mod_cast ((show 1 ≤ B by change 256 ≤ B at hb;linarith).trans (Nat.le_ceil B))
  have hK' : (K:ℝ) ≤ 2*B := by
    change 256 ≤ B at hb
    have := Nat.ceil_lt_add_one (show 0 ≤ B by linarith)
    unfold K
    linarith
  have hu := round_two hn' he
  have hl : ∀ p ∈ S, U < p := by
    intro p hp
    exact_mod_cast (hu.trans ha).trans_lt ((mem_band ..).mp (hS hp)).1.1
  have hT : 32768*t ≤ (T:ℝ) := Nat.le_ceil _
  have ht2 : 2 ≤ T := by exact_mod_cast (show (2:ℝ) ≤ T by linarith)
  have ht' : 16384*t ≤ ((T-2:ℕ):ℝ) := by
    rw [Nat.cast_sub ht2,Nat.cast_ofNat]
    linarith
  have hT' (x) (hx : x ∈ E) : T ≤ degree S a x := Nat.ceil_le.mpr (hd x hx)
  have hp := band_admissible hn hc le_rfl hS
  have h0 := endpoint_budget hn' hc
  have hw (x) (hx : x ∈ E) : (walks S E a x:ℝ) ≤ 32*B*t*(degree S a x:ℝ)^2 := by
    have hh : 2*t ≤ degree S a x := by
      have hh : 32768*t ≤ degree S a x := hd x hx
      linarith
    exact walk_bound a hn hp hE hU hl hK (step_ceiling hn hS) x hs (by positivity) hh
      (by positivity) (show 0 ≤ A by linarith) (Nat.le_ceil _) hu hK' h0.1 h0.2.1 h0.2.2
  have hm := walks_to_mass a hp hE hT' ht2 (by positivity) hw
  refine tail_coefficient (Nat.cast_nonneg _) ht hb ht' ?_ hm
  exact_mod_cast square_on_high (S:=S) (a:=a) (fun x hx => ht2.trans (hT' x hx))

theorem endpoint_loss {n : ℕ} {S P : Finset ℕ} {c : ℝ} (a : ℕ → ℕ)
    (hn : 1 < n) (hc : 9/25 ≤ c) (hb : 256 ≤ (n:ℝ)^(1-2*c))
    (ha : 2*(n:ℝ)^(coefficientPower c) ≤ (n:ℝ)^c)
    (hS : S ⊆ band n c 1) (hs : (S.card:ℝ) ≤ (n:ℝ)^c) (hp : S ⊆ P)
    (ht : (S.card:ℝ)^2*(n:ℝ)^(1-2*c) ≤ 16*Redundancy.T n S a) :
    (S.card:ℝ)^2*(n:ℝ)^(1-2*c) ≤ 1048576*(n:ℝ)^(1-lossPower c)*lost n P a := by
  let E := (interval n).filter (fun x => 32768*(n:ℝ)^(1-lossPower c) ≤ degree S a x)
  have h := endpoint_high a hn hc hb ha hS hs (show E ⊆ interval n from filter_subset _ _)
    (fun _ hx => (mem_filter.mp hx).2)
  have h' := slice_loss n a hp (Z := 32768*(n:ℝ)^(1-lossPower c)) (by positivity)
  unfold E at h
  linarith only [h,h',ht]

#print axioms endpoint_high
#print axioms endpoint_loss
end Erdos688.Pack
