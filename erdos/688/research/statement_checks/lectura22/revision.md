# Informe de revisión, segunda fase: B-175

**Versión:** 284335a0, revisiones 23/6/36. **Fuentes contrastadas:** `AnchorTriples.lean` (8c251bd9…), `AnchorTranslation.lean` (658c5501…), `AnchorTail.lean` (668f0bd5…), el informe de formalización (aebdd052…), B-171 (aa341f9e…, solo §2–§3 y las ecuaciones (6) y (9)), y las firmas de `premisas.txt` y `tipos.txt`.

**Alcance:** es una lectura manual. No he ejecutado ni compilado nada. La compilación, los axiomas y las huellas corresponden al orquestador.

## 1. Veredicto

La primera lectura es correcta en lo esencial. Las pruebas confirman las firmas y además muestran que dos enunciados son **más generales** de lo que se supuso:

- `translation` no necesita admisibilidad de `P`.
- `menu_translation` y `sum_translations` no tienen ninguna hipótesis sobre `P`, `A`, `a` ni `M`.

No he encontrado ningún paso inválido. Las reservas son de dos tipos:

- **Identidad de símbolos externos.** No dispongo de sus definiciones (§5); la compilación la resuelve.
- **Alcance.** Las versiones Lean de (6) y (9) son finitas y sin normalizar. Las estimaciones asintóticas de B-171 (δ ≪ n^{-u}, Mertens, criba grande, (10)) no están formalizadas, y el informe del autor lo declara así.

## 2. Contraste punto por punto con la primera lectura

**`B` y `triples`.** `B_eq` prueba `B d = (d-1).choose 2` para todo `d` y `card_triples` prueba `|triples S| = B |S|`, incluido `S = ∅`. Coincide con la lectura.

**`position_unique`.** Se razona por contradicción. Aplica `Centers.one_center` con `b := y` y `m := x`. La congruencia `y % p = x % p` se obtiene encadenando `a p % p = y % p` (simétrica) con `a p % p = x % p`. Concluye `T.card ≤ 2`, lo que contradice `3 ≤ T.card`.

- Admite `x = 0` o `y = 0` y cualquier cardinal ≥ 3, como se leyó.
- El argumento CRT es plausible. Con tres primos distintos de la ventana, `(pqr)^{25} > n^{27} ≥ n^{25}`, y `0 < |x−y| ≤ n`.
- `one_center` se admite por firma; no he visto su prueba.

**`edges_card` y `edges_card_le`.** `edges_card` usa `card_biUnion` con disyunción por `position_unique`. `edges_card_le` usa solo `card_biUnion_le` y **no necesita hipótesis**.

**`edges_add_lost`.** Pliega `(List.range' 1 n).toFinset` en `Window.interval n`, pasa a `Icc 1 n` y aplica `B_add` término a término. Es aritmética de `∸` correcta: los `m` con grado 0 aportan 0.

**`translation`: el mecanismo real difiere del conjeturado.** La primera lectura suponía un ancla que podría dejar de ser mínima en `A` y una inyectividad en `x`. La prueba no usa ninguna de las dos.

1. `incident_translate` da `incident (P∩A) (translate a h) (x+h) = incident P a x ∩ A`.
2. Si `T ⊆ A`, el mínimo `p` de `incident P a x` está en `T ⊆ A`, luego sigue siendo mínimo de `S_x ∩ A`. En consecuencia `T ∈ triples (incident (P∩A) …)`.
3. Así se obtiene una **inclusión de conjuntos de ternas sin etiqueta** (`surviving_edges`). La cota pasa por `edges_card_le`, sin unicidad de posición.
4. Finalmente se aplican `degree_mono` (`P∩A ⊆ A`) y `B_mono`.

Esto resuelve la duda 4 de la lectura: no se requiere `A ⊆ P`, y tampoco admisibilidad de `P`. Si `A` contiene enteros no primos (por ejemplo `1`, que incide en todo `x`), el lado derecho solo crece. La desigualdad sigue siendo cierta, pero es más débil.

**Extremos (duda 3).** Con `1 ≤ x ≤ n∸H` y `h ≤ H`, `omega` da `1 ≤ x+h ≤ n`.

- Si `H ≥ n`, entonces `Icc 1 0 = ∅` y el lado izquierdo vale 0.
- El caso `h = H` está cubierto. `menu_translation` exige `h < H` solo por coherencia con `range H`.

**`count_success`, `menu_translation`, `sum_translations`.**

