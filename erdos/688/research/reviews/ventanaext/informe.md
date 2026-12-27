# Revisión ciega · C-24 (RC24) · centros exteriores con a ≤ n L^B

Revisor: trabajador Orca `98d983ac` (familia Claude, Opus). 26 de diciembre de 2026, 06:11–06:25 CET (unos 15 minutos de reloj).

**Digest revisado:** `SHA256SUMS` = `71b6ed38e70286cc081a7989323a2e9cb408465a4486a57b4a393fb1d3cb7685`. Las 19 huellas del manifiesto dan OK (`sha256sum -c`), antes y después de la revisión. Las cuatro copias de `originales.txt` (`mpz.pdf`, `mpz.txt`, `gor.pdf`, `gor.txt`) coinciden con sus huellas.

**Material leído:** `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, `documentacion.txt`, `originales.txt`, `exterior-{informe,alcance}.md` (C-18), `polimath-{informe,alcance}.md` (C-20), `nivel-{informe,alcance}.md` (C-19), `frontera_centro-{informe,alcance}.md` (C-14, §§1–2). En `mpz.txt` leí la definición 1.2, las definiciones 2.1–2.6 y los teoremas 2.8 y 2.9. En `gor.txt` leí el teorema 1.2 y la cita de la proposición A.5. Solo hojeé las cabeceras de `revision-2350.md`, `688_estado.txt`, `195-serial.log` y una línea de `688_map.tsv`, para comprobar si C-17 estaba en el paquete. No los usé para el juicio.

**Veredicto inicial (06:11, antes de leer las notas citadas):** el enunciado da la cota inferior h ≥ (1/3 − o_B(1)) n/L con clases centradas solo en Z < p ≤ n/4. La estructura (masa en una ventana, cajas, criba de nivel Polymath, recuento final) parecía coherente. Los puntos que había que atacar eran el intercambio de primo del §1, la unicidad de las cajas del §2, la uniformidad de Polymath con x hasta 3nL^B, los extremos a = 0 y a ≈ n, y la cita de C-17, que no está en el paquete.

## 0. Controles mecánicos (separados del juicio matemático)

| Control | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: capacidad 21 0 7 2 1`, código 10 (lo esperado) |
| `python3 -I verificar.py` y también con `-O` | `CONTROL_OK 7482 1568 35 margen 1/3 0.3333333333333333`, código 0 |
| `packet_gate.py run --script <abs>/paquete/verificar.py --out recibo.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256 = 12a4e920…69b6` y `script_sha256 = 4a1d833a…972a8a`, **iguales** a los del recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. `constants` omitido porque no se aportó |

El verificador solo ensaya pasos discretos: la biyección de distancias en las dos orientaciones, las capacidades por paridad, el intercambio con corte auxiliar 3 en lugar de V, y el primer cruce y la unicidad con celdas racionales y y = 7. El autotest solo altera la capacidad. No hay mutaciones del intercambio ni de las cajas. No comprueba nada asintótico, ni lo pretende.

## 1. Enunciado y definiciones

- **Centro exterior.** b ∉ [0, n]. Con a = −b (b < 0) o a = b − n − 1 (b > n), las distancias σ(i − b) recorren exactamente los enteros de (a, a+n]. Lo comprobé a mano y el control lo confirma. a = 0 solo ocurre para b = n+1, y b = −1 da a = 1. Los centros 0 ≤ b ≤ n quedan fuera, correctamente, porque son interiores.
- **Opciones en los extremos.** Clases obligadas en (Z, n/4] con Z excluido y n/4 incluido. Clases libres en (y, Z] y en (n/4, n]. Los candidatos usan q > n/4 en sentido estricto y la capacidad se cuenta para p > n/4. Es coherente. En distancias, la clase centrada es el residuo 0, y el residuo pasa a σ(c_p − b), lo que comprobé para σ = ±1.
- **Encaje en Erdős 688.** Son primos n^ε < p ≤ n con ε = r = 1/u, y los primos ≤ y no tienen clase. El resultado trata un modelo restringido (centro común en una franja con altura acotada). No afirma nada sobre `erdos_688.parts.i/ii`. El texto lo dice en el §4 y en «Control y alcance».
- **No vacuidad.** Hay (4/3 − o(1)) n/L candidatos y la capacidad alta es (1+o(1)) n/L. La cota es positiva y no trivial.

Conclusión: el enunciado es preciso y no vacuo, y su alcance está bien declarado.

