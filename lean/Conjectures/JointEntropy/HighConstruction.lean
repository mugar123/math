import Conjectures.JointEntropy.HighBounds
import Conjectures.JointEntropy.HighPhysical

/-! Section 5's high-level construction before the scalar choice of E.
The threshold in t may depend on n. It is independent of the target
covariance subject to the displayed determinant condition. -/

open Real MeasureTheory InnerProductSpace
open Complex (I)
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace JointEntropy.High
open Quantum

open Cov Filter Topology

theorem eventual_measured {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ X Y C : ℝ,
      0 < X → C ≠ 0 → (internal n t)^2 < X*Y-C^2 →
      0 < jointLower n t → 0 < marginalLower n X Y C t →
      ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ) (g : Measured u w X Y C), Strict u w X Y C ∧
        jointLower n t ≤ wignerDeficit w ∧ marginalLower n X Y C t ≤ marginalDeficit w ∧
        EntropyIntegrable u.bornX ∧ EntropyIntegrable u.bornP ∧
        marginalLower n X Y C t ≤
          vacEntropy + u.measuredCorrection g.domain - entropy u.bornX - entropy u.bornP := by
  filter_upwards [Ioc_mem_nhdsGT (show 0 < T by norm_num [T]),
    high_positive (n := n) (by omega), entropy_high hn] with t ht hp hi
  intro X Y C hx hc hd hj hm
  obtain ⟨a,b,x,y,s⟩ := decompose hx hc (internal_pos n ht.1 ht.2) hd
  obtain ⟨u,g⟩ := family_measured hn ht.1 ht.2 s
  obtain ⟨iw,ix,ip,hw,hl⟩ := family_bounds hn ht.1 ht.2 hp hi s
  have hh := family_moments hn ht.1 ht.2 s
  refine ⟨u,family n a b t x y,g,
    ⟨g.toRealizes,family_pos ht.1 ht.2 hp a b x y,hh,iw,ix,ip,hj.trans_le hw,hm.trans_le hl⟩,
    hw,hl,?_,?_,?_⟩
  · rw [g.position]
    exact ix
  · rw [g.momentum]
    exact ip
  · rw [g.deficit_eq hh]
    exact hl

theorem eventual_construction {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ X Y C : ℝ,
      0 < X → C ≠ 0 → (internal n t)^2 < X*Y-C^2 →
      0 < jointLower n t → 0 < marginalLower n X Y C t →
      ∃ (u : Ensemble 3) (w : ℝ × ℝ → ℝ), Strict u w X Y C ∧
        jointLower n t ≤ wignerDeficit w ∧ marginalLower n X Y C t ≤ marginalDeficit w := by
  filter_upwards [eventual_measured hn] with t ht
  intro X Y C hx hc hd hj hm
  obtain ⟨u,w,_,hs,hw,hl,_⟩ := ht X Y C hx hc hd hj hm
  exact ⟨u,w,hs,hw,hl⟩

end JointEntropy.High
