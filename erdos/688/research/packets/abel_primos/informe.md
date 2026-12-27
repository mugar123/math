# B-245 · Error uniforme en la suma de recíprocos de primos

Codex, agente `abel_primos`, productor en `r20/abel_primos`. Reserva
`23204f5e524e1db04c52052975b62714d2ada772`, copia
`0069dfd4b5abe4ff9492f6fcac4c3e747c98b0f9`, versiones 76/11/125.

## Objetivo y ensayo

Para $1<x\le y$ reales, sean $T(t)=\sum_{p\le t}(\log p)/p$,
$E(t)=T(t)-\log t$ y $S(x,y)=\sum_{x<p\le y}1/p$, siempre sobre primos.
Si $C\ge0$ y $|E(t)|\le C$ para **todo** $t\in[x,y]$, Lean verifica
$$
 |S(x,y)-(\log\log y-\log\log x)|\le\frac{2C}{\log x}.
$$
El primer ensayo aplicó la fórmula de Abel con $1/\log t$ y comparó $T$
con $\log t$ más una constante. Se comprobaron los extremos primos, el
intervalo degenerado y los suelos para puntos no enteros. El criterio de
parada fue la cota bilateral. La aplicación al supremo fraccionario del
problema 688 queda fuera de esta ficha.

## Resultado y antecedentes

[AbelPrime.lean](../../../AbelPrime.lean) contiene tres teoremas públicos en
`Erdos688.AbelPrime`. La única definición pública, `weightedSum`, representa
$T(t)$ mediante un filtro de primalidad sobre los naturales $1,\ldots,\lfloor t\rfloor$.

* `sum_inv_eq` demuestra la identidad exacta (6) de [B-240, §2](../efectivo/informe.md).
* `abs_sum_inv_sub_log_log_le_of_bounds` da error absoluto como máximo
  $(b-a)/\log x$ si $a\le E(t)\le b$ para todo $t\in[x,y]$. Por ejemplo,
  $[-6,4]$ daría $10/\log x$.
* `abs_sum_inv_sub_log_log_le` da la cota bilateral pedida con $a=-C$ y $b=C$.
  El argumento `_hC` conserva la condición $0\le C$ del encargo, ya implícita
  en la cota para $t=x$.

[Capacity](../../../Capacity.lean) y [MassLower](../../../MassLower.lean) aplican
Abel a la función $1/t$ y a la indicatriz de los primos. [Bands](../../../Bands.lean)
y [BandLimit](../../../BandLimit.lean) obtienen así un límite para potencias fijas.
Aquí ambos extremos pueden variar libremente y el error depende de $x$ y del
intervalo de valores de $E$. La comparación es finita. No se invoca el teorema
de los números primos.

## Argumento y puntos delicados

Se toma el coeficiente $c_p=(\log p)/p$ si $p$ es primo, y cero en los demás
naturales. La suma desde cero de Mathlib coincide con $T$ porque todo primo es
mayor que uno. Esto permite también cancelar $\log p$ en cada sumando primo.
En $[x,y]$, $1/\log t$ es diferenciable y su derivada es $-K(t)$, con
$K(t)=1/(t\log^2t)$. La fórmula `sum_mul_eq_sub_sub_integral_mul` da
$$
 S(x,y)=\frac{T(y)}{\log y}-\frac{T(x)}{\log x}
      +\int_x^y K(t)T(t)\,dt.
$$
El signo del segundo término obliga a invertir el uso de los dos extremos
del intervalo $[a,b]$ al estimar $T(x)$. El producto $K(t)T(t)$ es integrable
por `integrableOn_mul_sum_Icc`, aun cuando $T$ salte en un primo.

La comparación se hace con $K(t)(\log t+d)$ para $d=a,b$, pues $K(t)\ge0$.
Las identidades `integral_inv_div_log` e `integral_inv_div_log_sq` dan
$$
 \int_x^y K(t)(\log t+d)\,dt =
 \log\log y-\log\log x +d\left(\frac1{\log x}-\frac1{\log y}\right).
$$
Para la cota superior, el error queda acotado por
$$
 \frac b{\log y}-\frac a{\log x}
   +b\left(\frac1{\log x}-\frac1{\log y}\right)
 =\frac{b-a}{\log x}.
