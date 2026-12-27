# Dictamen B-210 · Fase 1 (lectura ciega de tipos) · Erdős 688

**Alcance.** Solo dispuse del extracto de tipos con huella `25d18c…9a62d` (copia `9f0979b2…`, base `13b62824…`, versiones 49/7/80). No he visto demostraciones, ni `STATE`, ni el diario, ni he ejecutado nada; no hay compilación ni verificación Lean por mi parte. Lo que sigue es reconstrucción semántica, análisis de cuantificadores y búsqueda de puntos frágiles a partir de firmas. Las comprobaciones aritméticas que menciono son manuales y simbólicas, no certificadas.

## 1. Diccionario reconstruido

- `interval n = {1,…,n}` (vacío si `n = 0`).
- `degree S a m` = número de `p ∈ S` con `a p ≡ m (mod p)`. La función `a : ℕ → ℕ` codifica exactamente **una clase por primo**: la restricción está en el tipo, no en una hipótesis, lo cual es correcto y robusto.
- `lost n P a = ∑_{m=1}^{n} (degree − 1)` con **resta truncada en ℕ**. Luego `lost` es el *exceso de incidencias* `∑ max(deg−1,0)`: ignora los puntos no cubiertos. No es un déficit ni una medida de fallo de cobertura.
- `missing` = conjunto de `m ∈ [1,n]` con grado 0 (huecos).
- `nominal n P = ∑_{p∈P} ⌈n/p⌉` (división natural; `P.toList` no repite elementos). No aparece en ninguna declaración listada.
- `band n u v` = primos en `(⌊n^u⌋, ⌊n^v⌋]`, que para `p` entero coincide con los primos en `(n^u, n^v]`. Vacío si `u ≥ v`, y también para `n = 1`.
- `Erdos688Prop n ε`: **∃** asignación `a`, **∀** `m` con `1 ≤ m ≤ n`, **∃** primo `p` con `n^ε < p ≤ n` y `a p ≡ m (mod p)`. El orden ∃a∀m∃p es el fuerte correcto (una asignación uniforme sirve para todos los `m`).
- `epsilonFunction n = sSup {ε : Erdos688Prop n ε}`.
- `charge S a m = ((deg − 1 : ℕ) : ℝ)`: cast de la resta truncada, **no** `(deg:ℝ) − 1`. Siempre ≥ 0.
- `weight S = ∑ 1/p`, `diag S = ∑ 1/p²`.
- `together n S T a = ∑_{m≤n} (deg_S·deg_T − deg_{S∩T})` = número de pares ordenados `(p,q)`, `p∈S`, `q∈T`, `p≠q`, con un acierto común en `[1,n]`.
- `occupied A a x` = indicador de «x ya cubierto por A»; `fee n A T a = ∑_{x≤n} occupied_A(x)·deg_T(x)` = incidencias de `T` sobre puntos ya ocupados por `A` («coste de primera colisión»).
- `extra A T a x = charge(A∪T,x) − charge(A,x)` ≥ 0, entera.
- `toll n A T r = n(w_T − r·w_A)² + (|T| + r|A|)²`: término principal de Mertens más error de redondeo CRT.
- `gain n g p z` = coste de la clase `z` para `p` contra el peso `g`; `Cheapest n A T a` = cada `p ∈ T` usa `a p < p` que **minimiza individualmente** `gain` contra `occupied A a`. No hay interacción entre primos de `T`: es minimización voraz independiente, con `A` congelado.
- `Barrier n A T d` = cota inferior `d` para `fee` sobre configuraciones *cheapest*; `Waste n P d` = cota inferior `d` para `lost` sobre **toda** `a`.
- `Span u a v` = `0 < u < a < v ≤ 1/2`; `ratio u a v = log(v/a)/log(a/u)` (el cociente exacto de masas de Mertens entre las dos bandas).
- `factor r` = `r²+r+1` / `3` / `r+1` según `r ≤ 1`, `r ≤ 2`, `r > 2`; `scale r = min(1,r²)/factor r`.
- `FirstMargin u a v ρ`: **∀ w < ρ, ∀ᶠ n**, `Barrier n (band u a) (band a v) (n·w)`. `LossMargin u v ρ`: ídem con `Waste n (band u v) (n·w)`.
- `cut ρ = e^{−1−ρ}`.

## 2. Qué dicen exactamente las conclusiones finales

