import ForecastMenu

/-!
# Libro de precios para la regla de B-85

Hay un peso global de signo opuesto y un peso por cada celda de cada
turno. El libro es independiente de las respuestas y de las propuestas.
-/
namespace Erdos688.Forecast.Menu
open Finset Proposal

variable (d : Menu) (p : Play) {i : ℕ} {j : Ticket}

noncomputable def plain (X : Pool) (k : ℕ) : Book where
  tests := insert (k,X) (d.cells k)
  stop j := j.1
  start j := if j.1 = k then 1 else 1/(X.card:ℝ)^2
  scale j := if j.1 = k then d.peak else d.m j.1
  reverse j := j.1 = k
  value j _ U := ((j.2 ∩ U).card:ℝ)
  δ := d.δ
  rentRate := 1

theorem plain_init (h : d.Legal p) :
    ∑ j ∈ (d.plain p.X p.k).tests, (d.plain p.X p.k).start j ≤ 2 := by
  have hn := d.n_sq p h
  have hn' : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one hn
  have hg : (p.k,p.X) ∉ d.cells p.k := by simp [cell_iff]
  have he (j : Ticket) (hj : j ∈ d.cells p.k) :
      (d.plain p.X p.k).start j = 1/(p.X.card:ℝ)^2 :=
    ite_eq_right ((d.cell_iff _ _ |>.mp hj).1.ne)
  change ∑ j ∈ insert (p.k,p.X) (d.cells p.k), _ ≤ _
  rw [sum_insert hg,sum_congr rfl he,sum_const,nsmul_eq_mul,mul_one_div]
  have hc : ((d.cells p.k).card:ℝ) ≤ (p.X.card:ℝ)^2 := by exact_mod_cast d.cards p h
  have hh : (d.plain p.X p.k).start (p.k,p.X) = 1 := ite_eq_left rfl
  rw [hh]
  linarith only [(div_le_one hn').mpr hc]

theorem plain_funded (h : d.Legal p) :
    (d.plain p.X p.k).Funded p (p.X.card+2) ((p.X.card:ℝ)^2) := by
  have hl := d.n_sq p h
  have hg : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one hl
  refine ⟨by positivity,hg,one_le_mul_of_one_le_of_one_le (by linarith [d.n_pos p h]) hl,?_,?_⟩
  · intro j _
    dsimp only [plain]
    split
    · simpa only [mul_one] using hl
    rw [mul_one_div,div_self hg.ne']
  change 1 * (p.X.card:ℝ) + _ ≤ _
  rw [one_mul]
  exact add_le_add le_rfl (d.plain_init p h)

theorem plain_admissible (h : d.Legal p) :
    (d.plain p.X p.k).Admissible p := by
  have hh : 0 < (p.X.card:ℝ)^2 := lt_of_lt_of_le zero_lt_one (d.n_sq p h)
  refine ⟨h.data.positive,h.data.small,zero_le_one,?_,?_,?_,?_,?_⟩
  · intro j _
    dsimp only [plain]
    split <;> positivity
  · intro j hj
    rcases mem_insert.mp hj with rfl|hc
    · simpa [plain] using h.data.peak_pos
    have hl := ((d.cell_iff _ _).mp hc).1
    simpa [plain,hl.ne] using h.data.scale _ hl
  · intro j hj
    rcases mem_insert.mp hj with rfl|hc
    · exact le_rfl
    exact ((d.cell_iff _ _).mp hc).1.le
  · intro j hj i hi
    rcases mem_insert.mp hj with rfl|hc
    · simpa [plain] using d.peak_bound p h hi h.guess (sub_guess p i)
    have hl := ((d.cell_iff _ _).mp hc).1
    simpa [plain,hl.ne] using d.test_bound p h hc hi h.guess (sub_guess p i)
  · intro j hj i hi
    rcases mem_insert.mp hj with rfl|hc
    · simpa [plain] using d.peak_bound p h hi h.truth (sub_truth p i)
    have hl := ((d.cell_iff _ _).mp hc).1
    simpa [plain,hl.ne] using d.test_bound p h hc hi h.truth (sub_truth p i)

#print axioms plain_init
#print axioms plain_funded
#print axioms plain_admissible
end Erdos688.Forecast.Menu
