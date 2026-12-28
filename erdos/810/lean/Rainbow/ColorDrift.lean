module

public import Rainbow.Potential

@[expose] public section
namespace Rainbow
open Finset
open scoped Classical
noncomputable section

/-! The drift of the previous weights uses the *difference* between two
projections of the colour indicators. Its cost is measured by the drop
in the logarithmic potential. -/

variable {X Z : Type} [Fintype X]

namespace Table

variable (T : Table X Z) (P : Rows X) (K : ℕ)

lemma incident_sum (I : Finset X) (z : Z) :
    ∑ x ∈ I, T.incident K x z = ((T.sites I K z).card : ℝ) := by
  simp only [incident, sites, ← sum_filter, sum_const, nsmul_eq_mul, mul_one]

lemma incident_avg (x : X) (z : Z) :
    P.avg (T.incident K) x z =
    ((T.sites (P.part (P.lab x)) K z).card : ℝ) / (P.part (P.lab x)).card := by
  unfold Rows.avg Rows.mean
  rw [incident_sum]

lemma W_nonneg (z : Z) (x y : X) : 0 ≤ T.W P K z x y := by
  refine mul_nonneg (T.mult_nonneg _ _ _ _) ?_
  unfold factor
  split <;> positivity

lemma W_mass (i : Fin P.k) (z : Z) :
    ∑ x ∈ P.part i, ∑ y, T.W P K z x y = ((T.sites (P.part i) K z).card : ℝ) := by
  have he := T.atom_flat (P.part i) K z (fun _ _ => 1) (fun _ _ _ _ _ => rfl)
  simp only [one_mul, sum_const, nsmul_eq_mul, mul_one] at he
  refine Eq.trans ?_ he
  exact sum_congr rfl fun x hx => by simp only [W, P.mem_part.mp hx]

def capFactor (t : ℝ) (x : X) (z : Z) (a : ℝ) : ℝ :=
  if t ≤ P.avg (T.incident K) x z then a / ((T.sites (P.part (P.lab x)) K z).card:ℝ)
  else 0

def capped (t : ℝ) (F : Mat X Z) (z : Z) : Mat X X :=
  fun x y => T.mult (P.part (P.lab x)) K z y * T.capFactor P K t x z (F x z)

lemma capped_eq (t : ℝ) (z : Z) (x y : X) :
    T.capped P K t (T.incident K) z x y =
      if t ≤ P.avg (T.incident K) x z then T.W P K z x y else 0 := by
  unfold capped capFactor W atom factor incident
  by_cases h : (T.kept K x z).Nonempty <;>
    simp only [mem_sites, P.mem_part.mpr (rfl : P.lab x = P.lab x), true_and, h] <;>
    split <;> simp_all

lemma capped_project {Q : Rows X} (g : P.Finer Q) (t : ℝ) (z : Z) :
    Q.avg (T.capped P K t (T.incident K) z) =
      T.capped P K t (Q.avg (T.incident K)) z := by
  funext x y
  let I := P.part (P.lab x)
  let J := Q.part (Q.lab x)
  have he : (∑ u ∈ J, T.capped P K t (T.incident K) z u y) =
      ∑ u ∈ J, T.mult I K z y * T.capFactor P K t x z (T.incident K u z) := by
    refine sum_congr rfl fun u hu => ?_
    have hl := g (Q.mem_part.mp hu)
    simp only [capped, capFactor, hl, I, P.flat_avg (T.incident K) hl z]
  change (∑ u ∈ J, T.capped P K t (T.incident K) z u y) / J.card =
    T.mult I K z y * T.capFactor P K t x z ((∑ u ∈ J, T.incident K u z) / J.card)
  rw [he, ← mul_sum]
  unfold capFactor
  by_cases hb : t ≤ P.avg (T.incident K) x z
  · simp only [ite_eq_left hb, sum_quot]
    ring
  · simp [hb]

