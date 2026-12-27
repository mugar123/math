# Revisión ciega R85 · B-85 «Una propuesta por primo en cualquier orden y sin información inicial»

Revisor: asiento revisor Orca `f3594c17`, Claude Opus 5.5 (familia Anthropic). Fecha: 2026-12-26. Tiempo dedicado: unos 40 minutos.

**Digest revisado:** SHA-256 de `SHA256SUMS` = `a1f0936faaad40fc475bcde58bcec0f7bd586c481d93a0996916d72349c59dbd`. He cotejado el digest y he ejecutado `sha256sum -c`. Los nueve ficheros del manifiesto dan OK, entre ellos `paquete/informe.md` (`984d22c2…4104436`), `paquete/verificar.py` (`dad3cfc1…c08cb3`) y `paquete/gate0_receipt.json` (`083162d181b0834baca6cce7e3ee56414ded59672bdda1cb2071e28088b801c1`).

Ficheros leídos: la skill blind-review, `enunciado.txt` y los tres ficheros de `paquete/` completos. De los anexos del manifiesto (`688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log`, `revision-2350.md`) solo he leído el principio, después de fijar el primer veredicto. Ninguno trata la afirmación B-85 ni ha influido en el juicio. No he leído nada de Kanvas, del chat compartido ni del historial del ítem.

Primer veredicto: escrito en `primer_veredicto.md` a las 2026-12-26T02:17:28Z, antes de leer el verificador, el recibo y los anexos. Era «sin objeción matemática; posibles objeciones de redacción».

---

## A. Auditoría del paquete (Gate 0)

