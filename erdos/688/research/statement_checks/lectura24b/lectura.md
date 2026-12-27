# Informe B‑198 · Lectura ciega de tipos (fase 1)

**Alcance.** Única fuente leída: el extracto `research/statement_checks/lectura24b/tipos.txt` con huella `d1fb1b2c…b75646d96c1b69499fd8f76211d034`, en la copia `be2f27f4…` sobre base `9969c333…`, versiones 40/6/68. No dispongo de las demostraciones ni del resto del repositorio, no he ejecutado nada y no verifico compilación (eso corresponde al orquestador). Todo lo aritmético que sigue es cálculo a mano sobre las fórmulas del extracto. Lectura completa del extracto, parcial del argumento por diseño de la fase.

## 1. Qué dice la cadena en conjunto

`Erdos688Prop n ε` afirma: **existe** una asignación `a : ℕ → ℕ` tal que **para todo** `m` con `1 ≤ m ≤ n` **existe** un primo `p` con `n^ε < p ≤ n` y `a p ≡ m (mod p)`. El orden de cuantificadores es el correcto para el problema 688 (una clase por primo fijada antes de recorrer los `m`), y `a` está definida sobre todo ℕ aunque solo importa en primos del rango. `epsilonFunction n = sSup {ε | Erdos688Prop n ε}`.

La conclusión final del conjunto es un **límite superior condicional**: `upper_limit` da `limsup epsilonFunction ≤ targetCut ρ = exp(−1 − 25ρ/39)` bajo `Margin u ρ`, `u < 1` y `targetCut ρ < u`. `below36` la instancia en `limsup < 0.35999999` y `limsup < 9/25`, y `holes36` en «quedan más de `34·10⁻⁹·n` enteros sin cubrir». Las tres dependen de la hipótesis `Margin (9/25) (33776/10⁶)`, **que ninguna declaración del extracto demuestra**. `from_outputs` solo convierte datos ya construidos en `Tested`; no hay ningún teorema que produzca `Tested` o `Margin` sin suponerlos.

Observación interpretativa importante: con `ρ ≤ 0` la cota resultante sería `exp(−1) ≈ 0.367879`, que es exactamente la cota clásica por conteo (`∑_{n^c<p≤n} 1/p = log(1/c) + o(1) ≥ 1`). Por tanto **todo el aparato `Price`/`Recover` existe para ganar el término `25ρ/39` sobre esa cota trivial**, es decir, para probar que *toda* asignación desperdicia una proporción positiva de incidencias. `ρ = 0.033776` corresponde a una pérdida garantizada del `2.1651 %` de `n`.

## 2. Declaraciones finales por módulo: hipótesis y cuantificadores exactos

- **WindowBound/Energy/BandLoss/Bands.** `interval n = {1,…,n}`. `degree P a m` cuenta primos de `P` cuya clase acierta a `m`. `lost n P a = ∑_m (degree − 1)` con **resta truncada en ℕ**: los huecos (`degree = 0`) aportan 0, no −1; `lost` mide exceso, nunca déficit. `missing` es el conjunto de huecos. `band n u v` son los primos en `(⌊n^u⌋, ⌊n^v⌋]`; como `p > ⌊n^u⌋` equivale a `p > n^u` para `p` entero, `band n c 1` coincide **exactamente** con el conjunto de primos admisibles de `Erdos688Prop n c` (con `⌊n^1⌋ = n`). No hay desfase de extremos aquí. `nominal` no aparece en ninguna declaración.

- **PriceWeights/PricePoint/PriceSquare/PriceBound.** `rise b = 1 − 1/b` con un bulto `+1/300` solo en `b = 3`; `slope d = 1/(2d)` para `d ∈ {2,3}`, `1/(2(d−1)) − 1/(d−1)³` para `d ≥ 4`, y `0` para `d < 2`. El núcleo es `point`: **para todos** `d, b, c : ℕ` con `c ≤ d` y `c ≤ b`, se tiene `(b−1) − (39/25)(d−1) ≤ lead + change + pairDiff/2`. Las hipótesis `c ≤ d`, `c ≤ b` son precisamente las que garantizan `shared ≤ degree` por ambos lados (`shared_left`, `shared_right`), así que la instanciación posterior es legítima. `slack_square`, `offset_nonneg`, `square_two`, `square_five` son el desglose por casos de `slack_late`; `slack_early` cubre `2 ≤ d ≤ 3`, `slack_zero`/`slack_one` los casos `d ∈ {0,1}`.

