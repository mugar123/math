# Informe B-198 · Lectura matemática independiente (fase 2)

## 0. Alcance

**Fuentes leídas por completo.** Los 14 módulos `PriceWeights` … `PriceTarget`, `tipos.txt`, `premisas.txt`, mi lectura de fase 1 (`lectura.md`, 6a49d3ee…), el informe de autor B-198 (3a009449…), el informe B-197 (40e28982…) y su alcance (18471051…). Las huellas son las que se me entregaron. No las he recalculado. La base es 9969c333…, con versiones 40/6/68.

**No leído.** Los módulos B-194 de los que solo tengo firmas (`RecoverMix`, `OverlapKernel`, `BandLimit`, `MenuLoss`…), B-190, el dictamen de B-197 y `verificar.py`.

**Cómo uso las premisas.** Tomo como dadas las firmas de `premisas.txt`. Su prueba y los axiomas corresponden a la auditoría del orquestador.

No he ejecutado nada. Todo lo que sigue es reconstrucción a mano.

## 1. Reconstrucción por módulo

**PriceWeights.**
- `rise 3 = 2/3 + 1/300 = 67/100`.
- `rise_cost` da `b·rise b = (b−1)₊ + adjust b`. Lo comprobé: `3·0,67 = 2 + 1/100`.
- `slope_mul` en `d ≥ 4`: con `j = d−1`, `d·k_d = (j+1)(1/(2j) − 1/j³)`, que cae en `[1/2, 1]`.
- `twice_step` se sigue de `2(d−1) ≥ d` y de `slope ≥ 0`.

Correcto.

**PricePoint.**
- `slack_zero`. Con `k₀ = 0` queda `slack = b·rise b − (b−1)₊ = adjust b ≥ 0`.
- `slack_one`. Con `c = 0` queda `adjust b − rise(b+1) + b/2`. Con `c = 1` queda `(b−1)(rise b − 1/2)`.
- `slack_mono`. El coeficiente de `c` es `2(d−1)k_d + rise(b+1) − rise b − 1/2`. Es no negativo por `twice_step` y `rise_step`.
- `slack_expand`. Rehice el desarrollo. Los términos truncados `↑(b−1)` de `rise_cost` y de `slack` se cancelan literalmente, así que el truncamiento no deja residuo. El término constante sale `d(−3/2 + 39/25) − 39/25 = 3d/50 − 39/25`.
- `slack_early`. Usa `tilt = 1/2` en `d = 2, 3`. Las cotas AM-GM de Lean equivalen a `(z−2)² ≥ 0` y a `5z² − 24z + 30 > 0`. Los márgenes resultantes son `0,06 − 2/300` y `0,02 − 0,01`.

**PriceSquare.**
- Comprobé `tilt = d/j²` y `tilt(z−j) + d/z − d/j = squarePart`. El resto vale `d/j + 3d/50 − 39/25 = offset`.
- `offset·50j = 3j² − 25j + 50 = (3j−10)(j−5)`. Solo es negativo en `j = 4`, es decir `d = 5`.
- `square_two`: `16(d−4)² − (d−1)² = 3(5d−17)(d−5)`.
- `square_five`: `5(z−4)² ≥ z` para enteros `z ≠ 4`, con igualdad en `z = 5`.
- `point` recorre `d = 0`, `d = 1`, `2 ≤ d ≤ 3` y `d ≥ 4`.

Correcto.

**PriceBound.** `tangent` distingue dos casos.
- Si `y < j = d−2`, entonces `⌊y⌋+1 ≤ j` y por antitonía `k_d ≤ K(y)`, con factor positivo.
- Si `y ≥ j`, entonces `K(y) ≤ k_d`, con factor no positivo.

Es exactamente la desigualdad del §5 escrito.

**PriceSites / PriceCRT.**
- `off_both_sum` da `db − c`, `off_hit` da `d² − d`, y su diferencia es `pairDiff`.
- `pair_diff_row` usa `Function.update b p (a p)`. Así el par `(p, q)` con `p ≠ q` de `offBoth` se reduce al `off` de un solo perfil, y dos aplicaciones de `off_row` dan 2.
- Para `p = q` ambos sumandos son 0, también cuando los perfiles coinciden.