- `count_success` combina `prod_boole` y `card_filter`. Usa `T ⊆ P`, que se deduce de `incident ⊆ P`.
- `sum_translations` es `sum_comm` seguido de `sum_le_sum`.
- `M p` es un `Finset ℕ` arbitrario, sin tamaño ni restricción a `[0,p)`. Los elementos `≥ p` son inertes.

**Duda 1 (puente de primalidad).** Queda cubierta por `prime_iff_isPrime`, que se usa en `edges_round` y `edges_trim`.

**Duda 6 (error N²).** Procede de `together_round` con `S.card * T.card`. No se afina a `N(N−1)`.

**Cadena del §3 de la lectura.** Se **deduce** de `edges_round` y `edges_trim`, aunque no es un teorema enunciado:

|E_{n∸H}| ≥ n(w²−δ)/2 − lost − Hw²/2 − (3/2)N².

En concreto, `edges_round` da |E_n| ≥ n(w²−δ)/2 − lost − N²/2, y `edges_trim` resta Hw²/2 + N².

**Corrección a la lectura.** `edges_trim` no se apoya solo en `B ≤ C(·,2)`. También usa la identidad exacta `edges_cut`, que necesita **admisibilidad** a través de dos instancias de `edges_card`.

## 3. Reconstrucción independiente

Sea `D_A(x)` el número de `p ∈ A` con `a_p ≡ x (mod p)`.

**Primer momento.** Para `p > 0`, `|{x ∈ [1,L] : x ≡ a_p}| ∈ [⌊L/p⌋, ⌊L/p⌋+1]`. Por tanto `|∑_x D − L·s| ≤ N`.

- La cota inferior se prueba en el texto con `class_lower` y `Nat.lt_mul_div_succ`.
- La superior se delega a `RowMass.length_bound`.

**Segundo momento.** `∑_x D(D−1)` cuenta los pares ordenados `p ≠ q`. Por CRT, cada par tiene `L/(pq)` posiciones con error `< 1`, y `∑_{p≠q} 1/(pq) = s² − δ`. Como `D(D−1) = 2·C(D,2)`, el error total es `≤ N²`. Esto coincide con `pairs_round`.

**Cola.** Sea `L' = n∸H`. De las dos instancias de `pairs_round`:

2T ≤ (n−L')(w²−δ) + 2N² ≤ H·w² + 2N²,

usando `(n−L')δ ≥ 0` y `n ≤ L' + H`. Es exactamente la combinación que se pasa a `linarith only`, con los productos tratados como átomos.

**Ternas.** Cada `T` contiene un ancla en una única posición. Por eso `|E_L| = ∑_{x≤L} B(D(x))`, y la traslación conserva las ternas cuyo ancla y resto están en `A`. Mi reconstrucción coincide con la prueba Lean.

## 4. Usos concretos de B-171

**Inclusión de bandas.** B-171 trabaja con `n^u < p ≤ n^v`, `1/e < u < v < 1/2`.

- Como `e < 25/9`, se tiene `1/e > 9/25`, luego todo primo de la banda es `Admissible n p`.
- Con `u = 37/100` hay margen.
- La unicidad de la posición de B-171 (§2, «producto excede n») queda cubierta por la ventana `9/25 > 1/3`.

**Ecuación (6), dada en forma finita sin normalizar:**

| Afirmación de (6) | Teorema Lean | Qué falta |
|---|---|---|
| `E D_A = s_A + O(N/n)` | `degree_round` (error ≤ \|A\| ≤ N) | nada |
| `E C(D_A,2) = s_A²/2 + O(R)` | `pairs_round` | el paso `δ_A ≤ ∑_{p>n^u} p^{-2} ≪ n^{-u}` |
| `U_A = s_A²/2 − w_A + O(R)` | `edges_round` con `edges_card` | el mismo paso sobre δ |

- `pairs_round` conserva `−δ_A/2` y un error `N²/(2n)`.
- En `U_A = s_A²/2 − w_A + O(R)`, `w_A = lost/n`. La identidad `∑B = ∑C(·,2) − lost` es puramente aritmética (`B_add`). Solo la igualdad con `|edges|` usa admisibilidad.
- La afirmación «en cualquier tramo de r enteros, pares ≤ r·s²/2 + N²» solo está formalizada para tramos **finales** (`pairs_tail`). Para el uso de §3 (descartar los últimos H enteros) basta. El caso general sale del mismo argumento, pero no está probado en Lean.
- «La colección tiene nU_P = O(n) ternas» se obtiene de `edges_add_lost` y `pairs_round`, aunque no está enunciado.

**Ecuación (9).** `menu_translation` es `∑_{T∈E} F_pF_qF_r ≤ ∑_{x=1}^n B(D_{A_h}(x))`, con las clases trasladadas `b_p + h mod p`, es decir, `n·U_{A_h}`.

- La afirmación de B-171 de que «posiciones de origen distintas siguen separadas» no es necesaria. Como `E` es un conjunto, basta la inclusión.
- Vale para todo `h ≤ H`, todo `H`, todo perfil y todos los menús, sin densidades.

**Cuantificadores efectivos:**

- ∀ `n, H, h` con `h ≤ H` (o `h < H`).
- ∀ `P, A : Finset ℕ`, con admisibilidad solo donde aparece `hP`.
- ∀ `a : ℕ → ℕ`. Es una clase por primo, con representante cualquiera reducido por `%`.
- ∀ `M`.
- Posiciones en `Icc 1 n`. La posición 0 nunca se cuenta en los recuentos. Solo puede aparecer en la hipótesis de `position_unique`.

**No formalizado:** el CRT para `E_H F_pF_q`, la criba (7)–(8), la cota inferior (10), el control de masa del §4, Mertens, y el tamaño de `H` y de `R`.

## 5. Reservas sobre dependencias

1. **`RowMass.length_bound`.** En la firma figura un `weight` sin calificar y `A` como variable implícita. La prueba de `degree_round` necesita que sea sintácticamente `Sync.weight` para `linarith only`. No puedo confirmarlo.
2. **`Sync.degree_mono`, `Sync.together`, `Redundancy.lost`.** Usan `degree` e `interval` sin espacio de nombres visible. Las pruebas requieren que sean `Energy.degree` y `Window.interval`. No puedo confirmarlo.
3. **`Centers.one_center`, `together_round`, `class_lower`, `prime_iff_isPrime`.** Se admiten por firma. `together_round` es plausible por CRT, con error `< 1` por par ordenado distinto.
4. **Lemas de mathlib.** Los usados (`card_biUnion`, `sum_sdiff`, `prod_boole`, `Nat.cast_choose_two`, `Nat.ModEq.add_right_cancel'`, `Nat.lt_mul_div_succ`) son estándar. Su nombre exacto en Mathlib 4.36 lo comprueba la compilación.

## 6. Cola, redondeos y orientación

**Validez finita.** Las cotas valen para **todo** `n, H, L`, incluidos los casos degenerados:

- `L = 0` y `P = ∅`: casos triviales.
- `H = 0`: la cola es vacía.
- `H ≥ n`: la cola es `[1,n]`, acotada por `n·w²/2 + N² ≤ H·w²/2 + N²`.

**Escala de B-171.** Con `H ≈ n^{0.995}` y `N² ≈ n^{0.99}/log²n`, la pérdida es `o(n)`.

- Respecto al factor α³, el recorte se aplica **antes** de multiplicar por los éxitos, dentro de `U_P − o(1)` en (10). Por tanto no se exige `o(n·α³)`.
- `H·s²/(2n) ≈ n^{−0.005}` tiende a 0 muy despacio. Es válido, pero el margen numérico es pobre para `n` moderados.

**Redondeos.** Hay un error `±1` por primo en el primer momento y `< 1` por par ordenado en el segundo. En `pairs_tail` se duplican, a `2N²/2 = N²`. Se descarta `−δ`, lo que es legítimo porque `δ ≥ 0`.

**Orientación de los residuos.** `translate = (a p + h) % p` desplaza las incidencias de `x` a `x + h`.

- Por eso se recorta la **cola** `(n−H, n]` y los orígenes quedan en `[1, n−H]`.
- Con `a p − h` habría que recortar la cabeza `[1, H]`, y el enunciado actual sería falso. El contraejemplo del autor con `n = 600` y `h = 1` lo discrimina.
- B-171 §3 usa la misma orientación (`F_p(h) = 1{b_p + h ∈ M_p}`), así que es coherente.

**Controles del autor.** Los controles en Python del autor parecen discriminantes. Incluyen `h = H`, primos externos (2) y la supresión del mínimo. No los he reproducido.

## 7. Siguiente paso

El orquestador debe confirmar, al compilar, la identidad de `weight`, `degree` e `interval` en las dependencias del §5.

Para cerrar (6) en la banda de B-171 falta un lema `diag P ≤ C·n^{−u}`. La cota (10) sigue pendiente.