## 2. §1 · Masa en la ventana interior

- Ventanas: I = (X, X+n/4] ⊂ (a+n/2, a+3n/4] ⊂ (a, a+n], así que no hay pérdidas en los extremos. Tenemos F/W = (n/8)/(a+9n/16) ∈ [≍L^{−B}, 2/9] y n^{0,749}·(9/16) ≤ W ≤ 2nL^B. Correcto.
- **Fórmula de lisos.** Necesito Ψ(zW, Y) = (1+o(1)) zW ρ(u − log_y p) para Y ∈ {y, y/4} y z ∈ [1/3, 2]. La diferencia de argumentos es O(Bt/log y + u²/L), y ρ'/ρ = O(log u) en [0,7u, 1,1u]. La variación relativa es o(1). Correcto. Ver el hallazgo 1 sobre la fuente citada.
- **Intercambio del mayor primo** (el punto que carga el peso para B grande). Lo revisé línea por línea:
  - lℓ ∈ (W/3, W/2] con ℓ = P⁺ > V da T = W/l ∈ [2ℓ, 3ℓ), luego 2V < T < 3y/4.
  - Por base hay ≤ π(T/2) ≪ T/log T elecciones antiguas.
  - Los nuevos q ∈ (T, T(1+F/W)] son ≫ (F/W) T/log T. Basta el TNP con error T(log T)^{−D}, log T ≥ √L y D > 2B+4, porque T L^{−D/2} = o(T L^{−B−1}).
  - q ≤ (11/9)(3y/4) = 11y/12 < y y q > T > ℓ ≥ P⁺(l). Así lq es y-liso y q = P⁺(lq), y los productos son distintos entre bases.
  - La razón nuevo/antiguo ≥ c·F/W es uniforme en l. Sumando, se obtiene ≫ F ρ(u − log_y p).
  - La pérdida de los V-lisos (Rankin, W·exp(−c√L)) es despreciable frente a Wρ(u−1) ≍ Wt/L.
  - El cambio de umbral de y/4 a y está justificado.
- Como ρ(u − log_y p) ≥ ρ(u−1) ∼ ρ(u)·t, la suma sobre p ∈ S da (1) ≥ c n t M/L. Lo verifiqué a partir de r(v) = ξ(v) + O(1/v) y e^ξ = 1 + vξ, que es lo mismo que C-14 §2.

Conclusión del §1: correcto, salvo la cita (hallazgo 1).

## 3. §2 · Construcción y unicidad de las cajas