No se usa `Q ≤ √n`: la cota vale para cualquier par de primos distintos.

**PricePenalty.**
- Comprobé `fee_hit` en sus dos ramas. Si `b` acierta en `p`, `deg_{P∖p} + 1 = b`.
- `motion_eq` da `(b−c)h_b − (d−c)h_{b+1}`.
- `tariff_hit` usa `(d−1)(d−2) = d(d−1) − 2(d−1)`.
- `lead_eq` da `(d−1)k(d(d−2−b) + 2c)`.

**PriceQuery.**
- `probe_bound` aplica `Queries` en `z = b p % p < p` y cierra con `Nat.mod_mod`.
- El error `Σ 2e/p ≤ 2e` usa `weight ≤ 1`.
- `estimated_sum` usa `unmarked_sum`.

**PriceMean.** `vertex_bound` se obtiene sumando `point` en `x`, reescribiendo con `lead_eq`, `motion_eq` y `lost_sum`, y añadiendo la mitad de `pair_diff_bound`. `average_bound` lo promedia con `mean_mono`.

**PriceStop.**
- `direction_bound`: en el soporte, `rest a = d − 2`, y se aplica `tangent` con `y = mixed ≥ 0`.
- `true_test` acumula `e` de (5) y `2e` de las consultas.
- `stopped_mean` suma `average_bound`, `true_test` y `Stopped` en `y = a`. Resultado: `4e`.

**PriceFactor / PriceFamily.**
- `recover_price` toma el mínimo de pérdida, que queda por debajo de un elemento que está por debajo de la media.
- `tested_loss` encadena `Tested` → `stopped_mean` → `n·w ≤ (39/25)·lost_P a`. Después usa `P ⊆ band n c 1`, que vale por `n^c ≤ n^u` con `n ≥ 1`, y la monotonía de `(·−1)₊`.

**PriceLimit.**
- `holes_eventually` elige `w` entre `(39/25)(h + log(1/c) − 1)` y `ρ`. Aplica `tendsto_band_ceil` con `c < 1`, combina con `lost_le` y obtiene `missing > nh`.
- `exclude_eventually` usa `h = 0` y `missing_empty`.
- En `upper_limit`, la co-acotación se obtiene de `sup_nonneg`, y se pasa al límite superior desde una cota eventual.

Correcto.

**PriceTarget.** Detalle numérico en el §4.

**Recuento.** Hay 8+5+7+5+5+2+4+4+4+3+3+3+3+4 = **60 teoremas**, lo que coincide con el informe de autor.

## 2. Diferencias de alcance entre la prueba escrita y Lean

1. **Ley de la mezcla.** B-197 usa la ley producto del estado. Lean admite cualquier `Blend` finita que cumpla `Stopped`.
   - Que `direction + correction` coincida con `∇𝓛·(y−z)` solo está en prosa. Lo verifiqué: por independencia, `𝔼_B[X^b_p·h_{1+B₋p}] = f_p·𝔼 h_{1+B₋p}`.
   - Lean no necesita esa identidad, porque prueba más: la implicación vale para cualquier mezcla.
2. **Hipótesis sobre `P`.** Las condiciones `n^{1/3} < min P` y `max P ≤ √n` no aparecen en Lean. Solo sirven a la construcción: concentración de (6), masa `ΣF ≤ 2` y Lipschitz del algoritmo. Lean exige primalidad, `weight ≤ 1` y, en `Tested`, `P ⊆ band n u 1`. La implicación formal es más general.
3. **Normalización.** Lean trabaja con sumas sin dividir. Las equivalencias son `e = nδ`, `(5) ↔ Sample.2.1`, `(6)·n/q ↔ Queries` y el término `|P|(|P|−1)` sin dividir por `n`. Las constantes `4e` y `(2+2s)δ ≤ 4δ` coinciden.
4. **Fuera de Lean.** Quedan sin formalizar cinco piezas:
   - la existencia de palabras con `Sample` para todo `a`, que es concentración;
   - la terminación y existencia del estado de parada;
   - el redondeo por esperanzas condicionadas (`hl`);
   - racionalidad y complejidad;
   - el paso `liminf R_n ≥ ρ ⇒ Margin`.

   Reconstruí ese último paso. Como `R_n` es el mínimo sobre **todas** las palabras, `lost(out_i) ≥ n·R_n`, y con `e/n → 0`, `|P|²/n → 0` se obtiene `n·w + 4e + |P|(|P|−1) ≤ lost(out_i) ≤ cost(B_i)` para todo `i`. El paso es correcto dado B-197.
