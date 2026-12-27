# Revisión ciega R118 · B-117 y B-118 (ventanas altas)

Revisor: worker Orca `task_9fa78e6ff019`, familia Claude (Opus). Fecha: 2026-12-26. Tiempo dedicado: unos 45 minutos.

**Paquete revisado:** `/workspace/Erdos688/.jobs/revision_ventanasaltas/`. El fichero `SHA256SUMS` tiene el digest SHA-256 `9b08ae3eca1832a412a790d608833800b53f4a19df4c3bf7262fb7bca6f61e19`, que coincide con el del encargo. `sha256sum -c` da 13/13 OK, y el paquete no se modificó durante la revisión.

**Ficheros leídos:** `enunciado.txt`, `documentacion.txt`, `subgrupos-informe.md` (B-117), `subgrupos-verificar.py`, `subgrupos-gate0_receipt.json`, `paquete/informe.md` (B-118), `paquete/verificar.py` y `paquete/gate0_receipt.json`. También leí las líneas 50 a 75 de `/workspace/scratch/round15/literatura/roth.txt`, que contienen el teorema 1.2 de Kelley y Meka. De `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md` solo miré la cabecera para saber qué contenían. Eran antecedentes, el mapa de lemas, un registro de Lean y un recheck bibliográfico, así que no los usé para preservar la independencia. No leí Kanvas, el chat ni otras revisiones.

**Primer veredicto** (escrito antes de las comprobaciones, a las 2026-12-26T06:50Z, en `primer_veredicto.md`): no veo ningún paso falso. La reducción a "ninguna diferencia de S toca un punto añadido" funciona gracias a la identidad I = min(|H|, m+ν). Como posible hueco señalé la redacción de §3 de B-118 para el caso de un punto bajo y un punto alto de la clase "otros". Quedaban pendientes el cotejo de Kelley–Meka y la ejecución de los controles.

---

## 0. Comprobación del enunciado (antes de atacar la prueba)

- **Definiciones.** I_P(H) es el máximo número de puntos de H que se cubren eligiendo una clase por primo. F_P(H) es el máximo de Σ_{x∈H} min(1, d_x) cuando cada primo reparte una unidad de masa entre sus clases. Es la relajación lineal natural y en todos los casos F ≥ I y F ≤ |H|. Que la masa total sea "≤ 1" o "= 1" no cambia nada.
- **Estructura con p > n/2.** Una clase módulo p contiene a lo sumo dos puntos de [n], y si contiene dos, x y x+p, entonces x ≤ n−p < n/2. Si p = n, cada clase contiene un único punto de [n].
- **Identidad I = min(|H|, |P|+ν)**, donde ν es el máximo número de pares disjuntos de H cuyas diferencias son primos distintos de P.
  - Cota superior: cada acierto se asigna a un primo. Cada primo cubre a lo sumo dos puntos, y los primos que cubren dos forman pares disjuntos de colores distintos.
  - Cota inferior: se fijan las clases de los ν pares. Cada uno de los m−ν primos restantes cubre cualquier punto libre (todo x está en alguna clase módulo p, también para p = n).
  - La identidad es correcta. La usan B-117 con P = S y B-118 con P igual a todos los primos de (n/2, n].
- **Aritmética de B-118.** |Q| = m−u−5g, porque S ⊂ [0,60n; 0,625n] ⊂ (n/2, n) y el primo n solo está en P si u = 1.
  - Cardinal: 8g + 2(m−5g−u) + g + u = 2m−g−u. ✔
  - Emparejamiento: ν ≤ 3g + (m−5g−u). Los primos de Q aportan como mucho un par cada uno, y el primo n no aporta ninguno. Las parejas propias alcanzan esta cota.
  - Resultado: I = min(2m−g−u, 2m−2g−u) = 2m−2g−u y F = |H|. ✔
- **No vacuidad y alcance.** g = ⌊n·e^{−20√log n}⌋ → ∞. G_n ≥ g y G_n ≤ n, luego log G_n / log n → 1. ✔
  - El informe dice explícitamente que g = o(n/log n), que no resuelve si G_n = o(n/log n), que H es libre y que no se identifica con los huecos de la criba de #688. No afirma novedad ni verificación en Lean.
  - El alcance está bien delimitado: el resultado **no** dice nada directamente sobre ε_n ni sobre `erdos_688.parts.i` ni `parts.ii`.

