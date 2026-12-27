import UpperWitnessLimit

/-!
# Consecuencias numéricas condicionales de los dos perfiles de B-222

Las entradas A y B usan los mínimos de los perfiles y cotas inferiores
truncadas hacia abajo a diez decimales. No se formaliza aquí el barrido
racional ni la estimación de la suma de precios sobre primos.
-/

namespace Erdos688.Witness
open Finset Center Filter Topology

variable {wA MA wB MB : ℕ → ℕ → ℝ}

def ProfileA (w M : ℕ → ℕ → ℝ) : Prop :=
  Estimate 0 (window (92/100)) w M (1297514/10000000) (372820244/10000000000)

def ProfileB (w M : ℕ → ℕ → ℝ) : Prop :=
  Estimate 0 (window (75/100)) w M (873109/10000000) (35738426/10000000000)

/-- El precio fuera de la ventana A es uno en el extremo derecho de B-222.
Basta una cota por debajo para pasar de esa ventana a toda la mitad superior. -/
theorem numerical_holes (ha : ProfileA wA MA) (hb : ProfileB wB MB)
    (he : ∀ᶠ n in atTop, ∀ p ∈ freePrimes n \ window (92/100) n, 1 ≤ MA n p) :
    ∀ᶠ n in atTop, ∀ a : ℕ → ℕ,
      53728/100000 < normFactor n * (holes n (allowed 0 n) (freePrimes n) a).card ∧
      45728/100000 < normFactor n * (holes n (allowed 0 n) (window (92/100) n) a).card ∧
      25357/100000 < normFactor n * (holes n (allowed 0 n) (window (75/100) n) a).card := by
  have h₁ := eventual_holes (extend_estimate ha he) free_count
    (c := 53728/100000) (by norm_num)
  have h₂ := eventual_holes ha (window_limit ⟨by norm_num,by norm_num⟩)
    (c := 45728/100000) (by norm_num)
  have h₃ := eventual_holes hb (window_limit ⟨by norm_num,by norm_num⟩)
    (c := 25357/100000) (by norm_num)
  filter_upwards [h₁,h₂,h₃] with n hh₁ hh₂ hh₃ a
  exact ⟨hh₁ a,hh₂ a,hh₃ a⟩

/-- El mismo reparto y los mismos extremos dan las dos filas de la tabla.
La última fracción se refiere a todos los primos de la mitad superior. -/
theorem numerical_pairs (ha : ProfileA wA MA) (hb : ProfileB wB MB) :
    ∀ᶠ n in atTop, ∀ a f : ℕ → ℕ,
      Dealt (covered n (allowed 0 n) (freePrimes n) a) (freePrimes n) a f →
      normFactor n * (finalHoles n (allowed 0 n) a).card ≤ 2/1000000 →
      ∃ x, Matching (covered n (allowed 0 n) (freePrimes n) a) (freePrimes n) f x ∧
        Demand n (allowed 0 n) (window (92/100) n) a f x (wA n) (3728/100000) (887/10000) ∧
        Demand n (allowed 0 n) (window (75/100) n) a f x (wB n) (357/100000) (142/10000) ∧
        (745/10000:ℝ) * (freePrimes n).card <
          (positive (covered n (allowed 0 n) (window (92/100) n) a)
            (window (92/100) n) f (wA n)).card := by
  have h₁ := eventual_pairs ha (window_subset _) (window_limit ⟨by norm_num,by norm_num⟩)
    (δ := 2/1000000) (d := 3728/100000) (r := 887/10000) (by norm_num) (by norm_num)
  have h₂ := eventual_pairs hb (window_subset _) (window_limit ⟨by norm_num,by norm_num⟩)
    (δ := 2/1000000) (d := 357/100000) (r := 142/10000) (by norm_num) (by norm_num)
  have h₃ := fraction free_count (r := 745/10000) (d := 3728/100000) (by norm_num)
  filter_upwards [h₁,h₂,h₃] with n hh₁ hh₂ hh₃ a f hf hv
  obtain ⟨x,hx⟩ := exists_matching covered_subset (Subset.refl _) hf
  have hc := hh₁ a f x hf hx hv
  exact ⟨x,hx,hc,hh₂ a f x hf hx hv,hh₃ _ hc.count⟩

/-- Según el §6 de la revisión de B-222, basta el mínimo global de A y
su mínimo en el tramo central. Se incluyen todas las parejas cortas,
sin imponerles todavía el umbral de B. -/
theorem nested_pairs {n : ℕ} {P : Finset ℕ} {a f : ℕ → ℕ} {w : ℕ → ℝ}
    (hg : Dealt (covered n P (window (92/100) n) a) (window (92/100) n) a f)
    (ha : ∀ i ∈ Icc 1 n, 1297514/10000000 ≤ w i)
    (hc : ∀ i ∈ Icc 1 n, n ≤ 8*i → 8*i ≤ 7*n → 9016248/10000000 ≤ w i) :
    doubles (covered n P (window (75/100) n) a) (window (75/100) n) f ⊆
      positive (covered n P (window (92/100) n) a) (window (92/100) n) f w := by
  have ht : window (75/100) n ⊆ window (92/100) n := by
    intro p hp
    obtain ⟨hp,hl⟩ := mem_filter.mp hp
    exact mem_filter.mpr ⟨hp,hl.trans (by norm_num)⟩
  obtain ⟨x,hx⟩ := exists_matching covered_subset (window_subset _ _) hg
  intro p hp
  have hq := (doubles_restrict covered_subset (window_subset _ _) hg (covered_mono ht) ht hp).1
  have hi := covered_subset (endpoints hx hq).1.1
  have hj := covered_subset (endpoints hx hq).2.1
  have htop := window_subset _ _ (mem_filter.mp hp).1
  obtain ⟨hl,hu⟩ := mem_Ioc.mp (mem_filter.mp htop).1
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  have he := (mem_filter.mp (mem_filter.mp hp).1).2
  rw [location,div_le_iff₀ hn] at he
  have hstep : 4*p ≤ 3*n := by
    exact_mod_cast (show (4:ℝ)*p ≤ 3*n by linarith only [he])
  have hj' := (mem_Icc.mp hj).2
  have hne : x p ∉ ({x p+p} : Finset ℕ) := by rw [mem_singleton]; omega
  refine mem_filter.mpr ⟨(mem_filter.mp hq).1,?_⟩
  rw [score,hx.shape p hq,sum_insert hne,sum_singleton]
  by_cases h : n ≤ 8*x p
  · linarith only [hc _ hi h (by omega),ha _ hj]
  · linarith only [ha _ hi,hc _ hj (by omega) (by omega)]

#print axioms numerical_holes
#print axioms numerical_pairs
#print axioms nested_pairs
end Erdos688.Witness
