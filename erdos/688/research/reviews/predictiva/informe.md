# Revisión ciega R79 · B-79 «Predicción sin clases iniciales y propuestas elegibles»

Revisor: trabajador Orca task_da1cfbec0a8b, familia Claude (Opus). Fecha: 2026-12-26. Tiempo: unos 50 minutos.

**Digest revisado:** `SHA256SUMS` = `6eaf8e672e1286512c7e8e8b51d16eb4d4fbcce791d649086037c58024a4a7d1` (coincide con el encargo). `sha256sum -c SHA256SUMS`: los 9 ficheros OK. `paquete/informe.md` = `57099844e4b368d6a3753331b6a25a80ab7274cf602651df872b0d5611468711`, `paquete/verificar.py` = `38c23a3d715957517bb978b49587c03fd92f840154ee9f699c09210b61dac196`.

Ficheros leídos: guía `.agents/skills/blind-review/SKILL.md`; del paquete congelado `paquete/informe.md` (completo), `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`; después del primer veredicto, por encima, `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log`, `revision-2350.md` (todos del manifiesto). No he leído Kanvas, el chat compartido ni otros textos de investigación.

## Primer veredicto (2026-12-26T01:39:23Z, antes de los demás ficheros)

Guardado en `primer_veredicto.md`. Mis sospechas iniciales eran tres. La cota de Chernoff de §3 podía fallar si la media fuera menor que 1 para primos grandes. La unión sobre las pruebas Z de §5 podía no cerrar. La monotonía de g_β en §6 podía fallar. Las tres quedaron descartadas (véase abajo).

## Auditoría del paquete (Gate 0)

| Control | Resultado |
|---|---|
| `verificar.py --self-test` | `VIOLATION: transferencia de un fallo al conjunto común, p=7, X=2, menú=[0, 1]`, exit 10. El fallo plantado se detecta como debe. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS, exit 0, 0,42 s |
| `stdout_sha256` | `0a6c3a54…e787`, idéntico al recibo congelado |
| `script_sha256` | `38c23a3d…6a29`, idéntico al recibo congelado y a SHA256SUMS |
| `python3 -O verificar.py` | mismo stdout (sha `0a6c3a54…`). El script usa `need()` y no `assert`. |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No se aportó `constants.json`. |

El verificador solo hace ensayos finitos de juguete con un universo de 33 a 41 puntos y primos 3 a 19. Comprueba la transferencia de fallos, la decodificación en orden creciente, la ley binomial de las designaciones y la desigualdad suma más producto de la cascada. No certifica ninguna afirmación asintótica, y el propio informe lo reconoce. La única comprobación rigurosa con contenido es la de los extremos de r_*. La he repetido con mpmath: r_* = 0,0219081937163…, dentro de (0,021908193; 0,021908194). En `root_bounds` las sumas parciales de e^{-r} de grado 10 y 9 dan cotas superior e inferior, y la serie de 2·artanh(8/17) da log(25/9) con la cola acotada. Las direcciones son correctas.

## Enunciado (statement-check)

- Esto **no** es un enunciado de Erdős 688 (i) ni (ii). Son restricciones sobre objetos hipotéticos: asignaciones con c = 9/25 y h ≤ n/50000, y extensiones de menús aleatorios.
- **Parte determinista.** No sé si existen, para n grande, asignaciones con c = 9/25 y h ≤ n/50000. Si no existen, el enunciado es vacuamente cierto. Esto es aceptable para una estrategia por contradicción, pero el resultado no aporta nada sobre el problema original por sí solo. Los cuantificadores son correctos. El orden es «para toda asignación existe una descripción», con datos auxiliares que dependen de toda la asignación, también de las clases futuras (C = W_f ∩ {D>0} en (6)). Se trata de una cota de longitud de descripción y no de una predicción en línea. El informe lo reconoce en §1, §4 y §7.
- **Variante aleatoria (2).** Los cuantificadores son «con probabilidad → 1, para todas las A, todas las elecciones de los menús y todas las clases de B». Están bien colocados y la prueba los respeta, porque une sobre palabras, pruebas Z y subconjuntos. He comprobado la cota con casos de control. Con A = ∅ queda h/n ≥ 1 − s_B. Con A total y una sola propuesta uniforme queda h/n ≥ e^{−S}. Con todos los primos por encima de √n, el centro común da e^{−b}(1−s_B) y hay igualdad. No hay contradicción.

