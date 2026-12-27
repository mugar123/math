import MenuNumber

/-!
# Consecuencias numéricas y obstrucción en todas las familias

Los resultados superiores sobre el exponente presuponen la existencia
de familias de listas con el tope simultáneo. La implicación desde pocos
huecos hacia una violación del tope vale para todas las familias.
-/
namespace Erdos688.MenuBound
open Finset Anchor Bands Filter Topology Redundancy Energy

theorem bound24 (hl : ∀ᶠ n : ℕ in atTop, Lists n 24) :
    limsup epsilonFunction atTop < 3676258/10000000 ∧
    limsup epsilonFunction atTop < Real.exp (-1) := by
  have hh := limsup_le_threshold (by norm_num : (0:ℝ) < 24)
    (threshold24_lt.trans (by norm_num [u])) hl
  refine ⟨hh.trans_lt threshold24_lt, hh.trans_lt (Real.exp_lt_exp.mpr ?_)⟩
  linarith only [gain24]

theorem bound49 (hl : ∀ᶠ n : ℕ in atTop, Lists n 49) :
    limsup epsilonFunction atTop < 3598931/10000000 ∧
    limsup epsilonFunction atTop < 3599/10000 := by
  have hh := limsup_le_threshold (by norm_num : (0:ℝ) < 49)
    (threshold49_lt.trans (by norm_num [u])) hl
  exact ⟨hh.trans_lt threshold49_lt, hh.trans_lt (threshold49_lt.trans (by norm_num))⟩

theorem holes49 :
    ∀ᶠ n : ℕ in atTop, Lists n 49 →
      ∀ a : ℕ → ℕ, (n:ℝ)*(297/1000000) < ((missing n (band n (9/25) 1) a).card : ℝ) :=
  holes_eventually (by norm_num) (by norm_num) (by norm_num [u]) room49

/-- El presupuesto de huecos limita la pérdida real, uniforme en a. -/
theorem budget_eventually {c h w : ℝ} (hc : 0 < c) (hu : c ≤ u)
    (hw : h + Real.log (1/c) - 1 < w) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, ((missing n (band n c 1) a).card:ℝ) ≤ n*h →
      (lost n (P n) a:ℝ) ≤ n*w := by
  have ht := tendsto_band_ceil (P:=fun n => (band n c 1).toList)
    (fun _ => nodup_toList _) (fun _ _ => toList_toFinset _) hc
    (hu.trans_lt (by norm_num [u])) le_rfl
  have ht' := ht.eventually_lt_const
    (show Real.log (1/c) < 1 + w - h by linarith only [hw])
  filter_upwards [ht', eventually_gt_atTop (0:ℕ)] with n hn₁ hn a hh
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  have hn₂ : (nominal n (band n c 1) : ℝ) < (1+w-h)*n :=
    (div_lt_iff₀ hn').mp hn₁
  have he := lost_le (n:=n) (P:=band n c 1) a
    (fun p hp => ((mem_band _ _ _ _).mp hp).2.pos)
  have he' : (n:ℝ) + (lost n (band n c 1) a:ℝ) ≤
      (nominal n (band n c 1):ℝ) + ((missing n (band n c 1) a).card:ℝ) := by
    exact_mod_cast he
  have he'' : lost n (P n) a ≤ lost n (band n c 1) a :=
    sum_le_sum fun m _ => Nat.sub_le_sub_right (Sync.degree_mono (subband hu hn) a m) 1
  refine (Nat.cast_le.mpr he'').trans ?_
  linarith only [he',hn₂,hh]

/-- Las clases testigo salen de la asignación dada, trasladada por el
mismo entero para todos los primos conservados. -/
theorem translated_necessary {d c h : ℝ} (hd : 0 < d) (hc : 0 < c) (hu : c ≤ u)
    (hh : h < 1 + gain d - Real.log (1/c)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, ((missing n (band n c 1) a).card:ℝ) ≤ n*h →
      ∀ M : ℕ → Finset ℕ, (∀ p ∈ P n, ∀ b ∈ M p, b < p) →
      (∀ p ∈ P n, (M p).card = ⌊α n * p⌋₊) →
      ∃ j < H n, ∃ A : Finset ℕ, A ⊆ P n ∧ Sync.weight A ≤ 3/10 * α n ∧
        (∀ p ∈ A, (a p + j) % p ∈ M p) ∧
        n*α n^3 < d * ∑ x ∈ Icc 1 n, (B (degree A (translate a j) x) : ℝ) := by
  obtain ⟨w, hw₁, hw₂⟩ := exists_between
    (show h + Real.log (1/c) - 1 < gain d by linarith only [hh])
  filter_upwards [eventually_gt_atTop (0:ℕ), margin_eventually (k:=1/d) hw₂,
    pair_lower_eventually, mass_gap_eventually, budget_eventually hc hu hw₁,
    tendsto_r.eventually_const_lt (show (0:ℝ) < 1 by norm_num)]
    with n hn hmargin hl hgap hw hr a ha M hm hsize
  have hα := alpha_pos hn
  obtain ⟨j,hj,A,hA,hw',hm',ht⟩ := Sieve.menu_shift (admissible hn) (height_pos n)
    (product_bound hn) hm (density_range hn hsize) (hw a ha) (mul_nonneg hα.le hr.le)
    hα.le (by norm_num : (1:ℝ) ≤ 40) (by positivity) hl hgap hmargin
  refine ⟨j,hj,A,hA,hw',hm',?_⟩
  rw [mul_one_div] at ht
  rw [mul_comm d]
  exact (div_lt_iff₀ hd).mp ht

theorem translated49 :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      ((missing n (band n (9/25) 1) a).card:ℝ) ≤ n*(297/1000000) →
      ∀ M : ℕ → Finset ℕ, (∀ p ∈ P n, ∀ b ∈ M p, b < p) →
      (∀ p ∈ P n, (M p).card = ⌊α n * p⌋₊) →
      ∃ j < H n, ∃ A : Finset ℕ, A ⊆ P n ∧ Sync.weight A ≤ 3/10 * α n ∧
        (∀ p ∈ A, (a p + j) % p ∈ M p) ∧
        n*α n^3 < 49 * ∑ x ∈ Icc 1 n, (B (degree A (translate a j) x) : ℝ) :=
  translated_necessary (by norm_num) (by norm_num) (by norm_num [u]) room49

#print axioms bound24
#print axioms bound49
#print axioms holes49
#print axioms budget_eventually
#print axioms translated_necessary
#print axioms translated49

end Erdos688.MenuBound
