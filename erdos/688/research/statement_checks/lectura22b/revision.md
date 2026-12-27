# Auditoría de segunda fase — B‑177, versión `c649604…`, revisiones 23/6/39

**Rol y alcance.** Revisor independiente del enunciado y del argumento. No he ejecutado Lean, Python ni comprobado huellas: la compilación, la compuerta y las huellas quedan para el orquestador. Material disponible: los seis módulos `Anchor*` completos, los tipos de `lectura22b/tipos.txt`, las firmas de dependencias de `premisas.txt`, el informe B‑177, el informe B‑175 y el texto B‑171. Admito como ciertos los enunciados de mathlib y las firmas externas listadas; no reviso otras aseveraciones analíticas de B‑171 fuera de (6)–(10) y §7.

## 1. Contraste con la lectura congelada

La lectura de primera fase (`lectura.md`) identifica correctamente objetos, cuantificadores y el carácter **condicional y puramente combinatorio** de `finite_shift`. Reconstruidas las pruebas, siete de sus siete dudas se resuelven así:

1. **`IsPrime`↔`Nat.Prime`**: existe `RealBridge.prime_iff_isPrime` en `premisas.txt` y se usa en `edges_round`, `edges_trim` y `finite_shift`. Reserva: solo dispongo de la firma.
2. **`position_unique` degenerado**: correcto. De `3 ≤ T.card` y `Centers.one_center` (que da `card ≤ 2`) sale el absurdo vía `omega`; `x,y ≥ 1` no se necesita, y las ternas de `edges` tienen tres primos distintos por `card_eq_three` (usado en `order_edges`).
3. **`translation` con `h ≤ H`**: válido. En `surviving_edges`, de `1 ≤ x` y `x ≤ n−H` (resta truncada) `omega` deriva `x+h ≤ n`; si `H > n` el rango `Icc 1 0` es vacío y la afirmación es trivial. La transición `h < H` → `h ≤ H` en `menu_translation` es inocua. El paso delicado —"si se pierde el mínimo no sobrevive ninguna terna"— está probado exactamente en `triples_filter` y `retained_card`, y `translation` solo usa la mayoración (`card_biUnion_le` + `B_mono` + `degree_mono`), por lo que **no** exige `A ⊆ P`.
4. **`square_budget`**: no hay doble cobro. `order_edges` es inyectiva sobre `edges`, su imagen está en `P×P×P`, y `Σ_T f(eT)² ≤ Σ_{P³} f² ≤ N²V` con `f = 0` en la diagonal `p=q`. La asimetría de `r` es legítima: la hipótesis `hv` es uniforme en todas las parejas ordenadas distintas.
5. **`capped_total` con `c=1`**: `hgap` fuerza `target ≤ 0`; con densidades no negativas eso obliga a menús vacíos, luego `b₀=0` y `L·b₀=0`, y entonces `Margin` es falso. Es decir, `c=1` es admisible pero inútil, no incoherente.
6. **`origin`**: sí se consume, en `two_classes` (vía `origin_iff`), que no aparece en la firma porque está dentro de la prueba. Verifiqué `origin_iff` a mano: `origin a p z + a%p = z+1+p`, luego `origin ≡ z+1−a`, y la equivalencia con `(a+h)%p = z` requiere exactamente `z < p`.
7. **Restas truncadas y `H>n`**: `pairs_tail` sobrevive (`n ≤ (n−H)+H` en ℕ), `edges_cut` también. No hay cota falsa; sí trivialización.

## 2. Reconstrucción independiente de la cadena finita

Reproduzco el argumento sin apoyarme en la prosa de B‑177.

**(a) Recuento de ternas.** `card_triples` da `|triples S| = B(|S|)` (biyección "insertar/borrar el mínimo"), `position_unique` la disyunción de la unión y por tanto `edges_card`: `|E_L| = Σ_{x≤L} B(D_P(x))` para `L ≤ n`. De `edges_add_lost` (identidad `B(d)+(d−1)₊ = C(d,2)`) y `pairs_round` sale `edges_round`. Verifiqué que `finite_edges` es aritméticamente exacta: de `2(|E_n|+lost) ≥ n(s²−Δ) − N²`, `lost ≤ W` y `edges_trim` (`|E_n| ≤ |E_{n−H}| + Hs²/2 + N²`) resulta la cota inferior con el coeficiente **3N²/2** que figura en `lowerCount`; la superior usa `Δ ≥ 0`, `lost ≥ 0` y la monotonía `|E_{n−H}| ≤ |E_n|`.

**(b) Promedio en traslaciones.** `err_eq` da `err(p,q,r) = tally{p,q,r} − pairTotal(p,q)·θ_r`. Con `paired² = paired` y `dual`, `Σ_{r∈P} err² ≤ D·pairTotal(p,q) ≤ D·U`. Con `θ_r ≥ b₀ ≥ 0` y `pairTotal ≥ L ≥ 0` se obtiene `L·b₀ − tally{p,q,r} ≤ −err ≤ |err|`, que es la hipótesis `hcost` de `square_budget` con `V = D·U`. Sumando sobre `E_{n−H}` y usando `total_tally` (que es (9) de B‑171 sumada en `h`):
`|E_{n−H}|·L·b₀ ≤ Σ_h retained_h + √(|E_{n−H}|·N²·D·U)`. **Correcto y sin huecos.**