## Revisión por secciones

**§2 · Recortes, criba (3) y (4).** (3) es la gran criba de Gallagher, con separación 1/(4P²) y ∫|F′|² ≤ 4π²n²|Y|. La constante (4P²+4πn) es correcta. La he comprobado numéricamente en 300 casos aleatorios (n ≤ 3000) con cociente máximo LHS/RHS de 0,038. El paso (3)⇒(4) es correcto: cada residuo malo aporta n²/(L²p). Los recortes dejan clases de longitud ≥ ℓ: en la primera escala, n/p ≥ L^20 > L^14; en la segunda, n^{4η} > n^{2η}. Las condiciones 2ℓ < p y β ≤ 1 se cumplen. Hay una errata menor: «respectivamente» mezcla los dos recortes. El de n/L^20 cuesta O(log L/L) en masa y en posiciones; el de n^{1−4η} cuesta O(η) en masa y O(η+1/L) en posiciones. Es cosmético.

**§3 · Dos listas, (5) a (8).**
- (5) es correcta y no usa Z. Un fallo fuera de la primera lista con pN_p(W,d) > |W|+n/L obliga a que haya más de K_p residuos malos. Como (1+P²/n)/max(1,P²/n) ≤ 2, la masa es O(L^{−3}). La iteración con Σr_j² = O(1/L) es correcta.
- Las designaciones distintas son correctas: un segmento tiene paso q ∈ B, q ≠ p, y menos de p elementos, así que no contiene dos puntos congruentes módulo p. Lo he comprobado exhaustivamente para p, q < 60. La dominación binomial también es correcta: el segmento designado contiene x ∈ C ⊆ W_f ⊆ W_p.
- Chernoff está bien: t = μ − meta ≥ M/(pL), μ ≤ 2M/p y exponente ≥ M/(4pL²). En la primera escala vale ≥ L⁴/8, porque M = P L⁶ crece con P. Mi sospecha de que la media fuera menor que 1 era infundada. La unión sobre menos de n² pares y la cola (eμ/k)^k con K > 4eC_c son correctas. Condicionar al suceso bueno multiplica la media por como mucho 1+o(L^{−3}).
- (7) es correcta. Las excepciones de la segunda lista se transfieren al conjunto fijo C, con |C| = H. Los borrados de Z son disjuntos. U no depende de Z, y por eso la variante «Z que maximiza la masa predicha» de §4 también es válida.
- (8) es correcta: los U_j son disjuntos entre sí y de W_f, y Σ_{W_f} D ≥ H.

**§4 · Descripción.** (9) sale de (5) y (8) por álgebra directa, que he comprobado. Φ′ = 1 − z − re^{−r} ≥ 1 − z − 1/e > 0 y Φ(0) = 1 − z − S < 0, así que la raíz positiva es única. El argumento de las ⌈L⌉ etapas da una etapa con g_k ≤ (S+o(1))/L, y r es monótona. Decodificación: A_k es el conjunto de primos con etapa ≥ k o literales. El decodificador conoce las etapas de los primos anteriores, sus clases y Z. Por tanto reconstruye W y W_p sin clases posteriores ni una franja inicial. El ensayo `encoding()` cubre el modelo de juguete. El coste es O(log L) bits por primo y O(L²·P/L⁸) bits para las pruebas, en total O(P log L/L). Correcto. El tamaño (1) coincide con la unión de las dos listas de K_p.

**§5 · Aciertos de menús.** Las palabras son (R+1)^{π(2P)} = exp(o(P)) porque log R = o(log P). Hay exp(O(P n^{−η} L)) = exp(o(P)) pruebas Z y exp(O(P/L)) subconjuntos. Dados la palabra y Z, las listas de p quedan determinadas antes de revelar el menú de p, por lo que la cota (R/p)(2K_p+K′_p) ≤ n^{−η/3} es válida sin independencia. La exigencia ≥ εP/L de aciertos da exp(−εηP/3). La unión cierra y es uniforme en el condicionamiento anterior. En la variante de una propuesta, la probabilidad es ≤ 2(L^{−5}+L^{−10}) ≤ 4/L⁵ y el factor log L de la cota vence a exp(O(P/L)). Correcto.

