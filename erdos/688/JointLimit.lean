import JointScale

/-!
# Posiciones con muchos aciertos en dos grupos a la vez

Los grupos de primos pueden depender de las clases y solaparse entre sí.
El umbral de aciertos se puede elegir después de conocer la pérdida W.
-/
open Filter Topology
namespace Erdos688.Sync
open Finset Window Redundancy Energy PrimeBridge Bands

theorem power_dominates {n k : ℕ} {u : ℝ} (hn : 1 ≤ n) (hu : 1 ≤ k*u) :
    (n:ℝ) ≤ ((n:ℝ)^u)^k := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  rw [← Real.rpow_mul_natCast (Nat.cast_nonneg n)]
  rw [mul_comm] at hu
  simpa only [Real.rpow_one] using Real.rpow_le_rpow_of_exponent_le hn' hu

theorem scale_inputs {n : ℕ} (hn : 1 ≤ n) {x b c : ℝ} {S T : Finset ℕ}
    (hx : 1 ≤ 3*x) (hb : 1 ≤ 2*b) (hs : S ⊆ band n c x) (ht : T ⊆ band n c b)
    {w : ℝ} (ha : w ≤ n) (hw : weight T ≤ 2) :
    (S.card:ℝ)^3+w ≤ 2*((n:ℝ)^x)^3 ∧
    (n:ℝ)*weight T^2+(T.card:ℝ)^2 ≤ 5*((n:ℝ)^b)^2 := by
  constructor
  · have hs' := pow_le_pow_left₀ (Nat.cast_nonneg _) (band_card_power n hs) 3
    have hx' := power_dominates (k:=3) (u:=x) hn (by push_cast;exact hx)
    linarith
  · have ht' := pow_le_pow_left₀ (Nat.cast_nonneg _) (band_card_power n ht) 2
    have hb' := power_dominates (k:=2) (u:=b) hn (by push_cast;exact hb)
    have hw' := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (weight_nonneg T) hw 2)
      (Nat.cast_nonneg (α:=ℝ) n)
    linarith

theorem adaptive_shared {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {x b δ : ℝ}
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hd : 0 < δ) (hx : 1 ≤ 3*x) (hb : 1 ≤ 2*b) (hxb : x+b < 1) :
    ∀ᶠ i in l, ∀ (K : ℕ) (S T : Finset ℕ),
      ((K:ℝ)+1)*lost (N i) (band (N i) (c i) 1) (a i) ≤ δ^2/6*N i →
      S ⊆ band (N i) (c i) x → T ⊆ band (N i) (c i) b → δ ≤ weight S → δ ≤ weight T →
      (δ^2/2)^6*(N i:ℝ)^(6*(1-x-b)) ≤ 500*((shared (N i) K S T (a i)).card:ℝ) := by
  let ε := δ^2/6
  have he : 0 < ε := by unfold ε;positivity
  have hw := loss_tends_zero hN hc hu
  filter_upwards [hN.eventually (eventually_gt_atTop (1:ℕ)),
    hc.eventually_const_lt Moment.cut_lt_exp_neg_one, hN.eventually weight_two,
    hN.eventually (diag_small he), hN.eventually (product_small hxb he),
    hw.eventually_lt_const (show (0:ℝ)<1 by norm_num)]
    with i hi hci h2 hdi hprod hl K S T hl2 hs ht hS hT
  let P := band (N i) (c i) 1
  have hn : (0:ℝ)<N i := Nat.cast_pos.mpr (by omega)
  have hsp : S ⊆ P := hs.trans (band_inside hi.le le_rfl (by linarith))
  have htp : T ⊆ P := ht.trans (band_inside hi.le le_rfl (by linarith))
  have hp0 : P ⊆ band (N i) (9/25) 1 := band_inside hi.le hci.le le_rfl
  have hP (p) (hp : p ∈ P) := ((mem_band ..).mp hp).2
  have hSa (p) (hp : p ∈ S) : Admissible (N i) p := by
    have H := hp0 (hsp hp)
    rw [← primes_eq_band (N i) hi] at H
    exact (mem_primes (N i) p).mp (List.mem_toFinset.mp H)
  have hweightT := (weight_mono (htp.trans hp0)).trans h2
  have hdiag : diag (S ∩ T) ≤ ε :=
    (diag_mono (inter_subset_left.trans (hsp.trans hp0))).trans hdi
  have hprod' := (mul_le_mul (band_card_power (N i) hs) (band_card_power (N i) ht)
    (Nat.cast_nonneg _) (Real.rpow_nonneg (Nat.cast_nonneg _) _)).trans hprod
  have hwt : δ^2 ≤ weight S * weight T := by
    rw [sq]
    exact mul_le_mul hS hT hd.le (hd.le.trans hS)
  have hl1 : (lost (N i) P (a i):ℝ) ≤ N i := by
    simpa only [one_mul] using ((div_lt_iff₀ hn).mp hl).le
  have hmain : (δ^2/2)*(N i:ℝ) ≤ (N i:ℝ)*(weight S*weight T-diag (S ∩ T)) -
      S.card*(T.card:ℝ)-((K:ℝ)+1)*lost (N i) P (a i) := by
    have hf := mul_le_mul_of_nonneg_left (sub_le_sub hwt hdiag) hn.le
    unfold ε at hf hprod'
    unfold P
    linarith only [hf,hprod',hl2]
  have hf := finite_shared K (a i) hP hsp htp hSa (by positivity) hmain
  have ⟨hA,hB⟩ := scale_inputs hi.le hx hb hs ht hl1 hweightT
  apply scale_support (Nat.zero_lt_of_lt hi)
  refine hf.trans ?_
  gcongr

theorem eventual_shared {ι : Type*} {l : Filter ι} {N : ι → ℕ} {c : ι → ℝ}
    {a : ι → ℕ → ℕ} {x b δ : ℝ} (K : ℕ)
    (hN : Tendsto N l atTop) (hc : Tendsto c l (𝓝 (Real.exp (-1))))
    (hu : Tendsto (fun i => ((missing (N i) (band (N i) (c i) 1) (a i)).card:ℝ) / N i)
      l (𝓝 0)) (hd : 0 < δ) (hx : 1 ≤ 3*x) (hb : 1 ≤ 2*b) (hxb : x+b < 1) :
    ∀ᶠ i in l, ∀ S T : Finset ℕ, S ⊆ band (N i) (c i) x → T ⊆ band (N i) (c i) b →
      δ ≤ weight S → δ ≤ weight T →
      (δ^2/2)^6*(N i:ℝ)^(6*(1-x-b)) ≤ 500*((shared (N i) K S T (a i)).card:ℝ) := by
  filter_upwards [adaptive_shared hN hc hu hd hx hb hxb, (loss_tends_zero hN hc hu).eventually_lt_const
    (show 0<δ^2/6/((K:ℝ)+1) by positivity), hN.eventually (eventually_gt_atTop (0:ℕ))]
    with i hf hw hn S T
  apply hf K S T
  rw [mul_comm]
  exact ((div_lt_div_iff₀ (Nat.cast_pos.mpr hn) (by positivity : 0<(K:ℝ)+1)).mp hw).le

#print axioms scale_inputs
#print axioms adaptive_shared
#print axioms eventual_shared
end Erdos688.Sync