- **FirstSite/FirstIdentity/FirstRound**: identidades y desigualdades puntuales y sumadas. `balance` es una **identidad exacta** (requiere `Disjoint A T`); `balance_le` la convierte en desigualdad con `toll` bajo `r ≥ 0` y primalidad de todos los elementos de `A` y `T` (no se exige `p ≤ n` ni pertenencia a bandas).
- **FirstBound**: `sharp_loss`: para `r ≥ 2`, `A`,`T` disjuntos de primos, `lost(A∪T) ≤ (r+1)·fee + toll/2`, para **toda** `a`.
- **FirstChoice/FirstFinite**: `barrier_waste` transfiere una cota voraz sobre `fee` a una cota universal sobre `lost(A∪T)`; `compare_barrier` hace el camino inverso con pérdida `min(1,r²)/factor r`.
- **FirstLimit**: `positive_iff`: bajo `Span`, existe margen de primera colisión positivo **si y solo si** existe margen de pérdida positivo. Es una equivalencia *cualitativa* (positividad), no una igualdad de constantes.
- **FirstBands**: `holes_eventually`: bajo `Span u z v`, `0 < c ≤ u`, `FirstMargin … ρ` y `h < 1 + ρ − log(1/c)`, se tiene **∀ᶠ n, ∀ a**, `#missing(band(c,1)) > h·n`. La uniformidad en `a` está dentro del «eventualmente», que es la forma fuerte y correcta. `exclude_eventually`: si `cut ρ < c ≤ u`, entonces ∀ᶠ n, `¬Erdos688Prop n c`. `upper_limit`: si `cut ρ < u`, `limsup ε(n) ≤ cut ρ`. `below_baseline`: con `e^{−1} ≤ u` y `ρ > 0`, `limsup ε(n) < e^{−1}`.
- **FirstTarget**: `below36` y `holes36` instancian `ρ = 21651248/10⁹` y `u ≥ 9/25`, concluyendo `limsup ε(n) < 0{,}3599999999` y `limsup ε(n) < 9/25`, y `#missing(band(9/25,1)) > (4·10^{−10})·n` eventual y uniformemente en `a`.

**Todo el bloque final es condicional**: `FirstMargin u z v ρ` es hipótesis, no teorema, en este extracto. No hay ninguna declaración que la establezca para valores concretos de `u, z, v`.

## 3. Coherencia interna que sí pude comprobar a mano

- `point_balance` es correcta en los dos casos `d ≥ 1` (con `g = d−1`, `f = t`) y `d = 0` (con `g = 0`, `f = (t−1)⁺`); la verifiqué expandiendo ambos miembros. El término `2(r+1)·[0<d]·t` es precisamente el que se agrega a `fee`.
- `integer_gap` depende esencialmente de que `f, g` sean **naturales**: es falsa para reales (p. ej. `f = 1/4`, `g = 0`). Escribiendo `f − rg = k − δg` con `k` entero y `δ = r−2 ≥ 0`, la desigualdad se reduce a `s² − s + δg ≥ 0`, que se verifica por casos.
- `small_gap` y `mid_gap` son consistentes entre sí en `r = 1` (ambas dan `g ≤ (f−g)² + f`) y `mid_gap` es ajustada en `r = 2`, `f = 3`, `g = 1`.
- La conjunción `c ≤ 2` dentro de `Rule` parece ser exactamente lo que cubre el caso `d = 0` de `rule_site`, donde `Rule` acota con `b·f` mientras la conclusión usa `b·(occupied·deg_T) = 0`. Ahí hay que comprobar en fase 2 que `c·f ≤ f² + f` para `f` natural, que es donde entra `c ≤ 2`.
- Las cadenas de constantes encajan: `low_rule` + `rule_loss` dan `r²·lost ≤ (r²+r+1)fee + toll/2`; `mid_rule` da `lost ≤ 3·fee + toll/2`; `sharp_loss` da `lost ≤ (r+1)fee + toll/2`. Son exactamente los tres tramos de `factor`, así que `compare_loss` es la unificación esperada.
- Numéricamente, `log(25/9) ≈ 1,021651247532`. Entonces `1 + ρ − log(25/9) ≈ 4,68·10^{−10}`, compatible con `spare` (`> 4·10^{−10}`), y `cut ρ = (9/25)·e^{−4,68·10^{−10}} ≈ 0,36 − 1,68·10^{−10}`, compatible con `cut_lt` (`< 0,36 − 10^{−10}`). Los dos lemas numéricos son mutuamente consistentes y **muy ajustados**: `ρ` está elegido apenas por encima de `log(25/9) − 1`. Recomiendo que el orquestador rehaga ambos con aritmética de intervalos certificada; mi cálculo es manual.

## 4. Situaciones extremas y riesgos de lectura

