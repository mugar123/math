# Dictamen de revisión independiente — B-181 (segunda fase)

**Revisor:** agente distinto del autor. Copia `cf8b1c41998d35c50e4108f1dfb024b0540859ec`, versiones 28/6/47. **No he ejecutado ningún comando ni Lean**; toda la verificación es lectura de las fuentes con las huellas indicadas en el encargo. Contrasto mi lectura ciega registrada (`lectura23/lectura.md`, `43fecf32…`) con los seis módulos completos, las firmas de `premisas.txt` y el informe de autor (`3ab93d52…`).

## 1. Correspondencia entre el informe y el código

La desigualdad (1) del informe reproduce fielmente `Sieve.quadratic` desplegando `QuadraticBound`, `centered`, `density` y `constant`: suma sobre `h ∈ range H` (no promedio), constante `(2+2(2π)²)H·b = (2+8π²)Hb`, uniforme en `a`, en `c`, en las listas y en `P`. Las cinco etapas de la §2 del informe se corresponden una a una con `SieveGrid`, `SievePerturb`, `SieveNodes`, `SieveMenus` y `SieveQuadratic`, en ese orden de dependencia (`SieveMenus` importa además `AnchorPair`; `SieveQuadratic` importa `AnchorCriterion`). No he hallado ninguna afirmación del informe sin respaldo en los módulos, ni ninguna hipótesis del código omitida en la prosa. En particular la §1 enuncia explícitamente la diagonal `p·q ≤ H` «incluidos los iguales», que es exactamente `hs` de `quadratic`.

Comprobaciones aritméticas que rehíce a mano:

- **Constante.** `perturb` concluye `(2+2L²)·N·∑‖a‖²`. En `separated` se instancia `N := H`, `L := 2π` porque `phase_close` da `‖d−1‖ ≤ 2π/H`; eso coincide carácter a carácter con `constant H = (2+2*(2*π)^2)*H`. No hay factor perdido ni duplicado: el sumando `2‖z‖²` aporta `2NA` y el término de pasos aporta `2N·(N·(L/N)²A·N/N)=2L²NA`.
- **`node_order`.** La contradicción por `linarith` es lineal en los monomios `{Hlp, pqD, pq, Hkq, H}`: de `hh`/`h₁` sale `Hlp < pqD+pq`, de `h₂` `pqD ≤ Hkq`, de `hH` `pq ≤ H`, luego `Hlp < Hkq+H`, contra `h₃`. Correcto. Matemáticamente: `k/p < l/q` con `pq ≤ H` da separación `≥ 1/H`, luego los suelos `⌊Hk/p⌋` son estrictamente crecientes.
- **`angle_bounds`, `phase_factor`, `phase_close`.** `0 ≤ k/p − ⌊Hk/p⌋/H ≤ 1/H` y `e(k/p) = e(node/H)·e(ángulo)`; la cota `‖e^{i2πx}−1‖ ≤ 2π|x|` se usa con el signo correcto (`hl` garantiza el valor absoluto).
- **`menu_energy` y `coeff_energy`.** `grid_energy` con `N = p`, `S = M p`, nodos `z` (inyectivos por `hm : z < p`) da `∑_{k<p}‖menuSum‖² = p·|M_p|`; dividiendo por `p²` sale exactamente `θ_p`, y borrar el modo cero solo baja. El informe dice «a lo sumo θ_p»: es correcto (el valor exacto sería `θ_p−θ_p²`).
- **`zero_coeff`, `centered_wave`.** El modo cero vale `θ_p` y se resta una sola vez; `centered` queda con la misma `θ = density M` que exige `finite_shift`.
- **`label_expansion`/`label_energy`.** La suma sigma reindexa sin pérdida y `∑‖c_p u_{p,k}‖² ≤ b∑c_p²`. El encadenado final de `quadratic` es una cadena de desigualdades válida con `0 ≤ constant H`.

