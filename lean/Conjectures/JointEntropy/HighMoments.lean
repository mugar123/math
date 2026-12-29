import Conjectures.JointEntropy.HighRadial
import Conjectures.JointEntropy.CovMoments

/-! Exact high-level and coherent-state moments. Fourier inversion and
the normalized Hermite vectors give the diagonal mass. The Laguerre
recurrence then evaluates the radial first moment. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

def density (n : ℕ) (z : ℝ × ℝ) := gauss z * diag n (2*R z)

theorem density_wigner (n : ℕ) (x p : ℝ) :
    Ensemble.wigner (fun _ : Fin 1 => level n) x p = ↑(density n (x,p)) := by
  rw [Ensemble.wigner]
  simp only [Ensemble.kernel,Fin.sum_univ_one]
  exact dyad_diag n x p

theorem density_mass (n : ℕ) : HasMoment (density n) 1 := by
  let u : Ensemble 1 := fun _ => level n
  have ht : u.tr = 1 := by simp only [Ensemble.tr,u,Fin.sum_univ_one,level_norm]
  have hi : Integrable (density n) := (diag_poly n).integral
  refine ⟨hi,?_⟩
  apply Complex.ofReal_injective
  rw [Complex.ofReal_one,← ht,Ensemble.trace_integral,← integral_complex_ofReal]
  rw [Measure.volume_eq_prod] at hi ⊢
  erw [integral_prod _ (hi.ofReal (𝕜 := ℂ))]
  apply integral_congr_ae
  filter_upwards [hi.prod_right_ae] with x hx
  have hw (p : ℝ) : u.wigner x p = ↑(density n (x,p)) := density_wigner n x p
  have hi' : Integrable (u.wigner x) :=
    (hx.ofReal (𝕜 := ℂ)).congr (ae_of_all _ fun p => (hw p).symm)
  rw [Ensemble.kernel_self,← Ensemble.position_marginal _ x hi']
  exact integral_congr_ae (ae_of_all _ fun p => (hw p).symm)

theorem density_radius (n : ℕ) :
    HasMoment (fun z => density n z * R z) (2*n+1) := by
  cases n with
  | zero =>
    simpa [density,R] using (gauss_radius_pow 1)
  | succ n =>
    have he := ((((density_mass (n+2)).const_mul (n+2:ℝ)).add
      ((density_mass (n+1)).const_mul (2*n+3:ℝ))).add
      ((density_mass n).const_mul (n+1:ℝ))).const_mul (1/2)
    rw [show (1/2:ℝ)*(((n+2:ℝ)*1+(2*n+3:ℝ)*1)+(n+1:ℝ)*1) = 2*↑(n+1)+1
      by push_cast; ring] at he
    refine he.congr ?_
    intro z
    unfold density
    linear_combination gauss z / 2 * diag_succ n (2*R z)

theorem density_moments (n : ℕ) :
    Cov.Moments (density n) 0 0 (1/2+n) (1/2+n) 0 := by
  obtain ⟨x,p,xx,pp,xp⟩ := (diag_poly n).cartesian (density_radius n)
  rw [show (2*n+1:ℝ)/2 = 1/2+n by ring] at xx pp
  exact ⟨density_mass n,x,p,xx,pp,xp⟩

private theorem combine {n : ℕ} (t : ℝ) {a b : ℝ} {f : ℝ × ℝ → ℝ}
    (h₀ : HasMoment (fun z => density 0 z * f z) a)
    (h₁ : HasMoment (fun z => density n z * f z) b)
    (h₂ : HasMoment (fun z => gauss z * interference n z * f z) 0) :
    HasMoment (fun z => highW n t z * f z) ((1-t)*a+t*b) := by
  have he := ((h₀.const_mul (1-t)).add (h₁.const_mul t)).add
    (h₂.const_mul (2*√(7*t/8)))
  rw [mul_zero,add_zero] at he
  refine he.congr ?_
  intro z
  simp only [density,diag_zero,highW,highZ,radial,R]
  ring

theorem high_moments {n : ℕ} (hn : 3 ≤ n) (t : ℝ) :
    Cov.Moments (highW n t) 0 0 (1/2+n*t) (1/2+n*t) 0 := by
  have h₀ := density_moments 0
  have h₁ := density_moments n
  have hm := combine (n := n) t (f := fun _ => 1) (a := 1) (b := 1)
    (by simpa using h₀.mass) (by simpa using h₁.mass)
    (by simpa using interference_moment (n := n) (i := 0) (j := 0) (by omega))
  have hv : (1-t)*(1/2+(↑(0:ℕ):ℝ))+t*(1/2+n) = 1/2+n*t := by push_cast; ring
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · simpa only [mul_one,sub_add_cancel] using hm
  · simpa using combine t h₀.pos h₁.pos
      (by simpa using interference_moment (n := n) (i := 1) (j := 0) (by omega))
  · simpa using combine t h₀.mom h₁.mom
      (by simpa using interference_moment (n := n) (i := 0) (j := 1) (by omega))
  · simpa only [hv] using combine t h₀.xx h₁.xx
      (by simpa using interference_moment (n := n) (i := 2) (j := 0) (by omega))
  · simpa only [hv] using combine t h₀.pp h₁.pp
      (by simpa using interference_moment (n := n) (i := 0) (j := 2) (by omega))
  · simpa using combine t h₀.xp h₁.xp
      (by simpa using interference_moment (n := n) (i := 1) (j := 1) (by omega))

theorem high_energy {n : ℕ} (hn : 3 ≤ n) (t : ℝ) :
    HasMoment (fun z => highW n t z * ((R z-1)/2)) (n*t) := by
  have he := (high_moments hn t).energy
  rw [show (1/2+n*t+(1/2+n*t)-1)/2 = n*t by ring] at he
  exact he

end JointEntropy.High