5. **Premisa analítica.** Mertens entra mediante la premisa `tendsto_band_ceil`. Su prueba no forma parte de estos módulos.
6. **Hipótesis central.** `Margin (9/25) (33776/10⁶)` no está demostrada en ningún sitio. `below36` y `holes36` son condicionales. El informe de autor lo dice explícitamente (§5).

## 3. Cuantificadores y orden de las elecciones

- **`Tested`.** Primero se fijan `P`, `e`, `ι`, `T` y `B`. Después `∀ a ∃ i`: la palabra depende de `a`, y la familia no. La cota `n·w + … ≤ cost` se exige para **todo** `i`, incluidas palabras que no sirven a ningún perfil. Es coherente con `R_n` como mínimo global.
- **`select_all`.** El índice de salida `k i` se fija antes de cuantificar `a`. Es lo que dice el texto escrito: «la salida no consulta D».
- **`Margin`.** El orden es `∀ w < ρ, ∀ᶠ n`. El umbral de `n` depende de `w`, `c` y `h`, nunca de `a`. En `holes_eventually` el `∀ a` está dentro del `∀ᶠ`, así que la cota es uniforme en las clases.
- **`Stopped`.** Cuantifica `∀ y : ℕ → ℕ`. `direction` y `correction` solo dependen de `y p mod p` con `p ∈ P`, y toda función es una asignación de una clase por primo. Es equivalente al criterio por vértices del §4 escrito.
- **`Erdos688Prop`.** Una clase por primo, fijada antes de recorrer `m`. Los extremos son `n^ε < p ≤ n` y coinciden con `band n c 1` según `mem_band`.

No encuentro inversión de cuantificadores ni dependencias ocultas.

## 4. Constantes numéricas

**Tangencias de `point`.** La holgura se anula exactamente en:
- `(d,b,c) = (4,2,0)`: `1/75 − 4/300 = 0`;
- `(5,3,0)`: `−1/100 + 1/100 = 0`;
- `(6,4,0)`: `offset 6 = 0`;
- `(0,b,0)` con `b ≠ 3`;
- `(1,0,0)`, `(1,1,0)`, `(1,1,1)` y `(1,2,1)`.

Las siete filas de la tabla del §7 de B-197 están todas en este conjunto, como exige la holgura complementaria. Comprobé la tabla a mano:
- `Σd = Σb = 158`;
- `d(d−1)`, `b(b−1)` y `db−c` suman 266 cada una;
- los coeficientes de `h₁ … h₅` se anulan;
- el término de `lead` es nulo fila a fila;
- los excesos suman 50 y 78.

Por tanto **ninguna** elección de `k_d` y `h_j` con esta forma admite una constante menor que 78/50 = 39/25.

**El bulto 1/300 está forzado por ambos lados.** Llamo `β` al bulto añadido a `h₃`. La rama `(4,2,0)` da `1/75 − 4β ≥ 0`, es decir `β ≤ 1/300`. La rama `(5,3,0)` da `−1/100 + 3β ≥ 0`, es decir `β ≥ 1/300`. Así `h₃ = 67/100` es el único valor compatible con estas `k_d` y con 39/25.

**`cut_lt`.** Se tiene `1 + 25ρ/39 = 1,0216512820513`, `log(25/9) = 1,0216512475320` y diferencia `3,45193·10⁻⁸`. De ahí `targetCut = 0,3599999875731`, con margen `2,43·10⁻⁹` frente a `0,35999999`.

En la forma de Lean hay que probar `1 < 0,35999999·S₁₃`. La serie de Taylor tiene cola `≈ 2,3·10⁻¹⁰` en `x ≈ 1,0217`, y el producto queda `≈ 1 + 6,7·10⁻⁹`. Válido.

