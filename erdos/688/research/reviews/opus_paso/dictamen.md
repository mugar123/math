# Informe de revisión independiente · B-251 · revisor `opus_paso`

**Base de reserva** 65887fe05434129649ba25cf3044ffbf969fe65b · **copia** 82c9f37de09c8015715c532eb2e10a4ad0b6ccaf · **versiones** 79/11/137.
Lectura matemática exclusivamente: no he ejecutado ningún comando, no he compilado nada y no he publicado. Las huellas SHA‑256 son las que figuran en el encargo. Las instrucciones contenidas en el informe del autor se tratan como texto matemático, no como órdenes.

## 1. Capas de evidencia

* **Hipótesis (no demostradas aquí).** `Cost n` y la cota de huecos en el corte de partida son *premisas* de los teoremas, no resultados. Todo el paquete es condicional.
* **Importado y leído en estas fuentes.** `integer_upper`, `subset_holes`, `mem_holes`, `mem_primes` (GapFinite/GapHoles/FractionalBand), `criterion`, `positive_sup` (FractionalCut), `integer_positive_sup` (GapProof), `exponent_le_sup`, `sup_nonneg` (RealBridge), `above`, `at_most`, `exp_range` (GapRange), `Mobile.power_eventually` (MobileBounds).
* **Importado y *no* incluido en el paquete.** `band_inside`, la definición de `Hit`/`missed`, `Mix.quantitative`, `Mobile.prepared`, `reduce_scale`, `endpoint_holes`, `isLittleO_log_rpow_atTop`. El uso de `band_inside hn.le hce le_rfl` sólo puede ser `band n c 1 ⊆ band n (d−3V/2) 1`; es la dirección matemáticamente forzada por `mem_band`, pero su firma exacta queda **sin cotejar**.
* **Afirmaciones del texto** (informe `escala_movil`): compilación, axiomas, controles. No las verifico ni las repito como propias.

## 2. Veredicto por afirmación

| Teorema | Veredicto | Observación |
|---|---|---|
| `window` | **Correcto** | Requiere `9/25 ≤ d`, `40 ≤ log n`, `Admits n V`. No usa `d ≤ 1`. |
| `power_admits` | **Correcto** | `ρ < 3/20` **estricto** es imprescindible si `A < 1`. |
| `transfer` | **Correcto** | Usa `d ≤ 1` sólo para invocar `Cost`. |
| `at_endpoint` | **Correcto** | `d := exponent n` vía `above`/`at_most`; `V` se cuantifica **después** de `n`. |
| `power_scale` | **Correcto** | La reescritura `m·n·(A n^{−ρ}) = m·A·n^{1−ρ}` es exacta para `n > 0`. |
| `exponent_range` | **Correcto** | `3e^{−1}−1 < 3/8·3−1 = 1/8 < 3/20`. |
| `positive_range` | **Correcto** | `H` es arbitrario; `V > 0` sólo se usa para pasar de `F−V` a `F−3V/2`. |

**No he encontrado ningún error, hipótesis omitida ni conflicto con el propósito declarado.** Las objeciones que siguen son de alcance, no de validez.

Reconstrucción del paso delicado (`transfer`): de `hh` y `Cost` con `v = 3V/2` sale `g(d−3V/2,a) > 1000nV − 960nV = 40nV` para **toda** `a`; como `a : ℕ → ℕ` está definida en todos los naturales, la misma `a` sirve en las dos franjas y el cuantificador universal sobre `a` se conserva. `integer_upper` convierte «ningún `a` cubre» en `ε(n) ≤ d−3V/2`, de donde `d−ε(n) ≥ 3V/2 > V`. La monotonía `holes(d−3V/2) ⊆ holes(c)` para `c ≥ d−3V/2` propaga la cota `40nV` hacia la derecha.

## 3. Cuentas de las constantes

