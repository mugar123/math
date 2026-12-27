import RecycleThreshold

/-!
# Restringir una cobertura completa a un intervalo inicial

Un primo mayor que la longitud del nuevo intervalo solo puede explicar un
punto perdido. Se conserva la elección de clase para los demás primos.
-/

namespace Erdos688.Scale
open Filter Topology Finset Bands Center Repair

/-- Primos que se podrían perder al recortar a m desde un tamaño ≤ K m. -/
noncomputable def deleted (m : ℕ) (K : ℝ) : Finset ℕ :=
  (⌊K*m⌋₊).primesLE \ m.primesLE

theorem mem_deleted {m p : ℕ} {K : ℝ} (hK : 0 ≤ K) :
    p ∈ deleted m K ↔ p.Prime ∧ m < p ∧ (p : ℝ) ≤ K*m := by
  rw [deleted,Finset.mem_sdiff,Nat.mem_primesLE,Nat.mem_primesLE,
      Nat.le_floor_iff (by positivity)]
  constructor
  · rintro ⟨⟨h,hp⟩,hl⟩
    exact ⟨hp,lt_of_not_ge (fun he => hl ⟨he,hp⟩),h⟩
  · rintro ⟨hp,hl,h⟩
    exact ⟨⟨h,hp⟩,fun hbad => hl.not_ge hbad.1⟩

theorem restrict_image {n m : ℕ} {K a : ℝ} (ha : 0 ≤ a)
    (hK : 0 ≤ K) (hm : m ≤ n) (hn : (n : ℝ) ≤ K*m)
    (f : ℕ → ℕ)
    (hf : ∀ i : ℕ, 1 ≤ i → i ≤ n →
      ∃ p : ℕ, p.Prime ∧ (n : ℝ)^a < p ∧ p ≤ n ∧ f p ≡ i [MOD p]) :
    missed (Icc 1 m) (band m a 1) f ⊆ (deleted m K).image (fun p => f p % p) := by
  intro i hi
  obtain ⟨hxi,hmiss⟩ := mem_missed.mp hi
  obtain ⟨hlo,hup⟩ := mem_Icc.mp hxi
  obtain ⟨p,hp,hcut,hpn,hmod⟩ := hf i hlo (hup.trans hm)
  have hpm : m < p := by
    refine lt_of_not_ge fun hle => hmiss ⟨p,(mem_band ..).mpr ⟨⟨?_,?_⟩,hp⟩,hmod⟩
    · exact lt_of_le_of_lt (Real.rpow_le_rpow (by positivity) (Nat.cast_le.mpr hm) ha) hcut
    · rw [Real.rpow_one]
      exact_mod_cast hle
  refine mem_image.mpr ⟨p,(mem_deleted hK).mpr ⟨hp,hpm,(Nat.cast_le.mpr hpn).trans hn⟩,?_⟩
  exact Eq.trans hmod (Nat.mod_eq_of_lt (hup.trans_lt hpm))

theorem restrict_few {n m : ℕ} {K a : ℝ} (ha : 0 ≤ a) (hK : 0 ≤ K)
    (hp : 1 ≤ m) (hm : m ≤ n) (hn : (n : ℝ) ≤ K*m) (hc : Erdos688Prop n a) :
    Few m a (normFactor m * (deleted m K).card) := by
  obtain ⟨f,hf⟩ := hc
  refine ⟨f,mul_le_mul_of_nonneg_left (Nat.cast_le.mpr
    ((card_le_card (restrict_image ha hK hm hn f hf)).trans card_image_le)) ?_⟩
  exact div_nonneg (Real.log_nonneg (by exact_mod_cast hp)) (Nat.cast_nonneg _)

theorem deletion_limit {K : ℝ} (hK : 1 ≤ K) :
    Tendsto (fun m => normFactor m * (deleted m K).card) atTop (𝓝 (K-1)) := by
  refine ((prime_fraction (zero_lt_one.trans_le hK)).sub (prime_fraction zero_lt_one)).congr' ?_
  filter_upwards with m
  have hm : m ≤ ⌊K*m⌋₊ := by
    have hh := mul_le_mul_of_nonneg_right hK (Nat.cast_nonneg m : (0:ℝ) ≤ m)
    rw [one_mul] at hh
    exact Nat.le_floor hh
  have hs : m.primesLE ⊆ (⌊K*m⌋₊).primesLE := by
    intro p hp
    obtain ⟨hl,hr⟩ := Nat.mem_primesLE.mp hp
    exact Nat.mem_primesLE.mpr ⟨hl.trans hm,hr⟩
  rw [deleted,card_sdiff_of_subset hs,Nat.cast_sub (card_le_card hs),
    Nat.primesLE_card_eq_primeCounting,Nat.primesLE_card_eq_primeCounting,mul_sub,
    one_mul,Nat.floor_natCast]

theorem local_few {K a C : ℝ} (hK : 1 ≤ K) (ha : 0 ≤ a) (hC : K-1 < C) :
    ∀ᶠ m : ℕ in atTop, ∀ n : ℕ, m ≤ n → (n : ℝ) ≤ K*m →
      Erdos688Prop n a → Few m a C := by
  filter_upwards [eventually_ge_atTop (1:ℕ),(deletion_limit hK).eventually_lt_const hC]
    with m hm h
  intro n hmn hn hc
  obtain ⟨f,hf⟩ := restrict_few ha (zero_le_one.trans hK) hm hmn hn hc
  exact ⟨f,hf.trans h.le⟩

end Erdos688.Scale
