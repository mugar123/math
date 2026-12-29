import Conjectures.JointEntropy.BBMSplitEquation

/-! Uniform integrable majorants with finite second moments, built
from the Schwartz estimates on individual oscillator levels. The
density bound includes both endpoints. Derivative bounds are local
to compact subintervals of positive transmission and loss. -/

open Real MeasureTheory Set Finset
open scoped InnerProductSpace SchwartzMap
noncomputable section
namespace JointEntropy.BBM.Split

open High

variable {V W : Type*} [NormedAddCommGroup V] [NormedAddCommGroup W]

/-- A common bounded majorant with an integrable quadratic weight. -/
def Envelope (s : Set ℝ) (F : ℝ → ℝ → V) : Prop :=
  ∃ (M : ℝ) (b : ℝ → ℝ), (∀ x, b x ∈ Icc 0 M) ∧ Integrable b ∧
    Integrable (fun x => b x * x ^ 2) ∧ ∀ t ∈ s, ∀ x, ‖F t x‖ ≤ b x

namespace Envelope
variable {s : Set ℝ} {F G : ℝ → ℝ → V}

lemma bound (h : Envelope s F) : ∃ M ≥ 0, ∀ t ∈ s, ∀ x, ‖F t x‖ ≤ M := by
  obtain ⟨M, b, hb, _, _, he⟩ := h
  exact ⟨M, (hb 0).1.trans (hb 0).2, fun t ht x => (he t ht x).trans (hb x).2⟩

lemma majorize {H : ℝ → ℝ → W} (h : Envelope s F) {C : ℝ} (hc : 0 ≤ C)
    (he : ∀ t ∈ s, ∀ x, ‖H t x‖ ≤ C * ‖F t x‖) : Envelope s H := by
  obtain ⟨M, b, hb, hi, h₂, hf⟩ := h
  refine ⟨C*M, fun x => C*b x, fun x => ⟨mul_nonneg hc (hb x).1,
    mul_le_mul_of_nonneg_left (hb x).2 hc⟩, hi.const_mul _, ?_, ?_⟩
  · simp only [mul_assoc]
    exact h₂.const_mul _
  · exact fun t ht x => (he t ht x).trans (mul_le_mul_of_nonneg_left (hf t ht x) hc)

lemma add (hf : Envelope s F) (hg : Envelope s G) :
    Envelope s (fun t x => F t x + G t x) := by
  obtain ⟨M, b, hb, hi, h₂, h⟩ := hf
  obtain ⟨N, a, ha, hj, h₃, g⟩ := hg
  refine ⟨M+N, fun x => b x + a x, fun x => ⟨add_nonneg (hb x).1 (ha x).1,
    add_le_add (hb x).2 (ha x).2⟩, hi.add hj, ?_, ?_⟩
  · simp only [add_mul]
    exact h₂.add h₃
  · exact fun t ht x => (norm_add_le _ _).trans (add_le_add (h t ht x) (g t ht x))

lemma sub (hf : Envelope s F) (hg : Envelope s G) :
    Envelope s (fun t x => F t x - G t x) := by
  simp only [sub_eq_add_neg]
  exact hf.add (hg.majorize zero_le_one fun _ _ _ => by simp)

lemma sum {ι : Type*} (p : Finset ι) {U : ι → ℝ → ℝ → V}
    (h : ∀ i, Envelope s (U i)) : Envelope s (fun t x => ∑ i ∈ p, U i t x) := by
  classical
  induction p using Finset.induction_on with
  | empty => exact ⟨0, fun _ => 0, by simp, by simp, by simp, by simp⟩
  | insert i p hi ih =>
    simp only [sum_insert hi]
    exact (h i).add ih

lemma scalar {K : Type*} [NormedField K] {F : ℝ → ℝ → K} {a : ℝ → K}
    (h : Envelope s F) (hs : IsCompact s) (ha : ContinuousOn a s) :
    Envelope s (fun t x => a t * F t x) := by
  obtain ⟨M,hm⟩ := hs.exists_bound_of_continuousOn ha
  apply h.majorize (abs_nonneg M)
  intro t ht x
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_right ((hm t ht).trans (le_abs_self _)) (norm_nonneg _)

lemma inner {F G : ℝ → ℝ → ℂ} (hf : Envelope s F) (hg : Envelope s G) :
    Envelope s (fun t x => ⟪F t x,G t x⟫_ℝ) := by
  obtain ⟨M,hM,he⟩ := hf.bound
  exact hg.majorize hM fun t ht x => (norm_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_right (he t ht x) (norm_nonneg _))