| Comprobación | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | `a1f0936f…c59dbd`: coincide con el digest del encargo |
| `sha256sum -c SHA256SUMS` | 9/9 OK |
| `python3 -I verificar.py --self-test` (control negativo con el signo de G invertido) | sale con código 10 y `VIOLATION: diferencia de precios en (5) 7 5 3 0`. El control negativo detecta la corrupción |
| `python3 -I -O verificar.py` | código 0. Usa `need`/`SystemExit` y no `assert`, de modo que `-O` no lo desactiva |
| `packet_gate.py run --script <abs>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, exit 0 |
| `stdout_sha256` del revisor frente al recibo congelado | `8a3d039d96d77e31cbe8581e1ed9e9c0645bce75d94ad6d5095d35495e05561b` en ambos: **coincide** |
| `script_sha256` del revisor frente al recibo congelado | `dad3cfc12982246d832199ec875508be5e3c6f3920b3ec8f7d126a9721c08cb3` en ambos y en el disco: **coincide** |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. Se omite `constants` porque el paquete no trae ese fichero |

Alcance del verificador. Recorre exhaustivamente todas las respuestas y órdenes de 612 partidas pequeñas (n ∈ {7, 13, 31, 37}, tres etiquetas, δ = 1/3). Comprueba con fracciones exactas la causalidad de las propuestas, el cambio exacto L(prop) − L(real), (6), (8), (9), (10), la media geométrica y (3). Comprueba también los márgenes 95,76 % y 95,72 % con cotas racionales de log. Tiene tres limitaciones, que no son objeciones:
- usa `bit_length((n+2)n²)` en lugar de C = log((n+2)n²). La cota que comprueba es más débil que (8)–(9) tal como están escritas;
- el «paso del logaritmo» solo comprueba la desigualdad algebraica 12z² ≤ i + j con m = 12, no log(1+u) ≥ u − u²;
- no toca §6 (primos, recorte, Mertens) ni §7.

Ninguna de las tres cosas sustituye al argumento, y el informe tampoco lo pretende («Los controles finitos no certifican el enunciado asintótico»).

**Control independiente del revisor** (`scripts/control_revisor.py`, sha256 `5468415f06e01ffff36615a2934c12c89d6e4a241741813d999fce411a790d38`). He reimplementado la regla de §3 a partir del texto, sin copiar el verificador, con fracciones exactas y C natural. La he enfrentado a cuatro adversarios adaptativos:
- uno que falla siempre y maximiza la cobertura nueva;
- uno que falla siempre y la minimiza;
- uno aleatorio;
- uno voraz.

Los he probado sobre particiones aleatorias (n ≤ 14, hasta cuatro etiquetas, δ ∈ {1/2, 1/3, 1/7}) y sobre clases primas reales (n = 30, 40 y 60 con c = 0,3, 0,35 y 0,4, en orden creciente, decreciente y aleatorio). En cada turno comprueba (6), (8) antes del borrado, el cambio exacto del potencial, M ≤ 1 y M ≤ 0 en V. Al final comprueba (9), (10), Σ_fallos |R_p| ≤ E₀ + W y (3). Resultado: `CONTROL_REVISOR_OK recorridos 516`. Mi control negativo (`--plant` invierte el signo de F) sale con código 10.

Márgenes recalculados con mpmath a 40 dígitos:
- S = log(25/9) = 1,0216512475…
- b(0) = 0,0433024951 < 0,043303, y 1 − b(0)/S = 0,957615… > 0,9576
- b(1/50000) = 0,0436546879 < 0,043655, y 1 − b/S = 0,957270… > 0,9572
- b′ > 0 en [0, 1/50000] (b′(z₀) ≈ 16,2)

Los márgenes son correctos, aunque el segundo es ajustado (holgura de unos 3·10⁻⁷).

---

## B. Comprobación del enunciado

- **Definición de predicción.** Las etiquetas p se anuncian una a una. La regla propone una celda (una clase mod p) usando solo n, la familia de particiones y la historia pasada (etiquetas y valores reales). El adversario puede ser adaptativo y conoce todas las propuestas anteriores. La regla es determinista, así que su propuesta es función de 𝓕_i. Lo he comprobado en el texto de §3: V, M, F y G se actualizan solo con A y B, que dependen de la propuesta y de la respuesta ya revelada. El verificador lo comprueba de forma exhaustiva con `forecasts.setdefault`. Es una noción de predicción no trivial y bien definida.
- **No vacuidad.** Si el adversario contradice siempre la propuesta, el lado izquierdo de (1) es la masa total, ≈ log(1/c). Entonces (1) obliga a 2W/n + f(z) ≳ log(1/c). Con W/n = log(1/c) − 1 + z, esto da una restricción real cuando e⁻² < c ≤ 1/e. Para c ≤ e⁻² el lado derecho ya supera la masa total y (1) es trivial. El paquete no afirma nada en ese régimen, pero conviene decirlo (hallazgo 3).
- **Relación con Erdős 688.** El resultado **no** afirma nada sobre ε_n ni sobre las partes (i) y (ii). El propio informe (§1 y «Alcance») dice que no identifica cobertura con predictibilidad y que no excluye trayectorias con poca masa de error. Las cifras de c = 9/25 son condicionales: si existe una cobertura con c = 9/25, la regla acierta en más del 95,76 % de la masa. No se sabe si tales coberturas existen. 9/25 = 0,36 < 1/e, de modo que la cota limsup ε_n ≤ 1/e no las excluye. Esa condicionalidad está declarada. **El enunciado se ajusta a lo que se demuestra.**

---

## C. Revisión por secciones

**§2–§3. Regla y potencial (6).**
- Al comienzo, el potencial vale n + 1 + Σ F_T ≤ n + 2, porque hay a lo sumo Σ_q q ≤ n² celdas de peso 1/n².
- Borrar pesos solo reduce el potencial.
- En un fallo, A ⊂ R̂_p y B ⊂ R_p son disjuntos, porque son celdas distintas de la misma partición. Las posiciones de A permanecen en V y doblan 2^{−M}. Las de B salen de V. Por tanto Δ(Σ_V 2^{−M}) = Σ_A 2^{−M} − Σ_B 2^{−M}.
- ΔF_T = δF_T(|A∩T| − |B∩T|)/m_q y ΔG = δG(|B| − |A|)/r. Coinciden término a término con L(R̂) − L(R_p), porque |V∩R̂∩T| = |A∩T| y |V∩R_p∩T| = |B∩T|.
- Así, ΔΦ = L(R̂) − L(R_p) ≤ 0 por la minimalidad. En un acierto solo se retiran términos positivos.
- Los factores están en [1 − δ, 1 + δ]. Para ello se necesita |R∩T| ≤ m_{q(T)} cuando R es de p. Se obtiene de (2) intercambiando los papeles de R y T, porque (2) se exige para todos los pares. **Correcto.**
- M ≤ 1: M sube solo en B, que sale de V en ese mismo turno, y en V se tiene M ≤ 0. **Correcto.**

**§3. Complejidad.** Cada factor es (L·m_q + d)/(L·m_q) con |d| ≤ m_q. Los productos de n factores tienen O(n log n) bits y las sumas de ≤ n² términos admiten un denominador común polinómico. 2^{−M} con M ≥ −n cabe en n bits. Hay n turnos, n candidatos, n² celdas y enumeración de cardinales: el tiempo es polinómico en n. El texto no afirma nada en log n. **Correcto.**

**§4. Cuenta logarítmica (7), dos signos.**
- log(1 + u) ≥ u − u² en |u| ≤ 1/2: lo he comprobado por derivadas, g′(u) = u(1 + 2u)/(1 + u).
- Σz_i² ≤ Σ(a_i + b_i)/m, porque (a − b)² ≤ m(a + b) cuando 0 ≤ a, b ≤ m. Este paso queda implícito en el texto.
- Σ(a_i + b_i) = 2Σb_i + Σ(a_i − b_i) ≤ 2t + Z. Para F, Σ(a − b) = Z. Para G, Σ(a − b) = −Z, que da una cota aún mejor.
- De δZ − δ²(2t + Z) ≤ mC se despeja Z ≤ B(m, t).
- Cocientes: F_T va de 1/n² a ≤ n + 2. G va de 1 a ≤ n + 2.
- (8): la suma Σ(a_i − b_i) sobre T es −Σ_T M_{<q}, porque M parte de 0 y cambia exactamente en 1_B − 1_A. Además Σb_i ≤ |T| ≤ r_q, por ser disjuntos los B_i.
- (9): Σ_i(|B_i| − |A_i|) = Σ_X M, con t = n.
- (8) vale para todas las celdas de q a la vez, y por tanto también para una celda real elegida adaptativamente. **Correcto.**

**§5. Identidad de primeras coberturas (10).** En el turno p, M cambia sobre R_p solo en B_p, en +1, porque A está fuera de R_p. Después, todo R_p está fuera de V y M ya no cambia allí. Por tanto Σ_{R_p} M_final = Σ_{R_p} M_{<p} + |B_p|. Esto incluye aciertos posteriores sobre posiciones ya cubiertas y primeras coberturas en aciertos (con B = ∅). Sumando sobre p se obtiene (10). El resto de la cadena:
- (8) aplicada a las celdas reales da E₀ ≤ ΣMD + ΣB(m_p, r_p);
- D = 1 + (D − 1)₊ − 1_H, M ≤ 1 y (9) dan ΣMD ≤ B(r, n) + W + Σ_H(−M);
- Jensen con Σ_H 2^{−M} ≤ n + 2 da Σ_H(−M) ≤ h log₂((n + 2)/h);
- la carga de fallos es ≤ E₀ + W, porque cada posición se cubre por primera vez una sola vez y las demás coberturas suman W.

De ahí sale (3). No se usa ninguna independencia entre el orden o las respuestas y la regla. **Correcto.**

**§6. Recorte y especialización.**
- Con δ = 1/L, C ≍ L, r_q = ⌈n/q⌉ y m_q = ⌈n/(p₀q)⌉: es válido, porque la intersección de dos clases con p ≠ q es una clase mod pq, de tamaño ≤ ⌈n/(pq)⌉.
- Términos de error:
  - Σr_q = O(n);
  - r ≤ n^{1−c} + 1;
  - Σm_q ≤ n^{1−c}·O(1) + π(n/L⁴) = O(n^{1−c} + n/L⁵);
  - en total ≪ L²n^{1−c} + n/L ≪ n/L, uniformemente si c ≥ c₀ > 0.
- La redundancia es monótona bajo el recorte.
- h′ − h ≤ Σ_{p>n/L⁴} ⌈n/p⌉ = O(n log L/L), por Mertens, con un error O(1/log(n/L⁴)).
- Para f: f es subaditiva, por ser cóncava con f(0) = 0, y f(v) = O((log L)²/L) para v = O(log L/L). El factor 1 + 2/n cuesta O(1/n).
- Redondeo: 1/p < (|R_p| + 1)/n, lo que añade π(n)/n = O(1/L). La masa de los primos omitidos es O(log L/L).
- Recuento: W/n = log(1/c) − 1 + z + O(1/L), por la doble cuenta ΣD = Σ|R_p| = n log(1/c) + O(n/L).
- Si c → 1/e y z → 0, la masa de error es o(1).
- Con c = 9/25 se obtienen b(z), los márgenes y la monotonía, que he verificado numéricamente. **Correcto.**

**§7. Consecuencias.**
- *Probabilidad condicional (11).* â_{p_i} es 𝓕_i-medible, así que Pr(fallo | 𝓕_i) ≥ 1 − u_i. Se toma la esperanza de (1), que vale camino a camino con un O uniforme, y se aplica Jensen a la f cóncava. Esto vale aunque el orden dependa de toda la asignación. **Correcto.**
- *Mezclas libres con ramas.* En cada nodo del árbol hay al menos dos opciones, así que el adversario puede discrepar siempre. Todo el grupo falla, con masa ≥ s. Como cualquier hoja admite una extensión con z ≤ z₀, se aplica (1) junto con la monotonía de b en [0, 1/50000]. **Correcto.**
- *Mezclas con azar.* J se anuncia primero, de modo que las propuestas sobre J no dependen de la extensión. El suceso «existe una extensión con z ≤ z₀» depende solo de los valores en J y está contenido en {Σ_J 1_fallo/p ≤ b(z₀) + o(1)}. Los incrementos de la martingala están acotados por 1/p y Σ_{p>n^c} p⁻² = O(1/(n^c log n)). Azuma da exp(−Ω(ξ² n^c log n)). Para c = 9/25 es exp(−Ω_ξ(n^{9/25} log n)). **Correcto.** En el umbral, con c → 1/e y z₀ = o(1), b(z₀) → 0. **Correcto.**
- *Alcance.* Es prudente y coincide con lo demostrado.

---

## D. Hallazgos

1. [wording] §1 y Teorema. Se presupone que se anuncian **todos** los primos admisibles. «uno tras otro… sin repetir» no lo dice explícitamente. Si la partida se corta antes, (3) sigue valiendo con W y h de la asignación parcial, pero (1), con los W y h de la asignación completa, necesita la partida entera. Reparación: añadir «cada primo admisible se anuncia exactamente una vez». (Comprobada: con esa frase el argumento queda literal.)
2. [cosmetic] «â_p ≠ a_p» debe leerse módulo p. En el enunciado formal a: ℕ → ℕ, y el valor de a_p cuenta solo por su clase. Para los primos ignorados la propuesta es «0», es decir, la clase 0. Reparación: escribir «â_p ≢ a_p (mod p)».
3. [wording, alcance] (1) solo tiene contenido cuando 2(log(1/c) − 1) < log(1/c), es decir, c > e⁻². Para c ≤ e⁻², con cobertura completa, el lado derecho supera la masa total. No es falso, pero convendría decirlo al lado de «Se suponen 0 < c < 1». No se propone ninguna reparación matemática.
4. [cosmetic] §4 omite el paso (a − b)² ≤ m(a + b) en Σz_i² ≤ Σ(a_i + b_i)/m. En el caso de G, la igualdad «|Σ(a_i − b_i)| = Z» se usa en la forma Σ(a_i + b_i) ≤ 2t + |Σ(a_i − b_i)|. Es correcto, pero merecería una línea.
5. [cosmetic] Que los factores de F estén en [1 − δ, 1 + δ] requiere |R∩T| ≤ m_{q(T)}, no m_p. Se sigue de (2) por simetría, porque (2) se impone sobre todos los pares, pero el texto no lo dice.
6. [cosmetic, verificador] El verificador usa `bit_length` en lugar de C natural y δ = 1/3 fijo. Comprueba una versión más débil de (8)–(9). Mi control independiente sí usa C natural y varios δ, y pasa.

No hay ningún hallazgo de tipo gap, error o contraejemplo.

---

## E. Veredicto final

**Sin objeción** sobre el digest `a1f0936faaad40fc475bcde58bcec0f7bd586c481d93a0996916d72349c59dbd`. Solo hay observaciones de redacción, la 1 y la 3, que conviene incorporar en una revisión futura. Por la disciplina de congelado, eso crearía un digest nuevo.

Separación pedida:
- **Auditoría del proyecto / Gate 0:** PASS. Los hashes coinciden, el self-test falla como debe, el `stdout_sha256` y el `script_sha256` coinciden con el recibo congelado, y `check --strict-warnings` da PASS con 0 errores y 0 avisos.
- **lean_gate:** no aplica y no lo he ejecutado. B-85 es un resultado en prosa sin declaración Lean en el paquete. Ninguna afirmación de B-85 está verificada en Lean.
- **Revisión entre familias:** esta revisión (familia Anthropic) no encuentra objeciones matemáticas. Por sí sola no da convergencia; hacen falta otras familias sobre el mismo digest.
- **Estado del problema original:** sin cambios. B-85 no prueba ni refuta (i) ni (ii) de Erdős 688 y no afirma hacerlo.

«Sin objeción» no equivale a «correcto».

## F. Lo que no he comprobado

- Las constantes implícitas de Mertens y Chebyshev en §6: he aceptado los enunciados clásicos con errores O(1/log x) y su uniformidad en c ≥ c₀.
- Una cota explícita de n₀ para «n suficientemente grande».
- La constante de Azuma en §7: he comprobado el orden, no las constantes.
- La complejidad: solo he razonado su polinomialidad, sin implementarla ni medirla.
- Los anexos del manifiesto, de los que solo he hojeado el principio.
- Ninguna verificación Lean.

Ficheros en esta carpeta: `informe.md`, `primer_veredicto.md`, `recibo_revisor.json` (sha256 `27d75826…02d1cc7`) y `scripts/control_revisor.py`.