**(c) Selección simultánea.** `mass_square` es `QuadraticBound` evaluada en `c_p = p⁻¹` (de ahí `Σ c_p² = Δ`), y es válida porque `flag_sum` identifica `Σ_p p⁻¹·flag = W(acc_h)`. `oversized` lo verifiqué: de `s > m`, `c ≥ 1` y `c·t ≤ (c−1)m` sale `(c−1)s ≥ ct`, luego `c(s−t) ≥ s ≥ 0`. `retained_le` se sigue de `B ≤ C(·,2)` y `pairs_round` aplicada a `accepted` (con holgura: el `N²/2` se infla a `N²`). Juntos dan `capped_total`, y `select_shift` es su contraposición. **Correcto.**

**(d) Instanciación.** `two_classes` afirma `|Σ_{h<H} 1_{·}1_{·} − H/(pq)| ≤ 1`, que es el recuento correcto de `h ∈ [0,H)` en una clase módulo `pq` (CRT). `pair_round` suma `|M_p||M_q|` tales errores. `finite_pair` da `L = Hb₀²−Z²`, `U = Hb₁²+Z²`. En `finite_shift` las monotonías se aplican en el sentido debido: `upperCount` dentro de la raíz, `lowerCount` multiplicando `L·b₀ ≥ 0` (de ahí la necesidad real de `hL : Z² ≤ Hb₀²` y `hb : 0 ≤ b₀`), y `target_le` convierte `hgap` escrito en términos de `b₁·s` en el `hgap` de `select_shift`.

**No vacuidad estructural.** `Margin` tiene miembro izquierdo `≥ 0`, luego implica `lowerCount > 0` y `L·b₀ > 0`; en particular fuerza `H ≥ 1` y menús no vacíos. El teorema no es trivialmente aplicable por degeneración; sí puede ser **inaplicable** si ningún juego de parámetros lo satisface, cuestión que resuelve —solo en prosa— el §"Aplicación escrita".

## 3. Usos de B‑171: (6)–(10) y §7

- **(6)**: `degree_round` (error `≤ N`) y `pairs_round` (error `≤ N²`) son las versiones sin normalizar; Lean mantiene `Δ` explícita en vez de absorberla en el `O(R)` de B‑171, lo que es **más fino**, no más débil. Correspondencia fiel.
- **(9)**: `menu_translation` es literalmente `n·U_{A_h} ≥ Σ_{E} F_pF_qF_r` sin dividir por `n`, y con la mejora de valer para cualquier `A`.
- **(10)**: no se formaliza la conclusión `E_H U_{A_h} ≥ α³(U_P−o(1))`, sino su esqueleto finito `total_retained`, con `L`, `U`, `b₀` en lugar de `α` y el error `√(|E|N²DU)` en lugar de `o(nα³)`. El paso de uno a otro es el cálculo asintótico de §4 siguiente.
- **(7)/(8)**: se reemplazan por la hipótesis `QuadraticBound`. Comprobé la compatibilidad: (7) con `J=H` da `Σ_{h<H}(Σ c_p g_p)² ≤ (H+3Q²)·Σ c_p²σ_p²`, y como `θ_p = |M_p|/p` el centrado es **exacto** (media nula en el período) con `σ_p² = θ_p(1−θ_p) ≤ b₁ = α`; de ahí `D = (H+3Q²)α`, justo lo que declara B‑177. Nada de esto está probado en Lean.
- **§7**: la conclusión de `finite_shift` encaja con la hipótesis (13): una parte `A ⊆ P` con `W(A) ≤ m = 3α/10`, **una** clase por primo tomada del menú, y el recuento `Σ_{x∈[1,n]} B(D_A(x)) > K`. La orientación lógica es la correcta: `finite_shift` no demuestra `liminf w_* ≥ s²/2 − 1/d₀`; demuestra el paso de transferencia que, junto con (13), da la contradicción. También verifiqué la coherencia de bandas: `Admissible` exige `p > n^{9/25} = n^{0.36}`, y §7 usa `u = 0.37 > 0.36`; con `v = 0.495` el producto de tres primos admisibles supera `n^{1.08} > n`.

## 4. Margen de la especialización asintótica

Rehíce la división de (2) por `Hnα³` con `α = n^{−1/300}`, `H = ⌊n^{0.995}⌋`, `Q = ⌈n^{0.495}⌉`, `N ≪ Q/\log n`, `D ≍ Hα`, `U ≍ Hα²`, `Z = Qα`:

