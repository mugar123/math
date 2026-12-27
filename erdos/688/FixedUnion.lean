import LocalReduction

/-!
# Erdős 688 · Una sola franja, sin parámetro p

Al recortar la lista de filas a (n^(9/25), n^(3/7)] basta estudiar una
única familia de módulos por longitud L. Se usan L = ⌊n/p⌋ + 1 y el
corte q > L^(3/4) para no tener errores de redondeo en el primo inferior.
-/

open Filter
namespace Erdos688.Local
open PrimeBridge Peak Finset Bands

noncomputable def target (L : ℕ) (b : ℕ → ℕ) := by
  classical
  exact (Finset.Icc 1 L).filter fun i => ∃ q ∈ band L (3/4) (99/100), b q % q = i % q

/-- Hipótesis abierta. Para cada longitud solo depende de las clases elegidas. -/
def OneEighth : Prop :=
  ∀ᶠ L : ℕ in atTop, ∀ b : ℕ → ℕ, L ≤ 8 * (target L b).card

noncomputable def fixedRows (n : ℕ) := band n (9/25) (3/7)

theorem fixedRows_subset {n : ℕ} (hn : 1 < n) :
    fixedRows n ⊆ (smallPrimes n).toFinset := by
  rw [smallPrimes_eq_band n hn]
  intro p hp
  obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band n p (9/25) (3/7)).mp hp
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  exact (mem_band ..).mpr ⟨⟨hl,hu.trans
    (Real.rpow_le_rpow_of_exponent_le hn'.le (by norm_num))⟩,hpr⟩

private theorem fixed_cut {n p : ℕ} (hp : p ∈ fixedRows n) :
    p^4 < (n/p + 1)^3 := by
  obtain ⟨⟨_,hu⟩,hpr⟩ := (mem_band n p (9/25) (3/7)).mp hp
  have he : p^7 ≤ n^3 := by
    refine le_of_not_gt fun h => hu.not_gt ?_
    simpa only [Nat.cast_ofNat] using (rational_cut_iff n p 3 (k:=7) (by decide)).mpr h
  have hs : n < (n/p+1)*p := Nat.lt_div_mul_add hpr.pos |>.trans_le (by ring_nf; omega)
  have ht := he.trans_lt (Nat.pow_lt_pow_left hs (by decide : 3 ≠ 0))
  rw [show p^7 = p^4*p^3 by ring, mul_pow] at ht
  exact lt_of_mul_lt_mul_right ht (Nat.zero_le _)

theorem fixed_mods {n p : ℕ} (hp : p ∈ fixedRows n) (hle : p ≤ n/p) :
    band (n/p+1) (3/4) (99/100) ⊆ mods (n/p) p := by
  intro q hq
  obtain ⟨⟨hl,hu⟩,hpr⟩ := (mem_band ..).mp hq
  have hc : (n/p+1)^3 < q^4 := (rational_cut_iff (n/p+1) q 3 (k:=4) (by decide)).mp
    (by simpa only [Nat.cast_ofNat] using hl)
  have hpq : p < q := by
    by_contra! h
    exact (fixed_cut hp |>.trans hc).not_ge (Nat.pow_le_pow_left h 4)
  have hn1 : 1 < ((n/p+1:ℕ) : ℝ) := by
    have := ((mem_band n p (9/25) (3/7)).mp hp).2.pos
    exact_mod_cast (show 1 < n/p+1 by omega)
  have hlt : (q:ℝ) < ((n/p+1:ℕ) : ℝ) := by
    refine hu.trans_lt ?_
    simpa only [Real.rpow_one] using
      Real.rpow_lt_rpow_of_exponent_lt hn1 (show (99:ℝ)/100 < 1 by norm_num)
  exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨hpq,Nat.le_of_lt_succ (Nat.cast_lt.mp hlt)⟩,hpr⟩

theorem fixed_transfer {n p : ℕ} (hn : 1 < n) (hp : p ∈ fixedRows n) (a : ℕ → ℕ) :
    ∃ b : ℕ → ℕ, (target (n/p+1) b).card ≤ rowActive n a p + 1 := by
  have hs := fixedRows_subset hn hp
  obtain ⟨b,hb⟩ := transfer n p a hs
  have hi : target (n/p+1) b ⊆ insert (n/p+1) (covered (n/p) p b) := by
    intro i hi
    unfold target at hi
    simp only [mem_filter] at hi
    obtain ⟨hi,q,hq,he⟩ := hi
    obtain ⟨hil,hiu⟩ := mem_Icc.mp hi
    by_cases h : i = n/p+1
    · exact mem_insert.mpr (.inl h)
    exact mem_insert.mpr (.inr (mem_filter.mpr ⟨mem_Icc.mpr ⟨hil,by omega⟩,
      q,fixed_mods hp (row_parameters hs).2.1 hq,he⟩))
  exact ⟨b,(card_le_card hi).trans ((card_insert_le ..).trans (Nat.add_le_add_right hb _))⟩

private theorem fixed_log : (1743:ℝ)/10000 < Real.log ((3/7)/(9/25)) := by
  rw [show (3:ℝ)/7/(9/25) = 1+4/21 by norm_num]
  have h := Real.hasSum_log_one_add (by norm_num : (0:ℝ) ≤ 4/21)
  rw [← h.tsum_eq]
  refine lt_of_lt_of_le ?_ (h.summable.sum_le_tsum (Finset.range 2) (fun k _ => by positivity))
  norm_num [Finset.sum_range_succ]

theorem fixed_mass :
    ∀ᶠ n : ℕ in atTop, 1743*n ≤ 10000 * ∑ p ∈ fixedRows n, n/p ∧
        1000000 * (fixedRows n).card ≤ n := by
  let ps := fun n => (fixedRows n).toList
  have hnd : ∀ n, (ps n).Nodup := fun n => nodup_toList _
  have he : ∀ n : ℕ, 1 < n → (ps n).toFinset = band n (9/25) (3/7) := by
    intro n _
    simp [ps, fixedRows]
  have hf := tendsto_band_floor hnd he (by norm_num) (by norm_num) (by norm_num)
  have hl := tendsto_band_length hnd he (by norm_num) (by norm_num)
  filter_upwards [eventually_gt_atTop (1:ℕ), hf.eventually_const_lt fixed_log,
      hl.eventually_lt_const (show (0:ℝ) < 1/1000000 by norm_num)] with n hn hm hc
  have hn' : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  have h₁ := (div_lt_div_iff₀ (by norm_num) hn').mp hm
  have h₂ := (div_lt_div_iff₀ hn' (by norm_num)).mp hc
  rw [← List.sum_toFinset _ (hnd n), he n (by omega : 1 < n)] at h₁
  rw [mul_comm _ (10000:ℝ)] at h₁
  rw [mul_comm _ (1000000:ℝ), one_mul] at h₂
  simp only [ps, length_toList] at h₂
  constructor
  · unfold fixedRows
    exact_mod_cast h₁.le
  · exact_mod_cast h₂.le

theorem holes_of_eighth (h : OneEighth) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 135*n ≤ 1000000 * (holes n a).length := by
  obtain ⟨M,hM⟩ := eventually_atTop.1 h
  filter_upwards [eventually_gt_atTop (1:ℕ), eventually_ge_atTop (M^2), fixed_mass,
    Color.eventually_capacity_precise] with n hn hm hmass hc a
  have hstep : ∀ p ∈ fixedRows n, n/p ≤ 8 * (rowActive n a p + 1) := by
    intro p hp
    obtain ⟨b,hb⟩ := fixed_transfer hn hp a
    have hlen := row_length (fixedRows_subset hn hp) hm
    exact (Nat.le_succ _).trans ((hM (n/p+1) (by omega) b).trans (Nat.mul_le_mul_left _ hb))
  have hs := sum_le_sum hstep
  rw [← mul_sum, sum_add_distrib, sum_const, smul_eq_mul, mul_one] at hs
  have hw : (∑ p ∈ fixedRows n, rowActive n a p) ≤ Rows.redundancy n a :=
    (sum_le_sum_of_subset (fixedRows_subset hn)).trans (sum_active n a)
  have hu := Rows.redundancy_le n a
  omega

theorem limsup_le_of_eighth (h : OneEighth) :
    limsup epsilonFunction atTop ≤ (9 : ℝ) / 25 := by
  apply limsup_le_of_excess
  filter_upwards [holes_of_eighth h, eventually_gt_atTop (0:ℕ)] with n he hn a ha
  have hh := he a
  rw [Stair.zero_holes ha, List.length_nil] at hh
  omega

#print axioms fixedRows_subset
#print axioms fixed_mods
#print axioms fixed_transfer
#print axioms fixed_mass
#print axioms holes_of_eighth
#print axioms limsup_le_of_eighth
end Erdos688.Local
