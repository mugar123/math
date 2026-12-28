# Control en Lean de los costes, los saltos y la suma entre escalas

B-379, trabajo D. Esta es una comprobación focal de una nota de investigación con Lean 4.36.0. El [programa de reproducción](verificar_lean.py) extrae el único bloque de Lean de esta página a un directorio temporal, comprueba su huella, lo compila contra los módulos del proyecto y lo reproduce con el núcleo y la comprobación de axiomas. Necesita el proyecto previamente compilado y su cadena de herramientas. Se ejecuta con `python3 research/packets/contactos_consecutivos/d/verificar_lean.py` desde la raíz del #688.

* **Visitas sin marca.** `point`, `square_sum` y `unmarked_bound` demuestran la rama con coeficiente $3+2\mu K$ de la cota finita [D4](informe.md), para conjuntos arbitrarios de primos con las inclusiones, disjunción de los dos grupos de la pareja y masa positiva del tercer grupo indicadas en la firma. Se usa el [lema de la ronda 4](../../../../OverlapSync.lean).
* **Relación entre puntuaciones.** `signed_loss` transfiere los dos límites sobre las aportaciones de enlaces sin doble marca. `center_bound` controla la normalización individual. `jump_identity`, `link_point` y `chain_bound` comparan la pérdida de un producto con la de cada extremo bajo las hipótesis de las firmas. Son enunciados abstractos sobre puntuaciones acotadas y un sucesor inyectivo en su dominio.
* **No duplicar visitas.** `sum_unmarked` prueba en el intervalo grande que se pueden sumar los recuentos de subfamilias con bloques disjuntos, agrandando la primera familia y reduciendo la que decide la marca. `lift_bound` combina esa suma con la cota finita cuando se dispone de las minoraciones locales por escala.

La obtención de esas minoraciones mediante ventanas trasladadas y la deducción asintótica son argumentos escritos. No se han formalizado aquí (B), (L), los teoremas analíticos de los otros participantes ni una mejora de la cota general. Este bloque experimental se conserva separado de los 550 módulos permanentes. No forma parte de su verificación conjunta anterior.

~~~lean
import OverlapSync

/-!
Coste de las visitas sin marca y comparación firmada.
Comprobación focal de la sesión B-379. No se presupone (B).
-/
namespace Erdos688.Contact
open Finset Window Redundancy Sync
open Energy (degree)

/-- El coste de los cruces en los que la tercera familia tiene grado ≤ K. -/
noncomputable def unmarked (n K : ℕ) (P B T : Finset ℕ) (a : ℕ → ℕ) :=
  ∑ x ∈ interval n,
    if degree T a x ≤ K then (degree P a x : ℝ) * degree B a x else 0

theorem point (u v t K : ℕ) {μ : ℝ} (hμ : 0 ≤ μ) (hK : 1 ≤ K) :
    let g : ℝ := ((u+v-1 : ℕ) : ℝ)
    let f : ℝ := ((t-1 : ℕ) : ℝ)
    4 * (if t ≤ K then (u : ℝ)*v else 0) ≤
      (g - μ*f)^2 + (3+2*μ*((K:ℝ)-1))*g := by
  intro g f
  have hg : 0 ≤ g := Nat.cast_nonneg _
  have hk : 0 ≤ (K:ℝ)-1 := sub_nonneg.mpr (by exact_mod_cast hK)
  have hc : 0 ≤ 3+2*μ*((K:ℝ)-1) := by positivity
  split
  next ht =>
    have hf : f ≤ (K:ℝ)-1 := by
      have ha : f+1 ≤ (K:ℝ) := by
        dsimp [f]
        exact_mod_cast (show t - 1 + 1 ≤ K by omega)
      linarith
    have hu : 4*((u:ℝ)*v) ≤ g^2+3*g := by
      by_cases h : 2 ≤ u+v
      · have ge : 1 ≤ g := by
          dsimp [g]
          exact_mod_cast (show 1 ≤ u+v-1 by omega)
        have eq : (u:ℝ)+v = g+1 := by
          dsimp [g]
          exact_mod_cast (show u+v = u+v-1+1 by omega)
        have es : ((u:ℝ)+v)^2 = (g+1)^2 := congrArg (· ^ (2:ℕ)) eq
        nlinarith only [ge,es,sq_nonneg ((u:ℝ)-v)]
      · rcases (show u = 0 ∨ v = 0 by omega) with hz | hz <;>
          rw [hz] <;> simp only [Nat.cast_zero,zero_mul,mul_zero] <;> positivity
    have e := mul_nonneg (mul_nonneg hμ hg) (sub_nonneg.mpr hf)
    nlinarith only [hu, e, sq_nonneg (μ*f)]
  next =>
    rw [mul_zero]
    exact add_nonneg (sq_nonneg _) (mul_nonneg hc hg)

