import ScaleLocal

/-!
# Una sucesión con cocientes acotados basta para la parte II

No hace falta que la sucesión sea monótona. Usamos el primer cruce de cada
umbral después de haber alcanzado la cota elegida para los cocientes.
-/

namespace Erdos688.Scale
open Filter Topology

theorem crossing {u : ℕ → ℕ} (hu : Tendsto u atTop atTop)
    {L n : ℕ} (hn : u L ≤ n) :
    ∃ k : ℕ, L ≤ k ∧ u k ≤ n ∧ n < u (k+1) := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (hu.eventually (eventually_gt_atTop n))
  have hex : ∃ i : ℕ, n < u (L+i) := ⟨N,hN _ (Nat.le_add_left _ _)⟩
  have hh := Nat.find_spec hex
  have hpos : Nat.find hex ≠ 0 := by
    intro he
    rw [he,Nat.add_zero] at hh
    exact hn.not_gt hh
  obtain ⟨i,hi⟩ := Nat.exists_eq_succ_of_ne_zero hpos
  have hle : u (L+i) ≤ n := le_of_not_gt (Nat.find_min hex (m := i) (by omega))
  refine ⟨L+i,Nat.le_add_right _ _,hle,?_⟩
  rw [hi] at hh
  exact hh

theorem sequence_iff_target {u : ℕ → ℕ} (hu : Tendsto u atTop atTop)
    {K : ℝ} (hK : 1 ≤ K) (hr : ∀ᶠ k : ℕ in atTop, (u (k+1):ℝ) ≤ K*u k) :
    Tendsto (fun k => epsilonFunction (u k)) atTop (𝓝 0) ↔ Blueprint.TargetII := by
  refine ⟨fun h => target_of_local hK ?_,fun h => (tendsto_iff_target.mpr h).comp hu⟩
  intro c hc
  obtain ⟨L,hL⟩ := eventually_atTop.1 (hr.and (h.eventually_lt_const hc))
  filter_upwards [eventually_ge_atTop (u L)] with n hn
  obtain ⟨k,hk,hkn,hnk⟩ := crossing hu hn
  exact ⟨u k,hkn,(Nat.cast_le.mpr hnk.le).trans (hL k hk).1,(hL k hk).2.le⟩

theorem powers_iff_target {q : ℕ} (hq : 1 < q) :
    Tendsto (fun k : ℕ => epsilonFunction (q^k)) atTop (𝓝 0) ↔ Blueprint.TargetII := by
  apply sequence_iff_target (tendsto_pow_atTop_atTop_of_one_lt hq)
    (show (1:ℝ) ≤ q by exact_mod_cast hq.le)
  filter_upwards with k
  rw [pow_succ',Nat.cast_mul]

theorem dyadic_iff_target :
    Tendsto (fun k : ℕ => epsilonFunction (2^k)) atTop (𝓝 0) ↔ Blueprint.TargetII :=
  powers_iff_target (by decide)

theorem dyadic_iff_littleO :
    (fun k : ℕ => epsilonFunction (2^k)) =o[atTop] (fun _ : ℕ => (1:ℝ)) ↔
      epsilonFunction =o[atTop] (fun _ : ℕ => (1:ℝ)) := by
  rw [← targetII_iff_littleO,Asymptotics.isLittleO_one_iff ℝ,dyadic_iff_target]

end Erdos688.Scale
