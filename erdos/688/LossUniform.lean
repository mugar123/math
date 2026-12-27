import LossSlice

/-!
# El exponente de pérdida para un corte que puede variar con n

La franja auxiliar se escoge por encima del corte. Se usan un número finito
de franjas cuando los cortes están en un compacto por debajo de la raíz.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

noncomputable def lossPower (c : ℝ) : ℝ := min ((14-13*c)/10) ((7-9*c)/4)

theorem loss_scale {c ε : ℝ} (hl : 9/25 ≤ c) (hu : c < 1/2) (he : 0 < ε) :
    ∃ u v η τ : ℝ, c < u ∧ u < v ∧ RangeOK u v η τ ∧ lossPower c - ε/2 < 1-τ := by
  obtain ⟨δ,hd,hd'⟩ := exists_between
    (show (0:ℝ) < min ((1/2-c)/2) (ε/20) from lt_min (by linarith) (by linarith))
  obtain ⟨hd1,hd2⟩ := lt_min_iff.mp hd'
  have ha := min_le_left ((14-13*c)/10) ((7-9*c)/4)
  have hb := min_le_right ((14-13*c)/10) ((7-9*c)/4)
  change lossPower c ≤ _ at ha hb
  by_cases hc : c ≤ 7/19
  · refine ⟨c+δ,c+2*δ,(7-19*c)/5,1-lossPower c+ε/3,by linarith,by linarith,?_,
      by linarith⟩
    constructor <;> linarith
  · refine ⟨c+δ,c+2*δ,0,1-lossPower c+ε/3,by linarith,by linarith,?_,by linarith⟩
    constructor <;> linarith

theorem compact_eventually {K : Set ℝ} (hk : IsCompact K) {p : ℕ → ℝ → Prop}
    (h : ∀ c ∈ K, ∃ U ∈ 𝓝 c, ∀ᶠ n : ℕ in atTop, ∀ y ∈ U, p n y) :
    ∀ᶠ n : ℕ in atTop, ∀ y ∈ K, p n y := by
  classical
  choose! U hU hU' using h
  obtain ⟨s,hs,hcover⟩ := hk.elim_nhds_subcover U hU
  have he : ∀ᶠ n : ℕ in atTop, ∀ c ∈ s, ∀ y ∈ U c, p n y :=
    (eventually_all_finset s).mpr (fun c hc => hU' c (hs c hc))
  filter_upwards [he] with n hn y hy
  obtain ⟨c,hc⟩ := Set.mem_iUnion.mp (hcover hy)
  obtain ⟨hc',hy'⟩ := Set.mem_iUnion.mp hc
  exact hn c hc' y hy'

theorem uniform_power {b ε : ℝ} (hb : b < 1/2) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) b, ∀ a : ℕ → ℕ,
      (n:ℝ)^(lossPower c-ε) < lost n (band n c 1) a := by
  refine compact_eventually isCompact_Icc ?_
  intro c hc
  obtain ⟨u,v,η,τ,hu,huv,ho,ht⟩ := loss_scale hc.1 (hc.2.trans_lt hb) he
  obtain ⟨z,hz,hf⟩ := fixed_loss ho huv
  let U := {y : ℝ | y < u ∧ lossPower y < lossPower c + ε/2}
  have hw : Continuous lossPower := by unfold lossPower; fun_prop
  have hU : U ∈ 𝓝 c := inter_mem (gt_mem_nhds hu)
    ((hw.tendsto c).eventually_lt_const (show lossPower c < lossPower c + ε/2 by linarith))
  refine ⟨U,hU,?_⟩
  filter_upwards [eventually_gt_atTop (0:ℕ),hf,smaller_scale (C:=1) ht hz] with
    n hn hl hs y hy a
  rw [one_mul] at hs
  have hp := band_inside (n:=n) hn hy.1.le (show v ≤ 1 by linarith [ho.upper])
  refine lt_of_le_of_lt ?_ (hs.trans (hl _ a hp))
  exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast (show 1 ≤ n from hn))
    (by linarith [hy.2])

#print axioms loss_scale
#print axioms compact_eventually
#print axioms uniform_power
end Erdos688.Pack