lemma capFactor_estimate {t : ℝ} (ht : 0 < t) (x : X) (z : Z) (a : ℝ) :
    ((P.part (P.lab x)).card:ℝ) * ((T.sites (P.part (P.lab x)) K z).card:ℝ) *
      (T.capFactor P K t x z a)^2 ≤ 2*(a^2/(P.avg (T.incident K) x z+t)) := by
  let I := P.part (P.lab x)
  let N := (I.card:ℝ)
  let m := ((T.sites I K z).card:ℝ)
  have hn : 0 < N := by
    unfold N
    exact_mod_cast card_pos.mpr (show I.Nonempty from ⟨x,P.mem_part.mpr rfl⟩)
  have h0 : 0 ≤ m := Nat.cast_nonneg _
  unfold capFactor
  rw [incident_avg]
  change N*m*(if t ≤ m/N then a/m else 0)^2 ≤ 2*(a^2/(m/N+t))
  split
  · rename_i h
    have hm : 0 < m := (lt_div_iff₀ hn).mp (ht.trans_le h) |>.trans_eq' (zero_mul _)
    calc
      _ = a^2/(m/N) := by field_simp
      _ ≤ _ := by
        rw [← mul_div_assoc]
        apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
        linarith only [mul_le_mul_of_nonneg_left h (_root_.sq_nonneg a)]
  · simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, mul_zero]
    positivity

variable [Fintype Z]

lemma capped_row {t : ℝ} (ht : 0 < t) (F : Mat X Z) (x : X) :
    ∑ y, (bundle (T.capped P K t F) x y)^2 ≤
        2*∑ z, (F x z)^2/(P.avg (T.incident K) x z+t) := by
  let I := P.part (P.lab x)
  let f := fun z => T.capFactor P K t x z (F x z)
  calc
    _ ≤ ∑ y, (I.card : ℝ) * ∑ z, T.mult I K z y * f z ^ 2 := by
      refine sum_le_sum fun y _ => ?_
      exact (weighted_cs (fun z => T.mult I K z y) f
        (fun z => T.mult_nonneg I K z y)).trans
        (mul_le_mul_of_nonneg_right (T.mult_palette I K y) (sum_nonneg fun z _ =>
          mul_nonneg (T.mult_nonneg I K z y) (_root_.sq_nonneg _)))
    _ ≤ _ := by
      rw [← mul_sum, sum_comm, mul_sum, mul_sum]
      refine sum_le_sum fun z _ => ?_
      rw [← sum_mul, mult_sum, ← mul_assoc]
      exact T.capFactor_estimate P K ht x z (F x z)

