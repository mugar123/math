import StairNumbers
import StairLocal
import ThreeCenters

/-!
# Erdős 688 · Una cobertura exige once incidencias

Se cuentan los cruces en una escalera de franjas. La conclusión es uniforme
en los residuos, incluso los de los primos mayores que la raíz de n.
-/

open Filter
namespace Erdos688.Stair

open PrimeBridge Peak Bands Finset

theorem floor_crossing :
    ∀ᶠ n : ℕ in atTop, 622*n ≤
      10000 * ((stair (89/200) n 64).map (fun t => n / (t.1 * t.2))).sum :=
  eventually_floor_lower _ _ (by norm_num) (by norm_num) (by decide)
    (A := 622) (B := 10000) (by decide) (by push_cast; exact lower_crossing)

set_option maxRecDepth 8192 in
theorem floor_half :
    ∀ᶠ n : ℕ in atTop, 4405*n ≤
      100000 * ((stair (1/2) n 128).map (fun t => n / (t.1 * t.2))).sum :=
  eventually_floor_lower _ _ (by norm_num) (by norm_num) (by decide)
    (A := 4405) (B := 100000) (by decide) (by push_cast; exact lower_half)

theorem half_joint :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      4405*n ≤ 100000 * jointCount n a (stair (1/2) n 128) := by
  filter_upwards [floor_half, eventually_gt_atTop (1:ℕ)] with n hf hn a
  exact hf.trans (Nat.mul_le_mul_left _
    (floor_le a (by norm_num) (by norm_num) (by decide) hn))

theorem zero_holes {n : ℕ} {a : ℕ → ℕ} (h : Covers n a) : holes n a = [] := by
  apply List.filter_eq_nil_iff.mpr
  intro m hm
  obtain ⟨hl,hu⟩ := List.mem_range'_1.mp hm
  have := (covers_iff_total n a).mp h m hl (by omega)
  simp [Nat.ne_of_gt this]

/-- Las clases de todos los primos hasta n^(16/25) pasan por los centros de B. -/
def ShortLocated (n : ℕ) (a : ℕ → ℕ) (B : Finset ℕ) : Prop :=
  ∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
    ∃ b ∈ B, a p % p = b % p