/-- Versión reescalada de finite_sync. Solo se divide por la masa T. -/
theorem square_sum {A S T : Finset ℕ} (n : ℕ) (a : ℕ → ℕ)
    (hp : ∀ p ∈ A, p.Prime) (hs : S ⊆ A) (ht : T ⊆ A)
    {μ : ℝ} (he : weight S = μ * weight T) (hpos : 0 < weight T) :
    (∑ x ∈ interval n, (charge S a x - μ * charge T a x)^2) ≤
      ((S.card:ℝ)+μ*T.card)^2 + 2*μ*lost n A a := by
  have hh := finite_sync n a hp hs ht
  rw [gap, he] at hh
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hpos)
  rw [mul_sum]
  have eg : ∀ x, weight T ^ 2 * (charge S a x - μ * charge T a x) ^ 2 =
      (weight T * charge S a x - μ * weight T * charge T a x)^2 := by
    intro x
    ring
  simp_rw [eg]
  exact hh.trans (le_of_eq (by ring))

/-- En P y B disjuntas, no se exige tamaño mínimo ni densidad a B. -/
theorem unmarked_bound {P B T A : Finset ℕ} (n K : ℕ) (a : ℕ → ℕ)
    (hp : ∀ p ∈ A, p.Prime) (hs : P ∪ B ⊆ A) (ht : T ⊆ A)
    (hd : Disjoint P B) (hK : 1 ≤ K) {μ : ℝ} (hμ : 0 ≤ μ)
    (he : weight (P ∪ B) = μ * weight T) (hpos : 0 < weight T) :
    4 * unmarked n K P B T a ≤
      (((P ∪ B).card:ℝ)+μ*T.card)^2 + (3+2*μ*K)*lost n A a := by
  have hk : 0 ≤ (K:ℝ)-1 := sub_nonneg.mpr (by exact_mod_cast hK)
  have hc : 0 ≤ 3+2*μ*((K:ℝ)-1) := by positivity
  have eq : (lost n A a:ℝ) = ∑ x ∈ interval n, charge A a x := by
    simp only [lost,Nat.cast_sum,interval,charge]
  have sq := square_sum n a hp hs ht he hpos
  calc
    _ ≤ (∑ x ∈ interval n, (charge (P ∪ B) a x - μ * charge T a x)^2) +
        (3+2*μ*((K:ℝ)-1))*(lost n A a:ℝ) := by
      rw [unmarked, mul_sum, eq, mul_sum, ← sum_add_distrib]
      apply sum_le_sum
      intro x _
      refine le_trans ?_ (add_le_add le_rfl (mul_le_mul_of_nonneg_left (charge_mono hs a x) hc))
      have ha := degree_add P B a x
      rw [disjoint_iff_inter_eq_empty.mp hd] at ha
      rw [show degree ∅ a x = 0 by simp [degree], add_zero] at ha
      simp only [charge,ha]
      exact point (degree P a x) (degree B a x) (degree T a x) K hμ hK
    _ ≤ _ := by
      exact (add_le_add sq le_rfl).trans (le_of_eq (by ring))

/-- Relación cuantitativa entre enlaces marcados (C) y suma firmada (U).
La hipótesis sobre defectos es la cota cruda sobre cada enlace no marcado. -/
theorem signed_loss {M N C U ρ : ℝ} (hρ : 0 ≤ ρ) (hn : N ≤ M)
    (lo : -ρ*(N-C) ≤ U-C) (hi : U-C ≤ ρ^2*(N-C)) :
    (1-ρ^2)*(M-C) ≤ M-U ∧ M-U ≤ (1+ρ)*(M-C) := by
  constructor
  · nlinarith only [hi,mul_le_mul_of_nonneg_left hn (sq_nonneg ρ)]
  · nlinarith only [lo,mul_le_mul_of_nonneg_left hn hρ]

