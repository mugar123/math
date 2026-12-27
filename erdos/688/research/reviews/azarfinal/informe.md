# Revisión ciega R109 · B-109 «Huecos y filas de paso primo»

Revisor: Claude Opus (familia Anthropic), trabajador Orca `task_f9de2b9d760b`. Fecha: 2026-12-26. Tiempo: unos 45 minutos.

**Objeto revisado:** `/workspace/Erdos688/.jobs/revision_azarfinal/`, con `SHA256SUMS` de digest
`4303f75178b2fc6cfc34374125758dfeb52bf72035e4110749c4d22c389642e0` (comprobado con `sha256sum`). `sha256sum -c SHA256SUMS` da OK en los 11 ficheros. En particular:
`paquete/informe.md` `2d6a0c3dd00e3519e65b7170c3981a62dbb24edc6609e72dbc64ff4d8cf4625d` y
`paquete/verificar.py` `8bca78becfdae2563d324b54e6d9af2c0ff1d543e448278ae40e0d13731b9bce`. No modifiqué nada de lo recibido.

**Leído:** guía `blind-review`, `enunciado.txt`, `documentacion.txt`, el paquete completo y, después de fijar el primer veredicto, los ficheros de contexto del manifiesto (`ronda5-capacidad_geometrica.md` para cotejar la definición de \(B_\delta\), y `688.md`, `revision-2350.md`, `688_estado.txt`, `195-serial.log` y `688_map.tsv` por encima). No he leído nada fuera del manifiesto.

**Primer veredicto** (guardado en `veredicto_inicial.md` a las 2026-12-26T05:41:27Z, antes de leer el contexto): sin objeción matemática de fondo. Solo observaciones de redacción y de controles.

## 0. Auditoría de ejecución (Gate 0)