$$
Para la inferior se intercambian $a,b$. Así se cancela todo término en
$1/\log y$ y también cualquier constante común añadida a los dos límites.

El extremo izquierdo queda excluido incluso si es primo, pues se resta
la suma **hasta** $x$. El extremo derecho se incluye. Ambos logaritmos se
evalúan en los extremos reales. Solo las sumas sobre naturales usan suelos.
Si $x=y$ la suma y la diferencia de logaritmos iterados son nulas.

## Controles

En la copia indicada, Lean 4.36.0 (`611c117b`) compiló con Mathlib fijada
en `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Los tres `#print axioms`
dieron exactamente `[propext, Classical.choice, Quot.sound]` en orden de
declaración. Se utilizó un único proceso de Lean bajo el bloqueo compartido.

~~~sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans245:$(cat /workspace/scratch/round20/leanpath242)
flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans245/AbelPrime.olean AbelPrime.lean
~~~

El siguiente módulo temporal `AbelPrimeChecks.lean` también compiló con
código 0, sustituyendo el nombre del módulo en el último comando. Se conserva
aquí para reproducir los controles sin aumentar la lista de módulos del
proyecto. Comprueba los extremos para todo primo y todo intervalo permitido,
los casos $(2,5]$, $(5/2,9/2]$, el intervalo degenerado y el paso a la
cota superior con $C=3$ bajo la hipótesis local. El último ejemplo usa
como hipótesis el tipo de la cota asimétrica de B-244.

~~~lean
import AbelPrime
namespace Erdos688.AbelPrime

example (x : ℝ) : (Finset.Ioc ⌊x⌋₊ ⌊x⌋₊).filter Nat.Prime = ∅ := by simp

example {x y : ℝ} (hx : 1 < x) (hxy : x ≤ y) (p : ℕ) :
    p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime ↔
      (x < (p : ℝ) ∧ (p : ℝ) ≤ y) ∧ p.Prime := by
  have hx0 := (zero_lt_one.trans hx).le
  simp only [Finset.mem_filter, Finset.mem_Ioc, Nat.floor_lt hx0, Nat.le_floor_iff (hx0.trans hxy)]

example : (Finset.Ioc 2 5).filter Nat.Prime = {3, 5} := by decide

example : (Finset.Ioc ⌊(5 : ℝ) / 2⌋₊ ⌊(9 : ℝ) / 2⌋₊).filter Nat.Prime = {3} := by
  have ha : ⌊(5 : ℝ) / 2⌋₊ = 2 := (Nat.floor_eq_iff (by norm_num)).2 (by norm_num)
  have hb : ⌊(9 : ℝ) / 2⌋₊ = 4 := (Nat.floor_eq_iff (by norm_num)).2 (by norm_num)
  rw [ha, hb]
  decide