**Conclusión de la sección:** los enunciados son correctos tal como están escritos, no son vacíos y sus afirmaciones no exceden lo que prueban.

---

## 1. B-117 (requisito previo), prueba completa

**§2. Progresiones.**
- Cité el teorema 1.2 de Kelley–Meka del fichero local: si A ⊆ [N] tiene densidad ≥ 2^{−d}, entonces #{(x,y,z) ∈ A³ : x+y = 2z} ≥ 2^{−O(d^{12})}N². Coincide con el uso que se hace de él.
- Por el TNP y el principio del palomar, |A| ≫ n/(ML) con M = ⌈L^{2/3}⌉, luego d = O(ℓ) y 2^{−O(d^{12})} = e^{−O(ℓ^{12})} ≥ 2/E + o(1), con E = e^{ℓ^{13}}.
- Se quitan las ≤ n ternas constantes y se divide por 2, porque (x,y) y (y,x) dan la misma progresión. Así se obtienen ≥ n²/E progresiones (p, p−h, p−2h) con h > 0. La división por 2 no aparece escrita, pero el margen la absorbe. Cosmético.
- M | h porque los primos de A son congruentes módulo M. h ≤ n/80 porque 2h ≤ 0,025n. ✔
- Cauchy: Σ_p deg(p)² ≥ (n²/E)²/n = n³/E². ✔
- Descarte de pares de 𝒞 a distancia menor que Δ: comprobé los diez pares. En cada uno, al fijar p y el otro paso quedan O(1+Δ) valores, y se pierden O(n²(1+Δ)) = O(n³/E⁴) = o(n³/E²) ternas. Las coincidencias como h₁ = h₂ o h₂ = 2h₁ quedan incluidas, y en particular h_j ≥ Δ.
- Hay ≤ n² parejas de pasos, de modo que alguna tiene ≥ n/(2E²) bases. ✔

**§3. Esfera.**
- D es lineal y biyectiva entre el cubo equilibrado y [−(N−1)/2, (N−1)/2]. ✔
- log B = (1+o(1))√L, porque log(Δ/1000M) = L − O(ℓ^{13}). W = MN ≤ Δ/1000. ✔
- Hay (2⌊B/20⌋+1)^k ≥ (B/12)^k vectores pequeños cuando B ≥ 60. |MD(v)| ≤ M(B/20)·B^k/(B−1) < W/10. ✔
- Como a ≡ r (mod M), a toma O(n/M) valores. Para a fijo, la base p determina v, así que las bases son distintas. ✔
- El palomar sobre s da ≤ 1+kB² opciones. La cota final n·exp(−(log 12 + 2 + o(1))√L) es correcta (log 12 + 2 ≈ 4,48 < 20), luego hay ≥ g bases. ✔
- Los elementos de S son distintos porque los centros distan ≥ Δ y las desviaciones son < W/10. ✔ S ⊂ A ⊂ [0,60n; 0,625n] porque toda base cumple p+c ∈ A para todo c ∈ 𝒞. ✔

**§4. Ciclos.**
- Rangos: los puntos bajos están en n/10 ± W, y como h_j ≤ n/80, en [0,09n; 0,13n]. Los altos están en [0,68n; 0,74n]. ✔
- Distinción de los puntos: por la etiqueta t_j, por la inyectividad de D y porque h_j ≥ Δ ≫ W. ✔
- Las diferencias alto−bajo del tipo j valen a_c + MD(2v_b − v_i) con c ∈ {0, −h_j, −2h_j}. La separación de los centros excluye las demás familias. Las cifras de 2v_b − v_i tienen módulo ≤ 3B/20, de modo que la representación es única y 2v_b = v_i + v_d.
- Con las tres normas iguales a s, ‖v_i+v_d‖² = 4s ≤ 2‖v_i‖² + 2‖v_d‖², con igualdad solo si v_i = v_d = v_b. Quedan exactamente los dos 4-ciclos de la matriz. ✔

