# Informe B-194 · Lectura ciega de `research/statement_checks/lectura24/tipos.txt`

Huella del extracto cotejada con la indicada en el encargo: `0e73cf…5633`. Fase 1: solo tipos, sin acceso a las demostraciones ni al resto del repositorio. Todo lo que sigue es reconstrucción semántica y verificación algebraica a mano de la *coherencia interna* de los enunciados; no afirmo haber compilado ni ejecutado nada.

## 1. Diccionario reconstruido

- `interval n` es `{1,…,n}` (de `List.range' 1 n`), vacío si `n = 0`.
- `degree S a m` cuenta los `p ∈ S` con `a p ≡ m (mod p)`. `a : ℕ → ℕ` es total y sin restricción: «una clase por primo» queda codificado solo vía `a p mod p`. Para `p = 0` el test degenera en `a 0 = m`; la primalidad nunca está en la definición, siempre es hipótesis.
- `lost n P a = ∑_{m=1}^{n} (degree − 1)` **con resta natural**: es `∑ max(deg−1,0)`, es decir, incidencias totales menos residuos cubiertos. Los `m` no cubiertos aportan 0, no −1. Lo mismo `charge` (su casteo a ℝ), de ahí `charge_nonneg`.
- `weight P = ∑ 1/p`, `diag P = ∑ 1/p²`, `center n P = n(w_P² − diag P)`.
- `together n S T a = ∑_m (deg_S·deg_T − deg_{S∩T})` cuenta pares ordenados `p ≠ q` que coinciden en un mismo `m ∈ [1,n]`. `center_error` es el término principal por TCR con error ≤ `|P|²` (un ±1 por par), y exige primalidad.
- `score n P g a = center + |P|² + ∑g² + 2∑g − 2·pay`, donde `pay = ∑_x g(x)·deg(x)`. Como los dos primeros sumandos no dependen de `a`, minimizar `score` equivale a maximizar `pay`.
- `Blend` es una distribución de probabilidad finita sobre índices `i`, cada uno con una asignación `pick i`. Nota: `ids ≠ ∅` queda forzado por `total : ∑ mass = 1` (si fuera vacío la suma sería 0), lo que salva `member_le_mean`.
- `Batch` es un soporte de muestreo `(j,x)` con masa real **sin ninguna restricción estructural**; el signo y el sentido se los da únicamente `Sampled`.

## 2. Identidades verificadas a mano

Reconstruí la aritmética de los puntos que fijan el sentido del resto:

- `charge_sq`: `∑(d−1)₊² + ∑(d−1)₊ = ∑ d(d−1)`. Exacta en ambos casos `d = 0` y `d ≥ 1`; no necesita hipótesis.
- `point_score`: correcta tanto para `d = 0` (ambos lados `y² + 2y`) como para `d ≥ 1`. Es el núcleo de `score_identity`, que separa `score − lost` en «error de centrado», distancia `distSq(g, charge)` y un término de huecos `2∑_{d=0} g`.
- `two_anchors`: tras multiplicar por `d(2+f) > 0`, la desigualdad equivale a `(2+f−d)² + d(z+2−d) ≥ 0`, válida exactamente bajo `d ≤ 2+z`, `d > 0`, `f ≥ 0`. La hipótesis `hz` es la que aporta `omit_two`.
- `deficit_reverse`: tras cancelar `pay`, el enunciado se reduce exactamente a `r²[∑field² + cost + mean distSq + n·diag A] ≤ n·w_P² + r²|A|²`, que es `field_energy` multiplicada por `r²` usando `r·w_A = w_P`. El encaje es exacto, sin holgura: buena señal de que las constantes no están infladas ni truncadas.
- Contabilidad de errores: `test_lower` (4e) ← `Sampled`(e + 2e) + `Stationary`(e); `test_upper` añade `2e·weight P ≤ 2e`; `mean_pay_lower` da 6e y `mean_score` 12e por el factor 2 de `−2·pay`. Consistente.

## 3. Qué dice exactamente cada conclusión final

