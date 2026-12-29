import Conjectures.JointEntropy.Quantum

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.Quantum

theorem Ensemble.rank_of_independent {n : ℕ} (u : Ensemble n)
    (hu : LinearIndependent ℂ (fun i => (u i).ket)) :
    Module.finrank ℂ (LinearMap.range u.op.toLinearMap) = n := by
  let V := Submodule.span ℂ (Set.range fun i => (u i).ket)
  let W := LinearMap.range u.op.toLinearMap
  have hWV : W ≤ V := by
    rintro _ ⟨x, rfl⟩
    change u.op x ∈ V
    rw [Ensemble.op_apply]
    exact V.sum_mem fun i _ => V.smul_mem _ (Submodule.subset_span (Set.mem_range_self i))
  have : FiniteDimensional ℂ V := FiniteDimensional.span_of_finite ℂ (Set.finite_range _)
  have : FiniteDimensional ℂ W := Submodule.finiteDimensional_of_le hWV
  have hU : LinearIndependent ℂ (fun i => u.op (u i).ket) := by
    apply Fintype.linearIndependent_iff.mpr
    intro g hg
    apply Fintype.linearIndependent_iff.mp hu g
    simp only [← map_smul, ← map_sum] at hg
    rw [Ensemble.op_apply] at hg
    have hz := Fintype.linearIndependent_iff.mp hu _ hg
    apply (inner_self_eq_zero (𝕜 := ℂ)).mp
    rw [sum_inner]
    simp only [inner_smul_left, hz, mul_zero, Finset.sum_const_zero]
  have hUW : Submodule.span ℂ (Set.range (fun i => u.op (u i).ket)) ≤ W := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact ⟨(u i).ket, rfl⟩
  apply le_antisymm
  · simpa only [V, finrank_span_eq_card hu, Fintype.card_fin] using Submodule.finrank_mono hWV
  · simpa only [finrank_span_eq_card hU, Fintype.card_fin] using Submodule.finrank_mono hUW

theorem Ensemble.pointwise_zero {n : ℕ} (u : Ensemble n) (g : Fin n → ℂ)
    (h : ∑ i, g i • (u i).ket = 0) (x : ℝ) : ∑ i, g i * (u i).ψ x = 0 := by
  have h₀ : ∀ᵐ y : ℝ, ∀ i, (g i • (u i).ket : H) y = g i * (u i).ψ y := by
    apply Filter.eventually_all.mpr
    intro i
    filter_upwards [Lp.coeFn_smul (g i) (u i).ket, (u i).ae_ket] with y h₁ h₂
    simp only [h₁, Pi.smul_apply, h₂, smul_eq_mul]
  have h₁ := Lp.coeFn_finsetSum Finset.univ (fun i => g i • (u i).ket)
  rw [h] at h₁
  have hz : (fun y => ∑ i, g i * (u i).ψ y) =ᵐ[volume] (fun _ => (0:ℂ)) := by
    filter_upwards [h₀, h₁, Lp.coeFn_zero ℂ 2 (volume : Measure ℝ)] with y hy hsum hzero
    simp only [Finset.sum_apply, hy, hzero] at hsum
    exact hsum.symm
  exact congrFun (Measure.eq_of_ae_eq hz (by fun_prop) continuous_const) x

private def shifted (q k x : ℝ) : ℂ := Complex.exp (I * k * x) * ↑(v0 (x-q))

private lemma shifted_norm (q k x : ℝ) : ‖shifted q k x‖ = v0 (x-q) := by
  simp [shifted, Complex.norm_exp, abs_of_pos (v0_pos _)]

private lemma shifted_ne (q k x : ℝ) : shifted q k x ≠ 0 := by
  exact norm_pos_iff.mp ((shifted_norm q k x).symm ▸ v0_pos _)

private lemma shifted_det_ne {q₀ q₁ x y : ℝ} (k₀ k₁ : ℝ) (hq : q₀ ≠ q₁) (hxy : x ≠ y) :
    shifted q₁ k₁ x * shifted q₀ k₀ y - shifted q₁ k₁ y * shifted q₀ k₀ x ≠ 0 := by
  intro h
  have hm := congrArg norm (sub_eq_zero.mp h)
  simp only [norm_mul, shifted_norm, v0, div_mul_div_comm, ← exp_add] at hm
  have hd : (√(√π)) * √(√π) ≠ 0 := by positivity
  simp only [div_eq_mul_inv] at hm
  have h' := exp_injective (mul_right_cancel₀ (inv_ne_zero hd) hm)
  apply (mul_ne_zero (sub_ne_zero.mpr hq) (sub_ne_zero.mpr hxy))
  linear_combination -h'

