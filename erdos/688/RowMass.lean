import OverlapMoment

/-!
# Erdős 688 · Masa de cruces y pruebas por fila

Versión finita de B-146 (14). El segundo argumento de cada prueba es
el punto x de la fila de p. Se conserva la suma de (13) como un error
explícito. El error de conteo procede de `Sync.together_round`.
-/
namespace Erdos688.RowMass
open Finset Energy Window Redundancy Sync PrimeBridge
noncomputable section

/-- El cociente d²/(4(d−1)) crece a partir de d = 2. -/
def coefficient (T : ℝ) : ℝ := T^2 / (4 * (T - 1))

theorem coefficient_pos {T : ℝ} (hT : 2 ≤ T) : 0 < coefficient T := by
  exact div_pos (pow_pos (by linarith : 0 < T) _) (by linarith)

theorem coefficient_le {T : ℝ} (hT : 2 ≤ T) : coefficient T ≤ T / 2 := by
  rw [coefficient, div_le_iff₀ (by linarith)]
  nlinarith

/-- La resta en la derecha es natural. Incluye los grados cero y uno. -/
theorem low_degree {T : ℝ} (hT : 2 ≤ T) (j k : ℕ) (h : ((j+k : ℕ) : ℝ) ≤ T) :
    (j : ℝ) * k ≤ coefficient T * ↑(j+k-1) := by
  have hp := mul_nonneg (coefficient_pos hT).le (Nat.cast_nonneg (j+k-1))
  by_cases hj : j = 0
  · simpa only [hj, Nat.cast_zero, zero_mul] using hp
  by_cases hk : k = 0
  · simpa only [hk, Nat.cast_zero, mul_zero] using hp
  have hd : (2 : ℝ) ≤ (j : ℝ) + k := by exact_mod_cast (show 2 ≤ j+k by omega)
  rw [Nat.cast_add] at h
  have hu : 0 ≤ T * (j + (k : ℝ)) - T - (j + (k : ℝ)) := by
    linarith [mul_nonneg (sub_nonneg.mpr hT) (show 0 ≤ (j:ℝ) + k - 1 by linarith)]
  rw [Nat.cast_sub (show 1 ≤ j+k by omega), Nat.cast_add, Nat.cast_one, coefficient,
    div_mul_eq_mul_div, le_div_iff₀ (by linarith)]
  linarith only [mul_nonneg (sub_nonneg.mpr h) hu,
    mul_nonneg (sq_nonneg ((j : ℝ) - k)) (show 0 ≤ T - 1 by linarith)]

/-- Para todo umbral par positivo el coeficiente se alcanza en grados iguales. -/
theorem balanced_even (j : ℕ) (hj : 1 ≤ j) :
    (j : ℝ) * j = coefficient ((j+j : ℕ) : ℝ) * ↑(j+j-1) := by
  have hj' : (1 : ℝ) ≤ j := by exact_mod_cast hj
  rw [coefficient, Nat.cast_sub (show 1 ≤ j+j by omega), Nat.cast_add, Nat.cast_one,
    div_mul_eq_mul_div, eq_div_iff (by linarith)]
  ring

/-- J enumera todas las incidencias de A en un mismo punto, b las de B. -/
theorem point {α : Type*} (J : Finset α) (b : ℕ) (u : α → ℝ)
    {T : ℝ} (hT : 2 ≤ T) (hu : ∀ p ∈ J, 0 ≤ u p) :
    (J.card : ℝ) * b ≤ coefficient T * ↑(J.card+b-1) +
      (∑ p ∈ J, (b : ℝ) * u p) +
      ∑ p ∈ J, if T < ((J.card+b : ℕ) : ℝ) then (b : ℝ) * (1-u p) else 0 := by
  by_cases hh : T < ((J.card+b : ℕ) : ℝ)
  · have he (p : α) : (b : ℝ) * u p + (b : ℝ) * (1-u p) = b := by ring
    simp only [hh, ite_true]
    rw [add_assoc, ← sum_add_distrib, sum_congr rfl (fun p _ => he p), sum_const, nsmul_eq_mul]
    exact le_add_of_nonneg_left (mul_nonneg (coefficient_pos hT).le (Nat.cast_nonneg _))
  · simp only [hh, ite_false, sum_const_zero, add_zero]
    exact (low_degree hT _ _ (le_of_not_gt hh)).trans (le_add_of_nonneg_right
      (sum_nonneg fun p hp => mul_nonneg (Nat.cast_nonneg _) (hu p hp)))

