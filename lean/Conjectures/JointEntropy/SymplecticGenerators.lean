import Conjectures.JointEntropy.SymplecticParity

/-!
Every real two-by-two matrix of determinant one preserves the alternating
form. The implementation is a product of triangular unitaries and physical
Fourier transforms, with parity implemented by two quarter turns.
-/

open Real MeasureTheory InnerProductSpace
open scoped InnerProductSpace Matrix
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed Cov

abbrev UnitaryMap := H ≃ₗᵢ[ℂ] H

def act (a b c d : ℝ) (z : ℝ × ℝ) : ℝ × ℝ :=
  (a*z.1+b*z.2,c*z.1+d*z.2)

def row (a b : ℝ) (x p : H) := (a:ℂ) • x + (b:ℂ) • p

def omega (z w : ℝ × ℝ) := z.1*w.2-z.2*w.1

variable {a b c d e f g k : ℝ} {U V : UnitaryMap}

theorem symplectic_iff :
    (∀ z w, omega (act a b c d z) (act a b c d w) = omega z w) ↔ a*d-b*c = 1 := by
  constructor
  · intro h
    simpa [omega, act, mul_comm c b] using h (1,0) (0,1)
  · intro h z w
    unfold omega act
    dsimp
    linear_combination (z.1*w.2-z.2*w.1) * h

theorem inverse_left (h : a*d-b*c = 1) (z : ℝ × ℝ) :
    act d (-b) (-c) a (act a b c d z) = z := by
  apply Prod.ext <;> simp only [act]
  · linear_combination z.1 * h
  · linear_combination z.2 * h

theorem inverse_right (h : a*d-b*c = 1) (z : ℝ × ℝ) :
    act a b c d (act d (-b) (-c) a z) = z := by
  apply Prod.ext <;> simp only [act]
  · linear_combination z.1 * h
  · linear_combination z.2 * h

def planeEquiv (h : a*d-b*c = 1) : (ℝ × ℝ) ≃ᵐ (ℝ × ℝ) where
  toFun := act a b c d
  invFun := act d (-b) (-c) a
  left_inv := inverse_left h
  right_inv := inverse_right h
  measurable_toFun := by change Measurable (act a b c d); unfold act; fun_prop
  measurable_invFun := by change Measurable (act d (-b) (-c) a); unfold act; fun_prop

/-- The transformation is valid as a measure-preserving map, on the bounded
parity observables, and on the entire joint domain of X and P. -/
structure Implements (a b c d : ℝ) (U : UnitaryMap) : Prop where
  det : a*d-b*c = 1
  preserves : MeasurePreserving (act a b c d) volume volume
  parity_map : ∀ z (v : H), parity (act a b c d z) (U v) = U (parity z v)
  graph : ∀ {v x p : H}, Fock.Quadratures v x p →
    Fock.Quadratures (U v) (U (row a b x p)) (U (row c d x p))

