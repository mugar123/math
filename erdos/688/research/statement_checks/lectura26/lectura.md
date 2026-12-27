# Informe de lectura ciega B-219 · Erdős 688

**Alcance.** Primera fase: reconstrucción del sentido matemático *únicamente* a partir del extracto de tipos (huella `822c6565…0a0245`), sin acceso a las demostraciones ni a los documentos del argumento. No he ejecutado nada ni modificado nada; los controles de compilación, SHA y versiones (56/8/92, base `47094141`, copia `b2a8b240`) corresponden al orquestador. Todo lo que sigue es lectura de firmas y, cuando lo digo explícitamente, verificación aritmética a mano de las constantes numéricas que aparecen en los enunciados. No afirmo nada sobre si las pruebas existen o son correctas.

## 1. El objeto central y su dirección

`Erdos688Prop n ε` dice: **existe** una función `a : ℕ → ℕ` tal que **para todo** `m` con `1 ≤ m ≤ n` **existe** un primo `p` con `n^ε < p`, `p ≤ n` y `a p ≡ m [MOD p]`. El orden de cuantificadores es el correcto para el problema: una sola clase por primo elegida de antemano (la función `a` es global y no depende de `m`), cobertura de todo `[1,n]`, primos en la banda `(n^ε, n]` con desigualdad **estricta** por abajo y no estricta por arriba. No se exige `a p < p`, lo cual es inocuo porque solo interviene módulo `p`.

`epsilonFunction n := sSup {ε | Erdos688Prop n ε}`. Dos casos extremos que los tipos permiten detectar:

- `n = 0`: la condición sobre `m` es vacía, luego el conjunto es todo ℝ, no está acotado y `sSup` devuelve el valor basura `0`.
- `n = 1`: no hay primo con `1 < p ≤ 1`, el conjunto es vacío y `sSup ∅ = 0`.

En ambos casos `epsilonFunction` vale 0 por convención de Lean, no por un supremo genuino. Como todas las conclusiones finales son `limsup … atTop`, esto es irrelevante para el resultado, pero sí lo sería para cualquier enunciado puntual. Para `n ≥ 2` el conjunto es decreciente hacia abajo (si `ε' ≤ ε`, la banda crece), de modo que es un rayo y el supremo es el umbral esperado; esta monotonía es necesaria para pasar de «¬`Erdos688Prop n c`» a «`epsilonFunction n ≤ c`» y **no aparece como lema en el extracto**.

La dirección del trabajo es **negativa**: todas las conclusiones terminales acotan `limsup epsilonFunction` por arriba. El valor de referencia es `exp(-1) ≈ 0.367879`, y `cut ρ = exp(-1-ρ)` baja de él cuando `ρ > 0`.

## 2. Vocabulario combinatorio y sus trampas de lectura

`interval n = {1,…,n}`. `degree S a m` = número de `p ∈ S` con `a p ≡ m (mod p)`. Obsérvese que `S : Finset ℕ` **no** exige primalidad: con `p = 1` la condición es siempre cierta y con `p = 0` se reduce a `a 0 = m`. Los lemas genéricos que no piden `p.Prime` ni `0 < p` admiten esos elementos.

`lost n P a = ∑_{m=1}^n (degree P a m - 1)` usa **resta natural truncada**: es `∑ max(deg-1,0)`, el exceso de incidencias, sin crédito negativo por los huecos. Lo mismo vale para `charge`, que se castea a ℝ *después* de truncar: `charge = max(deg-1,0)`, no `deg-1`. Es la lectura correcta para que `defect_le` case con `local_bound`, pero el nombre invita al error contrario.

`nominal n P = ∑_{p∈P} ⌈n/p⌉` (división natural; con `p=0` daría 0). Es la cota superior del total de incidencias. La identidad implícita en todo el módulo es `∑_m deg = (n - #missing) + lost`.

`together n S T a = ∑_m (deg_S·deg_T - deg_{S∩T})` cuenta pares ordenados `(p,q)`, `p∈S`, `q∈T`, `p≠q`, que coinciden en un mismo `m`; aquí la resta sí es real. `weight S = ∑ 1/p`, `diag S = ∑ 1/p²`, `center n P = n(weight² - diag)` es el valor medio de `together n P P` en el modelo aleatorio. Verificado simbólicamente: `pair_sum` es exactamente la expansión `∑ (d_X-d_Y)² - (d_X+d_Y) = together(X,X)+together(Y,Y)-2together(X,Y)`, y la hipótesis `Disjoint X Y` es imprescindible (si no, `deg_{X∩Y} ≠ 0`).

`occupied A a x` = indicador de que `x` ya está cubierto por `A`; `fee n A T a = ∑_x occupied_A(x)·deg_T(x)` es la cantidad de incidencias de `T` desperdiciadas sobre lo ya cubierto.

