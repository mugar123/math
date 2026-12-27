import MomentLaw
import MomentPrimes

/-!
# Erdős 688 · Una barrera exacta para los argumentos de segundo orden

Los índices de una posición hipotética forman un subconjunto aleatorio de I.
Fijamos todas sus probabilidades de inclusión individuales y por parejas.
Buscamos una ley sin masa en el conjunto vacío, sin exigir que las posiciones
provengan de clases de congruencias en un intervalo.
-/

namespace Erdos688.Moment
open Finset

/-- Pesos no negativos sin masa en el vacío, con los dos primeros momentos dados.
    La normalización se impone por separado. -/
structure Profile (I : Finset ℕ) (w : ℕ → ℝ) (F : Finset ℕ → ℝ) : Prop where
  nonneg : ∀ S ∈ I.powerset, 0 ≤ F S
  empty : F ∅ = 0
  single : ∀ i ∈ I, (∑ S ∈ I.powerset with i ∈ S, F S) = w i
  pair : ∀ i ∈ I, ∀ j ∈ I, i ≠ j →
    (∑ S ∈ I.powerset with i ∈ S ∧ j ∈ S, F S) = w i * w j

def Possible (I : Finset ℕ) (w : ℕ → ℝ) : Prop :=
  ∃ F, Profile I w F ∧ (∑ S ∈ I.powerset, F S) = 1

/-- En los puntos sin i, los demás índices tienen que alcanzar probabilidad uno. -/
theorem necessary {I : Finset ℕ} {w : ℕ → ℝ} {i : ℕ} (hi : i ∈ I)
    (hlt : w i < 1) (h : Possible I w) :
    1 + w i ≤ ∑ j ∈ I, w j := by
  obtain ⟨F,hF,h1⟩ := h
  let T := I.powerset.filter fun S => i ∉ S
  have ht : (∑ S ∈ T, F S) = 1 - w i := by
    have hu := sum_filter_add_sum_filter_not I.powerset (fun S => i ∈ S) F
    rw [hF.single i hi, h1] at hu
    dsimp [T]
    linarith
  have hj : ∀ j ∈ I.erase i, (∑ S ∈ T with j ∈ S, F S) = w j * (1 - w i) := by
    intro j hmem
    obtain ⟨hne,hj⟩ := mem_erase.mp hmem
    have hu := sum_filter_add_sum_filter_not (I.powerset.filter fun S => j ∈ S)
      (fun S => i ∈ S) F
    rw [filter_filter, hF.pair j hj i hi hne, hF.single j hj, filter_filter] at hu
    unfold T
    rw [filter_filter, show (I.powerset.filter fun S => i ∉ S ∧ j ∈ S) =
      (I.powerset.filter fun S => j ∈ S ∧ i ∉ S) by ext; simp [and_comm]]
    linarith
  have hcov : (∑ S ∈ T, F S) ≤ ∑ j ∈ I.erase i, ∑ S ∈ T with j ∈ S, F S := by
    simp only [sum_filter (fun S : Finset ℕ => _ ∈ S)]
    rw [sum_comm]
    refine sum_le_sum ?_
    intro S hs
    obtain ⟨hsub,hnot⟩ := mem_filter.mp hs
    rcases S.eq_empty_or_nonempty with he | ⟨j,hj⟩
    · simp [he,hF.empty]
    have hj' : j ∈ I.erase i := mem_erase.mpr
      ⟨fun e => hnot (e ▸ hj), mem_powerset.mp hsub hj⟩
    have hnn : ∀ j ∈ I.erase i, 0 ≤ (if j ∈ S then F S else 0) :=
      fun j _ => ite_nonneg (hF.nonneg _ hsub) le_rfl
    simpa only [hj,ite_true] using single_le_sum hnn hj'
  rw [ht, sum_congr rfl hj, ← sum_mul, sum_erase_eq_sub hi] at hcov
  have hu : 1 ≤ (∑ j ∈ I, w j) - w i := by
    apply le_of_mul_le_mul_right _ (sub_pos.mpr hlt)
    simpa using hcov
  linarith

