import Conjectures.JointEntropy.MixedSaturationGraph
import Conjectures.JointEntropy.MixedWignerKernel
import Conjectures.JointEntropy.PathBalanceLaw

/-!
The generators act by conjugation on the displaced parity operators on all
of L². The Fourier identities pass from Schwartz space to L² by density.
-/

open Real MeasureTheory InnerProductSpace Filter Topology
open Complex (I)
open scoped InnerProductSpace SchwartzMap ENNReal
noncomputable section
namespace JointEntropy.Symplectic
open Quantum Quantum.Mixed Cov JointEntropy.Path

private theorem extend {F G : H → H} (hF : Continuous F) (hG : Continuous G)
    (h : ∀ s : S, F (s.toLp 2) = G (s.toLp 2)) (f : H) : F f = G f := by
  have hh (n : ℕ) := h (Fock.projSchwartz n f)
  simp only [Fock.projSchwartz_ket] at hh
  exact tendsto_nhds_unique ((hF.tendsto f).comp (Fock.proj_tendsto f))
    (((hG.tendsto f).comp (Fock.proj_tendsto f)).congr (fun n => (hh n).symm))

theorem fourier_twice (f : H) : momentumRep (momentumRep f) = reflection f := by
  refine extend (F := fun u => momentumRep (momentumRep u)) (G := reflection)
    (momentumRep.continuous.comp momentumRep.continuous) reflection.continuous ?_ f
  intro s
  rw [← physical_toLp, ← physical_toLp]
  apply Lp.ext
  filter_upwards [(Path.physical (Path.physical s)).coeFn_toLp 2 volume,
    reflection_ae (s.toLp 2),
    (Measure.measurePreserving_neg volume).quasiMeasurePreserving.ae_eq_comp
      (s.coeFn_toLp 2 volume)] with x hx hr hs
  rw [hx, Balance.physical_twice, hr]
  exact hs.symm

theorem fourier_displacement (q p : ℝ) (f : H) :
    momentumRep (displacement q p f) =
      Complex.exp (I*p*q) • displacement p (-q) (momentumRep f) := by
  refine extend (F := fun u => momentumRep (displacement q p u))
    (G := fun u => Complex.exp (I*p*q) • displacement p (-q) (momentumRep u))
    (momentumRep.continuous.comp (displacement q p).continuous)
    (by fun_prop) ?_ f
  intro s
  have hs : Path.physical (displace q p s) =
      Complex.exp (I*p*q) • displace p (-q) (Path.physical s) := by
    ext x
    rw [Balance.physical_displace, smul_apply, smul_eq_mul, displace_apply,
      ← mul_assoc, ← Complex.exp_add]
    push_cast
    ring_nf
  have ht := congrArg (SchwartzMap.toLpCLM ℂ ℂ 2 volume) hs
  rw [map_smul, SchwartzMap.toLpCLM_apply, SchwartzMap.toLpCLM_apply, physical_toLp,
    displace_toLp, displace_toLp, physical_toLp] at ht
  exact ht

theorem fourier_parity (x p : ℝ) (f : H) :
    parity (p,-x) (momentumRep f) = momentumRep (parity (x,p) f) := by
  obtain ⟨g, rfl⟩ := (displacement x p).surjective f
  rw [fourier_displacement, map_smul, parity_def, parity_def]
  simp only [LinearIsometryEquiv.symm_apply_apply, fourier_displacement, ← fourier_twice]

theorem triangular_parity {a : ℝ} (ha : 0 < a) (b x p : ℝ) (f : H) :
    parity (a⁻¹*x,b*x+a*p) (triangularUnitary ha b f) =
      triangularUnitary ha b (parity (x,p) f) := by
  apply Lp.ext
  filter_upwards [parity_ae (a⁻¹*x) (b*x+a*p) (triangularUnitary ha b f),
    triangularUnitary_ae ha b (parity (x,p) f),
    (Measure.measurePreserving_sub_left volume (2*(a⁻¹*x))).quasiMeasurePreserving.ae_eq_comp
      (triangularUnitary_ae ha b f),
    (dilation_quasi ha).ae_eq_comp (parity_ae x p f)] with t ht hu hv hw
  dsimp only [Function.comp_apply] at hv hw
  rw [ht, hu, hv, triangularAction, triangularAction, hw,
    show a * (2*(a⁻¹*x)-t) = 2*x-a*t by field_simp]
  unfold phase
  rw [← mul_assoc, mul_left_comm _ (↑(√a):ℂ), ← mul_assoc _ _ (f _),
    mul_assoc (↑(√a):ℂ) _ (Complex.exp _), ← Complex.exp_add, ← Complex.exp_add]
  congr 3
  have ha' := Complex.ofReal_ne_zero.mpr ha.ne'
  push_cast
  field_simp
  ring

theorem displacement_parity (q k x p : ℝ) (f : H) :
    parity (x+q,p+k) (displacement q k f) = displacement q k (parity (x,p) f) := by
  apply Lp.ext
  filter_upwards [parity_ae (x+q) (p+k) (displacement q k f),
    displacement_apply q k (parity (x,p) f),
    (Measure.measurePreserving_sub_left volume (2*(x+q))).quasiMeasurePreserving.ae_eq_comp
      (displacement_apply q k f),
    (measurePreserving_sub_right volume q).quasiMeasurePreserving.ae_eq_comp
      (parity_ae x p f)] with t ht hu hv hw
  dsimp only [Function.comp_apply] at hv hw
  rw [ht, hu, hv, hw, show 2*(x+q)-t-q = 2*x-(t-q) by ring,
    ← mul_assoc _ _ (f _), ← mul_assoc _ _ (f _), ← Complex.exp_add, ← Complex.exp_add]
  push_cast
  ring_nf

private theorem fourier_graph_core (f : S) :
    Fock.Quadratures (momentumRep (f.toLp 2)) (momentumRep (Fock.P (f.toLp 2)))
      (-momentumRep (Fock.X (f.toLp 2))) := by
  have hg := (Fock.wave_forms (Fock.asWave_domain (Path.physical f))).finiteEnergy
  rw [Fock.asWave_ket] at hg
  have h := hg.graph
  have hn (s : S) : (-s).toLp 2 volume = -s.toLp 2 volume :=
    map_neg (SchwartzMap.toLpCLM ℂ ℂ 2 volume) s
  rw [← X_toLp, ← P_toLp, X_physical, P_physical, hn, physical_toLp,
    physical_toLp, physical_toLp, P_toLp, X_toLp] at h
  exact h

theorem fourier_graph {f x p : H} (h : Fock.Quadratures f x p) :
    Fock.Quadratures (momentumRep f) (momentumRep p) (-momentumRep x) := by
  have hg (n : ℕ) := fourier_graph_core (Fock.projSchwartz n f)
  simp only [Fock.projSchwartz_ket, (Fock.eval_proj _ _).1, (Fock.eval_proj _ _).2] at hg
  obtain ⟨hx, hp⟩ := h.proj_tendsto
  exact Fock.Quadratures.closed hg ((momentumRep.continuous.tendsto _).comp (Fock.proj_tendsto f))
    ((momentumRep.continuous.tendsto _).comp hp) ((momentumRep.continuous.tendsto _).comp hx).neg








end JointEntropy.Symplectic
