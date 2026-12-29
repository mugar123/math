import Conjectures.JointEntropy.BBMSplitRegular

/-! Sharp entropic uncertainty for an arbitrary normalized finite
superposition of Hermite levels in one mode. The cutoff is inclusive
and may contain trailing zeros. No Gaussian component is required in
the input. This module does not take a limit over cutoffs. -/

open Real MeasureTheory Set Finset
open Complex (I)
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum

variable {N : ℕ} {c : ℕ → ℂ}

theorem flow (h : Cut N c) (hm : mass N c = 1) (hn : c N ≠ 0) :
    Flow (law N c 1) (law N c) :=
  (regular h hm hn).flow fun _ ht => ((splitAt h (Ioo_subset_Icc_self ht)).integrable ht).1

theorem occupied_flows (h : Cut N c) (hm : mass N c = 1) (hn : c N ≠ 0) :
    WaveFlows ℂ (wave_domain N c) := by
  apply wave_flows h
  · rw [← law_final]
    exact flow h hm hn
  · rw [← law_final_turn]
    exact flow h.turn ((mass_turn _ _).trans hm)
      (mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr Complex.I_ne_zero)) hn)

theorem highest (h : Cut N c) (hm : mass N c = 1) :
    ∃ n ≤ N, Cut n c ∧ mass n c = 1 ∧ c n ≠ 0 := by
  let s := (range (N+1)).filter (fun j => c j ≠ 0)
  have hs : s.Nonempty := by
    by_contra hn
    have hz : mass N c = 0 := by
      apply sum_eq_zero
      intro j hj
      have he : c j = 0 := by
        by_contra hne
        exact hn ⟨j, mem_filter.mpr ⟨hj,hne⟩⟩
      simp [he]
    exact zero_ne_one (hz.symm.trans hm)
  let n := s.max' hs
  obtain ⟨hn,hc⟩ := mem_filter.mp (s.max'_mem hs)
  have he : n ≤ N := Nat.le_of_lt_succ (mem_range.mp hn)
  have hcut : Cut n c := by
    intro j hj
    by_cases hjn : j ≤ N
    · by_contra hne
      exact hj.not_ge (s.le_max' j (mem_filter.mpr ⟨mem_range.mpr (by omega), hne⟩))
    exact h j (lt_of_not_ge hjn)
  refine ⟨n, he, hcut, Eq.trans ?_ hm, hc⟩
  apply sum_subset (range_mono (Nat.succ_le_succ he))
  intro j _ hj
  simp only [Finset.mem_range] at hj
  simp [hcut j (by omega)]

lemma synth_extend {n : ℕ} (h : Cut n c) (he : n ≤ N) : synth n c = synth N c := by
  funext x
  apply sum_subset (range_mono (Nat.succ_le_succ he))
  intro j _ hj
  simp only [Finset.mem_range] at hj
  simp [h j (by omega)]

theorem finite_flows (h : Cut N c) (hm : mass N c = 1) :
    WaveFlows ℂ (wave_domain N c) := by
  obtain ⟨n, he, hc, hm', hn⟩ := highest h hm
  have heq : wave n c = wave N c := by
    have ext {f g : Wave} (e : f.ψ = g.ψ) : f = g := by
      cases f; cases g; cases e; rfl
    exact ext (synth_extend hc he)
  have transfer {f g : Wave} {hf : f.InDomain} {hg : g.InDomain} (e : f = g) :
      WaveFlows ℂ hf → WaveFlows ℂ hg := by
    subst g
    exact id
  exact transfer heq (occupied_flows hc hm' hn)

/-- Sharp one-dimensional BBM inequality in the physical Fourier convention
for every normalized finite Hermite expansion. -/
theorem finite_uncertainty (h : Cut N c) (hm : mass N c = 1) :
    vacEntropy ≤ entropy (fun x => ‖(wave N c).ψ x‖^2) +
      entropy (fun p => ‖(wave N c).momentum p‖^2) :=
  (finite_flows h hm).uncertainty

theorem finite_synth (h : Cut N c) (hm : mass N c = 1) :
    vacEntropy ≤ entropy (fun x => ‖synth N c x‖^2) +
      entropy (fun p => ‖synth N (turn c) p‖^2) := by
  have he := finite_uncertainty h hm
  simp_rw [wave_momentum] at he
  exact he






end JointEntropy.BBM.Split
