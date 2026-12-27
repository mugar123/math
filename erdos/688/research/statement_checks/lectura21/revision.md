# Informe de revisión — B-165, fase 2 (auditoría)

Versión auditada `103d0f4121a15e2952683581f1404d0e26ab693b`, revisiones 18/5/27. **No he ejecutado nada**: no dispongo de herramientas. Todo lo que sigue es reconstrucción manual sobre el texto de los ocho módulos `Eleven*.lean`, las firmas de `premisas.txt` (admitidas como lemas), mi lectura de fase 1 y el informe de autor. La compilación módulo a módulo con Lean 4.36.0, el control `verificar.py` y las salidas de `#print axioms` son trabajo del orquestador; **no los he reproducido ni los doy por confirmados**.

## 1. Cadena reconstruida

`ElevenPrefix → ElevenColumns → ElevenCost` (combinatoria por columnas), `ElevenNumber → ElevenStair → ElevenBandCost` (certificados y masas), y ambas ramas confluyen en `ElevenMass → ElevenSets`. Los tipos encajan en cada uso; detallo los puntos delicados.

**Prefijo.** `early T` = elementos de rango ≤ 10, `early_le` da `|early T| ≤ 10` vía inyectividad de `rank` sobre `T`. `six_free`: si `4 ≤ |adjacent n A q|`, fijando `U` de tamaño 4 dentro de `adjacent` y eligiendo `W ⊆ prior T q \ U` con `|W| = 6`, el mapa `W ↦ insert q (U ∪ W)` es inyectivo (se recupera `W = (P.erase q) \ U`) y cae en `groups` con `sup id = q`; luego `C(|prior T q| − 4, 6) ≤ G_q`. Reproducido: correcto, incluida la disyunción `q ∉ U ∪ W` por `hlt`.

**Columnas y la excepción.** `rank_prior` da `rank q = |prior q| + 1`; `before_ten` da `|prior q| ≥ 10` para `q ∉ early T`. Dos casos:
- `rank q = 11` ⟹ `|prior q| = 10` ⟹ `C(6,6) = 1 ≤ G_q`, y `adjacent n A q ⊆ A ∩ early T` (por `rank p < 11`), luego `d ≤ c := |A ∩ early T|`. La cota `d ≤ 3 + 3G_q + (c − 6)` se cumple en ℕ con truncamiento: si `c ≤ 6`, `d ≤ c ≤ 6 ≤ 3+3`; si `c > 6`, `d ≤ c = 6 + (c−6)`.
- `rank q ≠ 11` ⟹ `|prior q| ≥ 11` ⟹ `|prior q| − 4 ≥ 7` y `choose_growth` da `G_q ≥ |prior q| − 4 ≥ 7`; con `d ≤ |prior q| = (|prior q|−4)+4 ≤ G_q+4 ≤ 3+3G_q`.

`correction` acota la suma del término excepcional por `k` **una sola vez**, porque a lo sumo un `q` tiene rango 11 (`rank_inj`). Es exactamente la «excepción» del informe, y está pagada globalmente, no por columna. `late_sum` agrega con `sum_card_fiberwise_eq_card_filter` (fibras por máximo, disjuntas).

**Coste.** `ten_rectangle`: `pairs j + 10jk + 10(j−6) ≤ 30(j+k−1)` para `j+k ≤ 10`. Comprobado a mano en los casos críticos: `(6,4) → 30+240+0 = 270 = 270` (igualdad), `(5,5) → 270 = 270`, `(7,3) → 262 ≤ 270`, `(10,0) → 130 ≤ 270`, y los bordes `j+k ≤ 1` con `30·(0−1) = 0` en ℕ. El término `10(j−6)` cabe justo en la holgura; con `(6,5)` (fuera de hipótesis) saldría `330 > 300`, que es el ensayo adverso del autor. `weighted_cost` descompone `rising A` y `L` en parte temprana (absorbida por `early_cost`) y parte tardía (absorbida por `late_pairs`), con `2|rising A| = pairs|A|` (`rising_count`). La contabilidad `2|U| + 10|V| ≤ 10(|U|+|V|)` cierra la suma. No encuentro fallo.

