# Revisión independiente B-159 — segunda fase (auditoría)

**Objeto:** versión de trabajo `cf7ce4df27aeb087c823273ec67b9c8b793b4719`, revisiones estado 13 / prioridad 4 / **catálogo 18**. Revisor independiente; **no he ejecutado Lean, `verificar.sh`, `compuerta.sh` ni el control en Python**. La compilación de las siete fuentes con Lean 4.36.0 y las 43 consultas de axiomas son trabajo del orquestador y las registro como declaradas, no como comprobadas por mí. Lo que sigue es reconstrucción matemática del texto de las fuentes, admitiendo como lemas los teoremas importados (`premisas.txt`) pero cotejando sus **tipos** con cada uso.

## 0. Procedencia: primera incompatibilidad

El informe de autor (§5) registra copia `b61c9805…`, reserva `74628ede…`, fuentes formales `9110e141…`, integración `b97dc5ce…`, y **estado 10, prioridad 4, catálogo 16**. El encargo fija 13/4/18 sobre `cf7ce4d`. Ninguna huella del informe es `cf7ce4d`, y el propio informe menciona el estado 13 solo para la integración técnica. No puedo verificar, con el material explícito, que el texto Lean que he leído sea el de `cf7ce4d`; la corrección de catálogo (16 → 18) no altera las fuentes matemáticas, pero la ficha de relevo queda **desactualizada en estado y catálogo** y debería reescribirse antes de cerrar el alcance. Asimismo, `tipos.txt` de la lectura previa no lista `TenCost.lean`, una de las siete fuentes: la lectura de firmas se hizo sobre un catálogo incompleto.

## 1. La cadena, reconstruida

**TenGrid.** `rank A p = |{q ∈ A : q ≤ p}|`; `rank_lt`/`rank_inj` dan inyectividad sobre `A`. `good i h ↔ i,h ≥ 4 ∧ i+h ≥ 10`. `box j k` cubre exactamente el complemento de `good` en `[1,j]×[1,k]` (`box_mem`: si `i,h ≥ 4` e `i+h ≤ 9`, entonces `(i,h) ∈ {(4,4),(4,5),(5,4)}` — correcto y exhaustivo), y `box_card` da `|box| + 6 ≤ 3(j+k)` con **igualdad** para `j ≥ 3` (`3k + 3(j−3) + 3`). `outside_le` traslada esto a `L ⊆ A×B` vía la inyección `e ↦ (rank A e.1, rank B e.2)`; el caso `|A| ≤ 2` se cierra con `|L| ≤ |A||B|` y `ht : 3 ≤ |A|+|B|`, que he comprobado caso por caso (`|A|=0,1` exigen `|B| ≥ 3,2` respectivamente, justo lo que `ht` garantiza). `edge_le` añade el descuento de esquinas usando `rank C ≤ rank B` por `C ⊆ B`; `corner_exists` produce una esquina a partir del par de máximos.

**TenCost.** `pairs s = s(s−1)` (de `pair_square`). Verificación independiente de las tres cotas:
- `small_rectangle` (`¬good j c`): si `s = j+c ≤ 9`, de `4jc ≤ s²` basta `s²+s ≤ 90`, cierto **exactamente** en `s = 9`; si `s ≥ 10`, `¬good` fuerza `j ≤ 3 ∨ c ≤ 3`, de donde `jc + 9 ≤ 3s` y luego `25s ≤ s²+156`, cierto con **igualdad en s = 12**.
- `large_rectangle`: `8y ≤ 24s+8z−48 ≤ s²−s+90+26z` se reduce a `25s ≤ s²+138+18z`, implicado por `quadratic` con `z ≥ 1`.
- `cost`: suma de `edge_le` (peso 30) y `rect_cost` (peso 26) da `30|L| + 8|A||C| ≤ 90(|A|+|B|) − 90 + pairs(|A|+|C|) + 56·corners`. La resta truncada `90(|A|+|B|−1)` es legítima porque `ht : 3 ≤ |A|+|B|`.

Las tres cotas son **ajustadas**: no hay margen que absorber un cambio de constantes. Esto confirma, sin reproducirlo, el sentido del ensayo adversario del autor (suma once rompería (1)), que **no he verificado**.