**§6 · Bloques altos.** La criba con X = V∩Z, |X| ≤ 2KM y umbral M/L da O(PL²n^{−η}), porque P² + n ≤ 5P² cuando 2P ≥ √n. La tercera lista transfiere las excepciones a X ⊆ W_p ∩ Z, con masa O(L²n^{−η/2}). (10) es correcta. Promediar en Z con E|Y∩Z| = βT_β(Y) es válido, porque x está en D(x) segmentos independientes. g_β decrece en β, β crece con P, y 1_{d>0} ≤ g_β(d) ≤ d. Con eso (11) es correcta. En los bloques bajos se usa (7), y Σr_j ≥ a − O(ε). La combinación (a+e^b)H ≤ s_B n + O((ε+1/L)n) y la restitución con coste O(η) son correctas, y el orden «η, ε y luego n» es correcto.

**§7 · Ajuste.** La cota superior |W_f| ≤ e^{−s_A}n + o(n) usa una cuarta lista por N_p(W_p,d) creciente y (4) con Y = V. Es correcta, y §5 la cubre con 3K_p. El centro común da que dos clases de módulos q, q′ > √n solo se cortan en t, porque qq′ > n. La cobertura es ≥ s_B|W_f| − π(n). Como s_B ≤ log 2 + o(1) < 1, hay igualdad e^{−b}(1−s_B).

## Hallazgos

1. **[wording] §1, frase «Cuando cada menú contiene una sola propuesta se permite también a>0 y R creciente».** Es ambigua. Si significa que la igualdad para la mejor extensión vale también con a > 0, no está probada: §7 solo construye la extensión óptima con a = 0. Si significa que (2) vale, es redundante, porque (2) ya permite a > 0 y R creciente con log R = o(log n). *Reparación:* suprimirla o sustituirla por «(2) vale en particular con una propuesta por primo». Comprobado: ninguna otra afirmación depende de ella.
2. **[wording · alcance] Igualdad con a = 0 y primos libres > √n.** Junto con a = 0, esto obliga a que todo 𝒫 esté por encima de √n, es decir, a c ≥ 1/2. Para c < 1/2, que es el régimen de interés en 688, la afirmación de igualdad es vacía. *Reparación:* decir explícitamente «solo cuando c ≥ 1/2». Comprobado.
3. **[wording] «Predicción».** Los datos auxiliares (Z y el número de etapa) se eligen conociendo toda la asignación, incluidas las clases posteriores. El resultado es una cota de longitud de descripción, como el informe admite en §1 y §7. El título puede inducir a leerlo como predicción en línea. *Reparación:* llamarlo «descripción con listas» en el título. Es cosmético.
4. **[wording · alcance] Parte determinista posiblemente vacía.** Depende de que existan casi-coberturas con c = 9/25 y h ≤ n/50000. Además, su coste total en bits puede ser del orden de r_*·n por los fallos literales y de log n por índice para p > √n, como el informe reconoce. No aporta nada a (i) ni a (ii) sin un argumento adicional que la contradiga.
5. **[cosmetic] §2,** «respectivamente» en los costes de los dos recortes, ya descrito en §2 arriba.

No he encontrado errores, contraejemplos ni lagunas que no se puedan reparar en las pruebas.

## Veredicto final

**Sin objeción matemática** a las demostraciones de §2 a §7 en el digest `6eaf8e67…a7d1`. Las observaciones 1 a 4 son de redacción y alcance. «Sin objeción» no significa «correcto». Es una revisión en prosa de una sola familia.

- Auditoría del proyecto: SHA256SUMS coincide. Gate 0 pasa: run PASS, stdout y script idénticos al recibo congelado, check --strict-warnings PASS, y el self-test falla como está previsto.
- lean_gate: no aplica y no se ejecutó. El paquete no contiene Lean y este encargo no lo pedía.
- Revisión entre familias: esta es una revisión de la familia Claude. Hacen falta otras familias sobre este mismo digest para hablar de convergencia.
- Estado del problema original: sigue abierto. Este resultado no resuelve ni (i) ni (ii).

## Lo que no he comprobado

- Las constantes implícitas O_c, más allá de su orden y de su independencia de ε.
- La existencia de asignaciones que hagan no vacía la parte determinista.
- La exactitud de Mertens y de π(x) ≪ x/log x con errores explícitos. Uso las formas estándar.
- Que el verificador cubra regímenes asintóticos. No lo hace por diseño.
- La formalización en Lean.
- Ningún fichero fuera del manifiesto.