/-- La ley independiente, con su masa en el vacío eliminada, tiene masa ≤ 1. -/
theorem low_profile {I : Finset ℕ} {w : ℕ → ℝ} (hw : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ 1) :
    ∃ F, Profile I w F ∧ (∑ S ∈ I.powerset, F S) ≤ 1 := by
  let F := fun S : Finset ℕ => if S = ∅ then (0 : ℝ) else W I w S
  refine ⟨F, ⟨?_,by simp [F],?_,?_⟩,?_⟩
  · intro S hs
    exact ite_nonneg le_rfl (W_nonneg hw hs)
  · intro i hi
    rw [← W_single w hi]
    apply sum_congr rfl
    intro S hs
    exact ite_eq_right (ne_empty_of_mem (mem_filter.mp hs).2)
  · intro i hi j hj hne
    rw [← W_pair w hi hj hne]
    apply sum_congr rfl
    intro S hs
    exact ite_eq_right (ne_empty_of_mem (mem_filter.mp hs).2.1)
  · rw [← W_sum I w]
    apply sum_le_sum
    intro S hs
    unfold F
    split
    · exact W_nonneg hw hs
    · exact le_rfl

noncomputable def atoms (I : Finset ℕ) (w : ℕ → ℝ) (S : Finset ℕ) :=
  ∑ j ∈ I, if S = {j} then w j else 0

theorem atoms_sum (I : Finset ℕ) (w : ℕ → ℝ) (T : Finset (Finset ℕ)) :
    (∑ S ∈ T, atoms I w S) = ∑ j ∈ I, if {j} ∈ T then w j else 0 := by
  unfold atoms
  rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_ite_eq' T {j} (fun _ => w j)