def row (n : ℕ) (a : ℕ → ℕ) (p : ℕ) : Finset ℕ :=
  (interval n).filter fun x => a p % p = x % p

def cost (n : ℕ) (A : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) : ℝ :=
  ∑ p ∈ A, ∑ x ∈ row n a p, ψ p x

def tested (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) : ℝ :=
  cost n A a fun p x => (degree B a x : ℝ) * ψ p x

def residual (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) (T : ℝ) : ℝ :=
  cost n A a fun p x =>
    if T < ((degree A a x + degree B a x : ℕ) : ℝ)
    then (degree B a x : ℝ) * (1 - ψ p x) else 0

/-- Suma de (13), sin normalizar. La prueba de una fila es común a todos los q. -/
def discrepancy (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) : ℝ :=
  ∑ p ∈ A, ∑ q ∈ B, |(∑ x ∈ row n a p with a q % q = x % q, ψ p x) -
    (q : ℝ)⁻¹ * (∑ x ∈ row n a p, ψ p x)|

variable {n : ℕ} {A B : Finset ℕ} {a : ℕ → ℕ} {ψ : ℕ → ℕ → ℝ} {T : ℝ}

theorem cost_swap (n : ℕ) (A : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) :
    cost n A a ψ = ∑ x ∈ interval n, ∑ p ∈ A with a p % p = x % p, ψ p x := by
  simp only [cost, row, sum_filter]
  exact sum_comm