**RecoverChoice.** `Best n P g a` es maximalidad **coordenada a coordenada** de `gain` restringida a `z < p`, más `a p < p`. Junto con `gain_reduce` (invariancia módulo `p`) esto basta para `best_score`, que compara con **toda** `b : ℕ → ℕ`, incluidas las que salen del rango. No hay truncamiento aquí. `best_exists` exige `0 < p`, no primalidad.

**RecoverRows/RecoverBound.** `mean_score` y `recover_mean` son condicionales: *si* existe `a` con `Sampled n P a T e` y `RowsBound n P a T e`, y *si* el blend `B` es `Stationary`, entonces el promedio sobre el blend de `lost + distSq` está ≤ `5·lost(a) + 2|P|² + 12e`. `recover_member` extrae un miembro.

**`recover_five`** es más fuerte en el orden de cuantificadores: elige `i` (minimizador de `lost` en `ids`) **antes** de cuantificar sobre `a`, y la cota vale para toda `a` admisible. El precio es que se pierde el término `distSq`. Las hipótesis externas son solo `hp, hs, he, hb`; `Sampled` y `RowsBound` quedan **dentro** del `∀ a`.

**RecoverExtend.** `recover_prefix` es la conclusión operativa del bloque: bajo `A ⊆ P`, `weight A ≤ 1`, `r·weight A = weight P` y `3r ≥ 5`, existe `b` óptima para el campo `r·field A B` tal que para toda `a` admisible respecto de **A** (no de P): `lost(b) + distSq ≤ (12r−5)·lost(a) + 2|P|² + 6(|P| + r|A|)² + (6/5)r²(2|A|² + 12e)`. Como `r ≥ 5/3`, el factor multiplicativo es ≥ 15. Obsérvese el desplazamiento de familia: el muestreo y el control por filas se suponen sobre `A`, y la conclusión se transfiere a `P` mediante `dist_ratio` y `dist_chain` (constantes 6 y 6/5, que son `1+t`, `1+1/t` con `t = 5`: óptimas para ese uso).

**RecoverDeficit.** `subfamily_bound`: para toda `S ⊆ P`, `n·w_P·w_S − (7/2)·margin ≤ pay n S (r·field) a`. Es una garantía de *no inanición* de subfamilias, obtenida de `deficit_nonneg` puntual más `deficit_bound` global. Se omite un sumando `r|S||A| ≥ 0`, lo que solo la debilita.

**RecoverCriterion.** `deficit_criterion` entrega una `b` que (i) es `Best` para `r·field`, (ii) minimiza el déficit en cada `p ∈ P` sobre **todo** `z : ℕ` (no solo `z < p`), (iii) satisface el certificado `lost(b) + distSq + r(r−2)cost ≤ 2∑deficit(b) + (|P| − r|A|)²`, y (iv) para toda `a` admisible, `∑deficit(b) ≤ (7/2)·margin n P A a r e`. Nótese que (iii) es **incondicional** respecto de `a` y de `Sampled/RowsBound`: es un certificado computable a partir de `b`, `P`, `A`, `B`, `r`. La parte condicional es (iv), que es la que convierte el certificado en una cota de aproximación.

## 4. Situaciones extremas