- **PriceSites/PriceCRT.** Identidades de doble suma: `pair_diff_sum` reescribe `∑_{p,q} (offBoth − off)` como `pairDiff(deg a, deg b, shared)`; `pair_diff_row` acota la contribución de cada par ordenado `p ≠ q` por 2 sobre `x ∈ [1,n]` (dos clases mod `pq`, cada conteo a distancia ≤1 de `n/pq`: la constante 2 es holgada, bastaría 1); `pair_diff_bound` suma a `2·|P|(|P|−1)`, consistente con el `pairDiff/2` de `point`.

- **PricePenalty.** `motion_eq` y `lead_eq` conectan las cantidades combinatorias (`fee`, `tariff`) con los símbolos abstractos `change` y `lead`. `lead_eq` no pide primalidad ni nada: es identidad algebraica.

- **PriceQuery.** `probe_bound` necesita `∀ p ∈ P, p.Prime`, `weight P ≤ 1`, `0 ≤ e` y `Queries … e`, y concluye `probe ≤ bill + 2e` para **todo** `b`. Detalle fino: `Queries` cuantifica `∀ z < p`, mientras que la aplicación usa `z = b p`, que puede ser `≥ p`; la definición solo depende de `z % p`, así que basta `p > 0`, para lo que sirve `hp`. El factor `2e·p⁻¹` sumado sobre `P` se absorbe con `weight P ≤ 1`. Coherente.

- **PriceMean/PriceStop.** `vertex_bound` (solo `hp`): `lost(b) − (39/25)·lost(a) ≤ target(a) − bill(a,b) + shiftCost(a,b) + |P|(|P|−1)`, válido para **todos** `a, b`. `stopped_mean` (con `hp`, `weight P ≤ 1`, `0 ≤ e`, `Sample n P a T e`, `Stopped n P T B e`): `cost n P B ≤ (39/25)·lost n P a + 4e + |P|(|P|−1)`. Es el enunciado de «punto estacionario a factor 39/25 del óptimo».

- **PriceFactor/PriceFamily.** `recover_price` extrae un índice minimizante de `B.ids` con `lost ≤ cost`; `dictionary` y `select_all` lo hacen uniforme en una familia indexada por un tipo `ι` arbitrario. En `dictionary` el orden es `∀ a, ∃ i`: el índice puede depender de `a`.

- **PriceLimit/PriceTarget.** `Tested n u w` es una existencial sobre `P, e, ι, T, B` con cinco condiciones, la última `∀ i, n·w + 4e + |P|(|P|−1) ≤ cost n P (B i)`. `tested_loss` (con `1 ≤ n`, `c ≤ u`) concluye `n·(25w/39) ≤ lost n (band n c 1) a` para **todo** `a`. `Margin u ρ := ∀ w < ρ, ∀ᶠ n, Tested n u w`; nótese que el `∀ᶠ n` es por cada `w`, sin uniformidad. `holes_eventually` exige `u < 1`, `0 < c`, `c ≤ u`, `h < 1 + 25ρ/39 − log(1/c)` y concluye `∀ᶠ n, ∀ a, n·h < |missing n (band n c 1) a|` (el `∀ a` está **dentro** del eventually: la cota es uniforme en `a` para `n` grande).

## 3. Coherencia aritmética interna y puntos de igualdad