**§5. Cuentas.**
- En un 4-ciclo, los dos emparejamientos perfectos son {p−h, p−h}, que repite color, y {p, p−2h}. Por tanto dos pares de colores distintos en un ciclo necesitan el color p_i, que comparten los dos ciclos del índice i. Esto da ν = 3g e I = 8g. ✔
- Fraccionario: los colores p_i y p_i−h_j usan 1 de masa cada uno y p_i−2h_j usan 1/2 cada uno. Las dos mitades sobrantes van al punto extra. F = 9g. ✔
- Los puntos extra de [0,45n; 0,55n] quedan aislados por distancia. ✔

**Conclusión de B-117:** sin objeción.

---

## 2. B-118

**§2. Reducción a cinco familias.** Las diferencias de S quedan en [0,60n; 0,625n]. Basta con que ninguna diferencia de S tenga un extremo añadido y con que las diferencias de S entre puntos de los ciclos sean las de B-117, que no se alteran. Los g+u puntos libres quedan aislados por distancia: |x−y| < 0,55n para todo y ∈ [n]. Los demás primos aportan como mucho un par cada uno. ✔

**§3. Tramo final.**
- Elección de D₀: se excluyen ≤ m(4M+1) = O(n L^{−1/3}) = o(n) valores de un intervalo de longitud 0,01n. ✔ En particular n−q ≠ D₀ para todo q.
- Parejas del tramo final: x_q = ⌈(n−q)/2⌉ ≥ 1 e y_q = n − ⌊(n−q)/2⌋ ≤ n. Ambas coordenadas son inyectivas, porque los valores n−q tienen todos la misma paridad y distan ≥ 2 entre sí. ✔
- x_q ≤ 0,01n + 1 e y_q ≥ 0,99n. Las diferencias cruzadas con el resto superan 0,639n, así que no están en S. ✔
- **Separación respecto de §4** (no aparece detallada en el texto, pero es cierta):
  - En el tramo final n−q < D₀−2M, luego x_q < D₀/2 − M + 1.
  - En §4 n−q > D₀+2M, luego x_q > D₀/2 + M/2.
  - Los extremos altos también quedan separados: n − D₀/2 frente a n − D₀/2 + M. ✔
- **Etiquetas:** los puntos bajos tienen residuo t ∈ {1,…,K−1} y los altos t+r. Una diferencia ≡ r exige la misma etiqueta. ✔
- **Regla de dos residuos:**
  - Si h ≤ K, se toma b = K y b+h ∈ [K+1, 2K], que no es ≡ 0,…,K porque 2K < M.
  - Si h > K, se toma b = 0 y h ∈ [K+1, M−1].
  - Comprobado a mano. Los tres hechos enunciados son correctos.
- **Elección voraz:** hay ≥ 0,001n/M − 1 candidatos y se prohíben ≤ 2m = O(n/L) = o(n/M). x < 0,275n e y > 0,725n. Las coincidencias con los grupos y los ciclos quedan excluidas por residuo, y las coincidencias con los puntos libres por rango. ✔

**§4. Lejos de los centros.**
- Dentro de un grupo, (p−q)/M es par, luego (n−p)/2 − (n−q)/2 ∈ Mℤ y el error de redondeo ε es constante.
- y_p − x_q = (p+q)/2 está en la misma componente abierta del complemento de ⋃J_c. Además S ⊂ ⋃J_c, porque |D(v_i)| ≤ (N−1)/2. Incluye el caso p = q, con q ∉ S. ✔
- Hay seis componentes y dos paridades, es decir, doce grupos. Las parejas caben en [n] porque n−q > 2M. ✔