- `n = 0`: todo se anula; las desigualdades sobreviven porque los lados derechos son sumas de cuadrados y términos no negativos.
- `A = ∅`: `r·w_A = w_P` fuerza `w_P = 0`, y con `hp` eso obliga `P = ∅`. Caso trivial, no una brecha.
- `r·w_A = w_P` con `A ⊆ P` fuerza `r ≥ 1`; las variantes con `r ≥ 5/3` o `r ≥ 2` exigen que `A` tenga a lo sumo 3/5 o la mitad del peso de `P`. `A = P` queda excluido en `recover_prefix` y `deficit_criterion`.
- `weight A ≤ 1` es la hipótesis, pero `weight P = r·w_A` puede superar 1. Verifiqué que `test_upper` (único punto que consume `weight ≤ 1`) se aplica siempre a `A`. No veo incoherencia, pero es un punto a confirmar en fase 2.
- **Batch degenerado**: con `T.ids = ∅`, `total ≡ 0`, luego `Stationary` se cumple trivialmente para `e ≥ 0`, y `Sampled` pasa a exigir `together(P,P,a) ≤ e`. Es decir, la hipótesis no es contradictoria pero puede vaciar el conjunto `{a : Sampled ∧ RowsBound}`. Entonces `recover_five`, `recover_prefix` y la cláusula (iv) de `deficit_criterion` se vuelven **vacuamente verdaderas**. Ninguna declaración del extracto afirma que ese conjunto sea no vacío.
- `Batch.mass` puede ser negativa si no se asume `Sampled`; `Stationary` se enuncia sin `Sampled`, y se usa así en `recover_five`, `recover_extension` y `deficit_criterion`.
- Régimen de los términos aditivos: `2|P|²`, `6(|P| + r|A|)²`, `(|P| − r|A|)²`, `n·diag`. Si `P` fuera «todos los primos hasta n», `|P|² ≫ n ≥ lost` y todo el bloque es vacuo. El resultado solo tiene contenido si `|P| ≪ √(lost)`, es decir, familias de primos mucho menores que `√n`. Esta restricción de rango no aparece en ninguna hipótesis: es una condición de utilidad, no de validez.
- Signo de `allowance`: `(2r−1)·lost` puede ser negativo si `r < 1/2`, lo que admitiría `field_bound` con `m` grande y `r = 5/(3m)`. Pero `field_scaled` implica `6·allowance ≥ distSq + (6/5)r²·cost ≥ 0` bajo esas mismas hipótesis, de modo que `allowance ≥ 0` y la cadena es autoconsistente.
- `deficit_certificate` pide `2 ≤ r` cuando `0 ≤ r` bastaría para `score_bounds`; `r(r−2)·cost` aparece en el lado izquierdo, así que `r < 2` solo debilitaría. Hipótesis más fuerte de lo necesario, probablemente por conveniencia aguas abajo.

## 5. Alias, nombres y truncamientos

- `Blend.positive : ∀ i ∈ ids, 0 ≤ mass i` es **no negatividad**, no positividad. Alias engañoso.
- `lost` y `charge` incorporan resta natural truncada. Es la decisión de modelado más delicada del extracto: convierte «pérdida» en «exceso de incidencias», no en «huecos».
- `off` no aparece en ninguna declaración del extracto; `hit` solo en `unmarked_sum`; `cross` solo en `dist_expand`/`dist_scale`. Posible material residual o uso en pruebas no expuestas.
- `total` está sobrecargado: campo de `Blend` (masa 1) y función de `RecoverStop`. No hay conflicto de tipos, sí riesgo de lectura.
- `Stationary` y `Sampled` son `Prop` sin constructor: son hipótesis puras, no construcciones.

## 6. Conclusiones que **no** se deducen solo de los tipos

1. **Nada sobre el objetivo del #688.** Todo el extracto mide redundancia (`lost`), no huecos. La relación `#no cubiertos = n − ∑deg + lost` no está enunciada en ninguna parte, ni hay cota inferior de `∑deg` por `n`. Sin eso, «`lost` pequeño» no implica cobertura.
2. **No hay teorema de existencia** de `T`, `B`, `e` con `Sampled`, `RowsBound` y `Stationary`. Toda la cadena es condicional y potencialmente vacua.
3. **No hay aproximación al óptimo.** `b` se compara solo con las `a` admisibles respecto de `A`, no con el minimizador de `lost` sobre todas las asignaciones.
4. No hay asintótica, uniformidad en `n`, normalización por `n` o `n/log n`, ni estructura de bandas o intervalos diádicos: `P` es un `Finset` arbitrario de primos.
5. No hay contenido algorítmico explícito: `best_exists` es existencia sobre un rango finito, sin coste afirmado.
6. `deficit_criterion` entrega un certificado verificable, pero su traducción a una cota numérica de `lost(b)` requiere, además, acotar `margin` y `(|P| − r|A|)²`, y eso depende de la existencia de `a` admisible.

## 7. Siguiente paso

En fase 2, con las fuentes: (a) comprobar que `dist_scale` sostiene el paso de `cross` a `lost S` con el truncamiento de `charge`; (b) localizar dónde, si existe, se construye un `Batch`/`Blend` que satisfaga las tres propiedades; (c) buscar el puente entre `lost` y el número de huecos. Lectura parcial: solo tipos, sin demostraciones.