| Comprobación | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: el reparto fraccionario obligaría a cubrir 14 con capacidad entera 13`, código 10, como se anuncia |
| `python3 -I -O verificar.py` | `CONTROL_OK`, código 0. No usa `assert` |
| `packet_gate.py run --script <ruta absoluta>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256 = 900ea9d2…de2e514` y `script_sha256 = 8bca78be…b9bce`, **idénticos** al recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. Se omite `constants` porque no hay `constants.json` |

## 1. El enunciado antes que la prueba

Notación: \(L=\log n\), \(l=\log L\), \(Q=n/L\), \(y=e^\xi n^{1/e}\). La capa inferior está formada por los primos \(y<p\le\delta n\), y el tramo superior \(P\) por los primos \(\delta n<p\le n\). \(H\) es el conjunto libre después de la capa inferior. Esto encaja con `Erdos688Prop`: \(\varepsilon=1/e+\xi/L\) y los primos \(\le y\) no se usan. El régimen \(y\approx n^{1/e}\) es el umbral de conteo \(\limsup\varepsilon_n\le1/e\). Ninguna afirmación del paquete toca (i) o (ii), y el propio informe lo dice (§5).

Las cuatro afirmaciones son:
1. Condiciones necesarias de masa, ventanas y residuos para la banda \(B=(\delta n,nl/L]\) con \(\delta=l/(10L)\).
2. Una cota de rareza para conjuntos uniformes del tamaño compatible.
3. Un umbral preciso \(B_\delta\) para huecos aleatorios con \(\delta\) fijo, cobertura entera por debajo e imposibilidad fraccionaria por encima.
4. Un ejemplo entero con \(n=81\).

Ninguna es vacía: 1 y 2 tienen coeficientes positivos para \(\xi=0\), 3 tiene \(0<B_\delta<\infty\), y 4 es un ejemplo concreto. La definición de \(B_\delta\) (sup con marginal \(dt\), configuraciones \((t,x,k)\), depósito \(\sum_{j<k}\delta_{x+jt}\)) coincide con la de `ronda5-capacidad_geometrica.md`. Allí aparece como máximo y con \(\delta<1/2\). El supremo se alcanza por compacidad, y el argumento de §3 vale para todo \(0<\delta<1\), porque solo usa \(2D<p\) y \(pq>n\).

## 2. Revisión por secciones

**§1 (déficits, ventanas, residuos, intervalos, (2)). Correcta.** Se cumple \(\sum_P(c_p-|W_p|)=S+u\) con todos los sumandos \(\ge0\), así que una banda pierde a lo sumo \(S+u\). En la prolongación a \(c_p\) términos desde el primer punto positivo, los términos ausentes son exactamente \(c_p-|W_p|\) y cada uno destruye como mucho \(k\) ventanas, lo que da (1). Los inicios son enteros distintos porque los \(W_p\) son disjuntos. Las versiones por residuos (una fila recorre todos los residuos módulo \(q\) coprimo), con suma de partes positivas de los déficits \(\le k(S+u)\), y por intervalos también son correctas. En (2), \(q\le y<p\) da coprimalidad y cada clase toca \(\le|J|/p+1\) puntos de \(J\). Lo comprobé además en mi script con asignaciones **aleatorias** (no voraces), retiradas, bandas iniciales arbitrarias, \(k\le5\), \(q\le6\) coprimos y la forma con \((\cdot)_+\), en \(n=30,47,60,97\). No hay violaciones.

**§2 (corte móvil). Correcta.** Por sumación parcial con \(\pi=\mathrm{Li}+O(x/\log^3x)\), el error de \(\sum 1/p\) es \(O(L^{-2})\). El desarrollo \(1-\sum_{y<p\le\delta n}1/p=(\log(1/\delta)+e\xi)/L+O(l^2/L^2)\) da \(|H|\ge Q(\log(1/\delta)+e\xi-o(1))\), con \(\pi(\delta n)=O(Qdl/L)=o(Q)\). El exceso de techos es \(\int_0^1(\lceil1/t\rceil-1/t)dt=\gamma\). Rehíce \(\int_{1/N}^1=H_N-1/N-\log N\) y la cola \(\le\pi(\varepsilon n)/Q\). De ahí \(S\le(\gamma-e\xi+o(1))Q\), \(M=Q\log(1/d)\) y \(|B|=(1-d)Ql/L\). Constantes: \(\log10-\gamma=1{,}72537\), \(\log10-3\gamma=0{,}57094>0{,}57\) y \(\log10-0{,}9-\gamma=0{,}82537>0{,}825\). La cota racional del verificador (\(\log10\) por 50 términos de \(2\,\mathrm{atanh}(9/11)\), \(\gamma<H_{10^4}-4\cdot\underline{\log10}\)) es válida. En (3), la unión acotada por \(n^{|B|}2^M(h/n)^m\) es correcta: \(|B|L=(1-d)Ql\), \(M\log2=O(Q)=o(Ql)\) y \(\log(n/h)=l-o(l)\) uniformemente en el rango de \(h\). La optimización en \(a\) (\(\log(a/d)-(a-d)\), máximo en \(a=1\)) también es correcta.

**§3 (umbral aleatorio con \(\delta\) fijo). Correcta en todos los pasos que comprobé.**
- *Necesidad:* la medida de configuraciones \((p/n,\min A/n,|A|)\) es admisible, la marginal tiende a \(dt\) y \(\lambda\mapsto D_\lambda\) es débilmente continua (\(k\le1+1/\delta\)). Las desigualdades de medidas pasan al límite. La convergencia casi segura por Hoeffding es sumable, y el paso de «casi seguro» a «probabilidad \(\to0\)» funciona por Fatou inverso.
- *Distribuciones difusas:* uso \(\nu_n\to D_\lambda\). Para \(D<m\le n-D\) los impactos son incompatibles porque \(2D<p\). La regla de borde da \(|P|\rho/(2D)\approx b_0/L\). Cada clase recibe probabilidad \(O(1/n)\). La reserva por Hoeffding tiene fallo \(\exp(-\Omega(n/L))\).
- *Plantado:* retener con probabilidad \(r/d_m\le1\) da peso exacto \(r\) por punto. Con los pesos \(w\,r^{-|T|}\), las esperanzas son \(\le1\) por primo y \(=1\) por punto presente. Hay independencia por clases disjuntas y por \(pq>n\). Cada sumando vale \(\le C r^{-K}/n\) y el codegrado es \(O(L^K/n)=o(1)\).
- *Lema de redondeo:* la activación auxiliar está bien definida porque \(d_v\le1\), y la supervivencia vale exactamente \(s\). Se cumple \(\Pr(\text{borrado sin emparejar})\le\alpha(1-d_v)+R\alpha^2\). La supervivencia conjunta es \(s^{|A|}(1+O(\alpha|A|^2\eta))\) por la fórmula de producto exacta. \(\mathrm{Var}\,Y_v=O_R(\eta)\), el recorte cuesta \(\le R\sum|Y_v-d_v|\), y con \(j=\lceil\alpha^{-3/2}\rceil\) se cierra. Es una variante con marcado del teorema de Kahn (Pippenger–Spencer fraccionario), y la prueba dada es autocontenida.
- *Tamaño fijo:* el acoplamiento monótono con binomiales a ambos lados es correcto.
- *Límite del modelo:* el propio informe declara bien que estos \(H\) no son conjuntos libres de una capa inferior.

**§4 (ejemplo entero). Correcta, comprobada con cálculo propio independiente.** Hay 10 primos en \((40{,}5,81]\) y 8 aristas, que forman dos 4-ciclos con colores opuestos \((61,61)/(43,79)\) y \((73,73)/(67,79)\). Por fuerza bruta, \(\nu=3\). La búsqueda exhaustiva directa sobre clases da un máximo cubrible de **13 < 14**. La solución fraccionaria con medias unidades tiene carga mínima 1 y presupuesto \(\le1\). El criterio \(|H'|\le|P'|+\nu(H')\) y su versión monótona son correctos.

## 3. Hallazgos

1. **[wording] Resultados, viñeta 3, y §3: la cobertura fraccionaria no se define en el informe.** Solo se deduce de la necesidad y de la ronda 5. *Reparación:* añadir «distribuciones \(\mu_p\) sobre \(\mathbb Z/p\) con \(\sum_p\mu_p(m\bmod p)\ge1\) para todo \(m\in H\)». *Comprobado:* sí, la prueba de necesidad funciona exactamente con esa definición.
2. **[wording] «En cambio» compara regímenes distintos.** Las viñetas 1 y 2 usan \(\delta=l/(10L)\to0\) y \(|H|\asymp Ql\). La viñeta 3 usa \(\delta\) fijo y \(|H|\asymp bQ\), y no es uniforme en \(\delta\). Por tanto §3 no dice nada sobre conjuntos uniformes del régimen de §2. No hay contradicción: con \(\delta\) fijo, el factor \(n^{|B|}=e^{\Theta(QL)}\) hace inútil (3). Además, los huecos aleatorios no son conjuntos libres de una capa inferior, cosa que el informe ya reconoce. *Reparación:* decir explícitamente que las dos comparaciones viven en escalas distintas. *Comprobado:* sí.
3. **[wording] Cifras con márgenes pequeños.** «Más de \(0{,}57Q\)» tiene un margen de \(0{,}0009\) y «supera \(0{,}825\)», uno de \(0{,}0004\). Ambas son asintóticas («para \(n\) grande» por el \(o(1)\)). La cifra de ternas solo vale para \(\xi=0\). En general es \(\log10-3\gamma+3e\xi\). *Reparación:* añadir «para \(n\) suficientemente grande».
4. **[cosmetic] Control de residuos en `verificar.py`, líneas 81-87.** Usa `(cap[p]-k+1)//q` sin parte positiva, así que comprueba una desigualdad más débil que la del texto cuando \(c_p<k-1\). Además \(q=3\) nunca llega a ejercitarse con \(5\le n\le11\), porque \(3\in P\) siempre que \(n\ge8\) y \(2\in P\) para \(n\le7\). La frase «residuos módulo 2 y 3» es, por tanto, parcialmente vacía. *Reparación:* usar `max(0, ·)` y \(n\) mayores. *Comprobado:* sí, mi script con \((\cdot)_+\), suma de déficits y \(q\le6\) pasa.
5. **[cosmetic] `verificar.py`, línea 55, imprime «carga mínima 1» como texto fijo.** La comprobación real es la de la línea 46, que sí es correcta. Las tolerancias de media y varianza en `rounding()` son constantes ad hoc, no las del texto. Sigue siendo un control finito razonable, y mi script comprueba además la pérdida \(\le\alpha(1-d)+R\alpha^2\) en 25 hipergrafos aleatorios por enumeración exacta.