- `H(K+N²)/(Hnα³) = 1/d₀ + N²/n^{0.99} = 1/d₀ + O(1/\log²n)`;
- `(n/2)c²DΔ/(Hnα³) ≍ c²Δ/(2α²) ≪ n^{−0.37+1/150} → 0`;
- `√(E₊N²DU)/(Hnα³) ≍ √(N²/(nα³)) = O(1/\log n)`;
- `E₋L b₀/(Hnα³) → (s²/2 − \lim W/n)·1·1`, pues `H/n = n^{−0.005}`, `N²/n → 0`, `Z²/(Hα²) ≍ n^{−0.005}`, `b₀/α → 1`.

Con `s = \log(99/74)`: la serie en `z = 25/173` da `s ≈ 0.2910546`, luego `s²/2 > 0.0423405`. Para `d₀ = 49` y `W/n ≤ 0.021671248`: `0.0423405 − 0.0216713 − 0.0204082 > 0.000261` ✓. Para `d₀ = 24` y `W = o(n)`: `0.0423405 − 0.0416667 > 0.0006738` ✓. La condición de masa `c·b₁·s_n ≤ (c−1)m` con `c=40`, `m=0.3α` exige `s_n ≤ 0.2925`, y `s < 0.2911` deja holgura `≈0.0014`; vale **para n grande**, no para todo n. `hL` exige `Z²/(Hb₀²) ≍ n^{−0.005} ≤ 1`, también solo eventualmente. **Los números del informe B‑177 se confirman**; el margen, aunque positivo, es de orden `2.6·10⁻⁴` en la fila de `d₀=49`, sin cuantificación del "n suficientemente grande".

## 5. Qué está probado y qué hay que asumir

**Probado (modulo firmas externas) para todos los parámetros, posiciones, clases, extremos y menús**: el recuento exacto de ternas y su unicidad de posición; el recorte de la cola; los dos momentos con errores `N` y `N²`; la transferencia (9) para toda parte y todo `h ≤ H`; la dualidad y el presupuesto cuadrático; el promedio `total_retained`; la selección simultánea `select_shift` y su instanciación `finite_shift`. Las restas truncadas, `H>n`, `S_x` vacío, grados 0,1,2 y `P=∅` están cubiertos o trivializados sin falsedad.

**Hay que asumir**: (i) `QuadraticBound` (la criba grande (7)/(8), no formalizada); (ii) `lost ≤ W`; (iii) la existencia de menús con `b₀ ≤ |M_p|/p ≤ b₁`, `|M_p| ≤ Z`, `M_p ⊆ [0,p)`; (iv) `Margin`; (v) toda la especialización asintótica (Mertens, `s_n = s+o(1)`, `N ≪ Q/\log n`, los límites del §4); (vi) la hipótesis (13) del §7, que **sigue abierta** incluso en la prueba escrita, y sin la cual no hay consecuencia alguna sobre `ε_n`.

## 6. Reservas, ausencias y límites reales

1. **Dependencias no exhibidas**: `Centers.one_center`, `Sync.together_round`, `Sync.off_row`, `Sync.degree_mono`, `RowMass.length_bound`, `PrimeBridge.class_lower`, `prime_iff_isPrime` solo constan como firmas. Sus enunciados son plausibles y del tipo correcto, pero no los he verificado.
2. **Ausencia material**: las definiciones de `Sync.off` y `Sync.hit` **no** figuran en ninguna fuente, y la prueba de `two_classes` las manipula con `simp`. El enunciado resultante es correcto por CRT, pero el paso `he` de esa prueba no es auditable con el material dado.
3. **`QuadraticBound` es el cuello real**: todo el informe reduce el problema a probarla con constante absoluta. Nada en estos módulos la respalda.
4. **Holgura no optimizada**: `retained_le` pierde `N²/2`, y `square_budget` usa `N²V` donde el conteo natural sería menor. Irrelevante asintóticamente, relevante si alguien intentara un `n` explícito.
5. **No hay interpretación aritmética formalizada** de la conclusión ni enlace Lean con `ε_n`, `w_*` o el enunciado del problema 688; ese puente es prosa de B‑171 §7.

## 7. Dictamen y primer paso siguiente

No he encontrado ningún paso inválido en la cadena `AnchorTriples → AnchorTranslation/AnchorTail → AnchorFibers → AnchorAverage → AnchorSelect → AnchorPair → AnchorCriterion`, ni hipótesis ausente en `finite_shift`, ni contraejemplo en los extremos. La correspondencia con (6), (9) y (10) de B‑171 es fiel y en dos puntos más fina. La aritmética del §7 y del margen asintótico se confirma con el dígito indicado. El resultado es **condicional**: su valor depende enteramente de (i) y (vi).

**Siguiente paso concreto**: formalizar (7)/(8) —la gran criba por separación de frecuencias `k/p`— como teorema que produzca `QuadraticBound H P (centered a M (density M)) ((H+3Q²)·b₁)`; es la única hipótesis que, demostrada, convierte `finite_shift` en incondicional salvo (13). En paralelo, exhibir las definiciones de `Sync.off`/`Sync.hit` para cerrar la única laguna de lectura detectada.
