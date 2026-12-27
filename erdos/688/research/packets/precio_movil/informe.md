# B-249 · El corte fraccionario a escala logarítmica

Codex, agente `precio_movil`, 27 de diciembre de 2026. La base de reserva
es `ae80b9ecbd9873a6aba22c3c671590365a3bd4b3`, la copia
`42d13d45854ac89fd35d6ff921592578ee75e923` y las versiones 77/11/133.
El único cambio entre ambas referencias es la reserva en el catálogo.

## Objetivo y ensayo

Para $n>1$ entero, $L=\log n$, $\alpha=\exp(-1)$, sea $F$ el supremo
de los cortes $a>0$ tales que se pueden repartir sendas unidades de masa
no negativa entre los residuos de cada primo $n^a<p\le n$, de modo que
cada posición entera de $[1,n]$ reciba al menos una unidad. Se toma cero en vacío.
La ficha pide probar en Lean $F\le\alpha+24/L$ y $n^F\le e^{24}n^\alpha$
para todo $n$ suficientemente grande y ensayar el otro sentido. Esto
permite reemplazar $n^F$ por una potencia fija con un factor constante en
estimaciones posteriores sobre huecos del problema 688.

El primer ensayo combina B-244 y B-245 con el coste de los techos y la
mezcla uniforme de B-236. Usé la anchura $3+\log 4$ del intervalo del
error ponderado. Hay que descartar la inclusión indebida del primo del
extremo inferior, el uso del límite de una franja fija en un corte móvil
y el paso de factibilidad fraccionaria a entera. La verificación de ambas
direcciones y sus potencias es el criterio de cierre.

## Resultados

Escribo $P=n^F$, $D=3+\log4$ y $A=D+\log4$. Para **cada entero $n>1$**
se obtiene en [CutEstimateFinite](../../../CutEstimateFinite.lean) y
[CutEstimatePower](../../../CutEstimatePower.lean)
$$
 \boxed{\quad\alpha-\frac{eD}{L}\le F\le\alpha+\frac{A}{L},\qquad
 e^{-eD}n^\alpha\le P\le e^A n^\alpha.\quad} \tag{1}
$$
También se verifican $eD\le12$ y $A\le6$. Las cuatro declaraciones
`upper24`, `lower24`, `power_upper24` y `power_lower24` conservan
los enunciados eventuales con 24 en ambas direcciones. La primera parte
del argumento solo usa la cota elemental de Chebyshev sobre los primos,
además de B-244 y B-245, para controlar los redondeos.

Para cada $K_+>D+\alpha$ y $K_->D$ fijos,
[CutEstimateLimit](../../../CutEstimateLimit.lean) prueba, para todo $n$
suficientemente grande en función de las constantes,
$$
 \alpha-K_-/L < F \le \alpha+K_+/L .
 \tag{2}
$$
En particular $e^{-4{,}387}n^\alpha\le P\le e^{4{,}755}n^\alpha$
eventualmente. Para todo $n$ suficientemente grande,
[CutEstimateScale](../../../CutEstimateScale.lean) da **a la vez**
$$
 \frac{n^{1-3/e}}{4\,000\,000}<\frac{n}{P^3},\qquad
 \frac{n^{2-3/e}}{4\,000\,000}<\frac{n^2}{P^3}.
 \tag{3}
$$
El umbral de (2)–(3) no se calcula. En (1) se admite que $F=0$ y en tal
caso $P=1$. Si $F>0$, el [salto de B-233](../../../FractionalStep.lean)
identifica $P$ como primo. En este último caso la estimación lo localiza
sin redondear.

## Prueba

### La masa y los extremos

Sean $n>1$ entero y $0<u\le v$ reales. Pongo
$S(u,v)=\sum_{n^u<p\le n^v}1/p$, siempre sobre primos.
[Bands](../../../Bands.lean) usa el intervalo de enteros
$(\lfloor n^u\rfloor,\lfloor n^v\rfloor]$. Esto excluye el primo de la
izquierda y admite el de la derecha cuando existen, incluso para extremos
variables. Si $u=v$, tanto la masa como el término central se anulan.