Verifiqué a mano las identidades numéricas que los tipos permiten comprobar sin pruebas: `rise_cost` en `b = 0,1,3`; `rise_next` con `chip`; la monotonía `rise 2 = 1/2 ≤ rise 3 = 0.67033 ≤ rise 4 = 0.75`; `slope_mul` (igualdad en `d = 2,3`); `twice_step` (igualdad exacta en `d = 2`); la equivalencia algebraica entre `slack_expand` y `slack_square`, que exige `tilt d = d/(d−1)²`, válida solo en la rama `d ≥ 4` — por eso `slack_square` pide `4 ≤ d` y `slack_expand` solo `2 ≤ d`: consistente.

Puntos de tensión máxima (relevantes como «situaciones extremas»):

- `offset d = 1/(d−1) + 3(d−1)/50 − 1/2` se anula **exactamente** en `d = 6` y es `−1/100` en `d = 5`. El mínimo continuo de esa expresión es `2√0.06 − 0.5 ≈ −0.0101`: la positividad se salva solo por integralidad de `d`, y el caso `d = 5` se rescata con `square_five` (`1/16`, igualdad en `b = 4`) y `square_two` (igualdad en `d = 5`).
- Como `squarePart d b = 0` cuando `b = d − 2`, en `d = 6, b = 4, c = 0` resulta `slack = offset 6 = 0`: **la desigualdad `point` es exactamente tangente ahí**. El coeficiente `3/50 = 39/25 − 3/2` está ajustado a ese punto; cualquier reducción del factor `39/25` rompe el caso `d = 6, b = 4` y, con poco más, el `d = 5`. Es decir, `39/25` no es un número redondo elegido con holgura sino el umbral del esquema.
- Los dos certificados numéricos finales son igualmente finos: `targetCut(33776/10⁶) = 0.36·exp(−3.4519·10⁻⁸) ≈ 0.359999987573`, frente al `0.35999999` de `cut_lt`: margen ≈ `2.4·10⁻⁹`. Y `1 + 25ρ/39 − log(25/9) ≈ 3.4519·10⁻⁸` frente a `34·10⁻⁹` de `spare`: margen ≈ `1.5·10⁻⁹`. Ambas son verdaderas, pero cualquier cambio en la séptima cifra de `ρ` las invalida.

## 4. Degeneraciones y casos frontera

- `epsilonFunction 0 = 0` y `epsilonFunction 1 = 0` por la convención `sSup` de Lean (conjunto vacío en `n = 1`, no acotado en `n = 0`). Irrelevante para `limsup atTop`, pero impide leer `epsilonFunction` como «el ínfimo de exponentes imposibles» para `n` pequeño.
- `Blend.total` fuerza `ids ≠ ∅` (suma vacía ≠ 1), lo que hace legítimo `recover_price`; `Tested` fuerza `ι` no vacío porque `∀ a, ∃ i` se aplica a `a = 0`.
- `P = ∅` satisface `weight ≤ 1`, da `cost = 0` y hace `Tested n u w` **trivialmente cierto para todo `w ≤ 0`**; por tanto `Margin u ρ` con `ρ ≤ 0` es trivial y la cadena degenera en la cota clásica `exp(−1)`. Todo el contenido está en `w ∈ (0, ρ)`.
- Restricción derivada no explícita: como `cost ≤ max_i lost ≤ n·weight P + |P| ≤ n + |P|`, la condición `|P|(|P|−1) ≤ cost` de `Tested` obliga a `|P| = O(√n)`. Con `u = 9/25` eso excluye usar toda la banda (que tiene `≈ n/log n` primos y peso `log(25/9) ≈ 1.0217 > 1`): `P` debe concentrarse cerca del extremo inferior, con `|P| ≈ n^{0.36+o(1)}` para alcanzar peso 1. Es coherente, pero es una condición fuerte que la fase de construcción tendrá que respetar.
- El término de error `4e` no está acotado respecto de `n` en ningún sitio; la arquitectura lo absorbe porque `Tested` pide `n·w + 4e + |P|(|P|−1) ≤ cost`. Es un diseño robusto: `tested_loss` sale limpio de `e`. La contrapartida es que `e` grande hace `Tested` inalcanzable.