theorem tested_bound (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) (ψ : ℕ → ℕ → ℝ) :
    tested n A B a ψ ≤ weight B * cost n A a ψ + discrepancy n A B a ψ := by
  have he (p : ℕ) : (∑ x ∈ row n a p, (degree B a x : ℝ) * ψ p x) =
      ∑ q ∈ B, ∑ x ∈ row n a p with a q % q = x % q, ψ p x := by
    simp only [sum_filter]
    rw [sum_comm (s := B)]
    refine sum_congr rfl fun x _ => ?_
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    rfl
  unfold tested cost discrepancy
  rw [mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun p _ => ?_
  rw [he, weight, sum_mul, ← sum_add_distrib]
  refine sum_le_sum fun q _ => ?_
  rw [add_comm]
  exact sub_le_iff_le_add.mp (le_abs_self _)

private theorem union_degree (hd : Disjoint A B) (a : ℕ → ℕ) (x : ℕ) :
    degree (A ∪ B) a x = degree A a x + degree B a x := by
  simpa [disjoint_iff_inter_eq_empty.mp hd, degree] using degree_add A B a x

/-- Descomposición por grado. No exige primalidad ni cobertura. -/
theorem truncation (hd : Disjoint A B) (hT : 2 ≤ T)
    (hψ : ∀ p ∈ A, ∀ x ∈ row n a p, 0 ≤ ψ p x) :
    (∑ x ∈ interval n, (degree A a x : ℝ) * degree B a x) ≤
      coefficient T * lost n (A ∪ B) a + tested n A B a ψ + residual n A B a ψ T := by
  unfold tested residual
  rw [cost_swap, cost_swap, lost, ← interval, Nat.cast_sum, mul_sum,
    ← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun x hx => ?_
  rw [union_degree hd]
  refine point (A.filter fun p => a p % p = x % p) (degree B a x) (fun p => ψ p x) hT ?_
  intro p hp
  obtain ⟨hp', hpx⟩ := mem_filter.mp hp
  exact hψ p hp' x (mem_filter.mpr ⟨hx, hpx⟩)

/-- Conteo de cruces de dos familias disjuntas, con multiplicidad. -/
theorem crossings (n : ℕ) (a : ℕ → ℕ) (ha : ∀ p ∈ A, p.Prime)
    (hb : ∀ q ∈ B, q.Prime) (hd : Disjoint A B) :
    (n : ℝ) * weight A * weight B ≤
      (∑ x ∈ interval n, (degree A a x : ℝ) * degree B a x) + (A.card : ℝ) * B.card := by
  have hc := (abs_le.mp (together_round n A B a ha hb)).1
  have hz (x : ℕ) : degree ∅ a x = 0 := by simp [degree]
  simp only [together, disjoint_iff_inter_eq_empty.mp hd, hz, Nat.cast_zero,
    Sync.diag, sum_empty, sub_zero] at hc
  linarith only [hc]

/-- Cota finita con el error real de la prueba y una unidad de redondeo por par. -/
theorem sharp_bound (ha : ∀ p ∈ A, p.Prime) (hb : ∀ q ∈ B, q.Prime)
    (hd : Disjoint A B) (hT : 2 ≤ T)
    (hψ : ∀ p ∈ A, ∀ x ∈ row n a p, 0 ≤ ψ p x) :
    (n : ℝ) * weight A * weight B ≤
      coefficient T * lost n (A ∪ B) a + weight B * cost n A a ψ +
      residual n A B a ψ T + discrepancy n A B a ψ + (A.card : ℝ) * B.card := by
  linarith only [crossings n a ha hb hd, truncation hd hT hψ, tested_bound n A B a ψ]

/-- (14) con E como cota explícita para la suma de (13). -/
theorem row_mass {E : ℝ} (ha : ∀ p ∈ A, p.Prime) (hb : ∀ q ∈ B, q.Prime)
    (hd : Disjoint A B) (hT : 2 ≤ T)
    (hψ : ∀ p ∈ A, ∀ x ∈ row n a p, ψ p x ∈ Set.Icc (0 : ℝ) 1)
    (hE : discrepancy n A B a ψ ≤ E) :
    (n : ℝ) * weight A * weight B ≤
      T * lost n (A ∪ B) a / 2 + weight B * cost n A a ψ +
      residual n A B a ψ T + E + (A.card : ℝ) * B.card := by
  have hs := sharp_bound (n := n) (a := a) (ψ := ψ) ha hb hd hT
    (fun p hp x hx => (hψ p hp x hx).1)
  have hk := mul_le_mul_of_nonneg_right (coefficient_le hT) (Nat.cast_nonneg (lost n (A ∪ B) a))
  linarith only [hs, hk, hE]

/-- Se paga el redondeo de cada fila al comparar su longitud con n/p. -/
theorem length_bound (n : ℕ) (a : ℕ → ℕ) (ha : ∀ p ∈ A, p.Prime) :
    (∑ p ∈ A, ((row n a p).card : ℝ)) ≤ (n : ℝ) * weight A + A.card := by
  have hc : (A.card : ℝ) = ∑ _p ∈ A, (1 : ℝ) := by simp
  rw [weight, mul_sum, hc, ← sum_add_distrib]
  refine sum_le_sum fun p hp => ?_
  have he : row n a p = (classMembers n p (a p)).toFinset := by
    ext x
    simp [row, interval, classMembers]
  have hpos := (ha p hp).pos
  have hp' : (0 : ℝ) < p := Nat.cast_pos.mpr hpos
  rw [he, ← div_eq_mul_inv]
  refine (Nat.cast_le.mpr ((List.toFinset_card_le _).trans
    (class_upper n p (a p) hpos))).trans (Nat.cast_div_le.trans ?_)
  have hu : (↑(n+p-1) : ℝ) ≤ (n : ℝ) + p := by exact_mod_cast Nat.sub_le (n+p) 1
  exact (div_le_div_of_nonneg_right hu hp'.le).trans (by rw [add_div, div_self hp'.ne'])

/-- Un ahorro ε en las filas da pérdida lineal si el residual y los errores
    juntos cuestan δ n con δ estrictamente menor que ε s_A s_B. -/
theorem linear_loss {ε δ : ℝ} (ha : ∀ p ∈ A, p.Prime) (hb : ∀ q ∈ B, q.Prime)
    (hd : Disjoint A B) (hT : 2 ≤ T) (hε : ε ≤ 1)
    (hψ : ∀ p ∈ A, ∀ x ∈ row n a p, ψ p x ∈ Set.Icc (0 : ℝ) 1)
    (hC : cost n A a ψ ≤ (1-ε) * ∑ p ∈ A, ((row n a p).card : ℝ))
    (hE : residual n A B a ψ T + discrepancy n A B a ψ + (A.card : ℝ) * B.card +
      weight B * (1-ε) * A.card ≤ δ * n) :
    (ε * weight A * weight B - δ) / coefficient T * n ≤ (lost n (A ∪ B) a : ℝ) := by
  have hs := sharp_bound (n := n) (a := a) (ψ := ψ) ha hb hd hT
    (fun p hp x hx => (hψ p hp x hx).1)
  have hw : 0 ≤ weight B := sum_nonneg fun _ _ => inv_nonneg.mpr (Nat.cast_nonneg _)
  have hc := mul_le_mul_of_nonneg_left
    (hC.trans (mul_le_mul_of_nonneg_left (length_bound n a ha) (sub_nonneg.mpr hε))) hw
  rw [div_mul_eq_mul_div, div_le_iff₀ (coefficient_pos hT)]
  linarith only [hs, hc, hE]

/-- Indicador exacto del soporte de B, restringido luego a cada fila. -/
def indicator (B : Finset ℕ) (a : ℕ → ℕ) (_p x : ℕ) : ℝ :=
  if 0 < degree B a x then 1 else 0

theorem indicator_cost (n : ℕ) (a : ℕ → ℕ) (hd : Disjoint A B) :
    cost n A a (indicator B a) ≤ lost n (A ∪ B) a := by
  rw [cost_swap, lost, ← interval, Nat.cast_sum]
  refine sum_le_sum fun x _ => ?_
  rw [union_degree hd]
  by_cases hx : 0 < degree B a x
  · simp only [indicator, hx, ite_true, sum_const, nsmul_eq_mul, mul_one]
    exact Nat.cast_le.mpr (show degree A a x ≤ degree A a x + degree B a x - 1 by omega)
  · simp [indicator, hx]

private theorem indicator_hit (B : Finset ℕ) (a : ℕ → ℕ) (p x : ℕ) :
    (degree B a x : ℝ) * indicator B a p x = degree B a x := by
  by_cases hx : 0 < degree B a x
  · simp [indicator, hx]
  · simp [Nat.eq_zero_of_not_pos hx]

theorem indicator_residual (n : ℕ) (A B : Finset ℕ) (a : ℕ → ℕ) (T : ℝ) :
    residual n A B a (indicator B a) T = 0 := by
  simp only [residual, cost, mul_sub, mul_one, indicator_hit, sub_self, ite_self, sum_const_zero]

/-- El indicador recoge todos los cruces. Si W es pequeño, su discrepancia
    debe pagar la masa que falta incluso sin truncar el grado. -/
theorem indicator_discrepancy (n : ℕ) (a : ℕ → ℕ) (ha : ∀ p ∈ A, p.Prime)
    (hb : ∀ q ∈ B, q.Prime) (hd : Disjoint A B) :
    (n : ℝ) * weight A * weight B ≤ weight B * lost n (A ∪ B) a +
      discrepancy n A B a (indicator B a) + (A.card : ℝ) * B.card := by
  have he : tested n A B a (indicator B a) =
      ∑ x ∈ interval n, (degree A a x : ℝ) * degree B a x := by
    rw [tested, cost_swap]
    simp only [indicator_hit, sum_const, nsmul_eq_mul]
    rfl
  have hw : 0 ≤ weight B := sum_nonneg fun _ _ => inv_nonneg.mpr (Nat.cast_nonneg _)
  linarith only [crossings n a ha hb hd, he, tested_bound n A B a (indicator B a),
    mul_le_mul_of_nonneg_left (indicator_cost n a hd) hw]

-- Dos pruebas distintas sobre el mismo punto con dos aciertos de B.
example :
    let a := fun _ : ℕ => 1
    let ψ := fun p _ : ℕ => if p = 2 then (1:ℝ)/2 else 1/4
    cost 1 {2,3} a ψ = 3/4 ∧ tested 1 {2,3} {5,7} a ψ = 3/2 ∧
      residual 1 {2,3} {5,7} a ψ 3 = 5/2 ∧ residual 1 {2,3} {5,7} a ψ 4 = 0 := by
  norm_num [tested, residual, cost, row, interval, degree, List.range',
    filter_insert, filter_singleton]

#print axioms coefficient_pos
#print axioms coefficient_le
#print axioms low_degree
#print axioms balanced_even
#print axioms point
#print axioms cost_swap
#print axioms tested_bound
#print axioms truncation
#print axioms crossings
#print axioms sharp_bound
#print axioms row_mass
#print axioms length_bound
#print axioms linear_loss
#print axioms indicator_cost
#print axioms indicator_residual
#print axioms indicator_discrepancy
end
end Erdos688.RowMass