**`spare`.**
- Margen real: `3,45193·10⁻⁸ − 3,4·10⁻⁸ ≈ 5,2·10⁻¹⁰`.
- Lean usa la cota intermedia `log(25/9) < 1,021651248`, con margen `≈ 4,7·10⁻¹⁰`. Necesita `S₁₃(1,021651248) > 25/9`. Como `exp = 25/9 + 1,30·10⁻⁹` y la cola es `≈ 2,3·10⁻¹⁰`, la desigualdad se cumple con `≈ 1,07·10⁻⁹`.
- El `linarith` final queda con un margen `≈ 5,1·10⁻¹¹`.

Es válido, pero muy ajustado. El valor 34·10⁻⁹ es arbitrario, y 30·10⁻⁹ daría holgura sin coste.

**Umbral.** `(39/25)(log(25/9) − 1) = 0,03377594614… < 0,033776`. Confirmado.

## 5. Correcciones respecto de la primera lectura

1. **`rise 3`.** Vale `67/100 = 0,67`, no 0,67033.
2. **Margen de `spare`.** Es `≈ 5,2·10⁻¹⁰`, no `1,5·10⁻⁹`. En el paso final de Lean queda `≈ 5·10⁻¹¹`. El margen de `cut_lt` (`2,4·10⁻⁹`) era correcto.
3. **Tangencia.** No es solo `(6,4,0)`. Con `d ≥ 2` también lo son `(4,2,0)` y `(5,3,0)`, y hay otras con `d ≤ 1` (§4).
   - Afirmé que «con poco más» se rompía `d = 5`. En realidad `(5,3,0)` ya es igualdad.
   - La optimalidad de 39/25 en esta forma no es análisis mío aislado: está certificada por la tabla de B-197 §7, que acabo de comprobar.
4. **`u < 1` en `holes_eventually`.** Sí se usa: `c ≤ u < 1` es la hipótesis `u < v` de `tendsto_band_ceil`. No es inexplicada.
5. **`Stopped` sobre todas las funciones.** No es más débil ni encarece la construcción. Es equivalente al criterio por vértices (§3).
6. **«P debe concentrarse cerca del extremo inferior para alcanzar peso 1».** Es incorrecto: no se requiere peso 1.
   - El plan escrito usa `P = (n^{0,36}, n^{0,48}]`, con peso `→ log(4/3) ≈ 0,288` y `|P| ≈ n^{0,48}/log n`, de modo que `|P|²/n → 0`.
   - La condición necesaria `|P| = O(√n)` sí es correcta.
   - El factor `log(1/c)` procede de la capacidad de **toda** la banda, vía `lost_le`, no del peso de `P`.
7. **Definiciones «no usadas».** `nominal` se usa en `PriceLimit` mediante `lost_le`, y `charge` en `lost_sum` mediante `charge_sum`. Solo `diag` y `together` no intervienen.
8. **Colisión de nombres.** No hay captura. `Recover.total` aparece siempre cualificado, y `Blend.total` es un campo.
9. **Interpretación general.** Dije que el aparato «prueba que toda asignación desperdicia». Es más preciso decirlo así:
   - Lean prueba la **implicación**.
   - La ganancia `25ρ/39` sobre `e⁻¹` está entera en `Margin`.
   - `tested_loss` muestra que `Margin` ya implica `lost_P(a) ≥ 25wn/39` para todo `a`.
   - El aparato es la vía para obtener esa cota a partir de salidas calculables.
10. **`pair_diff_row` con constante 1.** Es cierto matemáticamente: en `[1,n]` dos clases de un mismo módulo `pq` difieren en a lo sumo 1. Pero no se deduce de la premisa `off_row`. Reduciría el error a `|P|(|P|−1)/2`, lo que es irrelevante asintóticamente.

Se mantienen de la fase 1:
- la trivialidad de `Tested` para `w ≤ 0`;
- el cierre de los truncamientos en ℕ;
- `ι` no vacío;
- los valores convencionales de `epsilonFunction` en `n ≤ 1`.

Añado que en `n = 2` el conjunto también es vacío y `epsilonFunction 2 = 0`.

