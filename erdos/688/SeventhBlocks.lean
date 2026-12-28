import SeventhProduct

/-!
# Erdős 688 · Repetir una cota local en bloques enteros

Una clase por primo se traslada restando el comienzo del bloque.
Las clases de la fila están fijadas antes de elegir los bloques.
El último bloque, que puede estar incompleto, se descarta.
-/

namespace Erdos688.Seventh
open Finset Local

private theorem cover_mono {m M : ℕ} (hm : m ≤ M) (p : ℕ) (b : ℕ → ℕ) :
    covered m p b ⊆ covered M p b := by
  intro i hi
  obtain ⟨hl,q,hq,he⟩ := mem_filter.mp hi
  obtain ⟨hi₀,hi₁⟩ := mem_Icc.mp hl
  obtain ⟨hqm,hpr⟩ := mem_filter.mp hq
  obtain ⟨hpq,hqu⟩ := mem_Ioc.mp hqm
  exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hi₀,hi₁.trans hm⟩,
    q,mem_filter.mpr ⟨mem_Ioc.mpr ⟨hpq,hqu.trans hm⟩,hpr⟩,he⟩

private theorem append_block (a m p : ℕ) (b : ℕ → ℕ) :
    ∃ g : ℕ → ℕ, (covered a p b).card + (covered m p g).card ≤
        (covered (a+m) p b).card := by
  let g := fun q => b q + q - a % q
  let Y := (covered m p g).image (fun i => a+i)
  have hy : Y.card = (covered m p g).card :=
    card_image_of_injective _ fun _ _ he => Nat.add_left_cancel he
  have hd : Disjoint (covered a p b) Y := by
    refine disjoint_left.mpr ?_
    intro i hi hu
    obtain ⟨j,hj,hij⟩ := mem_image.mp hu
    have hu' := (mem_Icc.mp (mem_filter.mp hi).1).2
    have hl := (mem_Icc.mp (mem_filter.mp hj).1).1
    omega
  have hs : Y ⊆ covered (a+m) p b := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨hr,q,hq,he⟩ := mem_filter.mp hi
    obtain ⟨hi₁,him⟩ := mem_Icc.mp hr
    obtain ⟨hqm,hpr⟩ := mem_filter.mp hq
    obtain ⟨hpq,hqu⟩ := mem_Ioc.mp hqm
    refine mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega,by omega⟩,q,
      mem_filter.mpr ⟨mem_Ioc.mpr ⟨hpq,by omega⟩,hpr⟩,?_⟩
    have hz : (a + g q) % q = b q % q := by
      have := Nat.mod_lt a hpr.pos
      rw [← Nat.mod_add_mod, show a % q + g q = b q + q by unfold g; omega,
        Nat.add_mod_right]
    exact hz.symm.trans (Nat.ModEq.add_left a (show g q ≡ i [MOD q] from he))
  refine ⟨g,?_⟩
  rw [← hy, ← card_union_of_disjoint hd]
  exact card_le_card (union_subset (cover_mono (Nat.le_add_right _ _) _ _) hs)

/-- El número v de bloques no tiene por qué ser acotado. -/
theorem tile {m p : ℕ} {d : ℝ}
    (h : ∀ g, d * m ≤ ((covered m p g).card : ℝ)) (v : ℕ) (b : ℕ → ℕ) :
    (v:ℝ) * (d*m) ≤ ((covered (v*m) p b).card : ℝ) := by
  induction v with
  | zero => simp
  | succ v ih =>
    obtain ⟨g,hg⟩ := append_block (v*m) m p b
    have hh := Nat.cast_le (α := ℝ) |>.mpr hg
    rw [Nat.cast_add] at hh
    rw [Nat.succ_mul, Nat.cast_succ, add_mul, one_mul]
    exact (add_le_add ih (h g)).trans hh

def width : ℕ := 10000000
noncomputable def fee : ℝ := (6/7+eta) * (1+eta)^2

private theorem discard {R t : ℝ} {v m : ℕ} (ht : 1 ≤ t)
    (hv : width ≤ v) (hl : (v:ℝ)*m ≤ R) (hu : R ≤ ((v:ℝ)+1)*m) :
    (1-cap*t)*R ≤ (v:ℝ)*((1-fee*t)*m) := by
  have hprice : fee + eta ≤ cap := by norm_num [fee,cap,eta]
  have hv' : (width:ℝ) ≤ v := by exact_mod_cast hv
  have hgap : 1 ≤ (v:ℝ)*(cap-fee) := by
    calc
      (1:ℝ) = width * eta := by norm_num [width,eta]
      _ ≤ _ := mul_le_mul hv' (by linarith only [hprice]) eta_pos.le (Nat.cast_nonneg _)
  have h₁ := mul_le_mul_of_nonneg_left hl (mul_nonneg cap_pos.le (zero_le_one.trans ht))
  have h₂ := mul_le_mul_of_nonneg_right
    (one_le_mul_of_one_le_of_one_le hgap ht) (Nat.cast_nonneg m : (0:ℝ) ≤ m)
  linarith only [h₁,h₂,hu]

theorem blocks {n p m : ℕ} {t : ℝ} (hp : 0 < p) (hm : 0 < m)
    (hv : width * m ≤ n / p) (ht : 1 ≤ t)
    (hc : ∀ g, (1-fee*t)*m ≤ ((covered m p g).card : ℝ)) (b : ℕ → ℕ) :
    (1-cap*t) * ((n:ℝ)/p) ≤ ((covered (n/p) p b).card : ℝ) := by
  let v := (n/p)/m
  have hv' : width ≤ v := (Nat.le_div_iff_mul_le hm).mpr hv
  have hl : v*m ≤ n/p := Nat.div_mul_le_self _ _
  have hx : n < (v+1)*m*p := by
    have hu : n/p < (v+1)*m := by
      rw [add_mul, one_mul]
      exact Nat.lt_div_mul_add hm
    exact (Nat.div_lt_iff_lt_mul hp).mp hu
  have hu : (n:ℝ)/p ≤ ((v:ℝ)+1)*m := by
    rw [div_le_iff₀ (by positivity : 0 < (p:ℝ))]
    exact_mod_cast hx.le
  have hlo : (v:ℝ)*m ≤ (n:ℝ)/p := by
    rw [le_div_iff₀ (by positivity : 0 < (p:ℝ))]
    exact_mod_cast (Nat.le_div_iff_mul_le hp).mp hl
  exact (discard ht hv' hlo hu).trans
    ((tile hc v b).trans (Nat.cast_le.mpr (card_le_card (cover_mono hl p b))))

#print axioms tile
#print axioms blocks
end Erdos688.Seventh
