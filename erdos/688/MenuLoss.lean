import MenuMargin

/-!
# Consecuencia de la condición de listas para cualquier asignación libre

El orden de los cuantificadores permite variar las clases libres después
de elegir la familia de listas y también variar la familia con n.
-/
namespace Erdos688.MenuBound
open Finset Anchor Bands Filter Topology Redundancy

/-- La hipótesis de (13) es la única que depende de los perfiles. -/
theorem loss_eventually {d w : ℝ} (hd : 0 < d) (hw : w < s^2/2-1/d) :
    ∀ᶠ n : ℕ in atTop, Lists n d →
      ∀ a : ℕ → ℕ, (n:ℝ)*w < (lost n (P n) a : ℝ) := by
  filter_upwards [eventually_gt_atTop (0:ℕ), margin_eventually hw, pair_lower_eventually,
    mass_gap_eventually, tendsto_r.eventually_const_lt (show (0:ℝ) < 1 by norm_num)]
    with n hn hmargin hl hgap hr
  rintro ⟨M,hm,hsize,hcap⟩
  have ha := alpha_pos hn
  refine Sieve.loss_forced (admissible hn) (height_pos n) (product_bound hn) hm
    (density_range hn hsize) (mul_nonneg ha.le hr.le) ha.le
    (by norm_num : (1:ℝ) ≤ 40) (by positivity) hl hgap hmargin ?_
  intro A hA hmass b hb
  have h := hcap A hA hmass b hb
  rw [mul_one_div]
  exact (le_div_iff₀ hd).mpr (by rwa [mul_comm])

/-- La banda usada para el test está contenida en cada banda de cobertura
que comience en un exponente menor o igual que u. -/
theorem subband {c : ℝ} (hc : c ≤ u) {n : ℕ} (hn : 1 ≤ n) :
    P n ⊆ band n c 1 := by
  intro p hp
  obtain ⟨⟨h₁,h₂⟩,hp'⟩ := (mem_band _ _ _ _).mp hp
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  exact (mem_band _ _ _ _).mpr ⟨⟨(Real.rpow_le_rpow_of_exponent_le hn' hc).trans_lt h₁,
    h₂.trans (Real.rpow_le_rpow_of_exponent_le hn' (by norm_num [v]))⟩,hp'⟩

theorem extended_loss_eventually {d w c : ℝ} (hd : 0 < d) (hw : w < s^2/2-1/d)
    (hc : c ≤ u) :
    ∀ᶠ n : ℕ in atTop, Lists n d →
      ∀ a : ℕ → ℕ, (n:ℝ)*w < (lost n (band n c 1) a : ℝ) := by
  filter_upwards [loss_eventually hd hw, eventually_ge_atTop (1:ℕ)] with n hh hn hl a
  refine (hh hl a).trans_le (Nat.cast_le.mpr ?_)
  refine sum_le_sum fun m _ => Nat.sub_le_sub_right ?_ 1
  exact Sync.degree_mono (subband hc hn) a m

/-- Ninguna posición falta en la banda de un testigo de la cobertura. -/
theorem missing_empty {c : ℝ} {a : ℕ → ℕ} {n : ℕ}
    (h : ∀ m : ℕ, 1 ≤ m → m ≤ n → ∃ p : ℕ, p.Prime ∧ (n:ℝ)^c < p ∧ p ≤ n ∧
      a p ≡ m [MOD p]) :
    missing n (band n c 1) a = ∅ := by
  apply eq_empty_of_forall_notMem
  intro m hm
  obtain ⟨hi,hz⟩ := mem_filter.mp hm
  obtain ⟨hl,hu⟩ := List.mem_range'_1.mp (List.mem_toFinset.mp hi)
  obtain ⟨p,hp,hcut,hpn,hmod⟩ := h m hl (by omega)
  have he : p ∈ band n c 1 := by
    rw [mem_band,Real.rpow_one]
    exact ⟨⟨hcut,Nat.cast_le.mpr hpn⟩,hp⟩
  apply (Nat.ne_of_gt (show 0 < Energy.degree (band n c 1) a m from ?_)) hz
  exact card_pos.mpr ⟨p,mem_filter.mpr ⟨he,hmod⟩⟩

#print axioms loss_eventually
#print axioms subband
#print axioms extended_loss_eventually
#print axioms missing_empty

end Erdos688.MenuBound