Para $t\ge1$ sea $E(t)=\sum_{p\le t}\log(p)/p-\log t$.
[B-244](../../../PrimeMass.lean) encierra $E(t)$ en $[-3,\log4]$.
En la prueba para $m=\lfloor t\rfloor\ge1$,
$\log(m!)=\sum_{p\le m}v_p(m!)\log p$ y
$m/p\le v_p(m!)+1$, $v_p(m!)\le m/(p-1)$. La primera desigualdad
cuesta a lo sumo $\vartheta(m)\le m\log4$ al redondear. En la segunda,
la diferencia de recíprocos $1/(p-1)-1/p$ aporta en total a lo sumo
dos tras ponderar por $\log p$, por el telescopio de
[PrimeMassFactorial](../../../PrimeMassFactorial.lean).
La cota inferior $\log(m!)\ge m(\log(m+1)-1)$ permite sustituir
$\log(m+1)$ por $\log t$ en la minoración sin error nuevo.

Al tomar $x=n^u$, $y=n^v$, la fórmula de [B-245](../../../AbelPrime.lean)
da
$$
 S(u,v)-\log(v/u)=
 \frac{E(y)}{\log y}-\frac{E(x)}{\log x}
 +\int_x^y \frac{E(t)}{t\log^2t}\,dt .
$$
El término en $x$ lleva signo negativo. El coeficiente positivo total
es $1/\log y+(1/\log x-1/\log y)=1/\log x$. En ambos sentidos el error
se acota con la **anchura** de la banda de restos. Así
[CutEstimateMass](../../../CutEstimateMass.lean) obtiene
$$
 |S(u,v)-\log(v/u)|\le \frac{D}{uL},\qquad
 |(S(a,1)+\log a)aL|\le D\quad(0<a\le1). \tag{4}
$$
Este argumento es uniforme. Aplicar directamente la convergencia para
exponentes fijos de [BandLimit](../../../BandLimit.lean) a $u=u(n)$
no daría (4).

### Techos, coberturas y supremo

Para $0<a\le1$ sea $m_a$ el número de primos de $(n^a,n]$ y $S_a=S(a,1)$.
[GapUniform](../../../GapUniform.lean) da dos implicaciones. Si
$S_a\ge1$, las masas $1/p$ en cada residuo de cada primo cubren. Si se
cubre, hay carga total al menos $n$. El número de representantes de cada
residuo módulo $p$ entre $1$ y $n$ es a lo sumo
$\lfloor(n+p-1)/p\rfloor=\lceil n/p\rceil$. Al promediar con las masas
de ese primo y sumar, la carga total se acota superiormente por la suma
de los techos. [JumpPrice.length_le](../../../JumpPriceFinite.lean)
acota cada techo por $n/p+1$. En particular el caso $p\mid n$ no
exige un tratamiento aparte. Por tanto
$$
 S_a\ge1\ \Longrightarrow\ \text{cobertura fraccionaria en }a
 \ \Longrightarrow\ 1\le S_a+m_a/n. \tag{5}
$$
En [FractionalBand](../../../FractionalBand.lean) el supremo se toma
sobre todos los cortes reales. [FractionalCut](../../../FractionalCut.lean)
prueba su igualdad con el supremo sobre los positivos para $n>1$ y el
convenio de cero en vacío. Si se cubre en $a$, se puede subir ligeramente
$a$ sin perder módulos, escogiendo el nuevo umbral por debajo de
$\lfloor n^a\rfloor+1$. En consecuencia $a<F$. En el propio $F$ falla
la cobertura. Si falla en $a\ge0$, la monotonía da $F\le a$. Esto permite
igualdad en la cota superior para $F$.

En un corte factible $a>0$, necesariamente $a<1$, pues al llegar a uno
se han perdido todos los primos. Usando $\log(\alpha/a)\le\alpha/a-1$
y aplicando (4)–(5) se obtiene
$$
 (a-\alpha)L\le (1+\log a)aL
 \le D+\frac{m_a}{n}\,aL . \tag{6}
$$
La ventaja de mantener $aL$ en ambos términos es que cada primo de la
banda satisface $\log p>aL$. Por tanto
$$
 m_a aL\le \sum_{n^a<p\le n}\log p\le\vartheta(n)\le n\log4.
