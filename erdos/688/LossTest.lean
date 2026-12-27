import LossDyad

/-!
# Consecuencias para la capacidad y el supremo

Se requiere una sola cota inferior de n para todos los cortes del
intervalo. El resultado respeta la desigualdad estricta de los primos.
-/
open Filter Topology
namespace Erdos688.Pack
open Finset Energy Window PrimeBridge Bands Sync Redundancy

noncomputable def certifiedLoss (n : ℕ) (c : ℝ) : ℝ :=
  (n:ℝ)^(lossPower c)/(1048576*(Real.log n)^2)

theorem loss_convert {n : ℕ} {s w c : ℝ} (hn : 1 < n)
    (hs : (n:ℝ)^c ≤ s*Real.log n)
    (hw : s^2*(n:ℝ)^(1-2*c) ≤ 1048576*(n:ℝ)^(1-lossPower c)*w) :
    certifiedLoss n c ≤ w := by
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have h0 := zero_lt_one.trans hn'
  have hl := Real.log_pos hn'
  have hp := mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (Real.rpow_nonneg h0.le _) hs 2)
    (Real.rpow_nonneg h0.le (1-2*c))
  have hi : ((n:ℝ)^c)^2*(n:ℝ)^(1-2*c) = n := by
    rw [pow_two,← Real.rpow_add h0,← Real.rpow_add h0,show c+c+(1-2*c)=1 by ring,
      Real.rpow_one]
  rw [hi,mul_pow] at hp
  unfold certifiedLoss
  apply (div_le_iff₀ (by positivity)).mpr
  apply (mul_le_mul_iff_right₀ (Real.rpow_pos_of_pos h0 (1-lossPower c))).mp
  rw [← Real.rpow_add h0,show 1-lossPower c+lossPower c = 1 by ring,Real.rpow_one]
  linarith only [hp,mul_le_mul_of_nonneg_right hw (sq_nonneg (Real.log n))]

theorem uniform_certified_loss :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), ∀ a : ℕ → ℕ,
      certifiedLoss n c ≤ lost n (band n c 1) a := by
  filter_upwards [eventually_gt_atTop (1:ℕ),dyad_data,dyad_scales] with
    n hn hf hg c hc a
  obtain ⟨hp,hs,hl,ht⟩ := hf c hc
  obtain ⟨hb,ha⟩ := hg c hc
  exact loss_convert hn hl (endpoint_loss a hn hc.1 hb ha hp hs hp (ht a))

theorem loss_036 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^(0.932:ℝ)/(1048576*(Real.log n)^2) ≤ lost n (band n (9/25) 1) a := by
  filter_upwards [uniform_certified_loss] with n h a
  have he : lossPower (9/25) = 0.932 := by norm_num [lossPower,min_def]
  simpa only [certifiedLoss,he] using h (9/25) ⟨le_rfl,by norm_num⟩ a

theorem loss_exp :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      (n:ℝ)^((14-13*Real.exp (-1))/10)/(1048576*(Real.log n)^2) ≤
        lost n (band n (Real.exp (-1)) 1) a := by
  have hl : 9/25 ≤ Real.exp (-1) := by
    rw [Real.exp_neg,← one_div]
    exact (le_div_iff₀ (Real.exp_pos _)).mpr (by linarith [Real.exp_one_lt_d9])
  have hu : Real.exp (-1) < 0.36788 := exp_36788
  have he : lossPower (Real.exp (-1)) = (14-13*Real.exp (-1))/10 :=
    min_eq_left (by linarith)
  filter_upwards [uniform_certified_loss] with n h a
  simpa only [certifiedLoss,he] using h _ ⟨hl,by linarith⟩ a

theorem certified_capacity :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), ∀ a : ℕ → ℕ,
      (n:ℝ)+certifiedLoss n c ≤
        (nominal n (band n c 1):ℝ)+(missing n (band n c 1) a).card := by
  filter_upwards [uniform_certified_loss] with n h c hc a
  refine (add_le_add (le_refl (n:ℝ)) (h c hc a)).trans ?_
  exact_mod_cast lost_le (n:=n) (P:=band n c 1) a (fun p h => ((mem_band ..).mp h).2.pos)

theorem cover_no_missing {n : ℕ} {c : ℝ} (h : Erdos688Prop n c) :
    ∃ a : ℕ → ℕ, missing n (band n c 1) a = ∅ := by
  obtain ⟨a,ha⟩ := h
  refine ⟨a,eq_empty_of_forall_notMem ?_⟩
  intro m hm
  obtain ⟨hm,hz⟩ := mem_filter.mp hm
  obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp hm)
  obtain ⟨p,hp,hcp,hpn,hm⟩ := ha m hl (by omega)
  have hmem : p ∈ band n c 1 := by
    rw [mem_band,Real.rpow_one]
    exact ⟨⟨hcp,Nat.cast_le.mpr hpn⟩,hp⟩
  exact (Nat.ne_of_gt (show 0 < degree (band n c 1) a m from
    card_pos.mpr ⟨p,mem_filter.mpr ⟨hmem,hm⟩⟩)) hz

theorem certified_cover_capacity :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5), Erdos688Prop n c →
      (n:ℝ)+certifiedLoss n c ≤ (nominal n (band n c 1):ℝ) := by
  filter_upwards [certified_capacity] with n h c hc he
  obtain ⟨a,ha⟩ := cover_no_missing he
  simpa only [ha,card_empty,Nat.cast_zero,add_zero] using h c hc a

theorem certified_cut_test :
    ∀ᶠ n : ℕ in atTop, ∀ c ∈ Set.Icc (9/25:ℝ) (2/5),
      (nominal n (band n c 1):ℝ) < (n:ℝ)+certifiedLoss n c → epsilonFunction n ≤ c := by
  filter_upwards [certified_cover_capacity,eventually_gt_atTop (0:ℕ)] with n h hn c hc he
  exact sup_le_of_no_cover hn (le_trans (by norm_num) hc.1) (fun ha => he.not_ge (h c hc ha))

#print axioms loss_convert
#print axioms uniform_certified_loss
#print axioms loss_036
#print axioms loss_exp
#print axioms certified_capacity
#print axioms cover_no_missing
#print axioms certified_cover_capacity
#print axioms certified_cut_test
end Erdos688.Pack