/-- Si la fracción de marcas de la fila está por debajo de ρ/(1+ρ),
la marca centrada negativa no puede tener módulo mayor que ρ. -/
theorem center_bound {h ρ : ℝ} (hh : 0 ≤ h) (hh' : h < 1)
    (hρ : h*(1+ρ) ≤ ρ) :
    -ρ ≤ (0-h)/(1-h) ∧ (0-h)/(1-h) ≤ 0 := by
  have he : 0 < 1-h := sub_pos.mpr hh'
  constructor
  · rw [le_div_iff₀ he]
    linarith
  · exact div_nonpos_of_nonpos_of_nonneg (by linarith) he.le

/-- La parte que depende del orden de las visitas es la diferencia cuadrática. -/
theorem jump_identity {ι : Type*} (D : Finset ι) (σ : ι → ι) (f : ι → ℝ) :
    2 * ((D.card:ℝ) - ∑ i ∈ D, f i * f (σ i)) =
    ∑ i ∈ D, ((1 - (f i)^2) + (1 - (f (σ i))^2) + (f i - f (σ i))^2) := by
  rw [show (D.card:ℝ) = ∑ _i ∈ D, (1:ℝ) by simp, ← sum_sub_distrib, mul_sum]
  exact sum_congr rfl fun _ _ => by ring

/-- El signo del extremo de destino puede ser negativo. -/
theorem link_point {ρ x y : ℝ} (hρ : 0 ≤ ρ)
    (hx : -ρ ≤ x) (hx' : x ≤ 1) (hy : -ρ ≤ y) (hy' : y ≤ 1) :
    (1-ρ)*(1-x) ≤ 1-x*y ∧ 1-x*y ≤ (1-x) + (1-y) := by
  constructor
  · rcases le_total 0 x with hp | hm
    · nlinarith only [mul_nonneg hp (sub_nonneg.mpr hy'), mul_nonneg hρ (sub_nonneg.mpr hx')]
    · nlinarith only [mul_nonneg (neg_nonneg.mpr hm) (sub_nonneg.mpr hy), hx]
  · nlinarith only [mul_nonneg (sub_nonneg.mpr hx') (sub_nonneg.mpr hy')]

/-- Cada visita tiene a lo sumo un sucesor y a lo sumo un predecesor.
I enumera visitas con multiplicidad. D es el dominio del sucesor σ. -/
theorem chain_bound {ι : Type*} [DecidableEq ι] {I D : Finset ι}
    (σ : ι → ι) (f : ι → ℝ) (hd : D ⊆ I) (hc : ∀ i ∈ D, σ i ∈ I)
    (hinj : Set.InjOn σ ↑D) {ρ : ℝ} (hρ : 0 ≤ ρ) (hr : ρ ≤ 1)
    (h : ∀ i ∈ I, -ρ ≤ f i ∧ f i ≤ 1) :
    let V := ∑ i ∈ I, (1 - f i)
    let U := ∑ i ∈ D, f i * f (σ i)
    (1-ρ)*V ≤ (I.card:ℝ) - U ∧
      (I.card:ℝ) - U ≤ ((I.card:ℝ) - D.card) + 2 * V := by
  intro V U
  have hd' : D.image σ ⊆ I := by
    intro j hj
    rcases mem_image.mp hj with ⟨i, hi, rfl⟩
    exact hc i hi
  have err (J : Finset ι) (hs : J ⊆ I) :
      ∑ i ∈ J, (1 - f i) ≤ V := by
    exact sum_le_sum_of_subset_of_nonneg hs (fun i hi _ => sub_nonneg.mpr (h i hi).2)
  have ss : ∑ i ∈ D, (1 - f (σ i)) ≤ V := by
    have e := err _ hd'
    rw [sum_image hinj] at e
    exact e
  have mass : (D.card:ℝ) - U = ∑ i ∈ D, (1 - f i * f (σ i)) := by
    simp [sum_sub_distrib,U]
  have lr (i) (hi : i ∈ D) := link_point hρ
    (h i (hd hi)).1 (h i (hd hi)).2 (h _ (hc i hi)).1 (h _ (hc i hi)).2
  constructor
  · have a := sum_le_sum (s:=D) (fun i hi => (lr i hi).1)
    rw [← mass, ← mul_sum] at a
    have b : (1-ρ)*(∑ i ∈ I \ D, (1 - f i)) ≤ (I.card:ℝ) - D.card := by
      rw [mul_sum]
      have hsum : (∑ _i ∈ I \ D, (1:ℝ)) = (I.card:ℝ) - D.card := by
        simp [card_sdiff_of_subset hd, Nat.cast_sub (card_le_card hd)]
      rw [← hsum]
      refine sum_le_sum fun i hi => ?_
      have e := (h i (mem_sdiff.mp hi).1).1
      nlinarith only [mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr e),sq_nonneg ρ]
    rw [show V = (∑ i ∈ I \ D, (1 - f i)) + ∑ i ∈ D, (1 - f i) from
      (sum_sdiff hd).symm, mul_add]
    linarith only [a,b]
  · have a := sum_le_sum (s:=D) (fun i hi => (lr i hi).2)
    rw [← mass, sum_add_distrib] at a
    linarith only [a,ss,err _ hd]

