import RecycleFinish

/-!
# Primos con a lo sumo k aciertos por clase

Se agrupan según n/(i+2) < p ≤ n/(i+1). Los intervalos son disjuntos y
cubren el tramo de primos altos desde n/(K+1) hasta n.
-/

namespace Erdos688.Repair
open Finset Center Bands PrimeBridge Filter Topology

noncomputable def lower (n k : ℕ) := (⌊((k:ℝ)+1)⁻¹ * n⌋₊).primesLE

noncomputable def layer (n k : ℕ) := lower n k \ lower n (k+1)
noncomputable def layers (n K : ℕ) := n.primesLE \ lower n K

theorem mem_lower {n k p : ℕ} :
    p ∈ lower n k ↔ p * (k+1) ≤ n ∧ p.Prime := by
  rw [lower,Nat.mem_primesLE, Nat.le_floor_iff (by positivity), inv_mul_eq_div,
    le_div_iff₀ (by positivity : 0 < (k:ℝ)+1)]
  norm_cast

theorem lower_sub (n k : ℕ) : lower n k ⊆ n.primesLE := by
  intro p hp
  obtain ⟨hl,ht⟩ := mem_lower.mp hp
  exact Nat.mem_primesLE.mpr ⟨(Nat.le_mul_of_pos_right _ (Nat.succ_pos k)).trans hl,ht⟩

theorem lower_anti (n k : ℕ) : lower n (k+1) ⊆ lower n k := by
  intro p hp
  obtain ⟨hl,ht⟩ := mem_lower.mp hp
  exact mem_lower.mpr ⟨(Nat.mul_le_mul_left p (Nat.le_succ (k+1))).trans hl,ht⟩

theorem layers_succ (n k : ℕ) : layers n (k+1) = layers n k ∪ layer n k := by
  unfold layers layer
  have ha := lower_sub n k
  have hb := lower_anti n k
  apply Finset.ext
  intro p
  constructor
  · intro h
    obtain ⟨hl,hu⟩ := mem_sdiff.mp h
    by_cases hm : p ∈ lower n k
    · exact mem_union_right _ (mem_sdiff.mpr ⟨hm,hu⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hl,hm⟩)
  · intro h
    rcases mem_union.mp h with h|h
    · obtain ⟨hl,hu⟩ := mem_sdiff.mp h
      exact mem_sdiff.mpr ⟨hl,fun e => hu (hb e)⟩
    · obtain ⟨hl,hu⟩ := mem_sdiff.mp h
      exact mem_sdiff.mpr ⟨ha hl,hu⟩

theorem layers_disjoint (n k : ℕ) : Disjoint (layers n k) (layer n k) :=
  disjoint_left.mpr fun _ hp hq => (mem_sdiff.mp hp).2 (mem_sdiff.mp hq).1

theorem layer_cap {n k p : ℕ} (hp : p ∈ layer n k) (f : ℕ → ℕ) :
    (cells (Icc 1 n) f p).card ≤ k+2 := by
  obtain ⟨ht,hu⟩ := mem_sdiff.mp hp
  have hpr := (mem_lower.mp ht).2
  have hlo : n < p * (k+2) := lt_of_not_ge (fun h => hu (mem_lower.mpr ⟨h,hpr⟩))
  have hs : cells (Icc 1 n) f p ⊆ (classMembers n p (f p)).toFinset := by
    intro i hi
    obtain ⟨hm,he⟩ := mem_filter.mp hi
    exact List.mem_toFinset.mpr ((mem_classMembers ..).mpr ⟨mem_Icc.mp hm,he⟩)
  refine (card_le_card hs).trans
    ((List.toFinset_card_le _).trans ((class_upper n p (f p) hpr.pos).trans ?_))
  apply Nat.le_of_lt_succ
  rw [Nat.div_lt_iff_lt_mul hpr.pos,Nat.succ_mul,Nat.mul_comm (k+2)]
  omega

theorem layers_eventual {a : ℝ} (ha : a < 1) (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, layers n K ⊆ band n a 1 := by
  have ht := (tendsto_rpow_atTop (sub_pos.mpr ha)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [eventually_gt_atTop (0:ℕ),ht.eventually (eventually_gt_atTop ((K:ℝ)+1))]
    with n hn hm
  intro p hp
  obtain ⟨ht',hu⟩ := mem_sdiff.mp hp
  obtain ⟨hpn,hpr⟩ := Nat.mem_primesLE.mp ht'
  have hg : (n:ℝ) < p*((K:ℝ)+1) := by
    exact_mod_cast (show n < p*(K+1) from lt_of_not_ge fun h => hu (mem_lower.mpr ⟨h,hpr⟩))
  change (K:ℝ)+1 < (n:ℝ)^((1:ℝ)-a) at hm
  have hn' := Nat.cast_pos (α := ℝ) |>.mpr hn
  rw [Real.rpow_sub hn', Real.rpow_one, lt_div_iff₀ (Real.rpow_pos_of_pos hn' a),mul_comm] at hm
  rw [mem_band,Real.rpow_one]
  exact ⟨⟨(mul_lt_mul_iff_left₀ (by positivity : 0 < (K:ℝ)+1)).mp (hm.trans hg),
    Nat.cast_le.mpr hpn⟩,hpr⟩

theorem layer_limit (k : ℕ) :
    Tendsto (fun n => normFactor n * (layer n k).card) atTop
      (𝓝 (((k:ℝ)+1)⁻¹ - ((k:ℝ)+2)⁻¹)) := by
  have he (n i : ℕ) : (lower n i).card = Nat.primeCounting ⌊((i:ℝ)+1)⁻¹ * n⌋₊ :=
    Nat.primesLE_card_eq_primeCounting _
  have hf := (prime_fraction (show (0:ℝ) < ((k:ℝ)+1)⁻¹ by positivity)).sub
    (prime_fraction (show (0:ℝ) < (((k+1:ℕ):ℝ)+1)⁻¹ by positivity))
  rw [Nat.cast_add,Nat.cast_one,show (k:ℝ)+1+1 = (k:ℝ)+2 by ring] at hf
  refine hf.congr' ?_
  filter_upwards with n
  rw [layer,card_sdiff_of_subset (lower_anti n k), Nat.cast_sub (card_le_card (lower_anti n k)),
    he, he, mul_sub,Nat.cast_add,Nat.cast_one,show (k:ℝ)+1+1 = (k:ℝ)+2 by ring]

end Erdos688.Repair