**`menu_shift` es una instanciación estricta de `finite_shift`**, con `D := constant H * b₁` y `hq := quadratic …`. Respecto de la firma de `finite_shift` que recoge `premisas.txt`, `menu_shift` añade `hH`, `hs` y `hb₁` (esta última solo para `0 ≤ D`) y elimina `hD` y `hq`. No se altera ninguna otra hipótesis escalar ni la conclusión. Uso aquí `finite_shift` dentro del alcance ya admitido en B-177 (traslado único `a_p+h`, `0 ≤ h < H`, representantes `0..p−1`, parte en la conclusión, masa `≤ m`). **`loss_forced` es el contrarrecíproco limpio**: `by_contra!` produce `lost ≤ W`, `menu_shift` da `h` y `A`, y `translate a h` cumple literalmente la premisa de pertenencia de `hcap` (`translate a h p = (a p + h) % p`), de modo que `ht.not_ge (hcap …)` cierra. La dependencia de `degree A b x` solo en `b|A` no se necesita siquiera: la elección es la propia traslación.

## 2. Reservas de la primera fase: resolución

**(a) `success` / `flag` (objeción nº 1).** Sigue **sin estar en las fuentes**: `OverlapKernel.lean` y `AnchorAverage.lean` no se aportaron, y `complete_wave` la cierra con `simp [hv, flag, success, hpn]`. Resolución parcial pero suficiente en dos sentidos. Primero, *para la validez de `menu_shift`/`loss_forced` es irrelevante*: tanto `quadratic` como `finite_shift` hablan del mismo símbolo `centered a M (density M)`, así que la instanciación es correcta sea cual sea la definición de `success`. Segundo, *si los módulos compilan* (extremo que afirma el autor y que debe comprobar el orquestador), `complete_wave` fuerza `flag a M h p = 1_{(a_p+h) mod p ∈ M_p}`, pues el cálculo de la izquierda da exactamente `p⁻¹·(if (a p+h)%p ∈ M p then p else 0)`. Es decir, la compilación certifica la semántica; la lectura por sí sola no. **Reserva conservada como lectura parcial**, con consecuencia acotada: afecta a la interpretación de (1) como enunciado sobre indicadoras (§1 del informe), no a la cadena deductiva.

**(b) Asimetría de `node_inj` (hipótesis `0<k`, `k<p` solo en el primer índice).** **Resuelta.** La prueba obtiene `kq = lp` por tricotomía usando `node_order` en ambos sentidos, y de `¬p∣k` (que solo necesita `0<k<p`) deduce `p∣q`, luego `p=q` y `k=l`. No se requiere acotar `l`. En `separated` la inyectividad se aplica correctamente: `hk, hk'` salen de `mem_labels` del primer punto y basta `hq' : q ∈ P` del segundo.

**(c) Vacuidad y signo de `W` (objeción sobre `W<0`).** **Corrijo mi lectura ciega.** De `hmargin` se sigue siempre `b₀>0`, `Z² < H b₀²` *estricto* y `lowerCount > 0`; pero **`P ≠ ∅` solo se sigue si `W ≥ 0`**. En `menu_shift` eso está garantizado por `hw`, porque `lost` es un natural: `0 ≤ lost ≤ W`. En `loss_forced` no hay `hw` y `W<0` es admisible; comprobé el caso límite: con `P = ∅`, `W = −100`, `H=1`, `K=0`, `b₀=1`, `Z=0`, `c=2`, `m=0`, todas las hipótesis (incluida `hcap`, trivial) se cumplen y `Margin` se satisface — pero la conclusión `W < lost = 0` también es cierta. **No hay falsación.** Si `menu_shift` no llevara `hw`, el mismo juego de parámetros lo refutaría (daría `0 < 0`): `hw` no es decorativa, es la hipótesis que bloquea esa degeneración.