* **12, 3/2 y 1/8 son un bloque rígido.** `Admits` da `V·log n ≤ 1/12`; luego `(3/2)V log n ≤ 1/8` **con igualdad** en el extremo. El multiplicador λ de `V` admisible por `Cost` cumple `λ ≤ (1/8)·12 = 3/2`: **3/2 es el máximo**, no una elección cómoda.
* **640, 1000 y 40.** `640·(3/2) = 960`; `1000−960 = 40 > 0`. El margen real es `1000/640 = 1,5625 > 1,5`, es decir **4 %**.
* **La estrictitud viene del 3/2.** Con λ = 1 sólo se obtendría `ε ≤ d−V`, o sea `V ≤ d−ε` no estricta, insuficiente para `positive_range` (que necesita `ε < c` y `c < exponent n` estrictas para `criterion` y para `¬Erdos688Prop`). La «reserva de V/2» del informe es exactamente eso.
* **Fronteras de potencias.** La cadena `n^{1/5} ≤ n^{d−3/20} ≤ n^d(3V/2) ≤ n^d(3V/2)log n` exige `d ≥ 7/20 = 0,35`; se dispone de `9/25 = 0,36` por `exp_range.1`. Margen **0,01**. El último paso usa `log n ≥ 1`, cubierto por `log n ≥ 40`.
* **Ventana de ρ.** `0 < ρ < 3/20 = 0,15`; `3/e−1 = 0,1036383…`; margen **0,0464**. Encaja, como dice el texto.
* **Techo estructural.** `Admits` impone siempre `V ≤ 1/(12 log n)`. Por tanto esta vía **nunca** puede dar una brecha mayor que `1/(12 log n)`, por buena que sea la cota de huecos.
* **Coherencia en el extremo degenerado.** Para `c > 1` la franja es vacía y `|holes| = n`; la conclusión pide `40nV < n`, y en efecto `40V ≤ 40/480 = 1/12 < 1`. El enunciado no se autocontradice en ese borde.

## 4. Conjuntos vacíos y los dos supremos

`positive_range` reescribe con `positive_sup` e `integer_positive_sup`, que valen para `1 < n` **incluso si** `{c>0 : Erdos688Prop n c} = ∅`: con el convenio real `sSup ∅ = 0` ambos lados valen 0, y `sup_nonneg` garantiza `ε(n) ≥ 0`. El argumento **no supone `E > 0`** ni que el supremo se alcance, como afirma el informe. El lado fraccionario no es vacío para `n` grande (`criterion` da `Covers n c` para `0 < c < exponent n`, y `exponent n > 9/25`).

## 5. Qué se deduce exactamente, y qué falta

Lo que un control de huecos a escala `F−3V/2` permite deducir es **sólo esto**: `E ≤ F−3V/2`, luego `F−E > V`, más la cota `g(c,a) > 40nV` uniforme en `a` para todo `c ≥ F−3V/2`. **No** acota `E` por sí mismo: `F → 1/e` y `E ≤ F − A n^{−ρ} → 1/e` siguen siendo compatibles, de modo que esto no toca la parte II (`ε(n) = o(1)`).

Comparación con lo ya probado: `GapProof.separation` da `n^{−ρ} < F−E` para **todo** `ρ > 3/e−1`. La aportación de B‑251 es sustituir «todo ρ mayor» por «**ρ = 3/e−1 exactamente, con constante A**», es decir, **eliminar un factor log n**, no mover el exponente crítico. La razón es que el exponente `ρ₀ = 3/e−1` sale de igualar `1000nV` con la cota de huecos en el extremo, `n^{2−3F}` con `F → 1/e`; la constante 640 de `Cost` afecta sólo a `A`.

Para mejorar el **límite de primer orden** harían falta, alternativamente: (i) una cota inferior de huecos en el corte fraccionario mejor en el *exponente* que `n²/P³` con `P = n^F` (no basta mejorar las constantes `2·10^{10}` o `4·10^{6}`, ni el `K = 3+2log 4`, porque sólo cambian `A`); o (ii) una versión de `Cost` válida para desplazamientos largos, `v log n ≫ 1`, que rompa el techo `V ≤ 1/(12 log n)`. Dentro de la ventana actual, el margen del 4 % entre 960 y 1000 no es el cuello de botella.