**TenBands.** `lower = (n^{9/25}, n^{89/200}]`, `middle = (n^{89/200}, n^{1/2}]`, `upper = (n^{89/200}, n^{16/25}]`, primos. `disjoint lower middle` y `middle ⊆ upper`; `middle_prod` usa `89/200 + 1/2 ≤ 1`. Masas: `lower_mass` pide `2111/10⁴ < log((89/200)/(9/25))`, y `log_minor` da `34/161 = 0,2111801…`; `middle_mass` pide `1164/10⁴ < log(100/89)`, y `log_minor` da `22/189 = 0,1164021…`. **Ambos umbrales están a ~2·10⁻⁶ de saturarse**; son correctos, pero cualquier reajuste los rompe. `rectangle`: `together_round` con `S∩T = ∅` y error `≤ |lower||middle| ≤ n/10⁵` (vía `eventually_band_product`, `C = 100000`, usando `v+z = 89/200+1/2 ≤ 1`) da `0,2111·0,1164 − 10⁻⁵ = 0,02456204 ≥ 0,0245`. ✓ `pair_ceiling`: `log²(25/18) ≈ 0,1079152 < 0,108`, con holgura ~8,5·10⁻⁵. ✓

**TenLocal.** `point_cost` instancia `cost` con `A = incident(lower)`, `B = incident(upper)`, `C = incident(middle) ⊆ B` (por `middle_sub`), `L = links` (escalera filtrada por `pairHit`). Tres encajes que he cotejado tipo a tipo: `links_size` (requiere `stair_nodup`, `b ≤ 1/2`, `N > 0`, `n > 1`), `links_product` (producto `≤ n` por `min b (1−edge(i+1))`), `links_subset` (por `stair_cut`: `9/25 < 89/200 ≤ 1/2`, y `u.2 ≤ n^{16/25}` cae dentro de `upper`). `lower_middle` usa `degree_partition` y `smallPrimes_eq_band`; `lower_upper` acota `degree lower + degree upper ≤ total (primes n)` vía `primes_eq_band n hn : (primes n).toFinset = band n (9/25) 1`, que es lo que **sutura** `testPrime`/`Nat.Prime`. La primera lectura marcó esa brecha como abierta: con `testPrime_iff`, `prime_iff_isPrime` y `primes_eq_band` **queda cerrada**.

**TenMass.** `sum_cost` suma `point_cost` sobre `interval n \ Z` y devuelve a `Z` los términos `X` e `Y` (este último acotado por `charge` vía `rect_le_charge : jc ≤ pairs(j+c)`). Aritmética independiente de `eventual_margin`, en unidades de `n`:

`30·0,0622 + 8·0,0245 = 2,062`; `90·red ≤ 1,94861232 + 90h/n` (de `redundancy_le` y `eventually_capacity_precise`); `pairCount ≤ 0,108`; `30∑_Z X ≤ 3·10⁻⁵`; `8∑_Z charge ≤ 2,4·10⁻⁵`. Resta: **0,00533368 ≥ 0,0053**. ✓ `eventual_corners`: `900000h ≤ 18n` bajo `50000h ≤ n`, y `(53−18)/56 = 35/56 ⟹ 560000·Σ ≥ 35n ⟹ n ≤ 16000·Σ`, **exacto sin holgura**.

**TenGroups.** `tips_cover`: de una esquina `(p,q)` con rangos `(i,j)`, se toma `k = max 4 (10−j)`; `choose_with_tip` exige `k ≤ rank` y produce `U` con `sup id = p`. La aritmética `4 ≤ k ≤ i`, `4 ≤ 10−k ≤ j`, `k+(10−k) = 10` se sigue de `good i j` (requiere `k ≤ 10`, garantizado por `k = max 4 (10−j)` y `j ≥ 4`). `groups_disjoint` aplica `one_center` a `g.1 ⊆ incident(lower)`: tres primos admisibles con `x ≡ y` mod cada uno forzarían `pqr > n^{27/25} > |x−y|`; con `|g.1| ≥ 4 > 2`, contradicción. Por tanto `card_biUnion` es aplicable y `∑_{m∉Z} |points| ≤ |collections|` **sin identificación espuria**.