`gap`/`reward`: con `S = x+y`, `gap = min(S, 1+(x-y)²/S)` y `reward = max(4xy/S - 1, 0)`. He comprobado la identidad `gap + reward = S` (`gap_eq`) y los casos extremos: `S = 0` da `0/0 = 0` en Lean, luego `gap 0 0 = 0` como afirma `gap_zero`; `gap ≥ 1` cuando `S ≥ 1`. La función es un sustituto cuadráticamente manejable del indicador «ocupado», lo que hace coherente `fee_le_defect` (con `Disjoint X Y`, para que `d_{X∪Y} = d_X + d_Y`).

## 3. Optimalidad local: dos nociones opuestas

`Best n P g a` exige `a p < p` y que `a p` **maximice** `gain n g p ·`. `Cheapest n A T a` exige que `a p` **minimice** `gain n (occupied A a) p ·`. Son optimizaciones de signo contrario sobre perfiles distintos; el alias de nombres («mejor» / «más barato») es legítimo pero hay que no confundirlos.

Puntos delicados que los tipos dejan ver:

- `Cheapest` no pide `Disjoint A T`. Si se solapan, `occupied A a` depende de los `a p` que se están optimizando y la condición deja de ser una minimización coordenada a coordenada; en los usos reales la disyunción la da `separate_top`, pero no está en la definición.
- `Barrier n A T d := ∀ a, Cheapest → d ≤ fee`. Si `T` contuviera `0`, `a p < p` sería insatisfacible y `Barrier` sería **vacuamente cierto para cualquier `d`**, incluso absurdo. Las bandas solo contienen primos, así que el riesgo es de reutilización, no del resultado.
- El salto de `Barrier` (solo sobre `a` baratas) a una cota válida para **toda** `a` —necesario en `first_to_margin`— depende de que `fee = ∑_{p∈T} gain(occupied A a) p (a p)` se minimice coordenada a coordenada con `occupied A a` fijo, lo que exige `Disjoint A T` y existencia de extensión barata. Es correcto en el contexto, pero **no es visible en el tipo de `Barrier`**.
- `Waste n P d := ∀ a, d ≤ lost n P a` sí es universal sin hipótesis de optimalidad: es la afirmación fuerte.
- `extend` y `ceiling_iff` cierran este hueco del lado del `value`: con `0 < p` en `T` y disyunción, `Ceiling d` equivale a `∀ a, value ≤ d`. La hipótesis `0 < p` es exactamente la que impide la vacuidad.

## 4. Bandas, límites y el papel de `v ≤ 1/2`

`band n u v` = primos en `(n^u, n^v]` (los pisos dan la desigualdad estricta correcta por abajo). `Span u a v` fija `0 < u < a < v ≤ 1/2`. `Balanced u j z v` añade `ratio u j z = 1` y `ratio u z v = 1`: con `L := log(j/u)` se obtiene `log(z/j) = L`, `log(v/z) = log(z/u) = 2L`, `log(v/u) = 4L`, y `target u z v = 4L²= log(v/u)²/4`.

La cota `v ≤ 1/2` es la que hace `edge → 0` y la que anula los términos `card²/n` de `toll`: con `z < v ≤ 1/2` se tiene `n^{z+v} < n`, pero en el caso límite `v = z = 1/2` haría falta el ahorro logarítmico de `π(n^{1/2})² ≈ n/log²n`. Es un borde ajustado que merece comprobación en las pruebas. Las condiciones `ratio = 1` son exactamente lo que anula `(weight T - weight A)²` en `low_limit`: sin ellas `low` no converge a `target`.

Las conclusiones del bloque son límites: `mass → target`, `edge → 0`, `low → target`, `high → target` (todos con `Tendsto … atTop`, sin uniformidad en los parámetros, que están fijos). `lower_estimate` y `upper_estimate` son desigualdades **para toda `a`** con `1 ≤ n`, no asintóticas.

## 5. Declaraciones terminales y qué dicen exactamente

