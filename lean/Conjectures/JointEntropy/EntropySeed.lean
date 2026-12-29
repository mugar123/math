import Conjectures.JointEntropy.EntropyVacuum
import Conjectures.JointEntropy.GaussMoments

/-! The two joint entropy bounds before the rare displacement. -/

open Real MeasureTheory

namespace JointEntropy
noncomputable section

theorem entropy_gauss : EntropyIntegrable gauss ∧ entropy gauss = log π + 1 :=
  cross_gauss ⟨gauss_integrable, gauss_integral⟩ gauss_radius

/-- All integrals in the cubic bound are evaluated with respect to Lebesgue measure. -/
theorem entropy_seed {t : ℝ} (ht : 0 < t) (h : t ≤ T) :
    EntropyIntegrable (seedW t) ∧ seedBound t ≤ log π + 1 - entropy (seedW t) := by
  have hr : HasMoment (fun z => seedW t z * (z.1^2 + z.2^2)) (1 + 6*t) := by
    refine (gauss_radius.add (seedZ_radius t)).congr ?_
    intro z
    unfold seedW
    ring
  have hc := cross_gauss (seedW_mass t) hr
  have h1 := seedZ_first t
  have h2 := seedZ_second ht.le
  have h3 := seedZ_third ht.le
  have he := entropy_cubic gauss_pos (seedZ_pos ht h) (seedW_mass t).1 hc.1 h1.1 h2.1 h3.1
  refine ⟨he.1, ?_⟩
  have hb : entropy (seedW t) ≤ log π + (1 + 6*t) - 0 -
      ((14*t + 244*t^2) / 2 - (2604*t^2 + 173392*t^3) / 6) := by
    rw [← hc.2, ← h1.2, ← h2.2, ← h3.2]
    exact he.2
  unfold seedBound
  linarith only [hb]

end
end JointEntropy