lemma square {F : ℝ → ℝ → ℂ} (hf : Envelope s F) :
    Envelope s (fun t x => ‖F t x‖^2) := by
  simpa only [real_inner_self_eq_norm_sq] using hf.inner hf

lemma hermite (s : Set ℝ) (j : ℕ) : Envelope s (fun _ x => (level j).ψ x) := by
  let f := Fock.levelSchwartz j
  refine ⟨SchwartzMap.seminorm ℝ 0 0 f, fun x => ‖f x‖,
    fun x => ⟨norm_nonneg _, SchwartzMap.norm_le_seminorm ℝ f x⟩, f.integrable.norm, ?_, ?_⟩
  · simpa only [Real.norm_eq_abs, sq_abs, mul_comm] using f.integrable_pow_mul volume 2
  · intro t ht x
    simp [f, Fock.levelSchwartz_apply]

end Envelope

variable {s : Set ℝ} {N : ℕ} {c : ℕ → ℂ}

@[fun_prop] theorem continuous_entry (c : ℕ → ℂ) (j k : ℕ) :
    Continuous (fun t => entry c t j k) := by unfold entry; fun_prop

theorem row_envelope (hs : IsCompact s) (N : ℕ) (c : ℕ → ℂ) (k : ℕ) :
    Envelope s (fun t x => row N c t k x) := by
  unfold row synth
  exact Envelope.sum (U := fun j t x => entry c t j k * (level j).ψ x) _
    fun j => (Envelope.hermite s j).scalar hs (continuous_entry c j k).continuousOn

theorem counted_envelope (hs : IsCompact s) (N : ℕ) (c : ℕ → ℂ) (k : ℕ) :
    Envelope s (fun t x => counted N c t k x) := by
  unfold counted
  exact Envelope.sum (U := fun (j : ℕ) t x => (j:ℂ) * entry c t j k * (level j).ψ x) _
    fun j => (Envelope.hermite s j).scalar hs (by fun_prop)

theorem law_envelope (N : ℕ) (c : ℕ → ℂ) : Envelope (Icc 0 1) (law N c) :=
  Envelope.sum (U := fun k t x => ‖row N c t k x‖^2) _
    fun k => (row_envelope isCompact_Icc N c k).square

theorem flux_envelope (h : Cut N c) (hs : IsCompact s) (hs' : s ⊆ Ioo (0:ℝ) 1) :
    Envelope s (fun t => flux t (law N c t)) := by
  have hn (t : ℝ) (ht : t ∈ s) : 2*t ≠ 0 := (mul_pos (by norm_num) (hs' ht).1).ne'
  let A (k : ℕ) (t x : ℝ) :=
    (2*t)⁻¹ * ⟪row N c t k x,residual N c t k x⟫_ℝ
  have he (k : ℕ) : Envelope s (A k) := by
    have hr : Envelope s (fun t x => residual N c t k x) := by
      unfold residual
      exact (row_envelope hs N (lower c) k).scalar hs
        (a := fun t => Complex.ofReal (√t)) (by fun_prop)
    exact ((row_envelope hs N c k).inner hr).scalar hs
      (a := fun t => (2*t)⁻¹) (by fun_prop)
  apply (Envelope.sum (range (N+1)) he).majorize zero_le_one
  intro t ht x
  simp only [flux_eq h, A, one_mul, div_eq_inv_mul]
  exact le_rfl

theorem time_envelope (N : ℕ) (c : ℕ → ℂ) (hs : IsCompact s) (hs' : s ⊆ Ioo (0:ℝ) 1) :
    Envelope s (timeDeriv (law N c)) := by
  have hn (t : ℝ) (ht : t ∈ s) : t ≠ 0 := (hs' ht).1.ne'
  have hm (t : ℝ) (ht : t ∈ s) : 1-t ≠ 0 := (sub_pos.mpr (hs' ht).2).ne'
  let A (k : ℕ) (t x : ℝ) :=
    t⁻¹ * ⟪row N c t k x,counted N c t k x⟫_ℝ - ((k:ℝ)/(1-t)) * ‖row N c t k x‖ ^ 2
  have he (k : ℕ) : Envelope s (A k) := by
    have hr := row_envelope hs N c k
    unfold A
    exact ((hr.inner (counted_envelope hs N c k)).scalar hs (a := fun t => t⁻¹)
      (by fun_prop)).sub (hr.square.scalar hs (a := fun t => k/(1-t)) (by fun_prop))
  apply (Envelope.sum (range (N+1)) he).majorize zero_le_one
  intro t ht x
  simp only [timeDeriv_eq N c (hs' ht), A, one_mul, div_eq_inv_mul]
  exact le_rfl





end JointEntropy.BBM.Split