**TenSets.** `recover` recupera `(U,V)` de `U ∪ V` cortando con `lower`/`upper` (disjuntos); `forget_inj` da `|T| = |collections|`, y `card_union_of_disjoint` da `P.card = 10`.

## 2. Contraste con la primera interpretación (lectura de firmas)

Tres de sus siete advertencias **caen** al ver las pruebas: (i) la brecha `testPrime`/`Nat.Prime` está puenteada por `primes_eq_band`; (ii) la supuesta pérdida de cardinal en el `biUnion` no existe, por `groups_disjoint`; (iii) la discrepancia de extremos entre `band` (con `⌊·⌋`) y las cotas reales de `eventual_ten_sets` **no es tal**: `mem_band` caracteriza la pertenencia por `n^u < p ≤ n^v` con reales, y para `p` natural `p > ⌊x⌋ ↔ p > x` (`x ≥ 0`). Se mantienen, en cambio: `rank` se calcula en los conjuntos incidentes, no en las bandas; `T` no controla la multiplicidad de posiciones; y `eventual_sites` no habla de `Z`.

## 3. Hallazgos

1. **Procedencia** (§0): metadatos del relevo incompatibles con el encargo; ninguna huella coincide con `cf7ce4d`.
2. **Doble conteo entre `X` e `Y`**: los pares de la escalera y el rectángulo `lower×middle` se solapan y ambos aparecen en el lado izquierdo de (1). Esto es **legítimo** — `cost` acota `L ⊆ A×B` y `A×C` contra un único presupuesto `90(|A|+|B|−1) + pairs(|A|+|C|) + 56·corners` — pero la frase del informe «el solapamiento se conserva en ambos términos» no es una justificación; la validez descansa en que `edge_le` se aplica dos veces con descuentos 30 y 26 que suman 56.
3. **Hipótesis, no teorema**: `50000·|holes| ≤ n` es *antecedente*. Nada en la cadena prueba que exista una asignación con pocos huecos, ni se concluye nada sobre cobertura. `eventual_margin` es el único resultado incondicional en `h`.
4. **Brecha posiciones/conjuntos**: se prueban `≥ n/16000` **conjuntos** y `> K√n` **posiciones**. La cota lineal en posiciones no se sigue; la aplicación `P ↦ m` no es inyectiva y el enunciado no lo afirma. El informe lo dice correctamente en §1.
5. **`Z` admite `0`** (solo `∀ m ∈ Z, m ≤ n`), gastando presupuesto sin excluir ninguna posición de `interval n`. Correcto, y declarado.
6. **Márgenes saturados**: `2111/10⁴`, `1164/10⁴`, `108/1000`, y la conversión `35/56 = 1/16000` son ajustados; `35/56` es exacto.

No he localizado ningún error matemático, de cuantificador ni de extremo en la cadena de las siete fuentes.

## 4. Dictamen

**Correcto en lo que afirma, con alcance estrictamente condicional.** Queda probado: para cada `K`, para todo `n` suficientemente grande (umbral dependiente solo de `K`, **uniforme en `a` y en `Z`**, con `Z` elegible a posteriori), toda `a : ℕ → ℕ` con a lo sumo `n/50000` huecos y todo `Z` con `|Z| ≤ K√n`, `m ≤ n`, admiten `≥ n/16000` **conjuntos distintos** de diez primos, `≥4` en `(n^{9/25}, n^{89/200}]`, `≥4` en `(n^{89/200}, n^{16/25}]`, con todos los productos cruzados `≤ n`, cada uno incidente en algún `m ∈ [1,n] \ Z`. **No** queda probado nada sobre el #688 (ni cobertura, ni su imposibilidad), ni cota superior alguna, ni `Ω(n)` posiciones.

**Paso siguiente concreto:** reemitir la ficha de relevo con estado 13 / catálogo 18 y la huella `cf7ce4d` de las siete fuentes (SHA-256 por fichero), y declarar pendiente la verificación del ensayo adversario de `verificar.py`, que esta revisión no reproduce.
