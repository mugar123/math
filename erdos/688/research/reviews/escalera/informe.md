# Revisión ciega R65 · B-65 «Cincuenta rectángulos y una suma telescópica»

Revisor: claude-opus-5-6 (familia Claude, Anthropic), effort=high, trabajador Orca `task_6193751c8997`. Fecha: 2026-12-26 (UTC). Tiempo empleado: unos 25 minutos.

**Digest revisado:** SHA-256 de `SHA256SUMS` = `a4ceb088ff2ca65a2208ce2538b3b983a01a63e02d5b38d900c10c3949fcf857`. Coincide con el digest del encargo. `sha256sum -c SHA256SUMS` da OK en los 9 ficheros. Hashes que se usan abajo: `paquete/informe.md` `0f60e256…e692`, `paquete/verificar.py` `f9cce832…5942645` y `paquete/gate0_receipt.json` `ea221f07…b3fb3a`.

**Ficheros leídos:** la skill `blind-review`, `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log`. Todos figuran en el manifiesto. No he leído Kanvas, el chat compartido, el historial del ítem ni otras revisiones.

**Primer veredicto:** está en `primer_veredicto.md` con fecha 2026-12-26T00:38:13Z. Lo escribí después de leer solo la skill e `informe.md`. Decía: «la aritmética y el telescopado son correctos y la aplicación depende de B-57, que hay que cotejar». También listaba cuatro dudas sobre B-57: (a) a (d).

## Resultado de los controles (Gate 0)

