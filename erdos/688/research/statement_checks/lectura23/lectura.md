# Lectura ciega — B-181: `quadratic`, `menu_shift`, `loss_forced`

Fuente: `research/statement_checks/lectura23/tipos.txt`, SHA‑256 `7620abc201d63330debb7a9aa3d14f2cac9cfb44c0f4402c7a163d007f45a1d2`. Copia `cf8b1c41`, versiones 28/6/47. No he ejecutado nada; leo solo los tipos.

## 1. Lectura literal de `quadratic`

**Datos.** `H : ℕ`, `P : Finset ℕ`, `M : ℕ → Finset ℕ` (un «menú» de residuos por primo), `b : ℝ`.

**Hipótesis.** (i) `0 < H`; (ii) todo `p ∈ P` es primo; (iii) *condición de separación* `∀ p q ∈ P, p·q ≤ H` — nótese que incluye `p = q`, luego `p² ≤ H` para cada `p ∈ P`; (iv) `∀ p ∈ P, ∀ z ∈ M p, z < p` (los menús son sistemas de residuos genuinos); (v) `∀ p ∈ P, density M p ≤ b`, con `density M p = |M p| / p`. Luego, **para todo** `a : ℕ → ℕ`.

**Conclusión.** `QuadraticBound H P (centered a M (density M)) (constant H * b)`, es decir, desplegando ambas definiciones:

$$\forall c:\mathbb N\to\mathbb R,\quad \sum_{h<H}\Big(\sum_{p\in P} c_p\big(\mathrm{flag}(a,M,h,p)-\tfrac{|M_p|}{p}\big)\Big)^{2}\;\le\;(2+8\pi^{2})\,H\,b\sum_{p\in P}c_p^{2}.$$

Normalizaciones y orden: la constante `constant H = (2+2(2π)²)·H` **no depende de `a` ni de `c`**, y `a` está cuantificado *después* de todas las hipótesis; el vector `c` está cuantificado dentro de `QuadraticBound`, de modo que la desigualdad es uniforme en `c`. `c` se define sobre todo `ℕ`, pero solo sus valores en `P` intervienen en ambos miembros: no hay normalización implícita de `c` (ni `‖c‖₂=1` ni soporte).

**Qué es `flag`.** El extracto define `flag = success a M h p` pero **`success` no aparece en la fuente**: es la primera ambigüedad real. Su valor queda, sin embargo, determinado por `one_term` + `complete_wave`: el cálculo de `∑_{k<p} p⁻¹ζ_p^{k a_p}\overline{\mathrm{menuSum}}\,ζ_p^{kh}` da el indicador de `(a p + h) mod p ∈ M p`. Es decir, `flag` es la función indicadora del «acierto» del menú tras el desplazamiento `h`, y `centered` la resta de su media `|M_p|/p`. Objeción comprobable nº1: la revisión posterior debe verificar que la definición real de `success` coincide con ese indicador; si difiriera (p. ej. contando multiplicidad), `complete_wave` sería falso y toda la cadena se rompe.

**Cadena de implicaciones.** `orthogonal → grid_energy`; `wave_split + norm_sq_split + step_energy + grid_energy → perturb` (con `N = H`); `node_inj + phase_factor + phase_close → ` aplicar `perturb` con `L = 2π` y `j = node H p k`, lo que da `separated` con exactamente `constant H = (2+2L²)H`: la constante es coherente. `one_term → complete_wave → centered_wave`; `coeff_energy → label_energy`; finalmente `label_expansion + label_energy + separated → quadratic`, con `D = constant H · b` procedente del `b` de `label_energy`. Es decir, `quadratic` es una *consecuencia* de los lemas previos, no un axioma nuevo.

## 2. Lectura literal de `menu_shift`

Fijados `n, H, P, a, M` y reales `W, c, m, K, b₀, b₁, Z`, con:

1. `hP`: todo `p ∈ P` es **admisible**: primo, `n⁹ < p²⁵` y `p ≤ n`; luego `n^{9/25} < p ≤ n`.
2. `hH`, `hs` (misma separación `pq ≤ H`), `hm` (menús en `[0,p)`).
3. `hd`: para todo `p ∈ P`, `b₀ ≤ |M_p|/p ≤ b₁` y `|M_p| ≤ Z` (cota **absoluta**, no relativa).
4. `hw`: `lost n P a ≤ W`, donde `lost = ∑_{m=1}^{n} (degree P a m − 1)` con **resta truncada en ℕ**: es `∑_m max(deg−1,0)`, no `∑_m (deg−1)`. Es el exceso de colisiones, nunca negativo.
5. Signos y regularidad: `0 ≤ b₀`, `0 ≤ b₁`, `1 ≤ c`, `0 ≤ K`, `hL : Z² ≤ H b₀²`, `hgap : c·b₁·weight P ≤ (c−1)m`, y `hmargin : Margin n H P W (constant H · b₁) c K b₀ b₁ Z` — obsérvese que el parámetro `D` de `Margin` se **instancia** con la `D` de `quadratic` evaluada en la cota superior `b₁`.