theorem triangular (ha : 0 < a) (b : ℝ) :
    Implements a⁻¹ 0 b a (triangularUnitary ha b) := by
  refine ⟨by simp [ha.ne'], ?_, ?_, ?_⟩
  · have he : act a⁻¹ 0 b a = body a⁻¹ (-b) := by
      funext z
      simp [act, body, add_comm]
    rw [he]
    exact body_preserving (inv_pos.mpr ha) (-b)
  · rintro ⟨x,p⟩ v
    simpa only [act, zero_mul, add_zero] using triangular_parity ha b x p v
  · intro v x p h
    simpa only [row, Complex.ofReal_zero, zero_smul, add_zero] using h.triangular ha b

theorem quarter : Implements 0 1 (-1) 0 momentumRep := by
  refine ⟨by norm_num, ?_, ?_, ?_⟩
  · have he : act 0 1 (-1) 0 =
        Prod.map id (Neg.neg : ℝ → ℝ) ∘ (Prod.swap : ℝ × ℝ → ℝ × ℝ) := by
      funext z
      simp [act, Prod.map]
    rw [he, Measure.volume_eq_prod]
    exact ((MeasurePreserving.id volume).prod (Measure.measurePreserving_neg volume)).comp
      Measure.measurePreserving_swap
  · rintro ⟨x,p⟩ v
    simpa [act] using fourier_parity x p v
  · intro v x p h
    simpa [row] using fourier_graph h

private theorem act_comp (a b c d e f g k : ℝ) :
    act (a*e+b*g) (a*f+b*k) (c*e+d*g) (c*f+d*k) =
      act a b c d ∘ act e f g k := by
  funext z
  apply Prod.ext <;> simp only [act, Function.comp_apply] <;> ring

private theorem row_comp (a b e f g k : ℝ) (U : UnitaryMap) (x p : H) :
    row a b (U (row e f x p)) (U (row g k x p)) =
      U (row (a*e+b*g) (a*f+b*k) x p) := by
  simp only [row, map_add, map_smul, smul_add, smul_smul, Complex.ofReal_mul,
    Complex.ofReal_add, add_smul]
  abel

theorem Implements.comp (h : Implements a b c d U) (l : Implements e f g k V) :
    Implements (a*e+b*g) (a*f+b*k) (c*e+d*g) (c*f+d*k) (V.trans U) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · calc
      _ = (a*d-b*c)*(e*k-f*g) := by ring
      _ = 1 := by rw [h.det, l.det, one_mul]
  · rw [act_comp]
    exact h.preserves.comp l.preserves
  · intro z v
    rw [act_comp, Function.comp_apply, LinearIsometryEquiv.trans_apply, h.parity_map,
      l.parity_map, LinearIsometryEquiv.trans_apply]
  · intro v x p hv
    simpa only [row_comp, LinearIsometryEquiv.trans_apply] using h.graph (l.graph hv)

theorem half : Implements (-1) 0 0 (-1) (momentumRep.trans momentumRep) := by
  simpa using quarter.comp quarter

theorem Implements.neg (h : Implements a b c d U) :
    Implements (-a) (-b) (-c) (-d) (U.trans (momentumRep.trans momentumRep)) := by
  simpa using half.comp h

private theorem pos_upper (h : a*d-b*c=1) (hb : 0 < b) :
    ∃ U, Implements a b c d U := by
  have hc : d/b*a + -b⁻¹ = c := by
    field_simp
    linarith
  have hu := (triangular zero_lt_one (d/b)).comp (quarter.comp (triangular hb a))
  simp only [inv_one, zero_mul, one_mul, zero_add, add_zero, neg_mul, neg_zero,
    div_mul_cancel₀ _ hb.ne', hc] at hu
  exact ⟨_, hu⟩

private theorem zero_upper (h : a*d=1) (hd : 0 < d) (c : ℝ) :
    ∃ U, Implements a 0 c d U := by
  rw [show a = d⁻¹ by field_simp; exact h]
  exact ⟨_, triangular hd c⟩

/-- Construct an implementing unitary for every determinant-one real matrix.
The positive upper-right case is L(1,d/b) J L(b,a). -/
theorem implementation (h : a*d-b*c=1) : ∃ U, Implements a b c d U := by
  rcases lt_trichotomy 0 b with hb|hb|hb
  · exact pos_upper h hb
  · subst b
    simp only [zero_mul, sub_zero] at h
    rcases lt_trichotomy 0 d with hd|hd|hd
    · exact zero_upper h hd c
    · simp [← hd] at h
    · obtain ⟨U, hu⟩ := zero_upper (a := -a) (d := -d) (by rwa [neg_mul_neg])
        (neg_pos.mpr hd) (-c)
      exact ⟨_, by simpa using hu.neg⟩
  · obtain ⟨U, hu⟩ := pos_upper (a := -a) (b := -b) (c := -c) (d := -d)
      (by rwa [neg_mul_neg, neg_mul_neg]) (neg_pos.mpr hb)
    exact ⟨_, by simpa using hu.neg⟩










end JointEntropy.Symplectic
