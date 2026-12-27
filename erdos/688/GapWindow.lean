import GapBand

/-!
# Longitud del intervalo para buscar la traslación

La potencia que se persigue para los huecos sirve a la vez de
longitud de búsqueda, redondeada al entero superior.
-/

open Filter
namespace Erdos688.Gap
open Bands Sync Finset

theorem window_bound {n : ℕ} (hn : 1 ≤ n) {t : ℝ} (ht : 0 ≤ t) :
    1 ≤ ⌈(n:ℝ)^t⌉₊ ∧ (⌈(n:ℝ)^t⌉₊:ℝ) ≤ 2*(n:ℝ)^t := by
  have hn' : 1 ≤ (n:ℝ) := by exact_mod_cast hn
  have hp := Real.one_le_rpow hn' ht
  refine ⟨?_,?_⟩
  · exact_mod_cast hp.trans (Nat.le_ceil _)
  · linarith only [hp,Nat.ceil_lt_add_one (zero_le_one.trans hp)]

theorem square_size {v t κ : ℝ} (u : ℝ) (hv : 2*v < t) (hk : 0 < κ) :
    ∀ᶠ n : ℕ in atTop, ((band n u v).card:ℝ)^2 ≤ (⌈(n:ℝ)^t⌉₊:ℝ)*κ := by
  filter_upwards [eventually_gt_atTop (0:ℕ),
    (power_small (sub_neg.mpr hv)).eventually_lt_const hk] with n hn hs
  have hn' : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  change (n:ℝ)^(2*v-t) < κ at hs
  rw [Real.rpow_sub hn',div_lt_iff₀ (by positivity),mul_comm κ] at hs
  calc
    _ ≤ ((n:ℝ)^v)^2 := pow_le_pow_left₀ (Nat.cast_nonneg _) (band_max ..) _
    _ = (n:ℝ)^(2*v) := by
      rw [← Real.rpow_mul_natCast hn'.le, show v*(↑(2:ℕ):ℝ) = 2*v by push_cast; ring]
    _ ≤ _ := hs.le.trans (mul_le_mul_of_nonneg_right (Nat.le_ceil _) hk.le)

theorem window_pairs {u v t : ℝ} (hu : 0 < u) (huv : u < v) (hv : 2*v < t) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ᶠ n : ℕ in atTop, ((band n u v).card:ℝ)^2 ≤
      (⌈(n:ℝ)^t⌉₊:ℝ) *
        (weight (band n u v) * weight (band n u v) - Sync.diag (band n u v) - κ) := by
  obtain ⟨κ,hk,hm⟩ := room_pairs hu huv
  refine ⟨κ,hk,?_⟩
  filter_upwards [hm,square_size u hv hk] with n hs he
  exact he.trans (mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg _))

#print axioms window_bound
#print axioms square_size
#print axioms window_pairs

end Erdos688.Gap