1. **Resta truncada.** `lost` y `charge` usan `−` en ℕ. Quien lea `lost` como «grado menos uno» sumado se equivoca en los puntos vacíos. La identidad `extra_sum` y la positividad `extra_nonneg` son correctas precisamente por el truncamiento, pero cualquier paso que necesite `∑(deg − 1)` con signo (p. ej. relacionar con `nominal` y los huecos) exige la contabilidad `n = #missing + ∑deg − lost`.
2. **`Span.top : v ≤ 1/2` no es cosmético.** `toll` contiene `(|T| + r|A|)²`; solo es `o(n)` porque las bandas tienen `O(n^{1/2}/log n)` primos. En `v = 1/2` el término es `≍ n/(log n)²`, aún `o(n)`; para `v > 1/2` `toll_limit` sería falso. Es el punto de ruptura más claro del esquema.
3. **`remainder_le` no pide disjunción** (sí primalidad y `r ≥ 0`). Es plausible por la resta de `deg_{A∩T}` en `together`, pero conviene verificar el caso `A ∩ T ≠ ∅`.
4. **`extra_le` no pide disjunción ni primalidad.** Es correcto solo si `extra` es entera también sin disjunción (lo es, por monotonía de `charge`), pero el argumento debe usar esa integralidad explícitamente.
5. **`weighted_loss` no exige `0 ≤ c`** (inocuo: con `c ≤ 0` el enunciado es trivial), mientras que `waste_barrier` sí lo exige, porque ahí `c` multiplica `d`.
6. **`Barrier` y `Waste` admiten `d` negativo.** Las cotas derivadas `(c·d − toll)/(2(r+1))` y `(min(1,r²)d − toll/2)/factor r` pueden ser negativas y entonces el enunciado es vacío. De los tipos no se deduce que en el régimen usado sean positivas; eso depende de `toll/n → 0` y de que `d ≍ ρn`.
7. **`Cheapest` es minimalidad local y condicionada.** Minimiza `gain` contra `occupied A a`, no contra la pérdida total ni contra el estado dinámico de `T`. Una lectura de `Barrier` como «cota para cualquier estrategia óptima global» sería más fuerte de lo que dice. Lo que salva el puente es `all_iff_cheapest`/`barrier_waste`: la cota sobre voraces se traslada a **todas** las `a` a través de `choose_min`.
8. **Valores basura de `sSup`.** Para `n = 0` el conjunto es todo ℝ y para `n = 1,2` es vacío; en ambos casos Lean devuelve `0`. Esto es inofensivo porque todas las conclusiones son **cotas superiores** de `limsup`. Si alguien quisiera leer `below36` como información sobre el valor real de `ε(n)` por abajo, o como que el supremo se alcanza, estaría sobreinterpretando.
9. **`FirstMargin` es un enunciado tipo liminf**: `∀ w < ρ`, no `w = ρ`. No afirma que la barrera valga exactamente `ρn`, ni da `n₀` efectivo. Tampoco es uniforme en `w`.
10. **Pérdida en el viaje de ida y vuelta.** `first_to_loss` conserva `ρ`; `loss_margin_back` lo multiplica por `scale(ratio) < 1`. `positive_iff` solo recupera la positividad. No se puede citar como «equivalencia de márgenes».
11. **Definiciones sin uso aparente**: `hit`, `off`, `center`, `nominal` y `Energy.degree` frente a `Redundancy`/`Sync` no aparecen en ninguna firma listada. Pueden ser andamiaje interno (probablemente `nominal` y `center` se usan dentro de las pruebas de `holes_eventually` y `remainder_le`), pero también podrían ser restos muertos o indicio de que el extracto está **truncado**. Conviene confirmar que la lista de declaraciones es completa por módulo.
12. **Alias**: `a p ≡ m [MOD p]` en `Erdos688Prop` y `a p % p = m % p` en `degree` son el mismo predicado; el rango `(n^ε, n]` de `Erdos688Prop` coincide con `band n ε 1` porque `⌊(n:ℝ)^1⌋₊ = n`. Esa coincidencia es la bisagra de `exclude_eventually` y hay que comprobarla en la prueba, no darla por hecha.

## 5. Conclusiones que **no** se deducen solo de los tipos

- Que exista `(u,z,v)` con `9/25 ≤ u` y `Span u z v` para el que `FirstMargin … 0{,}021651248` sea **cierto**. Sin eso, `below36` y `holes36` son implicaciones vacías. Este es el hueco principal.
- Que las cotas `remainder_le`, `low_rule`, `mid_rule`, `integer_gap` tengan constantes correctas: las firmas son consistentes, pero la aritmética fina (en particular el error CRT `n/(pq)+1` y el tratamiento de `p = q`) solo se ve en las pruebas.
- Que `cut_lt` y `spare` sean ciertas: son afirmaciones numéricas al borde de `10^{−10}`; mi verificación es manual.
- Que `limsup ε(n) < e^{−1}` sea una mejora real sobre la barrera de conteo: la lectura natural es que `log(1/c) < 1 + ρ` sustituye al umbral trivial `log(1/c) ≤ 1`, con `ρ` como ganancia sobre el primer momento. De los tipos no se deduce que `ρ > 0` sea alcanzable ni que `ε(n)` sea positiva para algún `n`.
- Nada sobre uniformidad efectiva, `n₀` explícito, ni sobre el comportamiento de `liminf ε(n)`.

## 6. Primer paso siguiente

En fase 2, con fuentes: (a) comprobar `rule_site` en el caso `d = 0` y el papel de `c ≤ 2`; (b) reconstruir `remainder_le` sin disjunción y con `A ∩ T ≠ ∅`; (c) revisar la contabilidad `#missing = n − ∑deg + lost` y el uso de `nominal` y `π(n) = o(n)` en `holes_eventually`; (d) exigir al orquestador aritmética certificada para `cut_lt` y `spare`; (e) localizar dónde se prueba `FirstMargin` y con qué `u,z,v`.

**Lectura parcial declarada:** solo tipos; sin pruebas, sin compilación, sin acceso al estado del proyecto.