**Conclusión (orden de cuantificadores).** `∃ h < H, ∃ A ⊆ P` tal que: `weight A ≤ m`; `∀ p ∈ A, (a p + h) % p ∈ M p` (todos los primos de `A` «aciertan» simultáneamente con ese mismo `h`); y `K < ∑_{x=1}^{n} B(degree A (translate a h) x)`. El conjunto `A` depende de `h`. Con `B d = C(d,2) − (d−1)` en ℕ truncada: `B 0 = B 1 = B 2 = 0` y `B d = (d−1)(d−2)/2` para `d ≥ 1`; es un conteo de «exceso de coincidencias», no de pares.

## 3. Lectura literal de `loss_forced`

Mismas hipótesis que `menu_shift` **salvo** que se elimina `hw` y se añade

`hcap`: para **todo** `A ⊆ P` con `weight A ≤ m` y **toda** `b : ℕ → ℕ` con `b p ∈ M p` para `p ∈ A`, se tiene `∑_{x=1}^{n} B(degree A b x) ≤ K`.

**Conclusión:** `∀ a : ℕ → ℕ, W < lost n P a`. Aquí `a` está cuantificado *en la conclusión*, no en las hipótesis (contraste con `menu_shift`, donde `a` es fijo).

`loss_forced` es exactamente el **contrarrecíproco** de `menu_shift`: si existiera `a` con `lost ≤ W`, `menu_shift` daría `h, A` con `∑ B > K`, y `b := translate a h` satisface `b p ∈ M p` en `A`, contradiciendo `hcap`. La deducción es limpia porque `degree A b x` solo depende de `b|A`.

## 4. Vacuidad, casos límite y objeciones a contrastar

- **`hgap` degenera en `c = 1`:** da `b₁·weight P ≤ 0`, y como `b₁ ≥ 0` y `weight P ≥ 0`, fuerza `b₁ = 0` o `P = ∅`. El rango útil es `c > 1`, con `m ≥ c b₁ weight P/(c−1)`.
- **`hmargin` + `hL` fuerzan desigualdades estrictas.** El miembro izquierdo de `Margin` es suma de tres términos no negativos (`H(K+|P|²) ≥ 0`, `n c² D diag/2 ≥ 0`, raíz ≥ 0). Por tanto el derecho, `lowerCount · ((H b₀² − Z²) b₀)`, es **estrictamente positivo**: se deduce `b₀ > 0`, `Z² < H b₀²` (estricto, no solo `hL`) y `lowerCount > 0`, luego `P ≠ ∅`. Buen antídoto contra la vacuidad trivial, pero también una restricción fuerte que conviene exhibir con parámetros concretos.
- **Tensión de escalas.** De `|M_p| ≤ Z` y `|M_p|/p ≥ b₀` sale `p b₀ ≤ Z`, y con `Z² < H b₀²`, `p² < H`: más fuerte que `hs`. Además `hP` da `p > n^{9/25}`, luego `H > n^{18/25}`. Pero `lowerCount > 0` exige `n(weight²−diag) > H·weight² + 3|P|² + 2W`, esto es, `n ≳ H`. **Objeción comprobable nº2:** ¿existe algún `(n,H,P,b₀,b₁,Z,W,K,c,m)` que satisfaga simultáneamente `Margin`, `hgap` y `hL`? El término con raíz, `√(upperCount·|P|²·D·(H b₁²+Z²)) ≈ |P|·weight·b₁^{3/2}H·√(n/2)`, frente a `lowerCount·H b₀³ ≈ n·weight²·H b₀³/2`, pide `n ≳ |P|² b₁³/(weight² b₀⁶)`: debe exhibirse una instancia no vacía.
- **Asimetría en `node_inj`:** se exige `0 < k` y `k < p` solo para `k`, no para `l`. Es sanable (`node` es creciente en el índice, y `l ≥ q` da `node ≥ H`), pero conviene verificar que la prueba de `separated` no necesita la versión simétrica.
- **Restas truncadas** en `lost` y en `B`: cualquier lectura «con signo» de estas cantidades en el blueprint sería una discrepancia. Con `K ≥ 0`, `hcap` no es trivialmente cierta.
- **`W` sin cota inferior:** si `W < 0`, `loss_forced` es trivial (`lost ≥ 0`); `hmargin` lo excluye solo indirectamente vía `lowerCount > 0`.
- **Menor:** `quadratic` con `P = ∅` es trivialmente cierto (`0 ≤ 0`), y `b` podría ser negativo solo si `P = ∅`; sin consecuencias.