theorem high_profile {I : Finset ℕ} {w : ℕ → ℝ} {i : ℕ} (hi : i ∈ I)
    (ht : 0 < w i) (hlt : w i < 1) (hw : ∀ j ∈ I, 0 ≤ w j ∧ w j ≤ w i)
    (hs : 1 + w i ≤ ∑ j ∈ I, w j) :
    ∃ F, Profile I w F ∧ 1 ≤ ∑ S ∈ I.powerset, F S := by
  let u := fun j => w j / w i
  have hu : ∀ j ∈ I, 0 ≤ u j ∧ u j ≤ 1 := fun j hj =>
    ⟨div_nonneg (hw j hj).1 ht.le,(div_le_one ht).mpr (hw j hj).2⟩
  let F := fun S => (w i)^2 * W I u S + (1 - w i) * atoms I w S
  have eval (T : Finset (Finset ℕ)) : (∑ S ∈ T, F S) =
      (w i)^2 * (∑ S ∈ T, W I u S) +
      (1 - w i) * ∑ j ∈ I, if {j} ∈ T then w j else 0 := by
    unfold F
    rw [sum_add_distrib, ← mul_sum, ← mul_sum, atoms_sum]
  refine ⟨F, ⟨?_, ?_, ?_, ?_⟩, ?_⟩
  · intro S h
    exact add_nonneg (mul_nonneg (sq_nonneg _) (W_nonneg hu h))
      (mul_nonneg (sub_nonneg.mpr hlt.le) (sum_nonneg fun j hj => ite_nonneg (hw j hj).1 le_rfl))
  · have he := W_empty_zero (I := I) (w := u) hi (div_self ht.ne')
    simp [F, he, atoms]
  · intro j hj
    rw [eval, W_single u hj]
    have hx : (∑ k ∈ I, if {k} ∈ I.powerset.filter (fun S => j ∈ S) then w k else 0) = w j := by
      rw [sum_eq_single_of_mem j hj]
      · simp [hj]
      · intro k _ hne
        simp [Ne.symm hne]
    rw [hx]
    unfold u
    field_simp
    ring
  · intro j hj k hk hne
    rw [eval, W_pair u hj hk hne]
    have hx : (∑ r ∈ I, if {r} ∈ I.powerset.filter (fun S => j ∈ S ∧ k ∈ S)
        then w r else 0) = 0 := by
      apply sum_eq_zero
      intro r _
      apply ite_eq_right
      intro h
      have hh := (mem_filter.mp h).2
      exact hne ((mem_singleton.mp hh.1).trans (mem_singleton.mp hh.2).symm)
    rw [hx, mul_zero, add_zero]
    unfold u
    field_simp
  · rw [eval, W_sum, sum_congr rfl (g := w)
      (fun j hj => ite_eq_left (mem_powerset.mpr (singleton_subset_iff.mpr hj)))]
    nlinarith only [mul_le_mul_of_nonneg_left hs (sub_nonneg.mpr hlt.le)]

theorem interpolate {I : Finset ℕ} {w : ℕ → ℝ} {F G : Finset ℕ → ℝ}
    (hf : Profile I w F) (hg : Profile I w G)
    (hl : (∑ S ∈ I.powerset, F S) ≤ 1) (hh : 1 ≤ ∑ S ∈ I.powerset, G S) :
    Possible I w := by
  rcases hl.eq_or_lt with he | he
  · exact ⟨F,hf,he⟩
  let a := (∑ S ∈ I.powerset, G S) - 1
  let b := 1 - ∑ S ∈ I.powerset, F S
  have ha : 0 ≤ a := sub_nonneg.mpr hh
  have hb : 0 < b := sub_pos.mpr he
  have hd : 0 < a+b := by linarith
  let L := fun S => (a * F S + b * G S) / (a + b)
  have evaluate (T : Finset (Finset ℕ)) :
      (∑ S ∈ T, L S) = (a * (∑ S ∈ T, F S) + b * (∑ S ∈ T, G S)) / (a+b) := by
    unfold L
    rw [← sum_div, sum_add_distrib, ← mul_sum, ← mul_sum]
  refine ⟨L, ⟨?_,?_,?_,?_⟩,?_⟩
  · intro S hs
    exact div_nonneg (add_nonneg (mul_nonneg ha (hf.nonneg S hs))
      (mul_nonneg hb.le (hg.nonneg S hs))) hd.le
  · simp [L,hf.empty,hg.empty]
  · intro i hi
    rw [evaluate, hf.single i hi, hg.single i hi, ← add_mul, mul_div_cancel_left₀ _ hd.ne']
  · intro i hi j hj hne
    rw [evaluate, hf.pair i hi j hj hne, hg.pair i hi j hj hne, ← add_mul,
      mul_div_cancel_left₀ _ hd.ne']
  · rw [evaluate, div_eq_iff hd.ne']
    dsimp [a,b]
    ring

/-- Caracterización exacta para 0 < max w < 1. -/
theorem possible_iff {I : Finset ℕ} {w : ℕ → ℝ} {i : ℕ} (hi : i ∈ I)
    (ht : 0 < w i) (hlt : w i < 1) (hw : ∀ j ∈ I, 0 ≤ w j ∧ w j ≤ w i) :
    Possible I w ↔ 1 + w i ≤ ∑ j ∈ I, w j := by
  refine ⟨necessary hi hlt, fun h => ?_⟩
  obtain ⟨F,hf,hF⟩ := low_profile (I := I) (w := w)
    (fun j hj => ⟨(hw j hj).1,(hw j hj).2.trans hlt.le⟩)
  obtain ⟨G,hg,hG⟩ := high_profile hi ht hlt hw h
  exact interpolate hf hg hF hG

open Filter

/-- Por debajo de 1/e, los momentos de todos los primos individuales y
    todas las parejas son compatibles con una cobertura abstracta. -/
theorem eventual_possible (c : ℝ) (hc : 0 < c) (hce : c < Real.exp (-1)) :
    ∀ᶠ n : ℕ in atTop, Possible (Bands.band n c 1) (fun p => (p : ℝ)⁻¹) := by
  filter_upwards [eventually_prime_weights c hc hce] with n hn
  obtain ⟨i,hi,ht,hlt,hw,hs⟩ := hn
  exact (possible_iff hi ht hlt hw).mpr hs

theorem eventual_possible_cut :
    ∀ᶠ n : ℕ in atTop, Possible (Bands.band n (9 / 25) 1) (fun p => (p : ℝ)⁻¹) :=
  eventual_possible _ (by norm_num) cut_lt_exp_neg_one

#print axioms possible_iff
#print axioms eventual_possible
#print axioms eventual_possible_cut
end Erdos688.Moment
