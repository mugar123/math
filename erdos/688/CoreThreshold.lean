import CoreLimit

/-!
# Toda potencia estrictamente inferior a 3−6/e

Tras fijar la potencia, elegimos dos exponentes u,x para la familia de
referencia. Valen para cualquier número fijo de grupos de comparación.
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Energy Redundancy Bands

theorem band_core {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {u x τ γ : ℝ} (K J : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hτ : 0 < τ) (hcu : Real.exp (-1) < u) (hux : u < x) (hx : x ≤ 1/2)
    (hg : γ < 3-6*x) :
    ∀ᶠ i in l, ∀ X : Finset (Finset ℕ), X.card ≤ J →
      (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*τ ≤ weight T) →
      (N i:ℝ)^γ < ((coherent (N i) K (band (N i) u x) X (a i)
        τ ((N i:ℝ)^(3*x-1))).card:ℝ) := by
  have hu' := (Real.exp_pos _).trans hcu
  have ht := Real.log_pos ((one_lt_div hu').mpr hux)
  obtain ⟨δ,hd,hδ⟩ := exists_between ht
  have he : 0 < δ^2/2 := by positivity
  have h1 := (tendsto_band_mass hu' hux).eventually_const_lt hδ
  have hx' : 1 ≤ 3*x := by linarith [Moment.cut_lt_exp_neg_one]
  filter_upwards [eventual_core K J hN hc hu hτ he hx' hx,
    hN.eventually (eventually_ge_atTop (1:ℕ)), hc.eventually_lt_const hcu,
    hN.eventually h1,hN.eventually (absorb_scale hg he)]
    with i hf hn hci hh hz X hj hX
  have hf' := (hf (band (N i) u x) X (band_inside hn hci.le le_rfl) hj hX).2
  have hw : δ ≤ weight (band (N i) u x) := hh.le
  have h2 : δ^2/2 ≤ weight (band (N i) u x)^2-δ^2/2 := by
    linarith only [pow_le_pow_left₀ hd.le hw 2]
  have h3 : (N i:ℝ)^γ ≤ 500*(N i:ℝ)^γ :=
    le_mul_of_one_le_left (by positivity) (by norm_num)
  exact (h3.trans_lt hz).trans_le ((mul_le_mul_of_nonneg_right h2
    (by positivity : 0 ≤ (N i:ℝ)^(3-6*x))).trans hf')

theorem core_threshold {γ : ℝ} (hg : γ < 3 - 6*Real.exp (-1)) :
    ∃ u x : ℝ, Real.exp (-1) < u ∧ u < x ∧ x < 1/2 ∧
    ∀ {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
      {a : ι → ℕ → ℕ} {τ : ℝ} (K J : ℕ),
      Tendsto N l atTop → Tendsto c l (𝓝 (Real.exp (-1))) →
      Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
        l (𝓝 0) → 0 < τ →
      ∀ᶠ i in l, ∀ X : Finset (Finset ℕ), X.card ≤ J →
        (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*τ ≤ weight T) →
        (N i:ℝ)^γ < ((coherent (N i) K (band (N i) u x) X (a i)
          τ ((N i:ℝ)^(3*x-1))).card:ℝ) := by
  have h : Real.exp (-1) < min (1/2) ((3-γ)/6) :=
    lt_min (by linarith [exp_36788]) (by linarith)
  obtain ⟨x, hx, hx'⟩ := exists_between h
  obtain ⟨u, hu, hux⟩ := exists_between hx
  obtain ⟨h1,h2⟩ := lt_min_iff.mp hx'
  refine ⟨u,x,hu,hux,h1,?_⟩
  intro ι l N c a τ K J hN hc hU hτ
  exact band_core K J hN hc hU hτ hu hux h1.le (by linarith)

#print axioms band_core
#print axioms core_threshold
end Erdos688.Sync
