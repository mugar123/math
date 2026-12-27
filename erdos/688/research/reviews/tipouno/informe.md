# Revisión ciega R140 · tipo I sin divisores pequeños (B-140)

Primer veredicto (antes de atacar la prueba, 2026-12-26T09:08:48Z): el enunciado es plausible y del tipo esperable (Green–Tao–Ziegler + Teräväinen para sumas de tipo I con divisores sin factores pequeños, donde (1) elimina las mayores arcos). Riesgos a vigilar: usos de T fuera de rango (intervalos que empiezan cerca de 1, pesos), extracción de caracteres globales a partir de dilataciones, y el caso d=1.

---

Revisor: trabajador Orca `task_4e1ce97b22f8` (R140), familia Claude (Opus). Fecha: 2026-12-26. Tiempo: ≈40 min.

## Insumos y controles mecánicos

- Carpeta congelada: `/workspace/Erdos688/.jobs/revision_tipouno/`. `sha256sum SHA256SUMS` = `01f34897c309c6d50361ee92527e73997a3d426d36e2baee42a675a759a916e2`, que coincide con el digest del encargo. `sha256sum -c SHA256SUMS` da OK en los 11 ficheros, antes y después de la revisión (no se alteró nada).
- Leídos: `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, `documentacion.txt` y `originales.txt`. La fuente T es `uniform.txt` (sha256 `8b771a71…f0428f7`, coincide con originales.txt; arXiv:2610.03707v2). Contrasté en T las líneas 50–65, 270–930 y 2700–2902. No leí `uniform.pdf` (su hash coincide). No leí los demás ficheros del manifiesto (`688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log`, `revision-2350.md`) para mantener la revisión ciega frente a veredictos previos. Tampoco leí Kanvas, el chat ni otras revisiones.
- `python3 -I verificar.py`: `CONTROL_OK n=16384 divisores=15 recuentos=17280 margen_min=1/17`, código 0. Con `--self-test`: `VIOLATION: d=2 a=2 q=2 L=40 count=40 …`, código 10. Con `-O`, las dos modalidades dan el mismo resultado (el script no usa `assert`).
- `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/tipouno/recibo_revisor.json --timeout 10 --mem 2G`: PASS. `script_sha256` = `ca68ae42…6bfd55` y `stdout_sha256` = `9c1d2133…31341`, idénticos a los del recibo congelado.
- `packet_gate.py check --packet-dir …/paquete --strict-warnings`: `RESULT: PASS (0 error(s), 0 warning(s))`, sin `constants.json`.
- Alcance del verificador: solo comprueba la expansión por divisores y la cota de recuento (1) en un ejemplo finito con q ≤ N^δ = 4. No certifica nada asintótico, como el propio informe declara.

## Enunciado (comprobado antes de la prueba)

Para s ≥ 2 y δ, A, K, c, C fijos, I ⊂ [1,CN] con |I| ≥ cN, y f = 1∗c en I con |c_d| ≤ 1, soporte d ≤ N^{1−δ} formado por enteros N^δ-rugosos y |f| ≤ K en I, se afirma ‖f−μ‖_{U^s(I)} ≤ (log N)^{−A}, con μ = Σc_d/d. La norma es la de T (extensión por cero y normalización por ‖1_I‖).

- No es vacío ni trivial. Ejemplos con c_p = 1 en primos de (N^δ, N^{1−δ}] (f = ω restringida, K = 1/δ) o con la evitación de banda de la sección final cumplen las hipótesis y tienen ‖f−μ‖_{L²} ≍ 1.
- Plausibilidad: sin la rugosidad, f = 1_{2|m} tendría correlación 1/2 con e(m/2) y el enunciado fallaría. La rugosidad y (1) eliminan exactamente los arcos mayores de módulo ≤ N^δ. Un divisor aislado p ~ N^{1/2} da ‖1_{p|m}−1/p‖_{U²} ≍ p^{−3/4}. No encontré ningún contraejemplo.
- δ ≥ 1/2 fuerza el soporte {1} y f−μ ≡ 0. Correcto.
- La constante N₀ depende solo de (s, A, δ, K, c, C) y no de los c_d. Lo comprobé en cada paso: todas las pérdidas son de clase Z = exp((log log N)^{O(1)}), en un número de rondas acotado en función de s.
- Intervalos de longitud comparable: se permite que I empiece en 1. Por eso no se aplica la Prop. 4.3 de T, que exige 2 ≤ H ≤ X. El informe lo justifica bien y sustituye la Prop. 4.3 y el Lema 4.2 por un argumento directo, que reviso abajo.
- Admite c_d complejos. No se usa que sean reales.

## Revisión por secciones

**Escala de pérdidas.** Con λ = (log N)^{−A}/(2K+2), el Lema 3.9 da D ≤ (A log log N + O(1))^{A_k} y M, ρ^{−1} ≤ exp(…). Q = (M/ρ)^{D^{C}} queda en la clase Z, y Z^{D^{O(1)}} también. Correcto.

**(1) y normalización.** Para q ≤ N^δ, cada d del soporte con d > 1 es coprimo con q. En L términos consecutivos de la progresión, el número de múltiplos de d difiere de L/d en menos de 1. Hay a lo sumo N^{1−δ} índices, lo que da (1). De ahí |μ| ≤ K + N^{1−δ}/(cN) ≤ K+1, |f−μ| ≤ 2K+1 y |b_d| ≤ 1. La identidad w = b∗1 en I es exacta. La comprobación frente a la Def. 4.1 de T es correcta (variación TV(N;1) de la constante 1 igual a 1), aunque al final no se usa.

**Entradas de T.** Coteje enunciados e hipótesis:
- Lema 3.9 (465–488) y Lema 3.10 (494–523): coinciden con lo citado.
- Lema 3.12 (588–612): t = 1, período ≤ R, ε (R,I)-suave en la Def. 3.7, h polinomial en el núcleo con la filtración inducida.
- Teorema 3.13 (671–730): el informe no usa el enunciado. Usa la conclusión intermedia de la prueba (líneas 700–719): una lista de caracteres η con |η| y ‖η∘g‖_{C^∞} ≤ Q₀ y (3.10) para su núcleo común, con paso ≤ l−1 cuando dim G^{(l)} = 1. Esa conclusión está demostrada en T, pero T la toma de [7, Theorem 4] de Leng («The same theorem gives (3.10) for G*»). Ver hallazgo 1.
- Restricción geométrica (2843–2902, (7.13)): el uso es correcto. γ₀Γγ₀^{−1} = vΓv^{−1} cuando γ₀ ∈ vΓ. El núcleo de caracteres horizontales contiene [G,G] y por tanto es normal. Si λ ∈ L∩vΓv^{−1}, entonces λv ∈ vΓ y el test está bien definido.

**Inicio del descenso.** Una progresión con suma ≥ N/Z tiene longitud ≥ N/Z y paso ≤ Z < N^δ, así que el paso cero contradice (1). Aplicar el Lema 3.10 al peso w1_P en todo I conserva la misma P. Correcto.

**Estimaciones escalares.** Las rehice una a una.
- Caso base: con β = ‖bα‖ ≤ 2E, en cada clase módulo b los puntos forman una progresión real de paso β. El recuento total es ≤ (Yβ+2b)(2E/β+1) = O(YE + b + bE/β). Como YE ≤ Y·N^{−κ'} = o(Y/Z) y b ≤ 2Z = o(Y/Z), se obtiene β ≪ Z²E/Y. Correcto (requiere Y/Z ≥ 2 para el hueco entre soluciones consecutivas).
- Inducción j > 1, primera viñeta: hay ≫ Y²/Z² pares ordenados y cada h admite ≤ Y pares, luego ≥ Y/Z' diferencias buenas. El coeficiente superior de Δ_h p es jhθ. Tras el palomar en b₀, el error ZE/Y^{j−1} sigue siendo ≤ N^{−κ''} y el caso base da ZE/Y^j. Correcto.
- Segunda viñeta: el desarrollo |Σ|² = |J| + 2Re Σ_{h>0} … es correcto. Para j ≥ 2, Z/Y^{j−1} ≤ N^{−κ/2}. Correcto.

**Extracción de progresiones dilatadas.** P_d es vacío o una progresión, y su paso es ≤ CN/(d(L_d−1)) ≤ Z. Al descartar las sumas menores que N/(4UZ) quedan ≥ U/Z índices con L_d ≥ Y/Z y media ≥ 1/Z. Además Y = N/U > N^δ. Un bloque que contiene un d > 1 del soporte tiene U ≥ N^δ/2. Los bloques sin soporte tienen suma cero, así que el bloque elegido es el de d = 1 (U = 1/2, Y = 2N) o uno con U ≥ N^δ/2. Correcto, y elimina el régimen intermedio.

**Paso no abeliano (l ≥ 2).** Este es el paso que carga el peso. Lo revisé línea a línea.
- La composición afín es polinomial porque ∂_h(g∘φ) = (∂_{dq_d h} g)∘φ.
- El Teorema 3.13 se aplica con τ⁻¹ ≤ Z y L_d ≥ N^δ/Z > Q, así que el caso de longitud corta no ocurre.
- Las coordenadas duales son enteras. Hay ≤ (2Q+2)^{D²+D} ≤ Z listas, y el palomar deja ≥ U/Z índices con la misma lista.
- Coeficientes: desarrollé a_d·binom((x−t_d)/q_d−1, i) = (r!/i!)·q_d^{r−i}·Π(x−c_k), con c_k = t_d + q_d(1+k) y coeficientes enteros. El error en grado j es ≤ a_d·|e_i|·(|t_d|+rq_d)^{i−j} ≪ Z·Z/Y^i·(ZY)^{i−j} = Z/Y^j. Así ‖a d^j θ_j‖ ≤ Z/Y^j.
- a_d = r!·q_d^r no depende de η, así que basta un único palomar.
- La estimación en d en (U,2U], con E = Z/Y^j ≤ N^{−δ/2}, da Z/(UY)^j = Z/N^j.
- La cota ‖b_η η∘g‖_{C^∞(I)} ≤ Z vale también para I que empieza en 1.
- Este argumento sustituye correctamente la extrapolación ([7, A.12]) y la concatenación ([10, Cor. 2.4]) del Lema 4.2 de T: la parametrización de P_d cubre una fracción ≥ 1/Z de [1, CY] y |t_d| ≤ ZY.
- Lema 3.12 en I y troceado en O(B₀⁵) piezas. Por invariancia a derecha, d_{G/Γ}(ε(m)x, ε(m₀)x) ≤ d_G(ε(m), ε(m₀)) ≤ R/(100B₀⁴). El error total es ≤ H/(100B₀²) frente a una correlación ≥ H/B₀, lo que deja una pieza ≫ H/B₀⁶.
- Se recupera (2) en L/(L∩vΓv^{−1}), de paso ≤ l−1, dentro de P ⊂ I. Correcto.

**Toro y orden dos.** G = ℝ, Γ = ℤX₁ y ξ = k·(coordenada), así que F(g(m)Γ) = F(Γ)·e(k·g(m)), con F(Γ) ≠ 0.
- La segunda estimación con longitud L_d ≥ N^{δ/2} da ‖b'q_d^j d^j θ‖ ≤ Z/L_d^j ≤ Z/Y^j.
- El palomar y la estimación en d dan ‖bθ‖ ≤ Z/N^j.
- e(am^j/b) es constante en cada clase. La variación de e(σm^j) en [1,CN] es ≤ Z, y la sumación por partes deja una clase y un prefijo, que siguen siendo una progresión en I.
- Hay ≤ r iteraciones hasta grado 0, que contradice (1).
- Para s = 2 basta este caso. Correcto.

**Aplicación.** Para m ≤ CN no caben k primos de la banda, así que la expansión truncada es exacta. Las condiciones δ < u/C₀ y δ < 1 − (k−1)v/C₀ garantizan rugosidad y soporte, con el redondeo de N absorbido para n grande. K = 1. Cambiar μ por la media empírica cuesta O(N^{−δ}), con ‖c·1‖_{U^s(I)} = |c|. Correcto. El alcance declarado es honesto: no incluye la transferencia multilineal ni las preguntas de Erdős.

## Hallazgos

1. [wording · dependencia] Entrada 3: el informe usa una conclusión intermedia de la prueba del Teorema 3.13 de T (líneas 700–719), no su enunciado. Esa conclusión (la lista de caracteres y (3.10) para su núcleo) procede de Leng [7, Theorem 4]. `documentacion.txt` admite lo demostrado en T, así que no es una objeción. Aun así, la base de confianza real incluye [7, Thm 4] tal como T lo cita, y no lo contrasté con [7]. Reparación: hacerlo explícito en el ledger («T, prueba del Teorema 3.13 → [7, Thm 4]»). (Comprobado: sí, la cita en T es literal.)
2. [cosmetic] Estimaciones escalares: el caso base necesita Y/Z ≥ 2 para el hueco entre soluciones consecutivas, y absorbe constantes (por ejemplo 16Z²) en Z. Está implícito en «para N grande». Reparación: ninguna necesaria.
3. [cosmetic] Toro: la segunda estimación produce Z/L_d^j, no Z/Y^j. La conversión usa L_d ≥ Y/Z y absorbe Z^j. Está implícito. Reparación: ninguna necesaria.
4. [cosmetic] Extracción: el paso de P_d es q/gcd(d,q) en general (igual a q si d > 1 está en el soporte). El informe acota q_d por el span, lo que basta.

No encontré errores, contraejemplos ni lagunas sustantivas.

## Veredicto final

**Sin objeción** (que no es lo mismo que «correcto») para el enunciado de B-140 en el digest `01f34897c309c6d50361ee92527e73997a3d426d36e2baee42a675a759a916e2`, admitiendo lo demostrado en T v2 como indica `documentacion.txt`.

Separación pedida:
- Auditoría del paquete: SHA256SUMS OK, packet_gate run PASS con stdout y hash del script idénticos, packet_gate check --strict-warnings PASS.
- lean_gate: no aplica; no hay Lean en el paquete y no lo ejecuté.
- Revisión entre familias: esta revisión, de la familia Claude, no encuentra objeciones.
- Problema original: Erdős 688 sigue abierto. Este lema es una pieza auxiliar (uniformidad de tipo I) y no prueba ninguna parte de 688.

## Qué no comprobé

- Las pruebas internas de T (Lemas 3.9, 3.10 y 3.12, Teorema 3.13 y (7.13)). Solo cotejé sus enunciados, hipótesis y versión.
- Los resultados de Leng [7] y de Leng–Sah–Sawhney [8], y el uso de [7, Lemas B.6, B.13 y B.15] en (7.13).
- El PDF de T, más allá de su hash.
- El contexto «control-0837» y los ficheros del manifiesto ajenos al paquete (véase arriba).
- Ninguna formalización en Lean.