| Control | Resultado |
|---|---|
| `python3 verificar.py --self-test` | `VIOLATION: masa insuficiente N=20, masa=0.0646388920, umbral inferior=0.0649037500` y código 10, como se esperaba |
| `python3 -O verificar.py` | `CONTROL_OK` y código 0. No usa `assert`, así que `-O` no cambia nada |
| `packet_gate.py run --script <ruta abs>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, código 0 |
| `stdout_sha256` | `437fe9b243593cefe034646394969a5b55875c628705396c87de21e6cba964f5`. Es idéntico al del recibo congelado |
| `script_sha256` | `f9cce8326f59cefe5077013cae996177648a09d2dc06d20f9aeaa33571942645`. Es idéntico al recibo congelado y al manifiesto |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. `constants` se omitió porque no se suministró |

Mis comprobaciones propias están en `comprobaciones_revisor.py`, con su salida en `comprobaciones_revisor.out` (0 fallos). Comprueban con sympy que las cuatro identidades se cumplen como polinomios, no solo para k<50. También comprueban la derivada de log t − 2(t−1)/(t+1), la suma exacta 100/1521, el momento 166600 y el valor de L con 40 dígitos. Además verifican la equivalencia de la escalera con {i+j≤50}, el balance final y el umbral del grado. Por último comprueban la desigualdad de diagonal y retiradas con primos reales para n=10⁶ y 10⁸, con retiradas aleatorias de masa mucho mayor que 1/5000. No altero nada de lo recibido.

## Revisión por secciones

### 0. Enunciado

El enunciado afirma lo siguiente. Bajo la hipótesis de cobertura de B-57 y para n grande, se pueden retirar primos de masa recíproca total ≤1/5000. Quedan al menos n/10000 aristas antes de podar, con productos ≤ n^{87/100} y primos ≤ n^{51/100}.

No es vacío: la cota sale de un saldo positivo explícito. Tampoco dice más de lo que se prueba. No afirma el corte 49/100 y no toca las partes (i) y (ii) de `enunciado.txt`, que siguen abiertas. Es un eslabón intermedio de la ruta «ciclos», coherente con la fila GB del mapa.

Hay una salvedad (hallazgo 1). Las nociones de «arista», M, R, «redundancia» e «hipótesis de cobertura» vienen de B-57, que no está en el paquete. El enunciado solo se puede leer de forma relativa a B-57.

### 1. Rectángulos y partición por exponentes

Las comprobaciones salen bien:

- A_k = (0,507−0,003k, 0,510−0,003k], para k=0,…,49, recubre de forma disjunta la banda (0,36, 0,51] en 50 tramos de ancho 0,003. El tramo A_k es la celda 50−k.
- B_k es la unión de las celdas 1,…,k, y B_0 = ∅.
- Los extremos superiores suman 870, de modo que pq ≤ n^{0,87} en cada rectángulo. La igualdad pq = n^{87/100} es imposible para n>1, porque obligaría a que pq fuera una potencia 87-ésima.
- Como los A_k son disjuntos, cada par ordenado aparece como mucho una vez.
- La condición i+j≤50 es simétrica (comprobado en el script).
- Las escaleras caben en la banda, así que insertarlas por inclusión en «todos los pares ordenados de la banda con producto admisible» es legítimo.

El límite L es correcto. Por Mertens, w(P(s,t)) → log(t/s) para exponentes fijos 0<s<t, con s ≥ 360 > 0. Así w(A_k) → log((170−k)/(169−k)) y w(B_k) → log((120+k)/120). Es una suma finita de 50 productos, así que no hace falta uniformidad. L = 0,066455191466… con 40 dígitos, y coincide con el intervalo del verificador.

### 2. Cota logarítmica e identidades de telescopado

- Para t ≥ 1 se tiene log t ≥ 2(t−1)/(t+1). La derivada (t−1)²/(t(t+1)²) está comprobada simbólicamente.
- Los factores son exactamente 2/x y 2k/y, con x = 339−2k > 0 e y = 240+k.
- La igualdad x + 2y = 819 = 3·273 hace que AM-GM dé 273³ ≥ xy². La identidad 273³ − xy² = (k−33)²(753+2k) es cierta como polinomio.
- Al multiplicar las cotas inferiores no negativas se obtiene L ≥ Σ 4k/(xy) ≥ Σ 4ky/273³. Son legítimas: todos los factores son ≥ 0, y para k=0 ambos lados valen 0.
- F(k+1) − F(k) = k(240+k) es cierta como polinomio. F(50) = 334425 y 4·334425/273³ = 100/1521 exactamente, porque 273³ = 1521·13377.
- Mejora opcional: (c−a)² ≥ 0 da 1/a ≥ (2c−a)/c² con a = xy > 0. Se cumple que 2·273² − xy = 273y + 2(k−33)². El momento vale 166600 y la primitiva del momento es correcta como polinomio. Se llega a 0,0659861660… < L. Correcto, aunque no se usa.

### 3. Diagonal, retiradas y presupuesto

- **Diagonal.** Cuesta Σ 1/p² ≤ n^{−9/25}·W. Correcto, porque cada primo de la banda aparece una vez como (p,p) y p > n^{9/25}.
- **Retiradas.** Para pares ordenados con algún extremo retirado, Σ ≤ Σ_{p ret}1/p·W + W·Σ_{q ret}1/q ≤ 2ηW. Correcto, porque ambas coordenadas están en la banda.
- **Desigualdad de pares.** 2Σ_V 1/Q_e ≥ S_n − (n^{−9/25}+2η)W, porque los pares ordenados no diagonales son dos orientaciones de cada par creciente. Cuadra con primos reales para n = 10⁶ y 10⁸, sin fallos.
- **Masa de la banda.** W → log(17/12) ≈ 0,3483 < 5/12, así que eventualmente 2ηW ≤ 1/6000.
- **Recuento de pares.** |V| ≤ n^{0,87} por unicidad de la factorización, así que 2|V|/n ≤ 2n^{−0,13} → 0.
- **Redundancia.** La cuenta Σ_p(n/p+1) − (n − huecos) sobre primos de (n^{9/25}, n] da R/n ≤ log(25/9) − 1 + 1/50000 + o(1), si 1/50000 es la fracción de huecos que admite la hipótesis. Es coherente con la fila GB del mapa (≤ n/50000 huecos).
- **Cota de 3r.** Σ_{j≤5} t^j/j! > 5/3 con t = 10217/20000. Todos los términos son positivos, así que exp t > 5/3 y log(25/9) < 2t. Entonces 3r < 3(2t−1+1/50000) = 6516/100000 exactamente. El 3r real es 0,0650137.
- **Saldo.** 100/1521 − 1/6000 − 6516/100000 = 31907/76050000 > 4/10000, en exacto. Con el L real el margen es 0,00127. Todas las cotas o(1) son uniformes en clases y retiradas: Mertens, W, la diagonal, |V| y π(n)/n no dependen de ellas.

### 4. Aplicación a los grados

- **Poda.** Podar vértices de grado < d = 10⁻⁶ n^{0,13} pierde ≤ d·|V| ≤ 10⁻⁶ n aristas. Quedan ≥ n/10⁴ − n/10⁶ > 0, así que el grafo podado no es vacío y su grado medio es ≥ d.
- **Comparación con GT.** Como N ≤ n^{0,87} y 13/100 > 87/700, se cumple d > 434 N^{1/7} a partir de n ≈ 10^{1511,6}. «Eventualmente» es correcto, aunque el umbral es astronómico. Es irrelevante para un resultado asintótico, pero conviene que conste.
- **Alcance.** La aplicación de GT, es decir la coloración propia, los pares disjuntos y el carácter simple del grafo, queda fuera del paquete, como el propio informe declara.

### 5. Calibración y verificador

- **Calibración con 20 tramos.** Con N=20, hi20 = 0,0646388920 < 0,064639 < 0,0649037 ≤ 3r. La conclusión «esa escalera no basta» es correcta y su alcance está bien limitado.
- **Encierro de log t.** El intervalo 2(z+z³/3+z⁵/5) ≤ log t ≤ lo + 2z⁷/(7(1−z²)) es válido.
- **Auto-test.** Es genuino: cambia la masa exigida y hace fallar la comparación. Con todo, es un auto-test débil, porque no planta un error en la aritmética de certificación. Por ejemplo, no comprueba que una primitiva alterada falle.
- **Cotas de los logaritmos.** Las comparaciones encadenadas `a == b <= c` del verificador están bien usadas. Las cotas de logaritmos para N=50 se comparan con la cota inferior racional del logaritmo, lo cual es correcto.

## Hallazgos

1. **[gap] §3, «La desigualdad finita 4m ≥ M−3R de B-57» y «Ampliar la banda preserva el argumento de tres primos».** Todo el paso de la masa a las aristas descansa en B-57, y el paquete no incluye ni su enunciado ni las definiciones de m, M y R. En concreto, sin B-57 no puedo comprobar tres cosas:
   - (a) Que M esté normalizado con el factor 2, es decir M ≥ 2Σ_V(n/Q_e − 1). Este factor es imprescindible: con M = Σ_V(n/Q_e − 1), la masa sería unos 0,033 frente a 3r ≈ 0,065 y el balance fallaría. La propia calibración usa la misma convención.
   - (b) Que la desigualdad valga para una familia arbitraria V de pares (tras retiradas y con primos hasta n^{0,51} > n^{1/2}) mientras R se calcula con todos los primos originales.
   - (c) Que la hipótesis de cobertura sea «primos en (n^{9/25}, n] con ≤ n/50000 huecos», que es lo que fija el sumando 1/50000 de r.

   La justificación del «argumento de tres primos» es plausible, porque tres primos > n^{9/25} tienen producto > n^{1,08} > n y eso no depende del extremo superior. Aun así, es una afirmación de una línea sin la prueba a la vista.

   **Reparación propuesta.** Añadir al paquete el enunciado exacto de B-57 en esta forma: para toda familia V de pares de primos distintos de (n^{9/25}, n] con pq ≤ n^{87/100}, se cumple 4m(V) ≥ M(V) − 3R, con M(V) ≥ 2Σ_V(n/Q_e − 1) y R la redundancia de la cobertura completa, R ≤ n(log(25/9) − 1) + huecos + π(n) + o(n). Habría que añadir también su prueba o la referencia Lean con axiomas.

   **¿Basta?** Sí. He comprobado que, con esa forma, el resto de la cadena es correcto y cierra con margen exacto 31907/76050000 − 4/10000 > 0. Es una comprobación condicional: no he verificado B-57.
2. **[wording] §4, «borrar vértices de grado menor que…».** Debe decir «borrar iterativamente, hasta que no quede ninguno». La cota de coste d·|V| vale para el proceso iterado, y solo el proceso iterado garantiza el grado mínimo. Reparación: cambiar el texto. Basta.
3. **[wording] §3, «Por factorización única |V| ≤ n^{87/100}».** Es correcto, pero implícitamente cuenta los vértices de la red de contactos como pares {p,q}. Conviene decirlo, porque luego N = |V_vivo| se usa como número de vértices en GT.
4. **[cosmetic] Verificador.** El auto-test no planta un fallo en las identidades: solo cambia la masa exigida. No afecta a la corrección, porque mis comprobaciones simbólicas cubren las identidades.
5. **[cosmetic] Umbral «eventualmente» del grado.** Es del orden de n > 10^{1512}. Es irrelevante para la asintótica.

No he encontrado errores ni contraejemplos en la parte autocontenida del paquete.

## Veredicto final

**Objeción solo de dependencia (gap 1). Sin objeción a la matemática autocontenida.**

La partición, el límite de Mertens, la cota logarítmica, las identidades de telescopado (comprobadas como polinomios), el valor exacto 100/1521, la diagonal, las retiradas, la cota de 3r, el saldo 31907/76050000 > 4/10000 y la comparación de grados son correctos.

La conclusión «al menos n/10000 aristas» solo es válida relativa a B-57 con la normalización del hallazgo 1. Esa normalización no se puede comprobar dentro de este paquete congelado.

«Sin objeción» no significa «correcto».

## Lo que no he comprobado

- El enunciado y la prueba de B-57: la desigualdad 4m ≥ M − 3R, las definiciones de m, M y R y el argumento de tres primos con la banda ampliada.
- El teorema GT y sus demás hipótesis: coloración propia, pares disjuntos en vecindades y grafo simple frente a multigrafo.
- Las formalizaciones Lean. `195-serial.log` informa de un PASS de leanchecker en 195 módulos, pero no cubre ninguna declaración de B-65 ni las he auditado. Este paquete no tiene comprobación en Lean, y no ejecuté lean_gate.
- La auditoría del proyecto y la revisión por otras familias.
- Las fuentes de antecedentes que fallaron en `688.md` y `revision-2350.md`.

## Separación del estado

- **Auditoría del proyecto:** no se ejecutó en esta revisión.
- **lean_gate:** no se ejecutó, y B-65 no tiene declaración Lean.
- **Revisión entre familias:** esta es una revisión de la familia Claude sobre el digest `a4ceb088…cf857`. Faltan las de otras familias.
- **Problema original Erdős 688:** las partes (i) y (ii) siguen abiertas. B-65 es un paso intermedio de la ruta de ciclos.
