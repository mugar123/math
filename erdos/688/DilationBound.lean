import DilationLayers

/-!
# De los dos promedios a una cota para la lista residual

Las desigualdades se conservan primero para una reserva finita. Después
se eligen el número de franjas de la reserva y las tolerancias, en ese orden.
-/

namespace Erdos688.Dilation
open Finset Repair Center Bands Filter Topology

noncomputable def loss (n : ℕ) (a : ℝ) (f : ℕ → ℕ) :=
  normFactor n * (missed (Icc 1 n) (band n a 1) f).card

theorem loss_nonneg {n : ℕ} (hn : 1 < n) (a : ℝ) (f : ℕ → ℕ) : 0 ≤ loss n a f :=
  mul_nonneg (factor_pos hn).le (by positivity)

theorem loss_zero {n : ℕ} (hn : 1 < n) {a : ℝ} (h : Few n a 0) : Erdos688Prop n a := by
  obtain ⟨f,hf⟩ := h
  have hc : ((missed (Icc 1 n) (band n a 1) f).card:ℝ) ≤ 0 := by
    apply (mul_le_mul_iff_right₀ (factor_pos hn)).mp
    rwa [mul_zero]
  have he : missed (Icc 1 n) (band n a 1) f = ∅ :=
    card_eq_zero.mp (Nat.eq_zero_of_le_zero (by exact_mod_cast hc))
  refine ⟨f,fun x hl hu => ?_⟩
  have hh : Hit (band n a 1) f x := by
    by_contra ht
    have hm := mem_missed.mpr ⟨mem_Icc.mpr ⟨hl,hu⟩,ht⟩
    rw [he] at hm
    exact notMem_empty _ hm
  obtain ⟨p,hp,heq⟩ := hh
  obtain ⟨⟨hc',hl'⟩,hpr⟩ := (mem_band ..).mp hp
  rw [Real.rpow_one] at hl'
  exact ⟨p,hpr,hc',Nat.cast_le.mp hl',heq⟩

theorem partial_bound {a b s : ℝ} (hba : b < a) (ha : a < 1)
    (law : Estimates a b s) (K : ℕ) {e : ℝ} (he : 0 < e) :
    ∀ᶠ n : ℕ in atTop, ∀ f : ℕ → ℕ,
      Few n b (max 0 ((s+e) * loss n a f - series K (1-s) + K*e)) := by
  filter_upwards [eventually_gt_atTop (1:ℕ),layers_eventual ha K,law K e he] with n hn hl hd
  intro f
  obtain ⟨D,h₁,h₂⟩ := hd f
  have hd' : Disjoint (band n b a) (band n a 1) :=
    disjoint_left.mpr fun _ h h' => ((mem_band ..).mp h').1.1.not_ge ((mem_band ..).mp h).1.2
  obtain ⟨g,hg⟩ := averaged_reassign (X := Icc 1 n) hl hd' D f
  rw [band_union hn hba ha] at hg
  refine ⟨g,(mul_le_mul_of_nonneg_left hg (factor_pos hn).le).trans ?_⟩
  rw [mul_max_of_nonneg _ _ (factor_pos hn).le,mul_zero,mul_sub]
  refine max_le_max le_rfl ?_
  have hfree := free_sum D (band n b a) (cells (Icc 1 n) f) h₂
  have hsurv := live_le D (missed (Icc 1 n) (band n a 1) f) (band n b a)
    (s := s+e) (fun x hx => h₁ x (mem_missed.mp hx).1)
  have h' := mul_le_mul_of_nonneg_left hsurv (factor_pos hn).le
  rw [mul_left_comm (normFactor n) (s+e)] at h'
  unfold loss
  linarith only [h',hfree]

theorem few_mono {n : ℕ} {a s t : ℝ} (h : Few n a s) (hst : s ≤ t) :
    Few n a t := by
  obtain ⟨f,hf⟩ := h
  exact ⟨f,hf.trans hst⟩

theorem full_bound {a b s : ℝ} (hba : b < a) (ha : a < 1)
    (hs : 0 < s) (hs' : s < 1) (law : Estimates a b s) {d : ℝ} (hd : 0 < d) :
    ∀ᶠ n : ℕ in atTop, ∀ f : ℕ → ℕ,
      Few n b (max 0 ((s+d) * loss n a f - (1-s+s*Real.log s) + d)) := by
  obtain ⟨K,hK⟩ := ((series_limit hs hs').eventually_const_lt
    (show 1-s+s*Real.log s-d/2 < 1-s+s*Real.log s by linarith)).exists
  let e := d/2/((K:ℝ)+1)
  have hp : 0 < e := by unfold e; positivity
  have he : ((K:ℝ)+1)*e = d/2 := by
    unfold e
    field_simp
  have heu : e ≤ d := by nlinarith only [he,hd,mul_nonneg (Nat.cast_nonneg (α:=ℝ) K) hp.le]
  filter_upwards [eventually_gt_atTop (1:ℕ),partial_bound hba ha law K hp] with n hn h
  intro f
  refine few_mono (h f) (max_le_max le_rfl ?_)
  have hm := mul_le_mul_of_nonneg_right (add_le_add_right heu s) (loss_nonneg hn a f)
  linarith only [hm,he,hK,hp]

end Erdos688.Dilation