## 5. Hipótesis insuficientes, alias y truncamientos

- **Resta ℕ truncada** en `lost`, `charge`, `point` (`↑(b−1)`, `↑(d−1)`) y `missing`. Es sistemática y coherente entre módulos (`lost_sum` la respeta), pero significa que `lost` **no** es `∑ deg − n`: la relación correcta es `missing = n − ∑ deg + lost`. Un lector que confunda ambas sobrestimaría el resultado.
- `Blend.positive` enuncia `0 ≤ mass`, no positividad estricta: nombre engañoso, contenido correcto.
- Colisión de nombres `Blend.total` (campo) con `Recover.total` (función) y `Erdos688.Price.total`… no existe esta última, pero `RecoverStop.total` se usa cualificada en varios enunciados y sin cualificar en otros contextos; conviene confirmar en fase 2 que no hay captura de nombre.
- `Batch.mass` no tiene signo en la estructura: la no negatividad solo la impone `Sample`. Los lemas que no suponen `Sample` (`probe_mean`, `estimated_sum`, `direction`) manejan sumas con signo; correcto, pero cualquier lectura «probabilística» de `T` requiere `Sample`.
- Definidos y aparentemente **no usados** en ninguna declaración: `nominal`, `charge`, `weight`… (`weight` sí se usa), `diag`, `together`, `off` (usado solo en `pair_diff_sum`/`row`), `interval` en `lost` se reescribe literalmente. `diag`, `together`, `charge` y `nominal` son candidatos a resto de una vía anterior o a truncamiento del extracto.
- `holes_eventually` pide `u < 1` sin que el enunciado lo use de forma visible (el conteo es sobre `band n c 1`); probablemente se necesita para que `Tested` no sea vacuo, pero desde los tipos es una hipótesis inexplicada —solo restringe, no debilita la corrección.
- `Stopped` cuantifica sobre **todas** las funciones `y : ℕ → ℕ`, no solo sobre asignaciones admisibles. Como aparece siempre en posición de hipótesis, hace los teoremas más débiles y la construcción futura más cara.

## 6. Lo que no se deduce solo de los tipos

1. Que `Margin (9/25) (33776/10⁶)` sea cierta, ni siquiera que `Tested n u w` sea satisfacible con `w > 0`. Si no lo fuera, `below36` y `holes36` serían vacuos. Este es el hueco central.
2. Que exista, para cada `a`, un `T` con `Sample` y `e` pequeño: `Sample` exige `T.mass j x > 0 ⇒ degree ≥ 2 ∧ rest = degree − 2`, es decir, un muestreo exacto por pares de primos acertantes, más la captura de `∑ base` con error `e`. Nada en los tipos garantiza su existencia.
3. La corrección de las pruebas de `point`, `probe_bound`, `vertex_bound` y `direction_bound`; en particular el manejo de `z = b p ≥ p` y la aplicación de `pair_diff_row` a pares con `p = q`.
4. Que `39/25` sea óptimo (mi cálculo sugiere tangencia en `d = 6, b = 4`, pero eso es análisis mío, no contenido del extracto).
5. Cualquier cota **inferior** para `epsilonFunction`: el extracto no afirma que exista recubrimiento para ningún `ε`.

## 7. Dictamen provisional y primer paso

Los tipos son internamente coherentes, los cuantificadores están en el orden correcto, las truncaciones en ℕ son uniformes y no detecto ninguna hipótesis ausente que haga falsa una declaración tal como está escrita. La reserva principal es de **alcance, no de corrección**: la totalidad del resultado numérico cuelga de `Margin`, hipótesis no establecida aquí, y el presupuesto de error `|P|(|P|−1)` impone `|P| = O(√n)`.

Primer paso siguiente para la fase 2: leer las pruebas de `point`/`slack_late` comprobando el caso `d = 6, b = 4, c = 0` (igualdad) y `d = 5, b = 2`, y después la construcción que debería producir `Tested` con `w > 0`, verificando el tamaño real de `|P|` y de `e`.