/-- Para distintas escalas de longitud, la etiqueta del tercer bloque
debe permitir recuperar la escala. Los sitios sí pueden repetirse. -/
theorem sum_unmarked {ι : Type*} (J : Finset ι) (n K : ℕ) (a : ℕ → ℕ)
    (P' B' T' : ι → Finset ℕ) {P B T : Finset ℕ}
    (hp : ∀ j ∈ J, P' j ⊆ P) (hb : ∀ j ∈ J, B' j ⊆ B)
    (ht : ∀ j ∈ J, T ⊆ T' j)
    (hd : (J : Set ι).PairwiseDisjoint B') :
    ∑ j ∈ J, unmarked n K (P' j) (B' j) (T' j) a ≤
      unmarked n K P B T a := by
  classical
  unfold unmarked
  rw [sum_comm]
  apply sum_le_sum
  intro x _
  have db : (∑ j ∈ J, (degree (B' j) a x:ℝ)) ≤ degree B a x := by
    have hh : J.biUnion B' ⊆ B := by
      intro q hq
      obtain ⟨j,hj,hqj⟩ := mem_biUnion.mp hq
      exact hb j hj hqj
    have dm := degree_mono hh a x
    have ed : degree (J.biUnion B') a x = ∑ j ∈ J, degree (B' j) a x := by
      have dd (U : Finset ℕ) : degree U a x =
          ∑ p ∈ U, (if a p % p = x % p then (1:ℕ) else 0) := by
        rw [← sum_filter]
        simp [degree]
      simp_rw [dd]
      exact sum_biUnion hd
    rw [ed] at dm
    exact_mod_cast dm
  split
  next h =>
    refine le_trans ?_ (mul_le_mul_of_nonneg_left db (Nat.cast_nonneg (degree P a x)))
    rw [mul_sum]
    apply sum_le_sum
    intro j hj
    split
    · exact mul_le_mul_of_nonneg_right
        (Nat.cast_le.mpr (degree_mono (hp j hj) a x)) (Nat.cast_nonneg _)
    · positivity
  next h =>
    apply sum_nonpos
    intro j hj
    have hh : ¬ degree (T' j) a x ≤ K := fun htj => h ((degree_mono (ht j hj) a x).trans htj)
    simp [hh]

/-- Combinación de las cuentas a longitud N, suponiendo ya la
minoración por cada escala con sus ventanas válidas. -/
theorem lift_bound {ι : Type*} (J : Finset ι) (n K : ℕ) (a : ℕ → ℕ)
    (P' B' T' : ι → Finset ℕ) {P B T A : Finset ℕ}
    (hp : ∀ j ∈ J, P' j ⊆ P) (hb : ∀ j ∈ J, B' j ⊆ B)
    (ht : ∀ j ∈ J, T ⊆ T' j) (hd : (J : Set ι).PairwiseDisjoint B')
    (ha : ∀ p ∈ A, p.Prime) (hs : P ∪ B ⊆ A) (hts : T ⊆ A)
    (hd' : Disjoint P B) (hK : 1 ≤ K) {μ : ℝ} (hμ : 0 ≤ μ)
    (he : weight (P ∪ B) = μ * weight T) (hpos : 0 < weight T)
    {c m d : ℝ}
    (localBound : ∀ j ∈ J, c*(m-d*lost n A a) ≤ unmarked n K (P' j) (B' j) (T' j) a) :
    4*J.card*c*m ≤ (((P ∪ B).card:ℝ)+μ*T.card)^2 +
      (3+2*μ*K+4*J.card*c*d)*lost n A a := by
  have hh := (sum_le_sum localBound).trans (sum_unmarked J n K a P' B' T' hp hb ht hd)
  rw [sum_const, nsmul_eq_mul] at hh
  have hg := unmarked_bound n K a ha hs hts hd' hK hμ he hpos
  linarith only [hg,hh]

#print axioms point
#print axioms square_sum
#print axioms unmarked_bound
#print axioms signed_loss
#print axioms center_bound
#print axioms jump_identity
#print axioms link_point
#print axioms chain_bound
#print axioms sum_unmarked
#print axioms lift_bound
end Erdos688.Contact
~~~