**(d) Tensión de escalas (objeción nº 2: ¿hipótesis no vacías?).** No queda cerrada con una prueba, pero sí con una instancia heurística consistente que no detecta obstrucción. De `hs` sale `p² ≤ H` y de `lowerCount>0` sale `H·‖P‖² < n(‖P‖²−diag)`, luego **`H < n` y por tanto `p < √n`**: combinado con `Admissible` (`p > n^{9/25}`), el criterio solo es utilizable en la banda `n^{0,36} < p < n^{0,5}`, no en todo `p ≤ n`. Con `P ⊆ (P₀,2P₀]`, `P₀ ≈ n^{0,4}`, `H = 4(2P₀)²≈n^{0,8}`, `b₀=b₁=b` constante, `Z ≈ b·2P₀`: `weight ≍ 1/log n`, `diag ≍ n^{−0,8}·|P|`, y los tres sumandos de `Margin` quedan `≍ n^{1,6}/log²`, `≍ n^{0,6+0,8}`, `≍ n^{1,7}b^{3/2}/log²` frente a un miembro derecho `≍ n^{1,8}b³/log²`. Hay holgura polinómica. **Esto no sustituye a la verificación escalar con los parámetros de B-171**, que sigue pendiente, pero descarta que `Margin ∧ hgap ∧ hL` sea trivialmente insatisfacible.

**(e) Restas truncadas.** Confirmadas: `lost` suma `max(deg−1,0)` sobre `[1,n]` (`List.range' 1 n` ↔ `Icc 1 n` del recuento, dominios coherentes) y `B 0=B 1=B 2=0`, `B d=(d−1)(d−2)/2` para `d≥1`. Con `K ≥ 0`, `hcap` no es trivial. El informe («la pérdida es la suma del exceso de incidencias, sin dividir por n») es exacto.

## 3. Falsación en casos límite

- **Diagonal.** Sin `p=q` en `hs`, `P={3}`, `H=1`: `node 1 3 1 = node 1 3 2 = 0`, la inyectividad falla y `separated` se rompe. El ejemplo del informe (§4) es correcto y además necesario: la diagonal es la única fuente de `p² ≤ H`.
- **`z < p`.** Con `M_p = {0,p}` fallarían `one_term` (hipótesis `hz`) y la inyectividad de `menu_energy`; el indicador se duplicaría. Correctamente excluido.
- **`c = 1`.** `hgap` fuerza `b₁·weight P ≤ 0`, incompatible con `b₀>0` y `P≠∅`; el rango útil es `c>1`, `m ≥ c b₁ weight P/(c−1)`.
- **`b₁ = 0`** (listas vacías) es incompatible con `b₀>0` cuando `P≠∅`; `quadratic` en cambio sí admite listas vacías y `P=∅` (`0 ≤ 0`).
- **`h = 0`** y `H = 1` no usan restos negativos; `(a p + 0) % p` es legítimo.
- **`P = ∅` en `quadratic`**: ambos miembros nulos aunque `b<0`. Sin consecuencias.

## 4. Lo que queda fuera

Separo explícitamente, como pide el encargo, **la cuestión combinatoria abierta**: `hcap` —la existencia, para cada `n` grande, de listas `M` con tope simultáneo de ternas ancladas para toda parte de masa `≤ m`— **no se demuestra ni se aborda aquí**, y la criba no la implica. Igualmente pendiente: la verificación escalar de `Margin` con los parámetros de B-171, y la formalización/comprobación externa de axiomas y compilación (33 consultas `#print axioms`, Lean 4.36.0) que el autor reporta y yo no puedo confirmar.

## 5. Dictamen

**Correspondencia:** fiel; informe y código coinciden en hipótesis, constante, normalización (suma en `h`, sin dividir por `n`), orden de cuantificadores y orientación `a_p+h`.
**Validez:** la cadena `orthogonal → grid_energy → perturb → separated → quadratic → menu_shift → loss_forced` es correcta en todos los pasos que pude reconstruir; no hallé hipótesis ausente, contraejemplo ni degeneración que haga falso alguno de los tres enunciados. `quadratic` descarga genuinamente la hipótesis cuadrática de B-177 con constante absoluta `2+8π²`.
**Alcance:** condicionado a (i) la definición de `success`, verificable solo por compilación —**lectura parcial declarada**—, y (ii) `finite_shift` como caja negra en su alcance admitido en B-177. El criterio resultante solo opera con `n^{9/25} < p < √n` y `p_max² ≤ H < n`.
**Siguiente paso sugerido:** aportar `OverlapKernel.lean`/`AnchorAverage.lean` para cerrar la reserva (a), y una ficha nueva que fije parámetros concretos `(n,H,P,b₀,b₁,Z,W,K,c,m)` verificando `Margin` con aritmética exacta en la banda de B-171.