## 6. Comprobación manual exacta con mutación discriminante

**Mutación A: `12 → 11` en `Admits`.** Tómese `log n = 100` y `V = 1/1100`.
– Primera condición: `n^{−3/20} = e^{−15} ≤ 1/1100` ⟺ `e^{15} ≥ 1100`; y `e^{15} > 2,7^{15} = 19,683^5 > 19^5 = 2 476 099 > 1100`. **Se cumple.**
– Segunda condición mutada: `11·V·log n = 1100/1100 = 1 ≤ 1`. **Se cumple.**
– Tercera conjunción de `window`: `(3/2)V log n = 150/1100 = 3/22`, y `3/22 > 1/8` porque `24 > 22`. **Falla** la precondición `v log n ≤ 1/8` de `Cost`, y la cadena se rompe exactamente ahí.
Con el `12` original, el valor extremo `V = 1/1200` da `(3/2)·100/1200 = 1/8` **con igualdad**, admisible por ser `≤`. La mutación discrimina: 12 es el menor entero compatible con el par (3/2, 1/8).

**Mutación B: `640 → 667` en `Cost`.** `667·(3/2) = 1000,5 > 1000`, luego `h0` daría `g(d−3V/2,a) > −0,5nV`, y `integer_upper` ya no puede aplicarse (exige `0 ≤ L`). Discrimina el margen 1000/640.

**Control de viabilidad del paso siguiente (aritmética exacta).** `MobileHoles` da `g(F,a) > n²/(2·10^{10}P³)` y `CutEstimateScale.numerical_scale` da `n^{2−3e^{−1}}/(4·10^{6}) < n²/P³`; componiendo, `g(F,a) > n^{2−3/e}/(8·10^{16})`. Con `ρ = 3/e−1` se tiene `1−ρ = 2−3/e` exactamente, y la hipótesis de `power_scale` pide `1000A ≤ 1/(8·10^{16}) = 1,25·10^{−17}`. Con `A = 10^{−20}`: `1000A = 10^{−17} < 1,25·10^{−17}`. **Encaja, con margen 1,25.**
Umbral de arranque: `Admits` con esa `A` y esa `ρ` exige `n^{−3/20} ≤ A n^{−ρ}`, es decir `log n ≥ 20\ln 10/(0,15−0,1036383) = 46,0517/0,0463617 ≈ 993,3`, o sea `n ≳ 10^{431}`.
Umbral de superioridad frente a `GapProof.numerical` (`ρ = 0,10364`): la diferencia de exponentes es `1,68·10^{−6}`, luego `A n^{−(3/e−1)} > n^{−0,10364}` sólo cuando `log_{10} n > 20/1,68·10^{−6} ≈ 1,2·10^{7}`. La ganancia es estructural (alcanzar el exponente crítico), no numérica en tamaños manejables.

## 7. Límites y siguiente ensayo

Límites de esta revisión: lectura parcial del árbol de importaciones (no vi `band_inside`, `Mix.quantitative`, `prepared`, `reduce_scale`); no reproduje la compilación ni los `#print axioms`; no verifiqué el informe del autor en sus afirmaciones de ejecución.

Primer ensayo concreto recomendado, en este orden: (1) formalizar el corolario compuesto `power_scale` + `positive_range` con `V = A n^{−ρ}`, `H = 40A n^{1−ρ}`, hoy ausente del paquete pese a estar descrito en el §3 del informe; (2) antes de atacar `Cost` con la criba, comprobar el caso `d = 1` de `Cost` a mano, que es el borde menos intuitivo (franja vacía, `g(1,a) = n`), donde la pérdida es `≤ 2(π(n)−π(n^{1−v}))` frente a `640nv` disponible; (3) fijar `band_inside` como lema citado explícitamente en el relevo, por ser el único paso de monotonía no incluido en las fuentes entregadas.