- El primer cruce existe: p ≤ Z < √x y pm > x/2 ≥ √x. Se tiene √x ≤ A < j√x ≤ y√x y P⁺(k) ≤ j.
- **Unicidad.** Si α(A)β(k) ≠ 0, todos los primos de A/p son ≥ j > J ≥ P⁺(k). En orden decreciente salen primero los de A/p. Los productos parciales previos son ≤ A/j < √x y A ≥ R ≥ √x. Por tanto el primer cruce recupera A, y con él k, la celda de A y la celda de j. 𝓑' no tiene repeticiones. Lo comprobé a mano, también con primos repetidos.
- **Inclusión de los productos de I_0.** Hacen falta ηX ≤ n/16 y η(X+3n/16) ≤ n/16, y valen porque η = L^{−⌈B⌉−12} y X ≤ 2nL^B. Correcto, también para la celda truncada.
- **Pérdidas.** Por j ≤ V hay ≪ xL·e^{−c'√L}. Por P⁺(k) ∈ (J, j] hay ≤ x·max_J(η + 1/J)·Σ_{V<q≤y} 1/q ≪ x(η + 1/V) log L = O_B(nL^{−11} log L). Esto da (2). Hay O(L^{2C+2}) pares de celdas.
- Soportes: α en [R, U) ⊂ [R, 2R] y β en (N/2, 3N/4] porque n ≤ x. Cumplen la definición 2.5(i) de Polymath con constantes fijas.

Conclusión del §2: correcto.

## 4. §3 · Distribución y criba

- **Teorema 2.9.** Exige N ≥ x^ε y q ≤ x^{1/2}(log x)^{−B(A)}. Tenemos N ≥ √x/y = x^{1/2−o(1)}, y n^H = √n·e^{−L/u²} ≤ √x/(log x)^{C} porque L/u² ≫ log L. Correcto.
- **Teorema 2.8(iv)** (Type II, i = 1). 68ϖ + 14δ = 498/500 < 1, δ < 1/4 + ϖ, Q ≲ x^{1/2+2ϖ}, N ∈ [x^{1/2−o(1)}, x^{1/2}], la clase a₀ es primitiva módulo P_I y los módulos están en D_I^{(1)}(x^δ). El paso de densidad n^δ a x^δ es correcto, porque d sirve para R ∈ (n^δ d, x^δ d]. Correcto.
- **Siegel–Walfisz de β.** La descomposición k = l·P⁺(k) admite P⁺(l) = ℓ. Como Q ≤ L^{2A+10} = (log V)^{4A+20} < V, Siegel–Walfisz clásico con extremos ≥ V da un error (N/l)·e^{−cL^{1/4}} + O(1). Sumando hay O(N L^{−A−2} + N/V). Para Q grande basta la cota trivial. Correcto.
- **Uniformidad.** El paso de la peor caja es válido según la definición 1.2. El exponente D' = D + 2C + ⌈B⌉ + 6 absorbe el factor L^{2C+2}·x con x ≤ 3nL^B. Correcto.
- **Paso al término principal no coprimo.** Solo el primo marcado p puede dividir a la vez al producto y a d, y la clase de p es no nula. El coste es ≪ xL/y. Correcto.
- **Criba.** El minorante de primer acierto es puntual: λ⁻ − Σ_q E_q λ⁺_q ≤ 1_{evita todo}. El cálculo de la media solo depende de los primos de (y, Z] y de los niveles en base n, no del soporte ni del corte p > y² de C-20. Los coeficientes son L^{o(1)} porque ω(d) ≤ u y 3^u = L^{o(1)}. Recalculé con mpmath el margen 2log2 − A₀⁻¹ log(...) = 0,0030817 > 3/1000 y la cota I(t') ≤ 0,66309 < 2/3 de C-20 §5. También la deducción de I por separación en a = (t' − 2d₀)/3.
- **Conclusión del §3.** Los supervivientes, salvo los cubiertos por primos > n/4 (≤ 4π(n) en total), son huecos. Si h ≤ n/L, queda M ≤ C_B u/t, y u/t ∼ 1/log t → 0. Correcto. El paso «podemos suponer h ≤ n/L» es legítimo porque 1/3 < 1.

Conclusión del §3: correcto en las interfaces. La recursión de C-19 §§3–5 y C-20 §4 solo la comprobé en su estructura (ver «Qué no comprobé»).

## 5. §4 · Recuento final en una orientación

- **Capacidad en distancias impares.** La separación es múltiplo de 2p. Hay ≤ 2 posiciones para n/4 < p ≤ n/2 y ≤ 1 para p > n/2. El total es (1+o(1)) n/L. Correcto.
- **Candidatos.** Son dq con d ∈ {1, 3} y q > n/4 primo, más los lisos impares. Las listas son disjuntas y ningún primo centrado en (Z, n/4] los divide. Los primos de (y, Z] \ S tienen residuo 0 y tampoco los alcanzan.
- **Pérdidas por S.** Brun–Titchmarsh con H = n/d y log(H/p) ≥ 0,74 L da O(Mn/L). Para los lisos, la forma «sin marcar» de C-19 (1) con n' = 2n da Ψ(2n, y)·Σ1/(p−1) + O(nL^{−4}) = o(n/L). La prueba de C-19 (1) por la criba grande no usa la ecuación de Dickman. El cambio de base es admisible.
- **Caso 0 ≤ a ≤ n.** Los mínimos son 3/4 y 1/12, alcanzados en a = 0, más 1/2 de los lisos impares, con prefijos uniformes en [0, 2n] y monotonía cerca de 0. Total 4/3. Comprobado, incluido a = 0 (b = n+1).
- **Caso n < a ≤ nL^B.** a/3 > n/4, los extremos están en [n/3, 2nL^B] y log a ≤ L + B log L. El TNP con potencia B + 4 da 1 + 1/3 + o_B(1). Correcto.
- En los dos casos h ≥ (4/3 − 1 − O(M) − o_B(1)) n/L. El margen 1/3 es exacto, porque el mínimo 4/3 se alcanza en a = 0 y en todo el segundo caso.

Conclusión del §4: correcto.

## Hallazgos

1. **[gap reparable · cita] §1, «(1.6) y la proposición A.5 de Gorodetsky usadas en C-14».** C-14 cita *Smooth integers and de Bruijn's approximation Λ*. La copia local `gor.txt`, con su huella, es otro artículo: *Smooth numbers and the Dickman ρ function* (arXiv:2211.08973v6). En él, (1.6) es un régimen de y pequeño, y ≤ exp((log log x)^{3/5−ε}) log x, que no se aplica aquí, y la proposición A.5 solo aparece citada como [12]. Con el material del paquete, la referencia no se puede cotejar tal como está escrita.
   **Reparación:** usar el teorema 1.2(1), ecuación (1.5), de `gor.txt` (forma de Hildebrand): Ψ(x, y) = xρ(log x/log y)(1 + O(log(u+1)/log y)) para exp((log log x)^{5/3+ε}) ≤ y ≤ (1−ε)x. Aquí log y = L/u ≫ t^{5/3+ε}, log log(zW) ∼ t, y y ≤ (1−ε)zW porque zW ≥ n^{0,74}/3. El error relativo es O(u log u/L) = o(1), también con Y = y/4. Después, la misma comparación de argumentos con ρ'/ρ = O(log u). El factor K deja de hacer falta. **Comprobado: la reparación basta** para el §1 y para los prefijos de lisos del §4.
2. **[cosmético · paquete] Cita de C-17** (`../desplazados/informe.md` y su alcance) para u ∼ t/log t y ρ(u−1) ∼ t/L. C-17 no está en el paquete. Ambas relaciones se deducen de C-14 §2 (D = t + u + o(u)) y de las propiedades estándar de ξ. Las verifiqué por mi cuenta. No afecta a la prueba.
3. **[wording · control] El párrafo «Control y alcance» lo dice correctamente**, pero el verificador cubre poco: el autotest solo altera la capacidad, el intercambio usa corte 3 y no V, y las cajas usan celdas de anchura relativa n/(64x), no η = L^{−C}, sin ensayar la pérdida por la celda (J, J']. No es una objeción. Aun así, conviene no presentarlo como control del §2 ni del intercambio asintótico.
4. **[cosmético] §1, «O_B((t+u)/log y)».** Para Y = y/4 la diferencia es del orden de u·log 4/log y = O(u²/L), que la expresión ya incluye. Sería más claro escribir O_B((t+u)·u/L). Es inocuo.

No encontré errores, contraejemplos ni pasos falsos. Ninguna objeción afecta a la validez para todo B ≥ 0 fijo. Las constantes dependen de B solo a través de C, D', D > 2B+4 y la potencia B+4 del TNP, y todo es uniforme en a ≤ nL^B y en la elección adversaria de clases y de S.

## Veredicto final

**Sin objeción a la validez**, con la reparación de cita del hallazgo 1, comprobada, y las observaciones 2–4 de redacción y documentación. «Sin objeción» no significa «demostrado»: es un argumento escrito y asintótico, sin Lean, revisado por una sola familia en esta ronda.

Separación pedida:
- **Auditoría del paquete:** digest e huellas OK, copias de originales OK. C-17 no está en el paquete y `gor.txt` no es el artículo citado (hallazgos 1 y 2).
- **lean_gate:** no aplica. No hay Lean de C-24 y no he ejecutado lean_gate.
- **Revisión entre familias:** esta revisión (familia Claude) no tiene objeción en el digest `71b6ed38…7685`.
- **Problema original:** Erdős 688 (i) y (ii) sigue abierto. C-24 es un resultado de modelo con centro común y altura a ≤ nL^B.

## Qué no comprobé

- Las demostraciones de los teoremas 2.8(iv) y 2.9 de Polymath (solo enunciados, hipótesis y exponentes), de Siegel–Walfisz, de Brun–Titchmarsh y de la forma de Hildebrand.
- La recursión completa de C-19 §§3–5 (cota O(u³/L) de errores acumulados, demostración de (4) con λ = 301/200) y el detalle de las clausuras de densidad de C-20 §4, que no repetí línea a línea. Sí comprobé la estructura del primer acierto, la cota de masa (5) y los dos márgenes numéricos.
- La prueba de C-19 (1) por la criba grande. Acepto su enunciado, que coincide con resultados conocidos de tipo Bombieri–Vinogradov para lisos, y compruebo su aplicabilidad con n' = 2n.
- La proposición A.5 del artículo sobre Λ y su ecuación (1.6), que no están en el paquete y que sustituyo por (1.5) de `gor.txt`.
- No ejecuté pruebas numéricas propias de las asintóticas. A esta escala serían poco informativas.
