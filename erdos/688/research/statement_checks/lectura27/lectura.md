# Dictamen B-233 — Lectura ciega de tipos (lectura27)

**Alcance.** Lectura de firmas y definiciones únicamente (`tipos.txt`, `premisas.txt`), sin texto propuesto, sin demostraciones y sin ejecución. Juzgo *significado y fuerza de los enunciados*, no su corrección interna. Lectura necesariamente parcial: no puedo descartar que una demostración use hipótesis implícitas distintas de las que el tipo sugiere.

## 1. Objetos base

- `row X w p a` es la masa de `w` sobre la clase `a` mód `p` dentro de `X`; `load P μ x = ∑_{p∈P} μ p (x % p)` es la cobertura esperada de `x`.
- `Mixture P μ` exige `0 < p`, no negatividad y masa total 1 **solo sobre `a ∈ range p`**. Los valores `μ p a` con `a ∉ range p` o `p ∉ P` quedan libres, pero `load` únicamente evalúa `μ p (x % p)` con `x % p ∈ range p` cuando `p > 0`: no hay fuga. Es una distribución de probabilidad por primo, es decir **la relajación fraccionaria de "una clase por primo"**.
- `single c` es el punto extremo entero: clase `c p % p`, siempre en `range p` si `p > 0`.
- `band n u v` son los primos en `(⌊n^u⌋, ⌊n^v⌋]`; `mem_band` lo reexpresa con reales, lo que es legítimo porque `(n:ℝ)^u ≥ 0` (rpow) y la equivalencia con los suelos vale para argumentos no negativos. `mem_primes` especializa `v = 1` a `n^c < p ≤ n`. La banda es, pues, exactamente la del #688, con extremo inferior **estricto** y superior **cerrado**.

## 2. Enunciado objetivo y exponente entero

`Erdos688Prop n ε` : ∃ `a : ℕ → ℕ`, ∀ `m ∈ [1,n]`, ∃ primo `p` con `n^ε < p ≤ n` y `a p ≡ m [MOD p]`. El orden de cuantificadores es el correcto (la asignación precede a `m`), hay **una sola clase por primo** (`a` es función de `p`), y el intervalo recubierto es `[1,n]`. Fidelidad buena en este punto.

`epsilonFunction n = sSup {ε | Erdos688Prop n ε}`. `admissible_iff_lt_sup` (premisa, `1 < n`, `0 ≤ c`) afirma que el conjunto admisible entero es exactamente `(-∞, ε(n))` en su parte no negativa: decreciente (banda mayor) y **supremo no alcanzado** (un recubrimiento usa finitos primos, luego admite un `c` estrictamente mayor). Coherente.

## 3. Relajación y puente

`Feasible P X t` : existe mezcla con `load ≥ t` en todo `X`. `Covers n c := Feasible (band n c 1) (Icc 1 n) 1`, `exponent n := sSup {c | Covers n c}`.

El único puente con el problema es unidireccional: `of_integer` (`Erdos688Prop n c → Covers n c`) y, en consecuencia, `integer_le` : `epsilonFunction n ≤ exponent n`. **`exponent` no es el exponente del #688**: es el de un programa lineal que permite repartir masa entre clases de un mismo primo. No hay ningún tipo que acote la brecha de integralidad ni la dirección recíproca.

## 4. Dualidad lineal

`Certificate P X t w M` : `w ≥ 0` en `X`, masa 1, `row ≤ M p` en toda clase, `M p` alcanzado, y `∑_p M p < t`. `upper_price` es dualidad débil (no necesita `tight` ni `M ≥ 0`); `excludes` su contrapuesta. `certificate_of_failure` y `failure_iff` son **dualidad fuerte** para este LP finito, con la única hipótesis `0 < p` en `P`; `feasible_iff` es su versión positiva. La cadena `box` (compacto, convexo, contiene los `single`) → `loads` (imagen afín, compacta y convexa) → `separated` (Hahn–Banach con dos desigualdades estrictas, válido por compacto/cerrado disjuntos) → `coeff_nonneg`, `coeff_mass` (`0 < ∑ coeff`, lo que permite normalizar) → `maximizing`, `chosen_price`, `maximum_price` → `normalized` es una ruta de demostración estándar y bien tipada. Nada aquí excede un minimax finito.

Advertencias de vacuidad: `no_positions` hace `Feasible P ∅ t` cierto para **todo** `t`, de modo que `failure_iff` y compañía son vacuas con `X = ∅`; `no_modules` cubre el caso simétrico solo con `t > 0`.

## 5. Estructura del corte crítico

