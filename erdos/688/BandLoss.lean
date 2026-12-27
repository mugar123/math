import Redundancy
import Dyadic
import CenterPrimes

/-!
# Pérdida de capacidad uniforme cerca de 1/e

El parámetro c puede variar con n. Los momentos se estiman solo con los
primos diádicos iniciales. La pérdida se descuenta de la capacidad de la
franja completa (n^c,n]. Al dividir por n se pierde la mejora asintótica.
-/
open Filter Topology
namespace Erdos688.Redundancy
open PrimeBridge Energy Bands Finset

def lost (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :=
  ∑ m ∈ (List.range' 1 n).toFinset, (degree P a m - 1)

def missing (n : ℕ) (P : Finset ℕ) (a : ℕ → ℕ) :=
  (List.range' 1 n).toFinset.filter fun m => degree P a m = 0

noncomputable def nominal (n : ℕ) (P : Finset ℕ) :=
  (P.toList.map (fun p => (n+p-1)/p)).sum

theorem lost_le {n : ℕ} {P : Finset ℕ} (a : ℕ → ℕ) (hp : ∀ p ∈ P, 0 < p) :
    n + lost n P a ≤ nominal n P + (missing n P a).card := by
  let I := (List.range' 1 n).toFinset
  have hi : I.card = n := by
    rw [List.toFinset_card_of_nodup (List.nodup_range' 1), List.length_range']
  have ht : (∑ m ∈ I, degree P a m) ≤ nominal n P := by
    have he (m : ℕ) : degree P a m = (hits P.toList a m).length := by
      simpa only [toList_toFinset] using degree_hits a m P.nodup_toList
    simp_rw [he]
    rw [show I = (List.range' 1 n).toFinset from rfl, List.sum_toFinset _ (List.nodup_range' 1)]
    refine (double_count (List.range' 1 n) P.toList (fun m p => a p % p == m % p)).le.trans ?_
    exact List.sum_le_sum fun p h => class_upper n p _ (hp p (mem_toList.mp h))
  have he := sum_congr (s₁ := I) rfl (fun (m : ℕ) _ => show
    1 + (degree P a m - 1) = degree P a m + (if degree P a m = 0 then 1 else 0)
      by split <;> omega)
  rw [sum_add_distrib, sum_const, smul_eq_mul, Nat.mul_one, hi, sum_add_distrib, ← card_filter] at he
  exact he.le.trans (Nat.add_le_add_right ht _)

private theorem subset_moment {n : ℕ} {S P : Finset ℕ} (a : ℕ → ℕ)
    (hs : ∀ p ∈ S, Admissible n p) (hsp : S ⊆ P) :
    (T n S a)^2 ≤ lost n P a * (S.card^3 + 2*T n S a) := by
  refine (cs_repeated (List.range' 1 n).toFinset (degree S a)).trans (Nat.mul_le_mul ?_ ?_)
  · exact sum_le_sum fun _ _ => Nat.sub_le_sub_right (card_le_card (filter_subset_filter _ hsp)) _
  · simp only [second_identity, sum_add_distrib, ← mul_sum]
    exact Nat.add_le_add_right (triple_moment a hs) _

/-- Una versión con constantes más ajustadas del argumento de momentos. -/
theorem finite_band_loss (n Y s t w : ℕ) (hn : 0 < n) (hy : 100*Y^2 ≤ n)
    (hs : 2*n ≤ s*Y^2) (ht : s*(s-1)*(n / (4*Y^2)) ≤ t)
    (hw : t^2 ≤ w * (s^3 + 2*t)) :
    n^2*s ≤ 30*w*Y^4 := by
  have hy' : 0 < Y^2 := by
    by_contra! h
    simp [show Y^2 = 0 by omega] at hs
    omega
  have hs' : 6 ≤ s := Nat.le_of_mul_le_mul_right (by omega : 6*Y^2 ≤ s*Y^2) hy'
  have hf : 6*n ≤ 25*(Y^2*(n / (4*Y^2))) := by
    have := Nat.mod_lt n (show 0 < 4*Y^2 by omega)
    have he := Nat.mod_add_div n (4*Y^2)
    rw [Nat.mul_assoc 4] at he
    omega
  have he : 5*s^2 ≤ 6*(s*(s-1)) := by
    have h : s*(s-1) + s = s*s := by
      simpa only [Nat.mul_add,Nat.mul_one] using
        congrArg (fun z => s*z) (Nat.sub_add_cancel (show 1 ≤ s by omega))
    nlinarith
  have hlo : s^2*n ≤ 5*Y^2*t := by
    apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 30)
    calc
      _ = 5*s^2*(6*n) := by ring
      _ ≤ 6*(s*(s-1))*(25*(Y^2*(n/(4*Y^2)))) := Nat.mul_le_mul he hf
      _ = 30*(5*Y^2*(s*(s-1)*(n/(4*Y^2)))) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ht)
  rcases le_total (10*t) (s^3) with h|h
  · have hh : 5*t^2 ≤ 6*(w*s^3) := by
      calc
        _ ≤ 5*(w*(s^3+2*t)) := Nat.mul_le_mul_left _ hw
        _ = w*(5*(s^3+2*t)) := by ring
        _ ≤ w*(6*s^3) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by ring
    apply Nat.le_of_mul_le_mul_left _ (show 0 < s^3 by positivity)
    calc
      _ = (s^2*n)^2 := by ring
      _ ≤ (5*Y^2*t)^2 := Nat.pow_le_pow_left hlo _
      _ = (5*Y^4)*(5*t^2) := by ring
      _ ≤ (5*Y^4)*(6*(w*s^3)) := Nat.mul_le_mul_left _ hh
      _ = _ := by ring
  · have ht' : 0 < t := by
      have := Nat.le_self_pow (by decide : (3:ℕ) ≠ 0) s
      omega
    have hh : t ≤ 12*w := by
      apply Nat.le_of_mul_le_mul_right _ ht'
      rw [← sq]
      exact hw.trans ((Nat.mul_le_mul_left w (show s^3+2*t ≤ 12*t by omega)).trans_eq (by ring))
    apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 4)
    calc
      _ = (2*n)^2*s := by ring
      _ ≤ (s*Y^2)^2*s := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hs _)
      _ = s^3*Y^4 := by ring
      _ ≤ (120*w)*Y^4 := Nat.mul_le_mul_right _ (by omega)
      _ = _ := by ring

def dyad (Y : ℕ) := (Ioc Y (2*Y)).filter Nat.Prime

private theorem dyad_count :
    ∀ᶠ Y : ℕ in atTop, 4/5 ≤ Center.normFactor Y * (dyad Y).card := by
  have ht := (Center.prime_fraction (t := 2) (by norm_num)).sub
    (Center.prime_fraction (t := 1) (by norm_num))
  filter_upwards [ht.eventually_const_lt (show (4:ℝ)/5 < 2-1 by norm_num)] with Y h
  have hs : Y.primesLE ⊆ (2*Y).primesLE := by
    intro p hp
    obtain ⟨hl,hh⟩ := Nat.mem_primesLE.mp hp
    exact Nat.mem_primesLE.mpr ⟨by omega,hh⟩
  have hd : dyad Y = (2*Y).primesLE \ Y.primesLE := by
    ext p
    rw [dyad, mem_filter,mem_Ioc]
    constructor
    · rintro ⟨⟨hl,hu⟩,hp⟩
      exact Finset.mem_sdiff.mpr ⟨Nat.mem_primesLE.mpr ⟨hu,hp⟩,
        fun h => hl.not_ge (Nat.mem_primesLE.mp h).1⟩
    · intro h
      obtain ⟨hu,hl⟩ := Finset.mem_sdiff.mp h
      obtain ⟨h,hh⟩ := Nat.mem_primesLE.mp hu
      exact ⟨⟨lt_of_not_ge (fun e => hl (Nat.mem_primesLE.mpr ⟨e,hh⟩)),h⟩,hh⟩
  have he : ⌊(2:ℝ)*Y⌋₊ = 2*Y := by
    simpa only [Nat.cast_mul,Nat.cast_ofNat] using Nat.floor_natCast (R := ℝ) (2*Y)
  rw [hd,card_sdiff_of_subset hs,Nat.cast_sub (card_le_card hs),
    Nat.primesLE_card_eq_primeCounting,Nat.primesLE_card_eq_primeCounting,mul_sub]
  simpa only [one_mul,Nat.floor_natCast,he] using h.le

theorem dyad_uniform :
    ∀ᶠ n : ℕ in atTop, ∀ Y : ℕ, y n ≤ Y → (Y:ℝ) ≤ (n:ℝ)^((2:ℝ)/5) →
      0 < Y ∧ 100*Y^2 ≤ n ∧ 2*n ≤ (dyad Y).card * Y^2 ∧
        2*(Y:ℝ) ≤ (dyad Y).card * Real.log n := by
  have hnat : Tendsto (fun n : ℕ => (n:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := (isLittleO_log_rpow_atTop (by norm_num : (0:ℝ) < 2/25)).bound
    (by norm_num : (0:ℝ) < 1/8)
  obtain ⟨Z,hZ⟩ := eventually_atTop.mp dyad_count
  have ht := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 9/25)).comp hnat
  have hv := (tendsto_rpow_atTop (by norm_num : (0:ℝ) < 1/5)).comp hnat
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_y_lower, hnat.eventually hlog,
    ht.eventually (eventually_ge_atTop (2*((Z:ℝ)+1))),
    hv.eventually (eventually_ge_atTop 100)] with n hn hy hl hz hv' Y hy' hu
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn0 := zero_lt_one.trans hn'
  have hnlog := Real.log_pos hn'
  have hlow : (n:ℝ)^((9:ℝ)/25) ≤ 2*(Y:ℝ) :=
    hy.trans (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr hy') (by norm_num))
  have hz' : Z < Y := by
    change 2*((Z:ℝ)+1) ≤ (n:ℝ)^((9:ℝ)/25) at hz
    exact_mod_cast (show (Z:ℝ) < Y by linarith)
  have hy0 : 0 < Y := by omega
  have hy0' : 0 < (Y:ℝ) := Nat.cast_pos.mpr hy0
  have hb : 2*(Y:ℝ) ≤ (dyad Y).card * Real.log n := by
    have h := hZ Y hz'.le
    unfold Center.normFactor at h
    rw [div_mul_eq_mul_div, le_div_iff₀ hy0'] at h
    have hlog' := Real.log_le_log hy0' hu
    rw [Real.log_rpow hn0] at hlog'
    linarith only [h, mul_le_mul_of_nonneg_right hlog' (Nat.cast_nonneg (dyad Y).card)]
  refine ⟨hy0,?_,?_,hb⟩
  · have he : (n:ℝ)^((1:ℝ)/5) * ((n:ℝ)^((2:ℝ)/5))^2 = n := by
      rw [← Real.rpow_mul_natCast hn0.le, ← Real.rpow_add hn0]
      norm_num
    change (100:ℝ) ≤ (n:ℝ)^((1:ℝ)/5) at hv'
    have hle := mul_le_mul hv' (pow_le_pow_left₀ hy0'.le hu 2) (by positivity) (by positivity)
    rw [he] at hle
    exact_mod_cast hle
  · change ‖Real.log n‖ ≤ 1/8 * ‖(n:ℝ)^((2:ℝ)/25)‖ at hl
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hnlog,
      abs_of_pos (Real.rpow_pos_of_pos hn0 _)] at hl
    have he : ((n:ℝ)^((9:ℝ)/25))^3 = (n:ℝ) * (n:ℝ)^((2:ℝ)/25) := by
      rw [← Real.rpow_mul_natCast hn0.le, show (9:ℝ)/25 * (↑(3:ℕ):ℝ) = 1 + 2/25 by norm_num,
        Real.rpow_add hn0, Real.rpow_one]
    have hpow := pow_le_pow_left₀ (Real.rpow_nonneg hn0.le _) hlow 3
    rw [he] at hpow
    have hreal : 2*(n:ℝ) ≤ ((dyad Y).card:ℝ) * (Y:ℝ)^2 := by
      apply le_of_mul_le_mul_right _ hnlog
      linarith only [hpow,mul_le_mul_of_nonneg_left hl hn0.le,
        mul_le_mul_of_nonneg_right hb (sq_nonneg (Y:ℝ))]
    exact_mod_cast hreal

private theorem real_band_loss {n Y s w : ℕ} {c : ℝ} (hn : 1 < n) (hy : 0 < Y)
    (hu : (Y:ℝ) ≤ (n:ℝ)^c) (hs : 2*(Y:ℝ) ≤ s * Real.log n)
    (hw : n^2*s ≤ 30*w*Y^4) :
    (n:ℝ)^(2-3*c)/(15*Real.log n) ≤ w := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn₀ := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  have hy' : 0 < (Y:ℝ) := Nat.cast_pos.mpr hy
  have h₁ : (n:ℝ)^2 * s ≤ 30*w*(Y:ℝ)^4 := by exact_mod_cast hw
  have h₂ : (n:ℝ)^2 ≤ 15*(w:ℝ)*Real.log n*(Y:ℝ)^3 := by
    apply le_of_mul_le_mul_right _ hy'
    linarith only [mul_le_mul_of_nonneg_left hs (sq_nonneg (n:ℝ)),
      mul_le_mul_of_nonneg_right h₁ hl.le]
  apply (div_le_iff₀ (by positivity)).mpr
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < ((n:ℝ)^c)^3 by positivity)
  calc
    _ = (n:ℝ)^2 := by
      rw [← Real.rpow_mul_natCast hn₀.le, ← Real.rpow_add hn₀]
      rw [show 2-3*c+c*(↑(3:ℕ):ℝ) = 2 by push_cast; ring]
      norm_num
    _ ≤ _ := h₂
    _ ≤ 15*(w:ℝ)*Real.log n*((n:ℝ)^c)^3 := by gcongr
    _ = _ := by ring

/-- El umbral en n es independiente del corte real c en todo el intervalo. -/
theorem uniform_lost :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), ∀ a : ℕ → ℕ,
      (n:ℝ)^(2-3*c)/(15*Real.log n) ≤ lost n (band n c 1) a := by
  filter_upwards [eventually_gt_atTop (1:ℕ), dyad_uniform] with n hn hf c hc a
  let Y := ⌊(n:ℝ)^c⌋₊
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn.le
  have hY : (Y:ℝ) ≤ (n:ℝ)^c := Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg _) _)
  have hlo : y n ≤ Y := Nat.floor_le_floor (Real.rpow_le_rpow_of_exponent_le hn' hc.1)
  have hhi := hY.trans (Real.rpow_le_rpow_of_exponent_le hn' hc.2)
  obtain ⟨hy,hu,hs,hcard⟩ := hf Y hlo hhi
  have hd : 2*Y ≤ n := by
    have := Nat.le_self_pow (by decide : (2:ℕ) ≠ 0) Y
    omega
  have hp : dyad Y ⊆ band n c 1 := by
    intro p h
    obtain ⟨h,hpr⟩ := mem_filter.mp h
    obtain ⟨hl,hh⟩ := mem_Ioc.mp h
    rw [mem_band,Real.rpow_one]
    exact ⟨⟨(Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _)).mp hl,
      Nat.cast_le.mpr (hh.trans hd)⟩,hpr⟩
  have ha : ∀ p ∈ dyad Y, Admissible n p := by
    intro p h
    obtain ⟨h,hpr⟩ := mem_filter.mp h
    obtain ⟨hl,hh⟩ := mem_Ioc.mp h
    have he : (n:ℝ)^((9:ℝ)/25) < (p:ℝ) ↔ n^9 < p^25 := by
      simpa only [Nat.cast_ofNat] using rational_cut_iff n p 9 (k := 25) (by decide)
    exact ⟨(prime_iff_isPrime p).mp hpr,
      he.mp ((Nat.floor_lt (Real.rpow_nonneg (Nat.cast_nonneg n) _)).mp (hlo.trans_lt hl)),
      hh.trans hd⟩
  have ht := T_lower (y := Y) a ha (fun _ h => (mem_Ioc.mp (mem_filter.mp h).1).2)
  exact real_band_loss hn hy hY hcard
    (finite_band_loss n _ _ _ _ (by omega) hu hs ht (subset_moment a ha hp))

theorem uniform_capacity_loss :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), ∀ a : ℕ → ℕ,
      (n:ℝ) + (n:ℝ)^(2-3*c)/(15*Real.log n) ≤
        (nominal n (band n c 1):ℝ) + (missing n (band n c 1) a).card := by
  filter_upwards [uniform_lost] with n hn c hc a
  refine (add_le_add (le_refl (n:ℝ)) (hn c hc a)).trans ?_
  exact_mod_cast lost_le (n := n) (P := band n c 1) a
    (fun p h => ((mem_band ..).mp h).2.pos)

theorem uniform_cover_capacity :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), Erdos688Prop n c →
      (n:ℝ) + (n:ℝ)^(2-3*c)/(15*Real.log n) ≤ (nominal n (band n c 1):ℝ) := by
  filter_upwards [uniform_capacity_loss] with n hn c hc h
  obtain ⟨a,ha⟩ := h
  have he : missing n (band n c 1) a = ∅ := by
    apply eq_empty_of_forall_notMem
    intro m hm
    obtain ⟨hm,hz⟩ := mem_filter.mp hm
    obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
    obtain ⟨p,hp,hcp,hpn,hm⟩ := ha m hl (by omega)
    have hmem : p ∈ band n c 1 := by
      rw [mem_band,Real.rpow_one]
      exact ⟨⟨hcp,Nat.cast_le.mpr hpn⟩,hp⟩
    exact (Nat.ne_of_gt (show 0 < degree (band n c 1) a m from
      card_pos.mpr ⟨p,mem_filter.mpr ⟨hmem,hm⟩⟩)) hz
  simpa only [he,card_empty,Nat.cast_zero,add_zero] using hn c hc a

