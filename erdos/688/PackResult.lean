import PackThreshold

/-!
# Umbral general y ejemplo numérico

La primera parte concluye sin hipótesis de cobertura. En las otras dos
se permite una proporción de huecos tendente a cero y grupos adaptativos.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

theorem concrete_range : RangeOK 0.36788 0.367881 0.0020518 0.078246 := by
  constructor <;> norm_num

theorem sparse_08435 {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ (S H : Finset ℕ) (a : ℕ → ℕ),
      S ⊆ band n 0.36788 0.367881 → H ⊆ interval n → (H.card:ℝ) ≤ (n:ℝ)^(0.8435:ℝ) →
      ∑ x ∈ H, (degree S a x:ℝ)^2 ≤ ε*n :=
  sparse_energy concrete_range (by norm_num) he

theorem common_08435 {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {ρ : ℝ} (K J : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hr : 0 < ρ) :
    ∀ᶠ i in l, ∀ X : Finset (Finset ℕ), X.card ≤ J →
      (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*ρ ≤ weight T) →
      (N i:ℝ)^(0.8435:ℝ) < ((coherent (N i) K (band (N i) 0.36788 0.367881) X (a i)
        ρ ((N i:ℝ)^(0.103643:ℝ))).card:ℝ) := by
  rw [show (0.103643:ℝ)=3*0.367881-1 by norm_num]
  exact band_dense_core K J hN hc hu hr concrete_range exp_36788 (by norm_num) (by norm_num)

theorem pack_limit {γ : ℝ} (hg : γ < (9 - 13*Real.exp (-1))/5) :
    ∃ u v : ℝ, Real.exp (-1) < u ∧ u < v ∧ v < 1/2 ∧
    ∀ {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
      {a : ι → ℕ → ℕ} {ρ : ℝ} (K J : ℕ),
      Tendsto N l atTop → Tendsto c l (𝓝 (Real.exp (-1))) →
      Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
        l (𝓝 0) → 0 < ρ →
      ∀ᶠ i in l, ∀ X : Finset (Finset ℕ), X.card ≤ J →
        (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*ρ ≤ weight T) →
        (N i:ℝ)^γ < ((coherent (N i) K (band (N i) u v) X (a i)
          ρ ((N i:ℝ)^(3*v-1))).card:ℝ) := by
  obtain ⟨u,v,η,τ,hu,huv,ho,h⟩ := choose_pack_band hg
  refine ⟨u,v,hu,huv,ho.upper,?_⟩
  intro ι l N c a ρ K J hN hc hU hr
  exact band_dense_core K J hN hc hU hr ho hu huv h

#print axioms sparse_08435
#print axioms common_08435
#print axioms pack_limit
end Erdos688.Pack
