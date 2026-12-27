import CoreScale

/-!
# Masa simultánea y cantidad de posiciones para cualquier número fijo de franjas

Las familias se eligen en cada longitud, aun después de ver las clases.
No tienen por qué cubrir bandas completas ni ser disjuntas.
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Energy Redundancy PrimeBridge Bands

theorem energy_cap {S : Finset ℕ} {a : ℕ → ℕ} {H : Finset ℕ} {D : ℝ}
    (hH : ∀ m ∈ H, charge S a m ≤ D) :
    energy H S a ≤ H.card*D^2 := by
  refine (sum_le_sum (s:=H) (fun m hm =>
    pow_le_pow_left₀ (charge_nonneg S a m) (hH m hm) 2)).trans ?_
  rw [sum_const,nsmul_eq_mul]

theorem eventual_core {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {x τ ε : ℝ} (K J : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hτ : 0 < τ) (he : 0 < ε) (hx : 1 ≤ 3*x) (hx' : x ≤ 1/2) :
    ∀ᶠ i in l, ∀ (S : Finset ℕ) (X : Finset (Finset ℕ)),
      S ⊆ band (N i) (c i) x → X.card ≤ J →
      (∀ T ∈ X, T ⊆ band (N i) (c i) (1/2) ∧ 2*τ ≤ weight T) →
      let H := coherent (N i) K S X (a i) τ ((N i:ℝ)^(3*x-1))
      weight S^2-ε ≤ energy H S (a i)/N i ∧
      (weight S^2-ε)*(N i:ℝ)^(3-6*x) ≤ H.card := by
  let R := (K:ℝ) + 2*K/τ
  have hR : (K:ℝ) ≤ R := le_add_of_nonneg_right (by positivity)
  have hR' : 2*K ≤ τ*R := by
    unfold R
    rw [mul_add,mul_div_cancel₀ _ hτ.ne']
    exact le_add_of_nonneg_left (by positivity)
  have hhalf := half_pos he
  have hrate := core_rate_zero (x:=x) J R τ hN hc hu (by linarith)
  filter_upwards [hN.eventually (eventually_gt_atTop (1:ℕ)),
    hc.eventually_const_lt Moment.cut_lt_exp_neg_one, hN.eventually weight_two,
    hN.eventually (diag_small hhalf),hrate.eventually_lt_const hhalf]
    with i hi hci h2 hdi hrate' S X hS hJ hX
  let P := band (N i) (c i) 1
  let B := band (N i) 0 (1/2)
  let A := band (N i) 0 x
  let D := (N i:ℝ)^(3*x-1)
  have hn : (0:ℝ) < N i := Nat.cast_pos.mpr (by omega)
  have hn' : 1 ≤ (N i:ℝ) := by exact_mod_cast hi.le
  have hc0 : 0 ≤ c i := by linarith
  have hsp : S ⊆ P := hS.trans (band_inside hi.le le_rfl (by linarith))
  have hsb : S ⊆ B := hS.trans (band_inside hi.le hc0 hx')
  have hp0 : P ⊆ band (N i) (9/25) 1 := band_inside hi.le hci.le le_rfl
  have hp (p) (hh : p ∈ P) := ((mem_band ..).mp hh).2
  have hsa (p) (hh : p ∈ S) : Admissible (N i) p := by
    have H := hp0 (hsp hh)
    rw [← primes_eq_band (N i) hi] at H
    exact (mem_primes (N i) p).mp (List.mem_toFinset.mp H)
  have ht (T) (h : T ∈ X) : T ⊆ P ∧ T ⊆ B ∧ 2*τ ≤ weight T :=
    ⟨(hX T h).1.trans (band_inside hi.le le_rfl (by norm_num)),
     (hX T h).1.trans (band_inside hi.le hc0 le_rfl), (hX T h).2⟩
  have ⟨hD,hz⟩ := cubic_scale hn' hx
  have hf := coherent_finite (a i) hp ((weight_mono hp0).trans h2) hsp hsb hsa ht hJ
    hτ (zero_lt_one.trans_le hD) hR hR'
  have ha : S ⊆ A := hS.trans (band_inside hi.le hc0 le_rfl)
  have ha' : (S.card:ℝ) ≤ A.card := Nat.cast_le.mpr (card_le_card ha)
  have hf' : (N i:ℝ)*(weight S^2-diag S) - (B.card:ℝ)^2 - lost (N i) P (a i) ≤
      energy (coherent (N i) K S X (a i) τ D) S (a i) + (R*lost (N i) P (a i) +
        ((A.card:ℝ)^3+lost (N i) P (a i))/D +
        J*(16*(B.card:ℝ)^2+8*(lost (N i) P (a i):ℝ))/τ^2) := by
    refine hf.trans ?_
    unfold D
    gcongr
  have hmain := budget_bound hn hD hz (Nat.cast_nonneg _) hf'
  have hdiag : diag S ≤ ε/2 := (diag_mono (hsp.trans hp0)).trans hdi
  have hl : weight S^2-ε ≤ energy (coherent (N i) K S X (a i) τ D) S (a i)/N i := by
    unfold A B P at hmain
    linarith only [hmain,hdiag,hrate']
  refine ⟨hl, count_from_core hn hl (energy_cap ?_)⟩
  exact fun _ hm => (mem_filter.mp hm).2.2.1

#print axioms energy_cap
#print axioms eventual_core
end Erdos688.Sync