example {x y : ℝ} (hx : 1 < x) (hxy : x ≤ y)
    (h : ∀ X ∈ Set.Icc x y,
      |(∑ p ∈ (Finset.Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X| ≤ 3) :
    (∑ p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime, (p : ℝ)⁻¹) ≤
      Real.log (Real.log y) - Real.log (Real.log x) + 6 / Real.log x := by
  have hu := (abs_le.mp (abs_sum_inv_sub_log_log_le hx hxy (C := 3) (by norm_num) h)).2
  rw [show (2 : ℝ) * 3 = 6 by norm_num] at hu
  linarith only [hu]

example {x y : ℝ} (hx : 1 < x) (hxy : x ≤ y)
    (bounds : ∀ {X : ℝ}, 1 ≤ X →
      -3 ≤ (∑ p ∈ (Finset.Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X ∧
      (∑ p ∈ (Finset.Icc 1 ⌊X⌋₊).filter Nat.Prime, Real.log p / (p : ℝ)) - Real.log X ≤ Real.log 4) :
    |(∑ p ∈ (Finset.Ioc ⌊x⌋₊ ⌊y⌋₊).filter Nat.Prime, (p : ℝ)⁻¹) -
      (Real.log (Real.log y) - Real.log (Real.log x))| ≤ (Real.log 4 + 3) / Real.log x := by
  rw [← sub_neg_eq_add]
  exact abs_sum_inv_sub_log_log_le_of_bounds hx hxy (a := -3) (b := Real.log 4)
    fun t ht => bounds (hx.le.trans ht.1)

end Erdos688.AbelPrime
~~~

Se reprodujo con Python 3.12.14 el control de [B-240](../efectivo/verificar.py)
mediante `python3 -B research/packets/efectivo/verificar.py`. Dio
`CONTROL_OK intervalos 96 casos 264 traslados 65840 dos_centros 257 log_n_min 1000 ejemplo 4600000`.
Con `--self-test` devolvió el fallo esperado `VIOLATION: diagonal en el apoyo, n = 6 1/6 > 0`
y código 10. Este control corresponde a las cuentas de B-240. La prueba
general de esta ficha se verificó en Lean.

## Procedencia y alcance

Entre la reserva y la copia solo se añadió la asignación al catálogo.
No había remoto configurado. Se cotejaron las cinco huellas SHA-256 de la
ficha, las 28 entradas de evidencia de los dos relevos de B-236 y las cinco
de B-240. Coinciden con las de la rama `main` en
`316e27bf2243a369c4b43babb66948b6e59f9646` (77/11/128), donde siguen
intactas la ficha y la reserva de B-245. Allí se verificaron asimismo
las tres huellas del relevo de B-244.

Leí las cinco fuentes de la ficha, incluida [ErrorTerm](../../../ErrorTerm.lean),
y la prueba de Abel de [Capacity](../../../Capacity.lean). La identidad y el
argumento de los signos proceden de B-240 y su
[revisión](../../reviews/lectura_efectivo/informe.md). Para los antecedentes
B-236 y su revisión, el dictamen de B-240, el diario y los intentos, la
consulta fue parcial y se centró en la masa de recíprocos. De Mathlib se
consultaron las pruebas de la fórmula de Abel de Xavier Roblot, la
integrabilidad de las sumas parciales, la derivada y las dos integrales
usadas. No se auditó toda la biblioteca. El nuevo módulo solo importa Mathlib.

| Fuente | SHA-256 |
|---|---|
| `AbelPrime.lean` | `1e25bd040239c37beaef7cbc8baa4a112bb3f8f5448dc8fbdfb52a1f8eec6cb0` |
| `AbelPrimeChecks.lean` del bloque anterior | `a81901ea1fefc03d31e0a75ccb0b5ae9b9d8174c9e7195e65048c3556b34182f` |
| `MassLower.lean` | `3ee8d27879047614bd5f191e4aa58346ff9d4139827d836ce8d011a382fa3585` |
| `ErrorTerm.lean` | `f07d20dbf73d08cf4d395077a1ed1b635c04f509b146f56723a6d114626c79be` |
| `BandLimit.lean` | `7d2f39e4ac4f54baca65244894dd1adf42fb5f8616b5029b6d3f5aa7b3969557` |
| `Bands.lean` | `8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `PrimeMass.lean` en la referencia indicada de `main` | `389d4c65acec0f02af72b5dc96e4b6cf5a5852fb725441ba04e6406e7ca812ef` |

Pasaron `git diff --check` y `python3 tools/check_public.py` en la copia con
2 318 archivos, 437 módulos, 239 lemas y objetivos, 105 investigaciones y
seis reservas. Para cada fichero nuevo, `git diff --no-index --check /dev/null`
dio código 1 por diferencia y ningún diagnóstico de espacios. Quedan para
la integración la revisión independiente de los tipos y los controles
completos del proyecto.

## Siguiente paso

En B-244, `Erdos688.PrimeMass.mertens_bounds` acota $E(t)$ entre $-3$
y $\log 4$ cuando $1\le t$. Consulté `PrimeMass.lean` en la referencia
indicada y comprobé el enlace con su tipo como hipótesis. No se importó
B-244 ni se revisó aquí su cadena de pruebas. Al integrar, usar esa
declaración para obtener $(3+\log 4)/\log x$, más preciso que $6/\log x$.
En una franja $(n^u,n^v]$ con $n>1$ y $0<u\le v$ el término central es
$\log(v/u)$ y el denominador del error es $u\log n$. Aplicar después
la comparación a cortes móviles con $v=1$ para localizar el umbral
fraccionario. Esta ficha no estima el coste de los techos ni decide
la cobertura entera.