## 6. Ensayos de refutación propuestos

1. **Auditoría exacta de holguras.** Con aritmética racional sobre `d, b ≤ 300` y `c ≤ min(d,b)`:
   - comprobar que los mínimos nulos son exactamente los del §4;
   - perturbar 39/25 en `−10⁻⁶` y localizar la ruptura en `(4,2,0)`, `(5,3,0)` y `(6,4,0)`;
   - perturbar `β = 1/300` en `±10⁻⁶` y confirmar que la ruptura aparece en `(4,2,0)` o en `(5,3,0)` según el signo.

   Discrimina entre márgenes forzados y márgenes holgados.
2. **Identidad derivada = `direction + correction`.** Es la única pieza de la interpretación que solo está en prosa. Para `n = 512`, `P = {11,13,17,19}` y estados producto racionales aleatorios, comparar la derivada direccional exacta de (7) con la suma de Lean en todos los vértices. Una diferencia no nula refutaría la equivalencia entre `Stopped` y el criterio del algoritmo.
3. **Cota cruzada.** Para primos pequeños y pares `a, b` adversarios (por ejemplo, `b` igual a `a` salvo en un primo), maximizar `Σ_x pairDiff`. Sirve para medir si se alcanza `2|P|(|P|−1)` o solo `|P|(|P|−1)`.
4. **Ataque a `Margin`.** Es el ensayo decisivo. `tested_loss` implica que `Margin(9/25, ρ)` exige algún `P` admisible con
   `min_a lost_P(a)/n ≥ 0,021651 + o(1)`,
   donde admisible significa: dentro de la banda, `weight ≤ 1`, `|P| = O(√n)` y peso efectivo `≲ log(0,5/0,36) ≈ 0,33`.
   - Propuesta: búsqueda local o voraz de asignaciones de baja pérdida en `(n^{0,36}, n^{0,5}]`, con `n` entre `10⁶` y `10⁹`, y seguimiento de la tendencia.
   - Las referencias 0,0377 (media aleatoria) y 0,0414 (cota trivial) son cotas **superiores** de `w_*` y no refutan.
   - Una familia con `w_* < 0,02165` de forma estable cerraría esta vía con esa banda, porque `R_n ≤ (39/25)w_* + o(1) < ρ`.
5. **Recertificación por intervalos** de `cut_lt` y `spare` con un método independiente de la serie de Taylor.

## 7. Dictamen

**Favorable en el alcance formal, sin objeciones matemáticas.**

Los 14 módulos reconstruyen fielmente:
- la desigualdad puntual (2) de B-197;
- la comparación de derivadas del §5;
- la contabilidad de errores `4e + |P|(|P|−1)`;
- el paso de capacidad al exponente del §6.

En algunos puntos la formalización es más general que la prueba escrita: mezclas arbitrarias y sin restricción de banda en la implicación. No hay hipótesis ausentes, inversiones de cuantificadores, desfases de extremos ni errores de constantes. Las cotas numéricas son verdaderas, con márgenes de `10⁻⁹` a `10⁻¹¹`.

**Reservas que deben registrarse:**
- `below36` y `holes36` son **condicionales** a `Margin (9/25) (33776/10⁶)`, que es una pregunta abierta.
- La existencia de las palabras, la parada, el redondeo y Mertens quedan en prosa o en premisas.
- No procede promover ninguna cota incondicional sobre `limsup ε`.
- La compilación, los axiomas y las versiones son competencia del orquestador.

**Primer paso siguiente:** el ensayo 4, que discrimina directamente entre la viabilidad de `Margin` y el bloqueo. Antes, como control barato, el ensayo 1.

## 8. Versiones para el contraste

El informe de autor B-198 cita la copia `c75bd2…` con versiones **38/6/64**. Según el registro del catálogo, esa versión corresponde al estado posterior a integrar otra evaluación, mientras que la reserva, y por tanto el checkout `c75bd2`, tenía **37/6/64**.

Es una discrepancia de cita, sin efecto matemático. Las fórmulas leídas son las de las huellas indicadas en el §0. Mi lectura se hizo sobre la base `9969c333…` con versiones 40/6/68.