**§5. Dentro de una ventana.**
- La descomposición q = a_c + MD(v) es única porque q ≡ a_c (mod M) y |q−a_c| ≤ M(N−1)/2.
- Regla 1: la diferencia cruzada vale a_c + MD(2v−w), por linealidad.
- Regla 2: e es la paridad de D(v), y en el mismo grupo e_v = e_w. La diferencia cruzada vale a_c + M(D(v)+D(w))/2. ✔
- Rangos: los puntos bajos están en n/10 ± W y los altos en n/10 + a_c ± W. Las diferencias cruzadas quedan a ≤ 3W/2 de a_c, muy por debajo de Δ, así que solo hay que descartar los D(v_i) del mismo centro. ✔
- **Cifras grandes:**
  - Para l < j, |2v_l − w_l| ≤ 3⌊B/8⌋ < B/2.
  - La cifra 2v_j − w_j dista menos de B/30 de v_j, luego su módulo está en (B/8 − B/30, B/2 + B/30) ≈ (0,092B; 0,534B).
  - La diferencia con cualquier y tal que |y| ≤ B/20 cae en (0,042B; 0,584B), así que no es ≡ 0 (mod B).
  - Al reducir módulo B, en las posiciones l < j se cumple |u_l − v_{i,l}| ≤ 3B/8 + B/20 < B, de modo que hay igualdad, y en la posición j se llega a una contradicción. ✔
  - Hay O(k) grupos: k posiciones, 2 signos y unos 12 valores de ⌊30|v_j|/B⌋.
- **Norma superior:** comprobé la identidad ‖2v−w‖² = 2‖v‖² − ‖w‖² + 2‖v−w‖². Con α = ‖v‖² − s y β = ‖w‖² − s en [2^j, 2^{j+1}) se tiene 2α − β > 0. Las cifras de 2v−w tienen módulo ≤ 3B/8, así que la representación es única. ✔
- **Norma igual:** la misma identidad. Si v = w, la diferencia es q, que no está en S. ✔
- **Norma inferior:** las cifras de v+w tienen módulo ≤ B/4 y las de 2v_i módulo ≤ B/10. Por unicidad v+w = 2v_i, y entonces s = ‖v_i‖² ≤ (‖v‖² + ‖w‖²)/2 < s. ✔
- **Recuento de etiquetas:** K = 5·O(k + log(kB²)) + 12 + 2 + 1 = O(√L) = o(L^{2/3}) = o(M). ✔
- **Exhaustividad:** todo q ∈ Q cae en el tramo final, en §4, en §5 o en "otros". Todo v cae exactamente en una categoría. ✔

**Conclusión de B-118:** sin objeción matemática.

---

## 3. Controles de computación

| Control | Resultado |
|---|---|
| `paquete/verificar.py --self-test` | `VIOLATION: arista ajena 17`, salida 10 (el fallo plantado se detecta) ✔ |
| `subgrupos-verificar.py --self-test` | `VIOLATION: colores disjuntos`, salida 10 ✔ |
| `packet_gate.py run` (B-118, timeout 10 s, 2G) | PASS. script_sha256 `9b2590ad0c545ef726d21f22643e4166fd6a4b5e9c42f92c56beaef1c3806847` y stdout_sha256 `dc03e266d4bc5fba885e90843d5d19e2398dd42565c810a516d72aa734d2f753`, **iguales** al recibo congelado. Recibo: `recibo_revisor.json` |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | RESULT: PASS (0 errores, 0 avisos) ✔ |
| `packet_gate.py run` (B-117, sobre una copia en /tmp) | PASS. script_sha256 `450ae40dbd2b10ac21941f09c0a01f403fd804b21e82e917049224bc02152c95` y stdout_sha256 `771c3a3735588cc6177e2d997236a0c22e17784e47037635a5ea506b13caf2f6`, **iguales** al recibo congelado. Recibo: `recibo_revisor_B117.json` |
| Control propio `control_revisor.py` | Categorías de cifras de §5 con el U_s completo para todo s: B ∈ {21,41,61,81} con k = 2 y B = 21 con k = 3 completos, y B = 41 con k = 3 para las dos primeras esferas. 311 859 015 pares sin violaciones. El fallo plantado (fusionar las capas diádicas) da VIOLATION con salida 10 ✔ |

Ninguno de los dos verificadores usa `assert`, de modo que `-O` no los desactiva.