/-- The extra displaced Gaussian is linearly independent of the two seed levels.
At two zeros of the cubic the third-level contribution vanishes. The two
translated vacuum envelopes have different ratios at these points. -/
private lemma shifted_independent {q₀ k₀ q₁ k₁ : ℝ} (hq : q₀ ≠ q₁) (a b c : ℂ)
    (h : ∀ x, (a + b * ↑(h3 (x-q₀))) * shifted q₀ k₀ x + c * shifted q₁ k₁ x = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have h₀ := h q₀
  simp only [sub_self, h3, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
    zero_pow, mul_zero, zero_div, Complex.ofReal_zero, add_zero] at h₀
  let d : ℝ := √(3/2 : ℝ)
  have hd : 0 < d := by unfold d; positivity
  have hcub : h3 d = 0 := by
    have ds : d^2 = 3/2 := Real.sq_sqrt (by norm_num)
    unfold h3
    rw [pow_succ, ds]
    ring
  have h₁ := h (q₀+d)
  rw [add_sub_cancel_left, hcub, Complex.ofReal_zero, mul_zero, add_zero] at h₁
  have hdet := shifted_det_ne k₀ k₁ hq (show q₀ ≠ q₀+d by linarith)
  have hc : c = 0 := by
    refine (mul_eq_zero.mp ?_).resolve_right hdet
    linear_combination shifted q₀ k₀ (q₀+d)*h₀ - shifted q₀ k₀ q₀*h₁
  have ha : a = 0 := by
    rw [hc, zero_mul, add_zero] at h₀
    exact (mul_eq_zero.mp h₀).resolve_right (shifted_ne _ _ _)
  have h₂ := h (q₀+1)
  rw [add_sub_cancel_left, hc, zero_mul, add_zero, ha, zero_add] at h₂
  have h₃ : (↑(h3 1) : ℂ) ≠ 0 := by
    rw [Complex.ofReal_ne_zero]
    norm_num [h3]
  exact ⟨ha, (mul_eq_zero.mp ((mul_eq_zero.mp h₂).resolve_right
    (shifted_ne _ _ _))).resolve_right h₃, hc⟩

theorem witness_independent {t ε q₀ q₁ : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε)
    (he' : ε < 1) (k₀ k₁ : ℝ) (hq : q₀ ≠ q₁) :
    LinearIndependent ℂ (fun i => (witness t ε q₀ k₀ q₁ k₁ i).ket) := by
  apply Fintype.linearIndependent_iff.mpr
  intro g hg
  have hp := Ensemble.pointwise_zero _ g hg
  have hi := shifted_independent (k₀ := k₀) (k₁ := k₁) hq
    (g 0 * ↑(√(1-ε)) * ↑(√(1/8-t)) + g 1 * ↑(√(1-ε)) * ↑(√(7/8:ℝ)))
    (g 1 * ↑(√(1-ε)) * ↑(√t)) (g 2 * ↑(√ε)) (by
      intro x
      specialize hp x
      simp only [Fin.sum_univ_three, witness, mix, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Ensemble.shift, seed, ground,
        Wave.scale, Wave.shift, Wave.plus, vacuum, third, normalized, v3,
        Complex.ofReal_mul] at hp
      unfold shifted
      linear_combination hp)
  have he₀ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (sub_pos.mpr he')).ne'
  have he₁ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos he).ne'
  have ht₀ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos (admissible h)).ne'
  have ht₁ := Complex.ofReal_ne_zero.mpr (Real.sqrt_pos_of_pos ht).ne'
  have g₂ := (mul_eq_zero.mp hi.2.2).resolve_right he₁
  have g₁ := (mul_eq_zero.mp ((mul_eq_zero.mp hi.2.1).resolve_right ht₁)).resolve_right he₀
  have h₀ := hi.1
  rw [g₁, zero_mul, zero_mul, add_zero] at h₀
  have g₀ := (mul_eq_zero.mp ((mul_eq_zero.mp h₀).resolve_right ht₀)).resolve_right he₀
  intro i
  fin_cases i
  · exact g₀
  · exact g₁
  · exact g₂

theorem witness_rank {t ε q₀ q₁ : ℝ} (ht : 0 < t) (h : t ≤ T) (he : 0 < ε)
    (he' : ε < 1) (k₀ k₁ : ℝ) (hq : q₀ ≠ q₁) :
    Module.finrank ℂ (LinearMap.range (witness t ε q₀ k₀ q₁ k₁).op.toLinearMap) = 3 :=
  Ensemble.rank_of_independent _ (witness_independent ht h he he' k₀ k₁ hq)

end JointEntropy.Quantum