theorem uniform_cut_test :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5),
      (nominal n (band n c 1):ℝ) < (n:ℝ) + (n:ℝ)^(2-3*c)/(15*Real.log n) →
      epsilonFunction n ≤ c := by
  filter_upwards [uniform_cover_capacity, eventually_gt_atTop (0:ℕ)] with n h hn c hc he
  exact sup_le_of_no_cover hn (le_trans (by norm_num) hc.1) (fun ha => he.not_ge (h c hc ha))

theorem critical_cover_capacity :
    ∀ᶠ n : ℕ in atTop, Erdos688Prop n (Real.exp (-1)) →
      (n:ℝ) + (n:ℝ)^(2-3*Real.exp (-1))/(15*Real.log n) ≤
        (nominal n (band n (Real.exp (-1)) 1):ℝ) := by
  have hc : Real.exp (-1) ∈ Set.Icc (9/25:ℝ) (2/5) := by
    rw [Real.exp_neg, ← one_div]
    exact ⟨(le_div_iff₀ (Real.exp_pos _)).mpr (by linarith [Real.exp_one_lt_d9]),
      (div_le_iff₀ (Real.exp_pos _)).mpr (by linarith [Real.exp_one_gt_d9])⟩
  exact uniform_cover_capacity.mono fun _ h => h _ hc

#print axioms lost_le
#print axioms finite_band_loss
#print axioms dyad_uniform
#print axioms uniform_lost
#print axioms uniform_capacity_loss
#print axioms uniform_cover_capacity
#print axioms uniform_cut_test
#print axioms critical_cover_capacity
end Erdos688.Redundancy