- `Margin u j z v ρ`: `∀ w < ρ, ∀ᶠ n, Ceiling …(n(target - w))`. El orden es `∀w` → `∀ᶠ n` → `∀ a` (la cuantificación sobre `a` está **dentro** del enunciado puntual, que es el orden fuerte y deseable). El umbral en `n` puede depender de `w`: es un `liminf`, no una cota uniforme.
- `margin_to_loss`: `Margin ρ ⇒ LossMargin u v (2ρ/5)`; `loss_to_margin`: `LossMargin ρ ⇒ Margin (ρ/3)`; `positive_iff` es la equivalencia cualitativa. Las constantes 2/5 y 1/3 son compatibles entre sí (la composición contrae).
- `loss_holes`: si `c ≤ u` y `h < 1 + ρ - log(1/c)`, entonces eventualmente **toda** `a` deja más de `n·h` enteros sin cubrir con primos de `(n^c, n]`. Es coherente con la identidad `#missing ≥ n - nominal + lost` y con Mertens (`∑_{n^c<p≤n} 1/p → log(1/c)`); solo tiene contenido si `c > cut ρ`.
- `loss_exclude`: con `cut ρ < c ≤ u`, eventualmente `¬ Erdos688Prop n c`. La banda `band n c 1 = (n^c, n]` coincide exactamente con la del enunciado del problema.
- `loss_upper` / `upper_limit` / `below_baseline`: `limsup epsilonFunction ≤ cut ρ`, `≤ cut(2ρ/5)`, y `< exp(-1)` bajo `exp(-1) ≤ u` y `ρ > 0`. En `loss_upper` y `loss_holes` el parámetro `z` solo interviene a través de `Span u z v`; es un parámetro **redundante** (bastaría `0 < u < v ≤ 1/2`), signo típico de un enunciado heredado sin depurar.
- `attained`, `total_coeff`, `best`: la familia `Rule c p q` admite `(5/2, 3/2, 1/2)` y, recíprocamente, toda regla válida cumple `c ≥ 5/2` y `p+q ≥ 2`. Es un resultado de **optimalidad del esquema**, no del problema.
- Barreras numéricas. He verificado a mano, con aritmética decimal, las constantes:
 - `span_cap`: con `u ≥ 0.36`, `target ≤ (log(0.5/0.36)/2)² ≈ 0.026979 < 0.0275`. Correcto, holgura ≈ 5·10⁻⁴.
 - `cut_above36`: `2ρ/5 < 0.011` da `cut > e^{-1.011} ≈ 0.364179 > 0.3638`. Correcto.
 - `width`: de `cut(2ρ/5) < u`, `u ≤ v·e^{-D}` con `v ≤ 1/2` y `2ρ/5 ≤ D²/10` sale `D - D²/10 < 1 - log 2 = 0.3068528`. En `D = 0.3169` el lado izquierdo vale `0.3068574 > 0.3068528`: la afirmación es cierta **por 5·10⁻⁶**. Constante casi óptima.
 - `exp_floor`: `e^{-1-0.3169²/10} = e^{-1.010042561} ≈ 0.3642035 > 0.3642`. Cierto **por ≈ 3.5·10⁻⁷**.
 Ambas son numéricamente extremas: exigen aritmética exacta o intervalos certificados, y cualquier reajuste de `width` propaga directamente a `exp_floor`.
- `cut_floor`: `3642/10000 < cut(2ρ/5)` sin la hipótesis `9/25 ≤ u`. **Subsume a `cut_above36`** (0.3642 > 0.3638) con menos hipótesis: hay redundancia entre `HarmonyRange` y `HarmonyBarrier`.
- `loss_cap`, `reach`, `ratio_floor`, `loss_floor`: cadena independiente vía `greedy_bound`. Verifiqué la coherencia: `rate(band u v) → u/v`, `nominal/n → log(v/u)`, luego `ρ ≤ log(v/u)+u/v-1`; de ahí `t·e^{-t} ≤ cut ρ` con `t=u/v`; con `v ≤ 1/2` y `cut ρ < u` sale `e^{-t} < 1/2`, es decir `t > log 2`, y por monotonía de `t e^{-t}` en `(0,1)`, `cut ρ > log 2/2 ≈ 0.34657`. Todo encaja.

**Lectura global.** El programa es condicional: *si* existe `ρ > 0` con `Margin` (equivalentemente `LossMargin`), entonces el exponente límite baja estrictamente de `e^{-1}`; y simultáneamente el propio método no puede bajar de ≈ 0.3642. La ventana total de mejora alcanzable es `[0.3642, 0.36788]`, menos de 0.0037.

## 6. Lo que **no** se deduce de los tipos

1. **No hay ninguna declaración que afirme `∃ ρ > 0, Margin …` o `LossMargin …`.** Sin eso, `below_baseline`, `upper_limit` y `cut_floor` son implicaciones vacías de contenido incondicional. `example_span` solo exhibe una configuración `Balanced` admisible (comprobado: `0.37·1.05⁴ = 0.44974 ≤ 1/2` y `e^{-1} ≤ 0.37`), no un margen.
2. No se ve qué insumos analíticos (Mertens, Chebyshev, teorema de los números primos) se usan ni si están probados o axiomatizados; `mass_limit`, `edge_limit` y `greedy_bound` los requieren.
3. No se puede juzgar `first_to_margin` (requiere el argumento «barato ⇒ cota para toda `a`», invisible en los tipos), ni el factor `1/3` de `loss_to_margin`, ni la desigualdad `remainder ≤ toll` latente en `defect_round`.
4. Definiciones sin uso aparente en el extracto —`hit`, `off`, `center`, `distSq`, `extra`, `scale`, `factor`, `FirstBands.cut` si es distinta de la usada— sugieren o bien código muerto o bien **truncamiento del extracto**. Conviene confirmar que no se omitieron declaraciones terminales.
5. La monotonía en `ε` de `Erdos688Prop`, necesaria para `loss_upper`, no figura.
6. Nada acota `limsup` por abajo ni construye recubrimientos: no hay lado positivo del problema.

## 7. Primer paso siguiente

Antes de leer las pruebas, pediría al orquestador: (a) confirmación de que el extracto no omite declaraciones; (b) localización del lema que convierte `Barrier` (sobre `Cheapest`) en cota universal y de la disyunción usada; (c) el fichero donde se demuestra —si existe— algún `Margin` con `ρ > 0`. En la segunda fase me centraría en `first_to_margin`, `low_limit` (caso `v = 1/2`) y en la certificación de `width`/`exp_floor`.
