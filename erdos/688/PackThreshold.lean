import PackEnergy

/-!
# Dispersión de los solapamientos comunes en la frontera de capacidad

Toda potencia γ < (9−13/e)/5 puede alcanzarse eligiendo una franja
suficientemente próxima a 1/e. La prueba combina una cota para clases
arbitrarias con la concordancia de los grados de las franjas pequeñas.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

theorem energy_le_degree (H S : Finset ℕ) (a : ℕ → ℕ) :
    energy H S a ≤ ∑ m ∈ H, (degree S a m:ℝ)^2 := by
  apply sum_le_sum
  intro m _
  exact pow_le_pow_left₀ (charge_nonneg ..) (Nat.cast_le.mpr (Nat.sub_le _ _)) 2

theorem dense_core {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {u v η τ γ δ ρ : ℝ} (K J : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hr : 0 < ρ) (hd : 0 < δ) (ho : RangeOK u v η τ)
    (hcu : Real.exp (-1) < u) (hg : γ+2*τ < 1) :
    ∀ᶠ i in l, ∀ (S : Finset ℕ) (X : Finset (Finset ℕ)),
      S ⊆ band (N i) u v → δ ≤ weight S → X.card ≤ J →
      (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*ρ ≤ weight T) →
      (N i:ℝ)^γ < ((coherent (N i) K S X (a i) ρ ((N i:ℝ)^(3*v-1))).card:ℝ) := by
  have he : 0 < δ^2/3 := by positivity
  have hv : 1 ≤ 3*v := by linarith [ho.lower,ho.ordered]
  filter_upwards [hN.eventually (eventually_gt_atTop (1:ℕ)), hc.eventually_lt_const hcu,
    hN.eventually (sparse_energy ho hg he), eventual_core K J hN hc hu hr he hv ho.upper.le]
    with i hi hci hf he' S X hs hw hJ hX
  have hsub := hs.trans (band_inside hi.le hci.le le_rfl)
  have he0 := (he' S X hsub hJ hX).1
  let H := coherent (N i) K S X (a i) ρ ((N i:ℝ)^(3*v-1))
  have hH : H ⊆ interval (N i) := filter_subset _ _
  apply lt_of_not_ge
  intro hcard
  have hx := (energy_le_degree H S (a i)).trans (hf S H (a i) hs hH hcard)
  have hn := Nat.cast_pos (α:=ℝ) |>.mpr (Nat.zero_lt_of_lt hi)
  have h := he0.trans ((div_le_iff₀ hn).mpr hx)
  linarith only [h,he,pow_le_pow_left₀ hd.le hw 2]

theorem band_dense_core {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {u v η τ γ ρ : ℝ} (K J : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hr : 0 < ρ) (ho : RangeOK u v η τ)
    (hcu : Real.exp (-1) < u) (huv : u < v) (hg : γ+2*τ < 1) :
    ∀ᶠ i in l, ∀ X : Finset (Finset ℕ), X.card ≤ J →
      (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*ρ ≤ weight T) →
      (N i:ℝ)^γ < ((coherent (N i) K (band (N i) u v) X (a i)
        ρ ((N i:ℝ)^(3*v-1))).card:ℝ) := by
  have h0 := (Real.exp_pos _).trans hcu
  have hpos := Real.log_pos ((one_lt_div h0).mpr huv)
  obtain ⟨δ,hd,hδ⟩ := exists_between hpos
  filter_upwards [dense_core K J hN hc hu hr hd ho hcu hg,
    hN.eventually ((tendsto_band_mass h0 huv).eventually_const_lt hδ)] with i hf hw X
  exact hf _ X (by rfl) hw.le

theorem choose_pack_band {γ : ℝ} (hg : γ < (9-13*Real.exp (-1))/5) :
    ∃ u v η τ : ℝ, Real.exp (-1) < u ∧ u < v ∧ RangeOK u v η τ ∧ γ+2*τ < 1 := by
  let c := Real.exp (-1)
  have hcl : 0.367 < c := by
    unfold c
    rw [Real.exp_neg,← one_div,lt_div_iff₀ (Real.exp_pos _)]
    linarith [Real.exp_one_lt_d9]
  have hch : c < 0.36788 := exp_36788
  change γ < (9-13*c)/5 at hg
  have hf : 0 < min (0.00001:ℝ) ((9-13*c-5*γ)/30) := lt_min (by norm_num) (by linarith)
  obtain ⟨σ,hs,hs'⟩ := exists_between hf
  obtain ⟨ha,hb⟩ := lt_min_iff.mp hs'
  let u := c+σ
  let v := c+2*σ
  let η := (7+2*u-21*v)/5
  let w := (17*v-4-4*u)/10
  have hw : w < (1-γ)/2 := by unfold w v u;linarith
  obtain ⟨τ,ht,ht'⟩ := exists_between hw
  refine ⟨u,v,η,τ,?_,?_,?_,?_⟩
  · exact lt_add_of_pos_right c hs
  · unfold u v;linarith
  · unfold w v u at ht
    constructor <;> (try dsimp only [η,v,u]) <;> linarith
  · linarith

#print axioms dense_core
#print axioms band_dense_core
#print axioms choose_pack_band
end Erdos688.Pack
