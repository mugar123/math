import Conjectures.JointEntropy.BBMSplitFourier

/-! Initial and final laws, the annihilation energy and the physical
wave represented by an arbitrary finite Hermite expansion. -/

open Real MeasureTheory Set Finset
open Complex (I)
open scoped InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.BBM.Split

open Quantum High

variable {N : ℕ} {c : ℕ → ℂ}

lemma coeff_vector (h : Cut N c) (k : ℕ) : Fock.coeff (vector N c) k = c k := by
  by_cases hk : k ∈ range (N+1)
  · exact Fock.orthonormal.inner_right_sum c hk
  rw [Fock.coeff, vector, inner_sum]
  have hn : N < k := by simp only [Finset.mem_range] at hk; omega
  rw [h k hn]
  refine sum_eq_zero fun j hj => ?_
  rw [inner_smul_right, level_orthogonal (show k ≠ j by rintro rfl; contradiction), mul_zero]

lemma vector_proj (h : Cut N c) : Fock.proj N (vector N c) = vector N c := by
  simp only [Fock.proj_apply, coeff_vector h]
  rfl

theorem cost_energy (h : Cut N c) : cost N c = 2 * Fock.energy (vector N c) := by
  have he := Fock.energy_proj N (vector N c)
  rw [vector_proj h] at he
  simp only [cost, he, coeff_vector h, mul_sum, mul_assoc]

theorem cost_form (h : Cut N c) :
    cost N c = ‖(wave_domain N c).pKet - I • (wave_domain N c).xKet‖ ^ 2 := by
  rw [cost_energy h, ← wave_ket, (Fock.wave_forms (wave_domain N c)).energy_eq]
  ring

lemma row_initial (N : ℕ) (c : ℕ → ℂ) (k : ℕ) (x : ℝ) :
    row N c 0 k x = c k * (v0 x:ℂ) := by
  unfold row synth
  rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
  · simp [entry, level_zero, vacuum, normalized]
  · intro j _ hj
    simp [entry, zero_pow hj]

lemma law_initial (hm : mass N c = 1) : law N c 0 = g1 := by
  funext x
  simp only [law, row_initial, norm_mul, Complex.norm_real, Real.norm_eq_abs, mul_pow, sq_abs,
    v0_sq, ← sum_mul]
  rw [← mass, hm, one_mul]

lemma row_final (N : ℕ) (c : ℕ → ℂ) (x : ℝ) :
    row N c 1 0 x = synth N c x := by
  simp [row, synth, entry]

lemma law_final (N : ℕ) (c : ℕ → ℂ) :
    law N c 1 = fun x => ‖(wave N c).ψ x‖ ^ 2 := by
  funext x
  unfold law
  rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega)), row_final]
  · rfl
  · intro k _ hk
    simp [row, synth, entry, zero_pow hk]

lemma law_final_turn (N : ℕ) (c : ℕ → ℂ) :
    law N (turn c) 1 = fun p => ‖(wave N c).momentum p‖ ^ 2 := by
  rw [law_final]
  funext p
  rw [wave_momentum]
  rfl

/-- At every time strictly between the endpoints the top occupied
number state contributes a positive multiple of the vacuum density. -/
theorem law_lower (h : Cut N c) (t x : ℝ) :
    (√(1-t))^(2*N) * ‖c N‖^2 * g1 x ≤ law N c t x := by
  have hr : row N c t N x = ↑(√(1-t))^N * c N * (v0 x:ℂ) := by
    unfold row synth
    rw [sum_eq_single_of_mem 0 (mem_range.mpr (by omega))]
    · simp [entry, level_zero, vacuum, normalized]
    · intro j _ hj
      simp [entry, h (j+N) (by omega)]
  have he := single_le_sum (f := fun k => ‖row N c t k x‖^2)
    (fun k _ => sq_nonneg _) (show N ∈ range (N+1) by simp)
  simp only [hr, norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, mul_pow,
    abs_of_nonneg (sqrt_nonneg _), sq_abs, v0_sq, ← pow_mul, Nat.mul_comm N 2] at he
  exact he

theorem law_pos (h : Cut N c) (hn : c N ≠ 0) {t : ℝ} (ht : t < 1) (x : ℝ) :
    0 < law N c t x := by
  have hp := sub_pos.mpr ht
  have hg := g1_pos x
  exact lt_of_lt_of_le (by positivity) (law_lower h t x)

/-- A finite input now needs only the one-dimensional flow estimates. -/
theorem wave_flows (h : Cut N c)
    (hx : Flow (fun x => ‖(wave N c).ψ x‖ ^ 2) (law N c))
    (hp : Flow (fun p => ‖(wave N c).momentum p‖ ^ 2) (law N (turn c))) :
    WaveFlows ℂ (wave_domain N c) := by
  refine ⟨_, _, hx, hp, ?_⟩
  intro t ht
  rw [← cost_form h]
  exact splitAt h (Ioo_subset_Icc_self ht)







end JointEntropy.BBM.Split