Cadena: `lower_cut` (monotonía), `at_one` + `bounded` + `upper_of_failure`, `preceding_power` (existe `b < c` sin naturales en `(n^b, n^c)`; el enunciado cuantifica sobre **todo natural**, no solo primos, y es correcto tomando `b = log_n m` con `m` el mayor natural `< n^c`), `below`, `criterion` (`Covers n c ↔ c < exponent n` para `c ≥ 0`), `strict_endpoint`, `positive_sup`, `endpoint_prime`, `critical_certificate`, `jump`, `exact_jump`.

La afirmación **más fuerte realmente expresada** es `exact_jump`: para `n > 1` con `exponent n > 0`, existe un primo `p ≤ n` con `n^{exponent n} = p` **exactamente**, la banda abierta en el exponente crítico es infactible con certificado dual explícito, insertar ese único primo la hace factible, y alguna clase de `p` concentra todo el déficit `1 - ∑ M`. Es decir: *el exponente crítico fraccionario es de la forma `log p / log n` con `p` primo*, y el salto es de un solo primo. Es un resultado estructural no trivial y, hasta donde el tipo dice, internamente coherente (el supremo es abierto por `criterion`, y solo puede estancarse donde la banda cambia).

## 6. Señales de fidelidad y ambigüedades

1. **Sin asíntotas.** Todo es para `n` fijo. No hay ningún tipo sobre `n → ∞`, `liminf epsilonFunction n`, uniformidad en `n`, ni sobre "para todo `ε > 0` y `n` grande". El #688, en su formulación habitual, es asintótico: **ninguna de estas firmas lo decide ni lo acota**.
2. **Valores basura de `sSup ∅ = 0`.** Para `n = 1` (sin primos en la banda) y `n = 2` (`X = {1,2}`, único primo 2, imposible aun fraccionariamente) los conjuntos admisibles son vacíos y tanto `epsilonFunction` como `exponent` valen 0 por convención. `nonneg`, `positive_sup` e `integer_le` son entonces ciertos pero sin contenido; `exponent n = 0` **no distingue** "crítico nulo" de "nada es admisible". Conviene un lema de no vacuidad antes de leer `exponent n` como magnitud.
3. `n = 0`: `Icc 1 0 = ∅`, luego `Covers 0 c` y `Erdos688Prop 0 ε` son vacuamente ciertos para todo exponente; de ahí las guardas `1 ≤ n` / `1 < n`, presentes de forma consistente.
4. `box P` impone `0 ≤ μ ≤ 1` en **todos** los índices, luego es estrictamente menor que el conjunto de mezclas; `box_valid` solo da una dirección. Suficiente para compacidad, pero `separated` separa de `loads` = imagen de `box`, no de todas las mezclas: la equivalencia con `Feasible` descansa en que los extremos `single` ya están en `box`. Es correcto, pero es un punto donde una demostración podría deslizarse.
5. `evaluate`/`expand_axes` se enuncian para funciones restringidas de `ℕ → ℝ`; toda `y : X → ℝ` se extiende, así que no hay pérdida, aunque el tipo no lo dice.
6. `chosen_price` exige `c p ∈ range p`, mientras que `normalized` cuantifica sobre todo `c : ℕ → ℕ`: compatible gracias a la reducción mód `p` en `single`, pero es una asimetría a vigilar.

## 7. Qué **no** se desprende

- Ninguna cota numérica inferior de `exponent n` (ni `> 0` para `n` grande); `hpos` es siempre hipótesis, nunca conclusión.
- Nada sobre `epsilonFunction` salvo `≤ exponent` y su caracterización por el supremo: ni positividad, ni límite, ni brecha de integralidad.
- Ninguna conexión con las heurísticas de masa (`∑_{n^ε<p≤n} n/p ≍ n log(1/ε)`), huecos, exceso de incidencias ni cruces.
- `critical_certificate` **no** afirma que el recubrimiento entero falle en el exponente: solo que falla el LP.

## 8. Dictamen y siguiente paso

Los tipos son, en conjunto, honestos: separan nominalmente el problema entero (`Erdos688Prop`) de la relajación (`Covers`/`exponent`) y solo los unen por una desigualdad. No veo en las firmas ninguna sobreafirmación respecto del #688, siempre que el texto acompañante **no** lea `exponent` como el exponente del problema ni omita el carácter no asintótico. Riesgo principal de fidelidad: los valores basura del supremo vacío. Primer paso sugerido: un lema `Covers n 0` (o su negación) para `n` suficientemente grande, que distinga exponente nulo de conjunto vacío y dé contenido a `positive_sup` y `exact_jump`.