## 2. Aritmética independiente de los umbrales

Reproduje las cuentas enteras sin Lean.

- `narrow`: `M² = 21196² = 449 270 416`, `10⁵L = 6 254 400 000`, suma `6 703 670 416`; menos `6 501 704 400` da **201 966 016** (coincide con el informe). `×1500 = 302 949 024 000 ≥ 3·10¹¹` ✓, holgura 0,98 %.
- `wide`: `M² = 23198² = 538 147 204`, `10⁵L = 6 214 400 000`, suma `6 752 547 204`; menos `6 501 704 400` da **250 842 804` ✓. `×1200 = 301 011 364 800 ≥ 3·10¹¹` ✓, holgura 0,34 %.
- Constante de `margin`: `3·10¹¹ · 21 651 248/10⁹ = 6 495 374 400`, más `200 000` (redondeo de `low_limit`), `30 000` (carga en `Z`, con `D = 10⁶` y el `3n` de `eventually_charge`) y `100 000` (escalera en `Z`) = **6 495 704 400**, el literal del código. Y `6 495 704 400 + 3·10¹¹/50000 = 6 501 704 400`, el literal de `Parameters.ok`. La cadena aritmética es consistente, no hay desajuste de factores `10` entre `cost_sum` (peso 10 sobre `atPoint`) y la escala `10¹⁰` de `low_limit`.
- `small`: con `z = (x−y)/(x+y)`, `rel(89/200, 9/25)`: `z = 17/161`, `2z + 2z³/3 = 0,2119650 > 0,21196` ✓; `rel(227/500, 9/25)`: `z = 47/407`, valor `0,2319848 > 0,23198` ✓. Márgenes de ~5·10⁻⁶: correctos pero sin ninguna holgura sobrante.
- `stair_mass_*`: **no reproducible a mano** (127 bloques). Mi estimación numérica de `∫ log(min(b,1−v)/(9/25)) d log v` sobre `(b, 16/25]` da ≈ 0,0629 (`b = 0,445`) y ≈ 0,0625 (`b = 0,454`), compatibles con `62544/10⁶` y `62144/10⁶` por debajo, como exige `certificate ≤ constant`. Lo admito como `decide +kernel` del orquestador, no como verificación mía.

## 3. Conteo sin repetición, cuantificadores y conjuntos

El punto crítico es que `sets = (interval n \ Z).biUnion (found c n a)` tenga cardinal **igual** a la suma. `found_disjoint` lo obtiene de `one_center`: si `P ∈ found x ∩ found y` con `x ≠ y`, cada `p ∈ P ∩ adjacent n A_x (sup P)` cumple `a p % p = x % p` (por pertenecer a `A_x = incident (lowBand) a x`) y `a p % p = y % p` (por `P ⊆ targets n a y`), luego `y % p = x % p` con `p` admisible; `one_center` fuerza `≤ 2`, contra `≥ 4`. El uso de los argumentos (`hb := hy`, `hm := hx`, `hmb := hne`) es correcto respecto de la firma dada. Conclusión: **los conjuntos `P` contados son distintos como `Finset`**; no hay doble conteo ni por posición ni entre posiciones.

Cuantificadores del teorema final: `∀ K, ∀ᶠ n, ∀ a, ∀ Z, (Z ⊆ [0,n]) → |Z|² ≤ K²n → 50000·|holes n a| ≤ n → ∃ S ⊆ T …`. El umbral `n₀` depende de `K`, es **no efectivo** (herencia de `eventually_band_mass`, `eventually_capacity_precise`, `eventually_atPoint`, `eventually_charge`, `eventually_floor_lower`) y las familias `S, T` dependen de `a` y de `Z`. El testigo `m` está cuantificado **dentro** de `Pattern`, uno por `P`: se mantiene la advertencia de fase 1 de que no se afirma diversidad de posiciones. La familia ancha es `S ∪ T_wide`, y el ascenso de `89/200` a `227/500` usa `1 < n` en `Real.rpow_le_rpow_of_exponent_le` ✓. Posiciones: `eventual_sites` sí da `K²n < |sites|²` por reducción al absurdo tomando `Z := sites`, pero es un **enunciado aparte**, no parte de `eventual_eleven_sets`.

Extremos y ventanas: `Pattern` usa `(n^{9/25}, n^{16/25}]` (estricto abajo), mientras `holes` usa `primes n ⊆ (n^{9/25}, n]`; la hipótesis es por ello más débil y el teorema más fuerte, como ya anoté. `band n u v` filtra `Ioc ⌊n^u⌋₊ ⌊n^v⌋₊`, y `mem_band` devuelve justo las desigualdades reales que `Pattern` exige: no hay deslizamiento por suelos.

## 4. Discrepancias y lagunas detectadas

1. **No he hallado error matemático** en la cadena, ni en los cuantificadores, ni en la aritmética entera, ni en los extremos.
2. **Símbolos usados y ausentes del material.** `ElevenBandCost` y `ElevenMass` invocan `primes_nodup`, `smallPrimes_nodup`, `smallPrimes`, `nodup_toList`/`toList_toFinset` y `crosses` (dentro de `Energy.charge`), que **no figuran** en `premisas.txt`. Son plausibles, pero `degree_hits` exige `Nodup` y de ahí depende la identidad `degree = total`: la auditoría no puede cerrarlos. No invento su contenido.
3. **Salidas de `#print axioms` no suministradas.** Los módulos contienen las órdenes, pero no su resultado; no puedo descartar `sorryAx` ni axiomas no estándar en las 39 declaraciones.
4. **Margen numérico mínimo.** Las dos desigualdades `ok` se cumplen por 0,98 % y 0,34 %, y los umbrales `small` por ~5·10⁻⁶. Cualquier empeoramiento de la constante `1021651248` de `ColorTight`, o un `M` una unidad mayor, rompe el certificado. Es un resultado ajustado, no robusto.
5. **Lectura del informe de autor.** Es fiel al código en los puntos que verifiqué (tabla `M, L, D`, constante `6495704400`, peso 5 duplicado a 10, excepción única de rango 11, ausencia de corte separador común). Conviene no leer «$|S|\ge n/1500$» como más que `n ≤ 1500·|S|`.
6. **Alcance frente a las preguntas originales.** Lo probado **no** establece: testigos `m` distintos, un corte separador común a los once, no vacuidad de la hipótesis de huecos, ni mejora alguna del exponente `1/e`. El propio informe lo dice; la prueba no lo demuestra y no debe atribuírsele.

## 5. Dictamen

**Favorable con reservas.** Lo realmente probado es el enunciado condicional de `eventual_eleven_sets` tal como está escrito: bajo `|Z| ≤ K√n` y `|holes| ≤ n/50000`, para `n` grande en función de `K`, existen dos familias anidadas de `11`-conjuntos de primos de `(n^{9/25}, n^{16/25}]`, con `≥ n/1500` y `≥ n/1200` miembros distintos, cada uno con una posición testigo fuera de `Z` y cuatro primos bajo `n^{0,445}` (resp. `n^{0,454}`) multiplicativamente compatibles con todo el conjunto. La reconstrucción independiente de la combinatoria por columnas y de toda la aritmética entera no revela incompatibilidad; las reservas son de cobertura documental (puntos 2 y 3), no de contenido.

**Paso siguiente concreto:** solicitar al orquestador la salida literal de los `#print axioms` de las 39 declaraciones y las firmas de `primes_nodup`, `smallPrimes_nodup` y `crosses`; con eso cierro el dictamen. En paralelo, recomputar `certificate b 128` en aritmética racional exacta fuera de Lean para ambos `b`, por ser el único eslabón que no he podido reproducir.