No encontré ningún error (paso falso) ni contraejemplo.

## 4. Veredicto final

**Sin objeción** matemática a las afirmaciones de B-109 en la forma y el alcance en que están redactadas, con las observaciones de redacción 1 a 3 y las cosméticas 4 y 5. «Sin objeción» no significa «correcto».

**Lo que no he comprobado:** no he auditado el TNP con resto \(O(x/\log^3x)\), que es un resultado clásico aceptado. No he reproducido Hoeffding con constantes explícitas. No he calculado \(B_\delta\), que no se usa. No he comprobado ninguna declaración Lean, porque el paquete no afirma ninguna. No he consultado fuentes externas.

## 5. Separación pedida

- **Auditoría del proyecto:** digest correcto, los 11 hashes OK, el recibo reproducido con el mismo `stdout_sha256` y el mismo hash de script, y `packet_gate check --strict-warnings` en PASS.
- **lean_gate:** no aplica y no se ha ejecutado. El paquete no contiene Lean, y el registro `195-serial.log` del manifiesto se refiere a otros módulos y no respalda estas afirmaciones.
- **Revisión entre familias:** esta revisión (familia Anthropic) no tiene objeción. Hace falta al menos otra familia sobre el mismo digest para la convergencia.
- **Estado del problema original:** Erdős 688 (i) y (ii) siguen abiertos. B-109 son resultados parciales y estructurales sobre la capa superior y un modelo aleatorio, y no mejoran el coeficiente de \(\xi\).

Ficheros de esta revisión: `informe.md`, `veredicto_inicial.md`, `recibo_revisor.json` y `comprobaciones_revisor.py` (salida `REVISOR_OK`, que se ejecuta con `python3 -I comprobaciones_revisor.py`).
