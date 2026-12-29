import Conjectures.JointEntropy.PathGaussianEnsemble
import Conjectures.JointEntropy.MixedUncertainty
import Conjectures.JointEntropy.MixedEntropy

/-! Quadratic forms for finite Schwartz ensembles. We identify the five
first and second moments with the corresponding measured and operator
quantities before applying a change of coordinates. -/

open Real MeasureTheory InnerProductSpace
open scoped SchwartzMap InnerProductSpace ComplexConjugate
noncomputable section
namespace JointEntropy.Path.Balance
open Quantum Quantum.Mixed

variable {n : ℕ}

def waves (f : Fin n → S) : Ensemble n := fun i => Fock.asWave (f i)

theorem domain (f : Fin n → S) (i : Fin n) : (waves f i).InDomain :=
  Fock.asWave_domain _

theorem waves_eq {u : Ensemble n} {f : Fin n → S} (h : ∀ i, (u i).ψ = ⇑(f i)) :
    waves f = u := by
  have e : ∀ a b : Wave, a.ψ = b.ψ → a = b := by
    rintro ⟨_,_,_⟩ ⟨_,_,_⟩ rfl
    rfl
  exact funext fun i => e _ _ (h i).symm

/-- Real inner product on a family of complex amplitudes. -/
def form (f g : Fin n → S) : ℝ :=
  ∑ i, (⟪(f i).toLp 2, (g i).toLp 2⟫_ℂ).re

theorem form_self (f : Fin n → S) :
    form f f = ∑ i, ‖(f i).toLp 2‖^2 := by
  exact Finset.sum_congr rfl fun _ _ => inner_self_eq_norm_sq (𝕜 := ℂ) _

theorem form_comm (f g : Fin n → S) : form f g = form g f := by
  exact Finset.sum_congr rfl fun _ _ => inner_re_symm (𝕜 := ℂ) _ _

theorem form_add_right (f g h : Fin n → S) :
    form f (g + h) = form f g + form f h := by
  have add (a b : S) : (a+b).toLp 2 volume = a.toLp 2 volume + b.toLp 2 volume :=
    map_add (SchwartzMap.toLpCLM ℂ ℂ 2 volume) a b
  simp only [form, Pi.add_apply, add, inner_add_right, Complex.add_re, Finset.sum_add_distrib]

theorem form_smul_right (r : ℝ) (f g : Fin n → S) :
    form f ((r:ℂ) • g) = r * form f g := by
  have mul (a : S) : ((r:ℂ) • a).toLp 2 volume = (r:ℂ) • a.toLp 2 volume :=
    map_smul (SchwartzMap.toLpCLM ℂ ℂ 2 volume) (r:ℂ) a
  simp only [form, Pi.smul_apply, mul, inner_smul_right, Complex.re_ofReal_mul, Finset.mul_sum]

theorem form_add_left (f g h : Fin n → S) :
    form (f + g) h = form f h + form g h := by
  rw [form_comm, form_add_right, form_comm h f, form_comm h g]

theorem form_smul_left (r : ℝ) (f g : Fin n → S) :
    form ((r:ℂ) • f) g = r * form f g := by
  rw [form_comm, form_smul_right, form_comm g f]

theorem form_neg_right (f g : Fin n → S) : form f (-g) = -form f g := by
  simpa using form_smul_right (-1) f g

theorem form_neg_left (f g : Fin n → S) : form (-f) g = -form f g := by
  rw [form_comm, form_neg_right, form_comm g f]

theorem density_iff (f : Fin n → S) : IsDensity (waves f).op ↔ form f f = 1 := by
  rw [form_self]
  constructor
  · intro hd
    have h := (hasSum_fintype _).unique ((waves f).isExpansion hd).mass
    simpa only [waves, Fock.asWave_ket] using h
  · intro hm
    apply Ensemble.isDensity
    simp only [Ensemble.tr, waves, Fock.asWave_ket, inner_self_eq_norm_sq_to_K,
      RCLike.ofReal_eq_complex_ofReal, ← Complex.ofReal_pow, ← Complex.ofReal_sum,
      hm, Complex.ofReal_one]

variable {f : Fin n → S}

/-- Quadrature means and uncentered second moments. -/
theorem measured_forms (hd : IsDensity (waves f).op) :
    raw (waves f).bornX 1 = form f (X ∘ f) ∧
    raw (waves f).bornP 1 = form f (P ∘ f) ∧
    raw (waves f).bornX 2 = form (X ∘ f) (X ∘ f) ∧
    raw (waves f).bornP 2 = form (P ∘ f) (P ∘ f) ∧
    (waves f).symMoment (domain f) = form (X ∘ f) (P ∘ f) := by
  have he := (waves f).hasEnergy hd (domain f)
  have ex := (waves f).isExpansion hd
  have hx := ex.measured_moments he .position position_diagonal
  have hp := ex.measured_moments he .momentum momentum_diagonal
  have rawEq {g h : ℝ → ℝ} (hgh : g =ᵐ[volume] h) (k : ℕ) : raw h k = raw g k :=
    integral_congr_ae (hgh.symm.mul Filter.EventuallyEq.rfl)
  rw [rawEq (waves f).measured_position 1, rawEq (waves f).measured_position 2,
    rawEq ((waves f).measured_momentum (domain f)) 1,
    rawEq ((waves f).measured_momentum (domain f)) 2, hx.1.2, hp.1.2, hx.2.2, hp.2.2,
    ← ((waves f).moment_eq_forms hd he (domain f)).2.2]
  have h {A B : H → H} (ha : Fock.Factor A) (hb : Fock.Factor B) :
      (moment (waves f).op A B).re =
        ∑ i, (⟪A ((f i).toLp 2), B ((f i).toLp 2)⟫_ℂ).re := by
    rw [(waves f).moment_eq_sum hd he ha hb, Complex.re_sum]
    simp only [waves, Fock.asWave_ket]
  simp only [Mixed.mean, form, Function.comp_apply, X_toLp, P_toLp]
  exact ⟨h .identity .position, h .identity .momentum, h .position .position,
    h .momentum .momentum, h .position .momentum⟩

/-- Convenient form of the measured covariance entries. -/
theorem centered_forms (hd : IsDensity (waves f).op) :
    (waves f).vx = form (X ∘ f) (X ∘ f) - form f (X ∘ f)^2 ∧
    (waves f).vp = form (P ∘ f) (P ∘ f) - form f (P ∘ f)^2 ∧
    (waves f).cxp (domain f) = form (X ∘ f) (P ∘ f) -
      form f (X ∘ f) * form f (P ∘ f) := by
  obtain ⟨hx, hp, hxx, hpp, hxp⟩ := measured_forms hd
  simp only [Ensemble.vx, Ensemble.vp, Ensemble.cxp, hx, hp, hxx, hpp, hxp, and_self]





end JointEntropy.Path.Balance