theorem short_hits_outside {n m : ℕ} {a : ℕ → ℕ} {B : Finset ℕ}
    (hb : ∀ b ∈ B, b ≤ n) (ha : ShortLocated n a B) (hm : m ≤ n) (hmb : m ∉ B) :
    shortCount n a m ≤ 2 * B.card := by
  let S := (hits (primes n) a m).toFinset.filter fun p : ℕ => (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25)
  let U := fun b : ℕ => S.filter (fun p => b % p = m % p)
  have incl : S ⊆ B.biUnion U := by
    intro p hp
    obtain ⟨hp',hle⟩ := mem_filter.mp hp
    obtain ⟨had,he⟩ := (mem_hits n a m p).mp (List.mem_toFinset.mp hp')
    obtain ⟨b,hb',he'⟩ := ha p had hle
    exact mem_biUnion.mpr ⟨b,hb',mem_filter.mpr ⟨hp,he'.symm.trans he⟩⟩
  have two : ∀ b ∈ B, (U b).card ≤ 2 := by
    intro b hb'
    refine Centers.one_center (hb b hb') hm (fun e => hmb (e.symm ▸ hb')) ?_
    intro p hp
    obtain ⟨hp',he⟩ := mem_filter.mp hp
    exact ⟨((mem_hits n a m p).mp (List.mem_toFinset.mp (mem_filter.mp hp').1)).1,he⟩
  exact (card_le_card incl).trans (card_biUnion_le.trans
    ((sum_le_sum two).trans (by simp [Nat.mul_comm])))

theorem move_short {n : ℕ} {a : ℕ → ℕ} {B : Finset ℕ} {ps : List ℕ}
    (hb : B.Nonempty) (ha : Covers n a)
    (hex : ∀ p : ℕ, Admissible n p → (p:ℝ) ≤ (n:ℝ)^((16:ℝ)/25) →
      (∀ b ∈ B, a p % p ≠ b % p) → p ∈ ps) :
    ∃ a', ShortLocated n a' B ∧ (holes n a').length ≤ exceptionCost n ps := by
  obtain ⟨b,hb⟩ := hb
  let a' := fun p => if p ∈ ps then b else a p
  refine ⟨a',?_,holes_le_exceptionCost ha ?_⟩
  · intro p hp hle
    by_cases h : p ∈ ps
    · exact ⟨b,hb,by simp [a',h]⟩
    · simp only [a',h,ite_false]
      by_contra! hno
      exact h (hex p hp hle hno)
  · intro p _ hne
    by_contra h
    exact hne (by simp [a',h])

/-- Los once aciertos se cuentan solo hasta n^(16/25). -/
noncomputable def crowded (n : ℕ) (a : ℕ → ℕ) :=
  (List.range' 1 n).toFinset.filter fun m =>
    11 ≤ shortCount n a m ∧ 3 ≤ leftCount (89/200) n a m ∧ 3 ≤ rightCount (89/200) n a m

theorem mem_crowded (n : ℕ) (a : ℕ → ℕ) (m : ℕ) :
    m ∈ crowded n a ↔ 1 ≤ m ∧ m ≤ n ∧ 11 ≤ shortCount n a m ∧
      3 ≤ leftCount (89/200) n a m ∧ 3 ≤ rightCount (89/200) n a m := by
  simp only [crowded, mem_filter, List.mem_toFinset, List.mem_range'_1]
  omega

theorem crowded_mass :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, 183*n ≤ 10000 *
      (25 * (holes n a).length + 9 * ∑ m ∈ crowded n a, atPoint (89/200) n 64 a m) := by
  filter_upwards [floor_crossing, eventually_capacity_le, eventually_gt_atTop (1:ℕ)]
    with n hf hc hn a
  have h := stair_sum_bound (b:=89/200) (N:=64) a (crowded n a)
    (by norm_num) (by norm_num) (by decide) hn (by
      intro m hl hm h
      rw [mem_crowded] at h
      omega)
  omega

theorem crowded_of_cover :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ, Covers n a →
      61*n ≤ 30000 * ∑ m ∈ crowded n a, atPoint (89/200) n 64 a m := by
  filter_upwards [crowded_mass] with n he a h
  have ha := he a
  rw [zero_holes h, List.length_nil] at ha
  omega

/-- Fuera de cualquier cantidad fija de excepciones, diez aciertos no bastan. -/
theorem eventual_holes_ten (K : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (Z : Finset ℕ), Z.card ≤ K →
      (∀ m ≤ n, m ∉ Z → shortCount n a m ≤ 10) →
      731*n ≤ 1000000 * (holes n a).length := by
  filter_upwards [floor_crossing, eventually_capacity_le, eventually_gt_atTop (1:ℕ),
    eventually_length_upper (89/200) 64 (by norm_num) (by norm_num) (by decide) (1000000*K)]
    with n hf hc hn he a Z hz h
  have h₁ := stair_exception_bound (b:=89/200) (N:=64) a Z
    (by norm_num) (by norm_num) (by decide) hn h
  have h₂ := Nat.mul_le_mul_right (stair (89/200) n 64).length hz
  rw [Nat.mul_assoc 1000000] at he
  rw [Nat.mul_assoc 9] at h₁
  omega

theorem eventual_holes_five :
    ∀ᶠ n : ℕ in atTop, ∀ (a : ℕ → ℕ) (B : Finset ℕ), B.card ≤ 5 →
      (∀ b ∈ B, b ≤ n) → ShortLocated n a B → 731*n ≤ 1000000 * (holes n a).length := by
  filter_upwards [eventual_holes_ten 5] with n h a B hz hb ha
  exact h a B hz fun _ hm hz' => (short_hits_outside hb ha hm hz').trans (by omega)

#print axioms floor_crossing
#print axioms half_joint
#print axioms crowded_of_cover
#print axioms eventual_holes_five
end Erdos688.Stair
