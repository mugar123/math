import CenterCuts

/-!
# Obstrucción uniforme con centro medio y corte variable

La suma de los márgenes de paridad se acota integrando una serie
geométrica finita. Para los primos pequeños basta contar una unidad
por primo, sin necesidad de un teorema uniforme de los números primos.
-/
open Filter Topology MeasureTheory
namespace Erdos688.Center
open Finset

private noncomputable def piece (i : ℕ) : ℝ :=
  1/((2:ℝ)*i+2) - 1/(2*i+3)

private theorem piece_nonneg (i : ℕ) : 0 ≤ piece i :=
  sub_nonneg.mpr (one_div_le_one_div_of_le (by positivity) (by linarith))

private theorem sum_piece (J : ℕ) :
    ∑ i ∈ range J, piece i ≤ 1 - Real.log 2 := by
  let f (i : ℕ) (x : ℝ) := x^(2*i+1) - x^(2*i+2)
  have hc (i : ℕ) : Continuous (f i) := by unfold f; fun_prop
  have he (i : ℕ) : (∫ x in (0:ℝ)..1, f i x) = piece i := by
    unfold f
    rw [intervalIntegral.integral_sub (by exact (continuous_id.pow _).intervalIntegrable _ _)
      (by exact (continuous_id.pow _).intervalIntegrable _ _),integral_pow,integral_pow]
    norm_num [piece]
    ring
  have hu : IntervalIntegrable (fun x : ℝ => 1/(x+1)) volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    refine ContinuousOn.div (f := fun _ : ℝ => (1:ℝ)) (g := fun x => x+1)
      continuousOn_const (by fun_prop) ?_
    intro x hx
    rw [Set.uIcc_of_le (by norm_num : (0:ℝ) ≤ 1)] at hx
    linarith [hx.1]
  have hi : (∫ x in (0:ℝ)..1, (1 - 1/(x+1))) = 1 - Real.log 2 := by
    rw [intervalIntegral.integral_sub intervalIntegrable_const hu,
      intervalIntegral.integral_comp_add_right (fun x : ℝ => 1/x) 1,
      integral_one_div (by norm_num [Set.uIcc_of_le]),intervalIntegral.integral_const]
    norm_num
  have hs : Continuous (fun x => ∑ i ∈ range J, f i x) := continuous_finsetSum _ (fun i _ => hc i)
  rw [← hi,← sum_congr (s₁ := range J) rfl (fun i _ => he i),
    ← intervalIntegral.integral_finsetSum (fun i _ => (hc i).intervalIntegrable _ _)]
  apply intervalIntegral.integral_mono_on zero_le_one (hs.intervalIntegrable _ _)
    (intervalIntegrable_const.sub hu)
  intro x hx
  have hpos : 0 < x+1 := by linarith [hx.1]
  have hx0 := hx.1
  have hm : (∑ i ∈ range J, f i x)*(x+1) =
      x*((∑ i ∈ range J, (x^2)^i)*(1-x^2)) := by
    rw [sum_mul,sum_mul,mul_sum]
    apply sum_congr rfl
    intro i _
    unfold f
    rw [← pow_mul,pow_add,pow_add]
    ring
  rw [geom_sum_mul_neg] at hm
  rw [← mul_le_mul_iff_left₀ hpos, hm,sub_mul,div_mul_cancel₀ _ hpos.ne']
  nlinarith [show 0 ≤ x*(x^2)^J by positivity]

private theorem den_piece_le {J i : ℕ} (hJ : 0 < J) (hi : 0 < i)
    (ho : i%2 = 0) : 2*(1/(cutDen J i:ℝ)-1/(cutDen J (i+1):ℝ)) ≤ piece (i/2-1) := by
  by_cases hh : J ≤ 2*i
  · rw [show cutDen J i = J by unfold cutDen; omega,
        show cutDen J (i+1) = J by unfold cutDen; omega,sub_self,mul_zero]
    exact piece_nonneg _
  have hx : (cutDen J (i+1):ℝ) ≤ 2*((i:ℝ)+1) := by
    exact_mod_cast (show cutDen J (i+1) ≤ 2*(i+1) by unfold cutDen; omega)
  have hp : (0:ℝ) < cutDen J (i+1) := by
    exact_mod_cast (show 0 < cutDen J (i+1) by unfold cutDen; omega)
  have ha := one_div_le_one_div_of_le hp hx
  rw [show cutDen J i = 2*i by unfold cutDen; omega]
  push_cast
  apply le_trans (b := 2*(1/(2*(i:ℝ))-1/(2*((i:ℝ)+1)))) (by linarith)
  have he : (i:ℝ) = 2*((i/2-1:ℕ):ℝ)+2 := by
    exact_mod_cast (show i = 2*(i/2-1)+2 by omega)
  unfold piece
  rw [he]
  apply le_of_eq
  field_simp
  ring

theorem cutBound_le {J : ℕ} (hJ : 0 < J) : cutBound J ≤ 2 - Real.log 2 := by
  let E := (range J).filter fun i => i%2 = 0
  let T := E.erase 0
  let g (i : ℕ) := i/2-1
  let f (i : ℕ) : ℝ := 2*(1/(cutDen J i:ℝ)-1/(cutDen J (i+1):ℝ))
  have hz : 0 ∈ E := mem_filter.mpr ⟨mem_range.mpr hJ,rfl⟩
  have ht (i : ℕ) (hi : i ∈ T) : 0 < i ∧ i < J ∧ i%2 = 0 := by
    obtain ⟨hn,hi⟩ := mem_erase.mp hi
    obtain ⟨hi,ho⟩ := mem_filter.mp hi
    exact ⟨Nat.pos_of_ne_zero hn,mem_range.mp hi,ho⟩
  have hinj : Set.InjOn g ↑T := by
    intro i hi j hj he
    obtain ⟨_,_,_⟩ := ht i hi
    obtain ⟨_,_,_⟩ := ht j hj
    unfold g at he
    omega
  have hsub : T.image g ⊆ range J := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hj
    have := (ht i hi).2.1
    unfold g
    exact mem_range.mpr (by omega)
  have hzero : f 0 ≤ 1 := by
    unfold f
    rw [show cutDen J 0 = 1 by unfold cutDen; omega,Nat.cast_one]
    have hp : 0 < (cutDen J (0+1):ℝ) := by
      exact_mod_cast (show 0 < cutDen J (0+1) by unfold cutDen; omega)
    have hh : (cutDen J (0+1):ℝ) ≤ 2 := by
      exact_mod_cast (show cutDen J (0+1) ≤ 2 by unfold cutDen; omega)
    linarith [one_div_le_one_div_of_le hp hh]
  have hsum : (∑ i ∈ T, f i) ≤ 1 - Real.log 2 := by
    calc
      _ ≤ ∑ i ∈ T, piece (g i) := sum_le_sum fun i hi =>
        den_piece_le hJ (ht i hi).1 (ht i hi).2.2
      _ = ∑ j ∈ T.image g, piece j := (sum_image hinj).symm
      _ ≤ ∑ j ∈ range J, piece j :=
        sum_le_sum_of_subset_of_nonneg hsub (fun j _ _ => piece_nonneg j)
      _ ≤ _ := sum_piece J
  unfold cutBound
  rw [← sum_filter,mul_sum]
  change ∑ i ∈ E, f i ≤ _
  rw [← add_sum_erase E f hz]
  unfold T at hsum
  linarith

private theorem tail_limit {K : ℕ} (hK : 0 < K) :
    Tendsto (fun n => normFactor n * ((n/K).primesLE.card:ℝ)) atTop
      (𝓝 (1/(K:ℝ))) := by
  refine (prime_fraction (show (0:ℝ) < 1/K by positivity)).congr ?_
  intro n
  rw [one_div, inv_mul_eq_div,Nat.floor_div_eq_div,Nat.primesLE_card_eq_primeCounting]

/-- Corte variable. No se supone regularidad en la dependencia de J respecto de n. -/
theorem variable_cut_obstruction {κ : ℝ} {y : ℕ → ℝ} (hk : 2 - Real.log 2 < κ)
    (h : SmoothLaw y κ) :
    ∀ᶠ n : ℕ in atTop, ∀ J : ℕ, 0 < J → (J:ℝ) ≤ y n →
      ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/J) := by
  let δ := κ-(2-Real.log 2)
  have hd : 0 < δ := sub_pos.mpr hk
  obtain ⟨K,hK⟩ := exists_nat_gt (2/δ)
  have hp : (0:ℝ) < K := lt_trans (by positivity) hK
  have hp' : 0 < K := by exact_mod_cast hp
  have hz : (2:ℝ)/K < δ := by
    rw [div_lt_iff₀ hp,mul_comm]
    exact (div_lt_iff₀ hd).mp hK
  have hh (n : ℕ) : ⌊(1:ℝ)*n/2⌋₊ = n/2 := by
    simpa only [one_mul,Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 2
  have hq (n : ℕ) : ⌊(1/2:ℝ)*n/2⌋₊ = n/4 := by
    rw [show (1/2:ℝ)*n/2 = n/4 by ring]
    simpa only [Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 4
  have hl := (h 1 (by constructor <;> norm_num)).const_mul 2
  have hf : Tendsto normFactor atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have hu := ((((h (1/2) (by constructor <;> norm_num)).const_mul 2).add
    (cutBudget_limit hp')).add (tail_limit hp')).add hf
  have hlt : 2*(κ*(1/2)/2)+cutBound K/2+1/(K:ℝ)+0 < 2*(κ*1/2) := by
    unfold δ at hz
    rw [show (2:ℝ)/K = 2*(1/K) by ring] at hz
    linarith [cutBound_le hp']
  obtain ⟨z,hz,hz'⟩ := exists_between hlt
  filter_upwards [eventually_ge_atTop (2:ℕ),hu.eventually_lt_const hz,
    hl.eventually_const_lt hz'] with n hn hu' hl' J hJ hy ha
  have hn' : 1 < (n:ℝ) := by exact_mod_cast (show 1 < n by omega)
  have hw : 0 ≤ normFactor n := div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
  have hnJ : max J 2 ≤ max (n/J) ⌊y n⌋₊ := by
    have := Nat.le_floor hy
    by_cases hj : J = 1
    · simp [hj,hn,le_max_of_le_left]
    omega
  have hsmall (j : ℕ) (hj : 2*j < J) (_ : j%2 = 1) : j = 1 ∨ (j:ℝ) ≤ y n :=
    Or.inr (le_trans (by exact_mod_cast (show j ≤ J by omega)) hy)
  have hb : 2*((smoothUpTo (y n) (n/2)).card:ℝ) ≤
      2*(smoothUpTo (y n) (n/4)).card + (cutBudget n K + ((n/K).primesLE.card:ℝ)) + 1 := by
    exact_mod_cast cut_tail_necessary hp' hJ hnJ hsmall ha
  rw [hh] at hl'
  rw [hq] at hu'
  linarith only [hu',hl',mul_le_mul_of_nonneg_left hb hw]

#print axioms cutBound_le
#print axioms variable_cut_obstruction

private theorem limited_smooth {n K : ℕ} {y : ℝ} (hy : y ≤ K) :
    (smoothUpTo y (n/2)).card ≤ (∏ p ∈ K.primesLE, p)*n.sqrt := by
  classical
  let C := ∏ p ∈ K.primesLE, p
  let T := (Icc 1 C) ×ˢ (Icc 1 n.sqrt)
  have hs : smoothUpTo y (n/2) ⊆ T.image (fun z => z.2^2 * z.1) := by
    intro m hm
    obtain ⟨hm,hsm⟩ := mem_filter.mp hm
    obtain ⟨hl,hu⟩ := mem_Icc.mp hm
    obtain ⟨a,b,ha,hb,he,hf⟩ := Nat.sq_mul_squarefree_of_pos hl
    have hsub : a.primeFactors ⊆ K.primesLE := by
      intro p hp
      obtain ⟨hpr,hpa,_⟩ := Nat.mem_primeFactors.mp hp
      have hpm : p ∣ m := by rw [← he]; exact dvd_mul_of_dvd_right hpa _
      exact Nat.mem_primesLE.mpr ⟨by exact_mod_cast (hsm p hpr hpm).trans hy,hpr⟩
    have hac : a ≤ C := by
      calc
        a = ∏ p ∈ a.primeFactors, p := (Nat.prod_primeFactors_of_squarefree hf).symm
        _ ≤ C := prod_le_prod_of_subset_of_one_le hsub fun _ hp _ =>
          (Nat.mem_primesLE.mp hp).2.pos
    have hbn : b ≤ n.sqrt := by
      rw [Nat.le_sqrt,← pow_two]
      have := Nat.le_mul_of_pos_right (b^2) ha
      omega
    exact mem_image.mpr ⟨(a,b),mem_product.mpr ⟨mem_Icc.mpr ⟨ha,hac⟩,
      mem_Icc.mpr ⟨hb,hbn⟩⟩,he⟩
  refine (card_le_card hs).trans (card_image_le.trans ?_)
  simp [T,C,Nat.card_Icc]

/-- Una ley positiva de lisos fuerza que el umbral de lisura tienda a infinito. -/
theorem SmoothLaw.tendsto_atTop {κ : ℝ} {y : ℕ → ℝ} (h : SmoothLaw y κ) (hk : 0 < κ) :
    Tendsto y atTop atTop := by
  refine Filter.tendsto_atTop.2 fun t => ?_
  obtain ⟨K,hK⟩ := exists_nat_gt t
  let C := ∏ p ∈ K.primesLE, p
  have hs : Tendsto (fun n : ℕ => Real.sqrt n) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop
  have hsmall : Tendsto
      (fun n : ℕ => 2*(C:ℝ)*(Real.log (Real.sqrt n)/Real.sqrt n)) atTop (𝓝 0) := by
    have hl := (Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp hs).const_mul (2*(C:ℝ))
    simpa only [mul_zero, Function.comp_apply, id_eq] using hl
  have hh (n : ℕ) : ⌊(1:ℝ)*n/2⌋₊ = n/2 := by
    simpa only [one_mul,Nat.cast_ofNat] using Nat.floor_div_eq_div (K := ℝ) n 2
  have hlarge := h 1 (by constructor <;> norm_num)
  filter_upwards [eventually_gt_atTop (1:ℕ),hsmall.eventually_lt_const
    (show (0:ℝ) < κ/4 by positivity), hlarge.eventually_const_lt
    (show κ/4 < κ*1/2 by linarith)] with n hn hu hl
  rw [hh] at hl
  by_contra! htn
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hw : 0 ≤ normFactor n := div_nonneg (Real.log_pos hn').le (Nat.cast_nonneg n)
  have hcard : ((smoothUpTo (y n) (n/2)).card:ℝ) ≤ C*Real.sqrt n := by
    have hb : (n.sqrt:ℝ) ≤ Real.sqrt n :=
      Real.le_sqrt_of_sq_le (by rw [pow_two]; exact_mod_cast Nat.sqrt_le n)
    exact le_trans (b := (C:ℝ)*n.sqrt) (by exact_mod_cast limited_smooth (htn.trans hK).le)
      (mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg C))
  apply (hu.trans hl).not_ge
  refine (mul_le_mul_of_nonneg_left hcard hw).trans (le_of_eq ?_)
  have hp : (0:ℝ) < n := by linarith
  have hsp := Real.sqrt_pos.mpr hp
  unfold normFactor
  rw [Real.log_sqrt hp.le]
  field_simp
  rw [Real.sq_sqrt hp.le]
  ring

theorem fixed_cut_obstruction {κ : ℝ} {y : ℕ → ℝ} {J : ℕ} (hJ : 0 < J)
    (hk : cutBound J < κ) (h : SmoothLaw y κ) :
    ∀ᶠ n : ℕ in atTop, ¬FixedThrough n (mid n) ⌊y n⌋₊ (n/J) := by
  have hpos : 0 ≤ cutBound J := by
    unfold cutBound
    apply mul_nonneg (by norm_num)
    apply sum_nonneg
    intro i _
    split
    · have hp : 0 < (cutDen J i:ℝ) := by
        exact_mod_cast (show 0 < cutDen J i by unfold cutDen; omega)
      exact sub_nonneg.mpr (one_div_le_one_div_of_le hp
        (by exact_mod_cast (show cutDen J i ≤ cutDen J (i+1) by unfold cutDen; omega)))
    exact le_rfl
  exact cut_obstruction_of_tendsto hJ hk h (h.tendsto_atTop (hpos.trans_lt hk))

#print axioms SmoothLaw.tendsto_atTop
#print axioms fixed_cut_obstruction
end Erdos688.Center