**Qué prueban los controles:**
- Lo genuino: en los casos n = 2 600 000 y 2 600 011, el verificador de B-118 enumera directamente todas las aristas de los diez colores de S y comprueba que coinciden con las de los ciclos. Esto valida esas instancias concretas.
- Cifras derivadas: las cifras "entero" no son un cálculo independiente de I, sino la identidad aplicada con ν = |Q| + 3g. Esto se declara.
- Adaptaciones declaradas: el tramo "otros" usa una reserva de residuos distinta de la regla b ∈ {0, K}, que se comprueba aparte para M ≤ 80. Esta regla es además trivial a mano.
- Lo que no hacen: ninguno de estos controles establece los cuantificadores asintóticos, y no afirman hacerlo.

---

## 4. Hallazgos

1. **[wording] B-118 §3, los "tres hechos".** No se enuncia el caso "punto bajo de otros → punto alto de otros". El caso es cierto: los residuos de los puntos bajos son b ∈ {0, K} ⊂ {0,…,K}, y el residuo del punto alto menos r no está en {0,…,K}. Por tanto b'+h' ≢ b y la diferencia no es ≡ r.
   - Reparación: añadir un cuarto punto, "entre puntos de esta clase tampoco hay diferencias de S".
   - Comprobada: sí.
2. **[gap menor, repara el propio texto] B-118 §3 y §4, coincidencias entre el tramo final y los grupos de §4.** El texto dice que "esto evita las coincidencias con los primos finales" pero no hace la cuenta.
   - La cuenta es x_final < D₀/2 − M + 1 < D₀/2 < x_{§4}, y lo análogo para los puntos altos. Se sigue de |n−q−D₀| > 2M.
   - Reparación: explicitar esa línea.
   - Comprobada: sí.
3. **[cosmetic] B-117 §2.** No se escribe la división por 2 al pasar de ternas ordenadas a progresiones con h > 0. El margen entre e^{−O(ℓ^{12})} y 1/E la absorbe.
4. **[cosmetic] `paquete/verificar.py`, función `cifras()`.** Para s = 1 sustituye U por {±1}, cuando el conjunto excluido completo es {±1, ±B}. Esto debilita el ensayo en ese caso, aunque es coherente con el modelo finito de k = 1. Mi control propio cubre el U_s completo para todo s sin violaciones.
5. **[cosmetic] B-118 §2.** "Hay sitio pues m = O(n/log n)" no es el motivo pertinente. Solo se añaden g+u puntos, y ningún otro punto cae en [0,45n; 0,55n].

No encontré ningún error, ningún contraejemplo ni ninguna afirmación que exceda lo probado.

## 5. Veredicto final

**Sin objeción** para B-117 y para B-118 sobre el digest `9b08ae3eca1832a412a790d608833800b53f4a19df4c3bf7262fb7bca6f61e19`. Los hallazgos 1 y 2 son de redacción y se reparan con una línea cada uno. Si se aplican, generan un digest nuevo, que debe volver a revisarse según la disciplina de congelación.

"Sin objeción" no significa "correcto", ni que esté demostrado en Lean. Es una revisión en prosa hecha por una sola familia.

**Separación pedida:**
- **Auditoría del paquete:** SHA256SUMS cotejado (13/13). Los recibos de los dos verificadores se reprodujeron byte a byte en script_sha256 y stdout_sha256. Los dos self-tests fallan como deben.
- **lean_gate:** no aplica. El paquete no contiene Lean, y no ejecuté lean_gate.
- **Revisión entre familias:** esta es una revisión de la familia Claude. No conozco la familia del autor y no he visto otras revisiones.
- **Estado del problema original:** #688 sigue abierto. Este resultado trata la pérdida de redondeo entre F e I con primos altos sobre un H prescrito, y no implica nada sobre ε_n.

## 6. Qué no comprobé

- La demostración del teorema de Kelley–Meka. Solo cotejé el enunciado del teorema 1.2 en el fichero local.
- La forma explícita del TNP en clases módulo M = ⌈L^{2/3}⌉. Basta el TNP en el intervalo con el palomar, que es lo que se usa.
- Constantes explícitas para "n suficientemente grande": el umbral real de n es astronómico y no se calcula.
- Ninguna formalización en Lean.
- No leí los antecedentes (688.md, revision-2350.md), el mapa de lemas ni el registro de Lean más allá de su cabecera.