lemma capped_change {t : ℝ} (ht : 0 < t) (ht' : t ≤ 1) [Nonempty X]
    {Q : Rows X} (g : P.Finer Q) :
    sq (bundle (T.capped P K t (Q.avg (T.incident K)-P.avg (T.incident K)))) ≤
      16*(logPotential (T.incident K) P t-logPotential (T.incident K) Q t) *
        (Fintype.card X:ℝ)^2 := by
  simp only [sq, dot, ← pow_two]
  refine le_trans (sum_le_sum (s := univ) (fun x _ => T.capped_row P K ht _ x)) ?_
  simp only [← mul_sum, Pi.sub_apply]
  linarith only [logPotential_drop (T.incident_range K) g ht ht']

lemma capped_pair {Q : Rows X} (g : P.Finer Q) (t : ℝ) :
    dot (Q.avg T.A - P.avg T.A) (bundle (T.capped P K t (T.incident K))) =
    dot (Q.avg T.A - P.avg T.A)
      (bundle (T.capped P K t (Q.avg (T.incident K)-P.avg (T.incident K)))) := by
  let F := Q.avg T.A - P.avg T.A
  have hf : Q.Flat F := by
    intro x u hu y
    simp only [F, Pi.sub_apply, Q.flat_avg T.A hu y, P.flat_avg T.A (g hu) y]
  rw [dot_bundle, dot_bundle]
  refine sum_congr rfl fun z _ => ?_
  let H := T.capped P K t (T.incident K) z
  have he : T.capped P K t (Q.avg (T.incident K)-P.avg (T.incident K)) z =
      Q.avg H - P.avg H := by
    unfold H
    rw [T.capped_project P K g, T.capped_project P K P.finer_refl]
    funext x y
    simp only [capped, capFactor, Pi.sub_apply]
    split <;> ring
  change dot F H = _
  rw [he, dot_comm F H, dot_comm F (Q.avg H-P.avg H), dot_sub (Q.avg H) (P.avg H), Rows.dot_avg H hf]
  have hz : dot (P.avg H) F = 0 := by
    unfold F
    rw [dot_comm, dot_sub, Rows.dot_avg T.A (Rows.flat_finer (P.flat_avg H) g),
      Rows.dot_avg T.A (P.flat_avg H), sub_self]
  rw [hz, sub_zero]

omit [Fintype Z] in
lemma caught_mass {t : ℝ} (ht : 0 < t) (Q : Rows X) (z : Z) :
    dot (Q.avg T.A - P.avg T.A) (T.capped P K t (T.incident K) z) ≤
      dot (Q.avg T.A - P.avg T.A) (T.W P K z) + t * Fintype.card X := by
  let F := Q.avg T.A - P.avg T.A
  let H := T.capped P K t (T.incident K) z
  let W := T.W P K z
  have he (i : Fin P.k) : (∑ x ∈ P.part i, ∑ y, F x y * H x y) ≤
      (∑ x ∈ P.part i, ∑ y, F x y * W x y) + t*(P.part i).card := by
    by_cases h : t ≤ ((T.sites (P.part i) K z).card:ℝ) / (P.part i).card
    · refine le_add_of_le_of_nonneg ?_ (by positivity)
      apply le_of_eq
      refine sum_congr rfl fun x hx => sum_congr rfl fun y _ => ?_
      simp only [H,W,capped_eq,incident_avg,P.mem_part.mp hx,ite_eq_left h]
    · have hmass : ∑ x ∈ P.part i, ∑ y, W x y ≤ t*(P.part i).card := by
        unfold W
        rw [W_mass]
        by_cases hp : (P.part i).Nonempty
        · have hi : 0 < ((P.part i).card:ℝ) := by exact_mod_cast card_pos.mpr hp
          exact ((div_lt_iff₀ hi).mp (lt_of_not_ge h)).le
        · simp [not_nonempty_iff_eq_empty.mp hp, sites]
      refine le_trans ?_ (add_le_add le_rfl hmass)
      rw [← sum_add_distrib]
      refine sum_le_sum fun x hx => ?_
      rw [← sum_add_distrib]
      refine sum_le_sum fun y _ => ?_
      have hw : 0 ≤ W x y := T.W_nonneg P K z x y
      have ha : ∀ i j, T.A i j ∈ Set.Icc (0:ℝ) 1 :=
        fun i j => ⟨T.A_nonneg i j, T.A_le i j⟩
      have hl : -1 ≤ F x y := sub_le_iff_le_add'.mp (by
        linarith [(Q.avg_range ha x y).1,(P.avg_range ha x y).2])
      have hz : H x y = 0 := by
        simp only [H,capped_eq,incident_avg,P.mem_part.mp hx,ite_eq_right h]
      rw [hz,mul_zero]
      linarith only [mul_le_mul_of_nonneg_right hl hw]
  have hs := sum_le_sum (s := univ) (fun i _ => he i)
  rw [P.sum_parts, sum_add_distrib, P.sum_parts, ← mul_sum, P.sum_cards] at hs
  exact hs

variable [Nonempty X]

def colorPotential (C : ℕ) : ℝ := logPotential (T.incident K) P (smoothing C K)

lemma potential_bounds {C : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X) :
    0 ≤ T.colorPotential P K C ∧
    T.colorPotential P K C ≤ C*(1+Real.log (1+8*(K:ℝ))) :=
  ⟨logPotential_nonneg (T.incident_range K) P (smoothing_range hC hK).1,
   logPotential_le hC hK pal (T.incident_range K) (T.incident_total K) P⟩

lemma potential_mono {C : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K) {Q : Rows X} (g : P.Finer Q) :
    T.colorPotential Q K C ≤ T.colorPotential P K C := by
  obtain ⟨ht, ht'⟩ := smoothing_range hC hK
  have hb := le_trans (sq_nonneg _) (T.capped_change P K ht ht' g)
  apply sub_nonneg.mp
  apply nonneg_of_mul_nonneg_right _ (by positivity : 0 < (8:ℝ))
  have hz := nonneg_of_mul_nonneg_left hb (by positivity)
  unfold colorPotential
  linarith

lemma color_drift {C : ℕ} (hC : 1 ≤ C) (hK : 1 ≤ K)
    (pal : Fintype.card Z ≤ C * Fintype.card X)
    (hh : 1/(K:ℝ) ≤ energyGap T.A P)
    {Q : Rows X} (g : P.Finer Q)
    (small : (energyGap T.A Q-energyGap T.A P) *
      (T.colorPotential P K C-T.colorPotential Q K C) < energyGap T.A P ^ 2 / 1024) :
    -(energyGap T.A P * (Fintype.card X : ℝ)^2 / 4) ≤
      dot (Q.avg T.A - P.avg T.A) (bundle (T.W P K)) := by
  let n := (Fintype.card X : ℝ)
  let t := smoothing C K
  let h := energyGap T.A P
  let F := Q.avg T.A - P.avg T.A
  let G := bundle (T.capped P K t (T.incident K))
  let D := bundle (T.capped P K t (Q.avg (T.incident K)-P.avg (T.incident K)))
  have hn : 0 < n := by unfold n; positivity
  have hp : 0 < h := lt_of_lt_of_le (by positivity) hh
  obtain ⟨ht, ht'⟩ := smoothing_range hC hK
  have hb : (dot F G)^2 ≤ (h*n^2/8)^2 := by
    have he : dot F G = dot F D := T.capped_pair P K g t
    rw [he]
    have hm := (dot_sq_le F D).trans
      (mul_le_mul_of_nonneg_left (T.capped_change P K ht ht' g) (sq_nonneg F))
    unfold F at hm
    rw [← gap_sub T.A g] at hm
    refine hm.trans ?_
    unfold n h
    unfold colorPotential at small
    linarith only [mul_le_mul_of_nonneg_right small.le (by positivity :
      0 ≤ (Fintype.card X:ℝ)^4)]
  have hl : -(h*n^2/8) ≤ dot F G := (abs_le.mp (le_of_sq_le_sq (by rw [sq_abs]; exact hb)
    (by positivity : 0 ≤ h*n^2/8))).1
  have hs : dot F G ≤ dot F (bundle (T.W P K)) + (Fintype.card Z:ℝ)*(t*n) := by
    have ha := sum_le_sum (s := univ) (fun z _ => T.caught_mass P K ht Q z)
    rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul] at ha
    unfold G
    rw [dot_bundle,dot_bundle]
    exact ha
  have hpal : (Fintype.card Z : ℝ) ≤ C*n := by unfold n; exact_mod_cast pal
  have hu : (Fintype.card Z:ℝ)*(t*n) ≤ h*n^2/8 := by
    calc
      _ ≤ C*n*(t*n) := mul_le_mul_of_nonneg_right hpal (mul_pos ht hn).le
      _ = 1/(K:ℝ)*n^2/8 := by
        unfold t smoothing
        field_simp
      _ ≤ _ := by gcongr
  change -(h*n^2/4) ≤ dot F (bundle (T.W P K))
  linarith only [hs,hl,hu]

end Table

end
end Rainbow

end
