# Informe de revisión — B-165, fase 1 (lectura independiente)

Versión de trabajo `103d0f4121a15e2952683581f1404d0e26ab693b`, revisiones 18/5/27. Material disponible: cuatro definiciones y una firma de teorema, sin pruebas. No he ejecutado nada; todo lo que sigue es lectura del texto.

## 1. Contenido de las definiciones

**`testPrime p`.** `List.range' 2 (p-2) = [2, …, p-1]` (resta truncada en ℕ; vacía si `p ≤ 2`). Luego `testPrime p = true` ⟺ `2 ≤ p` y ningún `j ∈ [2, p-1]` divide a `p` ⟺ `p` es primo. Casos borde correctos: `p = 0,1` fallan la primera conjunción; `p = 2` da lista vacía y `true`. Obsérvese que `2 ≤ p` es una proposición insertada en posición `Bool`: se elabora vía la coerción `decide`. Es correcto, pero es un punto de lectura rápida que conviene no confundir con una comparación booleana primitiva.

**`hits` / `total`.** `total ps a m = #{p ∈ ps : a p ≡ m (mod p)}`, contado **con multiplicidad de la lista** `ps`. No es un problema aquí porque `primes n` se construye filtrando `List.range`, que no tiene repeticiones, pero la definición en sí no lo garantiza.

**`primes n`.** Primos `p` con `p ≤ n` (por `List.range (n+1)`) y `n^9 < p^25` en ℕ. Como `x ↦ x^25` es estrictamente creciente en los reales no negativos, `n^9 < p^25 ⟺ (n:ℝ)^(9/25) < p`; la condición entera y la real coinciden exactamente, incluidos `n = 0, 1`. Es decir: `primes n = {p primo : n^{9/25} < p ≤ n}`.

**`holes n a`.** Los `m ∈ [1, n]` (longitud `n`, extremos incluidos) tales que **ningún** `p ∈ primes n` cumple `a p ≡ m (mod p)`.

**`Pattern b n a Z P`.** `P` es un conjunto de 11 primos, todos en el intervalo **semiabierto** `(n^{9/25}, n^{16/25}]` (estricto abajo, no estricto arriba), que admiten un **mismo** testigo `m ∈ [1, n] \ Z` con `a p ≡ m (mod p)` para todo `p ∈ P`; y existe `U ⊆ P` con `|U| = 4` tal que cada `p ∈ U` cumple `p ≤ n^b` **y** `p·q ≤ n` para todo `q ∈ P`. La cláusula `(P \ U).card = 7` es redundante (se sigue de `U ⊆ P`, `|P| = 11`, `|U| = 4`).

## 2. Delimitación del teorema

`eventual_eleven_sets K` afirma: existe `N` (dependiente de `K`, sin cota efectiva) tal que para todo `n ≥ N`, toda `a : ℕ → ℕ` y todo `Z` finito con `Z ⊆ [0,n]` y `|Z|² ≤ K²n` (o sea `|Z| ≤ K√n`), si `50000·|holes n a| ≤ n`, entonces existen `S ⊆ T` familias de 11-subconjuntos con `|S| ≥ n/1500`, `|T| ≥ n/1200`, patrones de parámetro `89/200 = 0.445` en `S` y `227/500 = 0.454` en `T`.

## 3. Qué se puede concluir y qué no

- **Sí:** al menos `⌈n/1500⌉` conjuntos `P` **distintos** de 11 primos del rango con testigo fuera de `Z`, y `⌈n/1200⌉` con el umbral relajado.
- **No:** nada sobre la **distinción de los testigos** `m`. Cada `P` tiene su propio `m` cuantificado existencialmente dentro de `Pattern`; nada impide que todos los `P ∈ T` compartan un único `m`. Este es, a mi juicio, el principal riesgo de sobrelectura: el enunciado **no** da `≫ n` valores de `m`.
- **No:** nada sobre no vacuidad. El enunciado es condicional; no se afirma que exista `a` con `50000·|holes n a| ≤ n`. Con `a ≡ 0`, por ejemplo, `holes` cuenta los `m ≤ n` sin factor primo en `(n^{9/25}, n]`, que no es obviamente `≤ n/50000`.
- Como `89/200 < 227/500` y `t ↦ n^t` es monótona no decreciente para `n ≥ 1`, todo patrón con `b = 89/200` lo es con `b = 227/500`: `S ⊆ T` es consistente, pero **no** trivializa el enunciado, pues `T` debe superar la cota mayor `n/1200`.
- La cláusula `∀ q ∈ P, p·q ≤ n` incluye `q = p`, luego `p ≤ √n` para `p ∈ U`, y es **independiente** de `p ≤ n^b`: con `q ≤ n^{16/25}` y `p ≤ n^{0.445}` se tendría solo `pq ≤ n^{1.085}`. Ambas condiciones son restricciones genuinas.

## 4. Puntos fáciles de malinterpretar

1. **Desajuste de ventanas.** `holes` usa `primes n`, cuyo tope es `p ≤ n`, mientras que `Pattern` exige `p ≤ n^{16/25}`. La hipótesis habla de huecos respecto de un conjunto de primos **mayor**, luego es más débil que su análogo en la ventana `(n^{9/25}, n^{16/25}]`; el teorema es por ello formalmente más fuerte. Un lector puede asumir sin más que ambas ventanas coinciden.
2. **Consistencia interna.** Para `n ≥ 1`, todo `p ∈ P` pertenece a `primes n`; luego el testigo `m` de un patrón nunca es un hueco. Coherente, pero es inferencia, no enunciado.
3. **Extremos.** `(n^{9/25}, n^{16/25}]`: estricto abajo, cerrado arriba. `Icc 1 n` y `range' 1 n` ambos son `[1,n]`: coinciden.
4. **Aritmética en ℕ vs ℝ.** `|Z|²≤K²n` y `50000·|holes|≤n` son en ℕ (sin truncamiento problemático); los exponentes `(9:ℝ)/25` etc. son `rpow`. `K = 0` fuerza `Z = ∅`.
5. `≤ 1500·|S|` es cota inferior sobre `|S|`, no sobre `n`.