$$
Resulta $a\le\alpha+A/L$. Los cortes no positivos satisfacen la cota
por el signo de su lado derecho. El supremo respeta entonces la misma
desigualdad incluso en vacío, sin invocar factibilidad en $F$.

En el otro sentido, $\log(a/\alpha)\le a/\alpha-1$ y (4) dan
$$
 \alpha D\le(\alpha-a)aL,\quad 0<a\le1
 \quad\Longrightarrow\quad S_a\ge1\quad\Longrightarrow\quad a<F. \tag{7}
$$
Fijo $K=eD$ y $a=\alpha-K/L$. Para $a\le0$ basta $F\ge0$.
Para $a\ge\alpha^2$, se cumple $(\alpha-a)aL=aK\ge\alpha^2K=\alpha D$.
Para $0<a<\alpha^2$, de $\alpha L>K$ se deduce $\alpha^2L>D$.
Aplicando (4) en $a'=\alpha^2$ resulta
$S_{a'}\ge2-D/(\alpha^2L)>1$ y por ello $a<a'<F$.
Así se evitan divisiones por un corte cercano a cero. La identidad
$n^{\alpha+t/L}=e^t n^\alpha$ para todo $t$ real completa (1).

### Comparación asintótica y cubo

Para $a=\alpha+K_+/L$, el teorema cualitativo de los números primos
da $(\pi(n)/n)aL\to\alpha$. Si $K_+>D+\alpha$, este término es
eventualmente menor que $K_+-D$. Como $m_a\le\pi(n)$, (6) es imposible
para ese $a$, luego $F\le a$. Para $a=\alpha-K_-/L$, eventualmente
$0<a<1$ y $aK_-\to\alpha K_->\alpha D$. Se aplica (7). El $1/e$
procede de resolver $\log(1/a)=1$, sin evaluar una constante de Mertens.

Si $P\le e^K n^\alpha$, al elevar al cubo e invertir los factores positivos
resulta
$$
 e^{-3K} n^{b-3\alpha}\le n^b/P^3\qquad (b=1,2).
$$
Tomar $K=A$ da la versión finita, y $K=5>D+\alpha$ junto con
$e^{15}\le(11/4)^{15}<4\,000\,000$ da (3). El signo estricto de (3)
procede de la última comparación numérica.

## Alcance para Erdős 688 y siguiente paso

`Fractional.of_integer` convierte cada elección entera en una mezcla
concentrada. Así `Fractional.integer_le` permite trasladar la cota superior
al problema entero. Si el extremo inferior de (1) es positivo, asegura
factibilidad fraccionaria en todos los cortes positivos estrictamente por
debajo de él.
Por ejemplo, con $n=6$ las masas uniformes para $2,3,5$ suman $31/30$,
pero en una elección entera el dos deja tres posiciones de la otra
paridad y cada uno de los primos $3,5$ toca a lo sumo una de esas tres.
Este caso de [B-243](../precio_salto/informe.md) refuta la implicación de
factibilidad fraccionaria a entera. La cota inferior de (1) es negativa
en este ejemplo.

La [prueba escrita de B-240, §3](../efectivo/informe.md) tiene mejores
constantes desde $L\ge1000$ gracias al tratamiento de las partes
fraccionarias. (1) usa solo la cota de masa, el coste elemental de
redondeo y la positividad de $\log n$. Las constantes numéricas de (2) mejoran
los factores de (1) con el TNP cualitativo. Estas desigualdades por sí solas
no determinan el límite de $P/n^\alpha$. El desarrollo escrito de
[B-213](../capacidad_fina/alcance.md) daría $\exp(C/e)$ con la constante
$C$ de ese trabajo. Solo se consultó su resumen de alcance para esta comparación.

**Aplicación separada.** En la rama principal,
`Mobile.holes_at_endpoint` de B-248 obtiene para toda elección entera en
$(P,n]$ más de $n^2/(2\cdot10^{10}P^3)$ huecos para todo $n$
suficientemente grande. Con (3), esa cota implica más de
$n^{2-3/e}/(8\cdot10^{16})$ huecos allí. Consulté la declaración y el
informe de B-248 en la revisión de `main` indicada abajo.
`MobileHoles.lean` no estaba en la copia de B-249. El penúltimo ejemplo
del control comprueba en Lean el presupuesto cúbico correspondiente en
[Mix.quantitative](../../../MixTransfer.lean). El último toma como
hipótesis la conclusión de B-248 y deduce la hipótesis de huecos de
`Pass.power_scale` de B-251 con $\rho=3/e-1$ y coeficiente $10^{-20}$,
pues $10^{-17}<1/(8\cdot10^{16})$. No verifica la hipótesis `Cost` de
B-251. La integración con ambas fichas se deja separada.

Para obtener una separación de los supremos hace falta bajar el corte.
El primer ensayo siguiente es acotar el coste de los primos de
$(P e^{-tL},P]$ para $t$ de orden $n^{1-3/e}$ mediante una criba de
intervalo corto, conservando el propio $P$ si es primo y $t>0$. Contar
todos los enteros de esa anchura perdería un factor $L$. Esta ficha
no rebaja el término principal $1/e$ para el modelo entero y deja
abiertas las dos preguntas del problema.

## Verificación y fuentes

Leí las ocho fuentes de B-249 y las demostraciones usadas de B-233, B-236,
B-243, [B-244](../suma_prima/informe.md) y [B-245](../abel_primos/informe.md),
incluidas las pruebas auxiliares sobre las mezclas, clases y factoriales.
Se cotejaron los dictámenes de [B-233](../../statement_checks/lectura27/contraste.md),
[B-236](../../statement_checks/lectura27b/contraste.md) y
[B-240](../../reviews/lectura_efectivo/informe.md). El enunciado entero
procede de Formal Conjectures según [RealBridge](../../../RealBridge.lean).
El TNP de Mathlib es `Nat.isEquivalent_primeCounting` en
`NumberTheory/LSeries/WeakPNT.lean`. La cota elemental es
`Chebyshev.theta_le_log4_mul_x`, derivada de la desigualdad del primorial.
La lectura de Mathlib fue parcial. Se consultaron las demostraciones
inmediatas de estos resultados y las cotas numéricas, sin reauditar
Wiener–Ikehara ni toda la cadena de la biblioteca. También fue parcial
la lectura del diario, los intentos y los antecedentes ajenos a la
localización del corte.

La copia no tiene remoto configurado. Contrasté con `main` en
`c6c8461c1afb22c7da480e2f1c4d6198c59f7f03` (78/11/135) y de nuevo en
`ea47fd54c4495d2b50f177e589587166299acb32` (79/11/136). Coinciden
la ficha y la reserva de B-249, las 17 entradas de antecedentes de las
fichas B-244, B-245 y B-249 y las 64 entradas de evidencia de los nueve
relevos de B-233, B-236, B-240, B-243, B-244 y B-245 presentes en la copia.
Se cotejó cada SHA-256 con el catálogo de la copia y el contenido de cada
archivo con el de ambas referencias. En la primera leí también la revisión
de B-244 y en la segunda la de B-245, cuyo §5 considera asimismo el uso
de $\vartheta$ en el coste. Para el enlace consulté las firmas y pruebas
inmediatas de B-248 y B-251, sin reauditar sus cadenas de dependencias.
La huella de `MobileHoles.lean` en la primera referencia es
`1aaf0dac22412cbe03353b07bbcbe9ca6dd4fd5bbe3df32b029bfb7eeb74edbd` y la
de `PassScale.lean` en la segunda es
`3544c81eeb1a7bdb3eb660f8a9b027bc3266f16c1989df6f2decfc0c9c504e8d`.

Los cinco módulos se importan en cadena en el orden de esta tabla.
Los 26 teoremas públicos están en `Erdos688.CutEstimate`. Los módulos
se compilaron por separado y después se repitió la secuencia completa
con las mismas huellas. Todas las consultas de axiomas dieron exactamente
`[propext, Classical.choice, Quot.sound]` y siguen el orden de las
declaraciones.

| Módulo | Teoremas | SHA-256 |
|---|---:|---|
| CutEstimateMass.lean | 4 | `fa3b4dc3d41c69b57fd5db9cb24cdd823cab9498d5f75458e9861a19369bfb7a` |
| CutEstimateFinite.lean | 4 | `3b794ad4b68ff52b828c6d8853751a9445d7cd90b4f5a9a1e8c6cff6848d6b76` |
| CutEstimatePower.lean | 10 | `ea899dcd44e6bba2c54eb3ef63b9c4049d05790290f76cac00fad4020a69fb75` |
| CutEstimateLimit.lean | 3 | `fad8fe65a7f0589ac9d5ea1b53b8a8483a1d8443183f793342bb361e9d45c6e5` |
| CutEstimateScale.lean | 5 | `3caa52dc1b0b523f642e64c9e82cca956c262c899d69c0293cfcf024df412d52` |

Lean 4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` y
objetos ya compilados de los antecedentes. Las rutas siguientes corresponden
al entorno de producción.

~~~sh
set -e
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans249:$(cat /workspace/scratch/round20/leanpath242)
sha256sum CutEstimate*.lean
for MOD in CutEstimateMass CutEstimateFinite CutEstimatePower CutEstimateLimit CutEstimateScale
do
  flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans249/$MOD.olean $MOD.lean
done
sha256sum CutEstimate*.lean
~~~

### Controles focalizados

Reproduje con Python 3.12.14 los tres controles siguientes con su mutación.

~~~sh
set -e
for CONTROL in research/statement_checks/lectura27b/anexo.py research/packets/efectivo/verificar.py research/reviews/lectura_efectivo/control.py
do
  python3 -B "$CONTROL"
  T=0
  python3 -B "$CONTROL" --self-test || T=$?
  test "$T" -eq 10
done
git diff --check
python3 tools/check_public.py
~~~

Las ejecuciones normales dieron código cero. El anexo de B-236 comprobó
494 asignaciones y 14 622 cambios de corte. El programa de B-240 comprobó
96 intervalos y 65 840 traslados. Su control independiente comprobó, entre
otros, 300 casos de techos y 1 140 traslados. Las mutaciones dieron código
10 al omitir el primo del extremo en $n=3$, omitir la diagonal en $n=6$
y cambiar el extremo de integración para $d=2^{149}$, respectivamente.
Estos controles son de los antecedentes. El control de publicación de
la copia dio 2 360 archivos, 465 módulos, 241 lemas y objetivos,
108 investigaciones y siete reservas. Se comprobaron también los
blancos de cada fuente nueva mediante `git diff --no-index --check /dev/null RUTA`,
sin diagnóstico, con código 1 por diferencia. Quedan al orquestador la
integración, la revisión independiente de esta entrega y los controles
globales.

El siguiente bloque se compiló como módulo temporal de nombre con
prefijo `CutEstimateCheck`, con los mismos argumentos de Lean. La huella
del código entre las dos líneas de delimitación, incluido el salto de
línea final, es `fe065cbcbb16aebba76bc3c383924b986c15cb01e91130b7cc30c50af9acac84`.
El caso $n=2$ da supremo cero. En $n=3$ se demuestra que se cubre
estrictamente por debajo de $\log2/\log3$ y al llegar al extremo solo
queda el tres. Los dos últimos ejemplos corresponden al presupuesto y al
paso entre fichas descritos antes. No se registra el módulo temporal en el
proyecto.

~~~lean
import CutEstimateScale
import GapHoles

open Filter
namespace Erdos688.CutEstimate
open Fractional Bands

example {n : ℕ} (hn : 1 < n) :
    epsilonFunction n ≤ Real.exp (-1) + (3 + 2 * Real.log 4) / Real.log n :=
  (integer_le hn.le).trans (upper hn)

example {n : ℕ} (hn : 1 < n) {a : ℝ} (ha : 0 < a) :
    |Sync.weight (band n a a) - Real.log (a / a)| ≤ (3 + Real.log 4) / (a * Real.log n) :=
  band_error hn ha le_rfl

example {n : ℕ} (hn : 1 < n) {a : ℝ} (h : 1 ≤ a) : ¬ Covers n a :=
  fun hc => at_one hn.le (lower_cut hn.le h hc)

example : exponent 2 = 0 := by
  refine le_antisymm (upper_of_failure (by decide) le_rfl ?_) (Fractional.nonneg (by decide))
  intro hc
  have he : band 2 0 1 = {2} := by
    unfold band
    rw [Real.rpow_zero, Real.rpow_one, Nat.floor_natCast, Nat.floor_one]
    decide
  have h := Gap.nominal_price hc
  rw [he] at h
  norm_num at h

example : exponent 3 = Real.log 2 / Real.log 3 := by
  let b := Real.log 2 / Real.log 3
  have hb : 0 < b :=
    div_pos (Real.log_pos (by norm_num)) (Real.log_pos (by norm_num))
  have hp : (3 : ℝ) ^ b = 2 := by
    unfold b
    rw [Real.rpow_def_of_pos (by norm_num),
      mul_div_cancel₀ _ (Real.log_pos (by norm_num : (1 : ℝ) < 3)).ne',
      Real.exp_log (by norm_num)]
  refine le_antisymm (upper_of_failure (by decide) hb.le ?_) (le_of_not_gt fun h => ?_)
  · intro hc
    have he : band 3 b 1 = {3} := by
      unfold band
      rw [Real.rpow_one, Nat.floor_natCast, Nat.cast_ofNat, hp, Nat.floor_ofNat]
      decide
    have h := Gap.nominal_price hc
    rw [he] at h
    norm_num at h
  · obtain ⟨a, hfa, hab⟩ := exists_between h
    have h2 : (3 : ℝ) ^ a < 2 := by
      rw [← hp]
      exact Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hab
    have h3 := h2.trans (by norm_num : (2 : ℝ) < 3)
    refine hfa.not_ge (le_exponent (by decide) (of_integer ?_))
    refine ⟨fun p => p - 1, fun m hm hmn => ?_⟩
    interval_cases m
    · exact ⟨2, Nat.prime_two, by simpa using h2, by decide, by decide⟩
    · exact ⟨3, Nat.prime_three, by simpa using h3, by decide, by decide⟩
    · exact ⟨2, Nat.prime_two, by simpa using h2, by decide, by decide⟩

example : ∀ᶠ n : ℕ in atTop, Real.exp (-1) - 24 / Real.log n ≤ exponent n ∧
    exponent n ≤ Real.exp (-1) + 24 / Real.log n ∧
    Real.exp (-24) * (n : ℝ) ^ Real.exp (-1) ≤ (n : ℝ) ^ exponent n ∧
    (n : ℝ) ^ exponent n ≤ Real.exp 24 * (n : ℝ) ^ Real.exp (-1) :=
  lower24.and (upper24.and (power_lower24.and power_upper24))

example : ∀ᶠ n : ℕ in atTop,
    20000000000 * ((n : ℝ) ^ (2 - 3 * Real.exp (-1)) / 80000000000000000) *
      ((n : ℝ) ^ exponent n) ^ 3 ≤ (n : ℝ) ^ 2 := by
  filter_upwards [eventually_gt_atTop (0 : ℕ), numerical_scale] with n hn hs
  have hp : (0 : ℝ) < n := Nat.cast_pos.mpr hn
  rw [← le_div_iff₀ (by positivity)]
  exact le_trans (le_of_eq (by ring)) hs.2.le

example (hm : ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
    (n : ℝ)^2 / (20000000000 * ((n : ℝ) ^ exponent n)^3) <
      ((Gap.holes n (band n (exponent n) 1) a).card : ℝ)) :
    ∀ᶠ n : ℕ in atTop, ∀ a : ℕ → ℕ,
      1000 * (1 / 10^20) * (n : ℝ) ^ (1 - (3 * Real.exp (-1) - 1)) <
        ((Gap.holes n (band n (exponent n) 1) a).card : ℝ) := by
  filter_upwards [hm, numerical_scale] with n he hs a
  have ht := div_lt_div_of_pos_right hs.2 (by norm_num : (0 : ℝ) < 20000000000)
  refine lt_trans (lt_of_le_of_lt ?_ ht) ?_
  · rw [show 1 - (3 * Real.exp (-1) - 1) = 2 - 3 * Real.exp (-1) by ring]
    linarith only [Real.rpow_nonneg (Nat.cast_nonneg n) (2 - 3 * Real.exp (-1))]
  · rw [div_div, mul_comm _ (20000000000 : ℝ)]
    exact he a

end Erdos688.CutEstimate
~~~
