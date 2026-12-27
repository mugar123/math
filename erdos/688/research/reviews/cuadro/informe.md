# Revisión independiente R58 · B-58 «Rectángulos simultáneos y cierre aritmético de ternas»

**Revisor:** asiento de revisión R58 (Claude, familia Anthropic, modelo claude-opus-5-6 configurado, esfuerzo alto). Trabajo con la skill blind-review.
**Fecha:** 2026-12-26, de 00:15 a 00:35 UTC aproximadamente según el reloj del sistema. Unos 25 minutos.
**Objeto revisado:** `/workspace/Erdos688/.jobs/revision_cuadro/`
**Digest del manifiesto:** `SHA256SUMS` = `0b1e6385591517b6045c72b5f1f8df2cd3fddb6534ba3b9828e9cb32a6577d68`. Coincide, y `sha256sum -c` da 9/9 OK antes y después de la revisión.

| Fichero | SHA-256 |
|---|---|
| paquete/informe.md | e50af04075a48a3bfc539a5bd58ed9d1d41b25c68f0de0a81aa2731925cb0bc8 |
| paquete/verificar.py | 9dd6eb01721a2a610548010a38c6db5e0e873a9f7fb1959b4d45aa7a8fde2af9 |
| paquete/gate0_receipt.json | aae07f594b32ab6654069537d188b9d481b86fd1791ef45007162c266cf0d729 |
| enunciado.txt | a01b12e14f5c57271b3a7d8f67d0237aaafde32aab37551e2a5c87cbe1bb0fb3 |

**Ficheros leídos:** la skill blind-review y los nueve ficheros del manifiesto: enunciado.txt, paquete/{informe.md, verificar.py, gate0_receipt.json}, 688.md, 688_estado.txt, 688_map.tsv, 195-serial.log y revision-2350.md. No he leído ningún otro texto de investigación, ni Kanvas, ni el chat, ni el historial del ítem. No he modificado nada de lo recibido.

**Veredicto inicial:** está en `veredicto_inicial.md`, con fecha 2026-12-26T00:16:05Z y sha256 d2794ee23561ca583f8c0076028c99faacddfd970b26ac63f516aad92f0ad2a2. Lo escribí tras leer solo el enunciado y el informe, antes de abrir el resto del manifiesto.

---

## 0. Separación exigida por el proyecto

| Plano | Estado |
|---|---|
| **Auditoría del proyecto** | No la he hecho ni se me pidió. Solo he leído 688_estado.txt y 688_map.tsv como contexto. El mapa no tiene una entrada propia para B-58. La más cercana es WR, en `unchecked`. |
| **lean_gate** | No aplica, porque B-58 es prosa sin Lean. El registro 195-serial.log muestra RESULT: PASS para otros módulos (195 replays y 16 auditorías de axiomas sobre otros teoremas). Ese registro no afecta a nada de este paquete y no lo he reejecutado. |
| **Revisión entre familias** | Esta es una revisión de la familia Anthropic. Si el autor es de otra familia, cuenta como una de las revisiones necesarias, pero no la sustituye. |
| **Problema original** | Erdős 688 sigue abierto en sus partes (i) y (ii). B-58 es un lema estructural condicional a W=o(n), con una disyuntiva final sin cerrar. No mejora ninguna cota de εₙ, y el propio informe lo dice. |

## 1. Controles mecánicos (Gate 0 repetido por el revisor)

Todo se ejecutó fuera del directorio del autor, con `python3 -I`.

| Control | Resultado |
|---|---|
| `python3 -O verificar.py --self-test` | Imprime `VIOLATION: orden 4, columnas 0,3, parejas 8/16` y sale con código **10**. Coincide con lo descrito: 8 de 16 parejas en las columnas 0 y 3. |
| `python3 -O verificar.py` | Sale con código 0 e imprime `CONTROL_OK`. El sha256 de stdout es 6acadddb…4325. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | **RESULT: PASS**, exit_code 0 y 0,448 s. |
| Comparación con el recibo congelado | `script_sha256` es idéntico (9dd6eb01…f9). `stdout_sha256` también es idéntico (6acadddb95…cfe4325), con 277 bytes. |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | **RESULT: PASS** con 0 errores y 0 avisos. El paso «constants» se omite porque no hay constants.json. |

Mi recibo es `recibo_revisor.json`, con sha256 8ebadf8413a89277ceaef45686c51ed68f4a4619fce206fea1f92218b5445af2.

**Mis comprobaciones independientes** están en `comprobaciones_revisor.py` (sha256 e34aa3ce5512b6a73e8e25e405e1d6565de9bb71ab65febb3da62d634e6f77c9). No importan nada del paquete. Las ejecuté con `python3 -I -O`. El autotest plantado falla con código 10, como debe. La ejecución normal imprime `REVISOR_OK` con código 0, y el sha256 de su stdout es 0f3a512f46c224e19aecb50a856c618fa09746af113f2dd380374d4dafc73952. Comprueban lo siguiente:

1. Las desigualdades puntuales de §1, de forma exhaustiva para grados entre 0 y 9 en las cuatro familias:
   * 0 ≤ d_Ud_V − g_Ug_V ≤ (D−1)₊;
   * d_U−k ≤ 1+Σ|d_X−d_Y|;
   * d_Ud_V−k² ≤ D((d_U−k)+(d_V−k));
   * el déficit es nulo cuando D<2.
2. La tabla (i,j,i+j,i+2j) mod k tiene las seis proyecciones biyectivas exactamente cuando k es impar, para k ≤ 61.
3. La cuadrícula de §3 con los parámetros literales del informe: h,k coprimos en [H/2,H] y b en [0,⌊T/2⌋). El verificador del autor usa [1,H] con min(h,k) ≥ N. Compruebo que los índices caben y son distintos, que los pares tienen a lo sumo |[H/2,H]| preimágenes y que las ternas no colineales tienen a lo sumo una. Compruebo también que las ternas colineales sí tienen varias, lo que confirma que el alcance «no colineales» es necesario.
4. Las identidades algebraicas de §5, verificadas simbólicamente con sympy:
   * X−y = zH_PPf;
   * X−w = tJQ′f;
   * B₀X−C = H_PP·JQ′·f;
   * B₀x−C = pqf, B₀y−C = qfH_PP y B₀w−C = pfJQ′;
   * y_i−x_i = q(r₀a+Dk_i).
5. 78 sistemas plantados con primos reales, en los que r₁=r₀A₀+B₀h y r₂=r₀A₀+B₀k son primos. Dentro de una caja con |det| < r₁r₂, todas las soluciones son múltiplos de (A₀,B₀). Fuera de la caja, construyo por CRT soluciones no proporcionales en 5 de 5 casos, así que la cota del determinante es necesaria.

## 2. El enunciado antes que la prueba

Resumo lo que el informe afirma. Fija la banda de exponentes (0,369; 0,370] y cuatro subfranjas A, B, Q y S de igual longitud logarítmica, formadas por celdas diádicas completas. Toma clases arbitrarias a_p. Supone W=Σ(D−1)₊=o(n). Con eso afirma:

* (a) una tabla común de tuplas con masa (c²+o(1))n en cada una de las seis parejas;
* (b) tras una poda que pierde o(n), cada contacto tiene muchos rectángulos en los 12×2 grafos;
* (c) en casi toda fila (p,q), ponderada por T, hay una cuadrícula N×N con N=⌊n^0,001⌋ y densidad 1−o(1), en la que toda terna de índices no colineales de posiciones ocupadas tiene al menos L₃−1 cierres en cuatro orientaciones;
* (d) una muestra n^0,25 con las propiedades de §4;
* (e) para la esquina primitiva, una disyuntiva.

El informe declara de forma explícita que no excluye ninguna rama, que no obtiene una pérdida lineal y que no mejora 1/e.

**Vacuidad.** La hipótesis W=o(n) obliga a que Σ_{D≥2}D=o(n), mientras que Σd_Ud_V≍n. Por tanto, la masa de parejas tiene que concentrarse en enteros con D→∞, es decir, en configuraciones de tipo «centro». El lema no prueba que existan perfiles con W=o(n), y la ruta del proyecto («rigidez», W) busca justamente excluirlos. Como lema para una reducción al absurdo, que sea vacuo no es un defecto: es el objetivo. Pero ninguna de sus conclusiones debe leerse como información sobre coberturas reales mientras W=o(n) no se haya establecido o refutado. El enunciado no toca εₙ y no contradice el enunciado de Formal Conjectures. No lo traduce: es un lema auxiliar.

## 3. Revisión por secciones

### §1 · Tabla común y seis proyecciones: correcta, con una laguna cosmética

* Σg_U² ≤ Σd_U(d_U−1) ≤ na_U²+M² es correcto, porque cada pareja ordenada de primos distintos tiene a lo sumo n/(pp′)+1 soluciones.
* Para la cota inferior Σd_Ud_V ≥ na_Ua_V−|U||V| uso CRT en sentido inverso. El informe la usa de forma implícita. Con ella sale la desigualdad Σ(g_U−g_V)² ≤ n(a_U−a_V)²+4M²+2W, que es exacta. Mertens con celdas completas da a_U−a_V=O(1/log n).
* **Hallazgo 1 (cosmético, laguna menor).** La frase «al reponer los indicadores … solo hay a lo sumo W puntos con D≥2» no basta tal como está escrita. En un punto con d_U=0 y d_V=d, el término (d_U−d_V)² excede a (g_U−g_V)² en 2d−1, no en 1. Mi script encuentra un exceso de 9 con grados pequeños. **Reparación:** la corrección total es Σ_{D≥2}(2D−1) ≤ 4W, porque D ≤ 2(D−1) cuando D≥2. Sigue siendo o(n). Reparación comprobada.
* Si k es impar, los determinantes de las seis parejas de columnas son ±1 o ±2, así que cada proyección es biyectiva. Lo comprobé simbólicamente y por enumeración hasta k=61.
* Σ(d_Ud_V−k²)=o(n) se sigue de d_Ud_V−k² ≤ D((d_U−k)+(d_V−k)), de Σ_{D≥2}D ≤ 2W y de Cauchy–Schwarz con ΣD²=O(n). Es correcto.
* La unicidad triple vale porque el producto de tres primos mayores que n^0,369 supera n^1,107, y dos etiquetas en un mismo x fijan la tupla. Es correcta.
* **Hallazgo 2 (redacción).** Dice «más generalmente, dentro de cuatro franjas prefijadas de anchura positiva …». Todos los presupuestos de exponentes dependen de que las cuatro subfranjas estén dentro de (0,369; 0,370]. Por ejemplo, con una banda (0,36; 0,40] el margen full_degree=1−2v−t−d ya es negativo. Hay que limitar la frase a franjas prefijadas *contenidas en (u,v]*. La conclusión del paso no cambia.

### §2 · Poda simultánea en doce grafos y dos orientaciones: correcta

* Los grafos son simples por la unicidad triple. s y x son coloraciones propias por la unicidad triple y por la propiedad de parejas. Hay 4×3=12 grafos por grupo, y se toman los dos sentidos.
* **Coste por grado.** Como los grados solo decrecen, cada par (grafo, vértice) se cobra menos de d veces. El total es n^{0,003+2v}d·polylog = n^0,998, lo que está bien.
* **Coste por conjuntos malos.** Cada cargo al conjunto S corresponde a borrar la arista (p,r) con S⊂N(p), así que p deja de ser vecino común de S. Los vecinos comunes nunca reaparecen, de modo que cada S recibe menos de L_j cargos a lo largo de toda la historia. Esto vale aunque haya borrados intercalados por otras causas, porque solo intervienen la monotonía y el hecho de que p∈CN(S) en el momento del cargo. Cada borrado por la regla j con a ≥ d produce más de η·C(a−1,j−1) ≫ ηd^{j−1} cargos. Los exponentes son 0,003+1,11+0,134+0,001−0,255=0,993 y 0,003+1,48+0,020+0,001−0,510=0,994. Los he comprobado.
* Al final, cada arista tiene al menos (1−η)(d−1)(L₂−1) rectángulos. La pérdida de a lo sumo 4 cierres por segundo vecino, al exigir x y colores distintos, es correcta: solo pueden coincidir aristas diagonales, y cada coloración propia admite a lo sumo una coincidencia por diagonal.
* El argumento es determinista y no usa ninguna heurística sobre los grados esperados. Las cotas de coste valen sin condiciones.

### §3 · Cuadrículas dentro de filas aritméticas (la elección de las progresiones): correcta

* Las filas de CRT tienen T=F/(pq)+O(1) ≫ n^0,257 posiciones. Los huecos son o(n) por §§1–2. Cada posición retenida determina r y s, que no se repiten dentro de la fila.
* **Recuento de malos.** Basta fijar (intervalo, etiqueta fija, r₁..r_j), y entonces p pertenece a un conjunto de vecinos comunes de tamaño menor que L_j. Como las posiciones son inyectivas por la unicidad triple, el total es O(n^{0,003+(j+1)v}L_j). Al normalizar por T^j con peso T salen n^{−0,010} y n^{−0,011}. Lo he comprobado.
* **Progresión bidimensional b+ih+jk.**
  * Cabe, porque b+(N−1)(h+k) < T/2+2NH ≤ T.
  * Los índices son distintos, porque gcd(h,k)=1 y k ≥ H/2 > N.
  * El número de pares coprimos es ≫ H², porque ζ(2)−1<1.
  * La probabilidad de que una posición dada ocupe un índice es O(1/T).
  * Para un par de índices hay a lo sumo H/2+1 soluciones (h,k), lo que da una probabilidad O(N/T²). Es mejor que la O(N²/T²) que se afirma.
  * Para una terna no colineal hay una sola solución, con probabilidad O(N²/T³).
  * La unión da N⁶n^−0,010+N⁸n^−0,011 = n^−0,004+n^−0,003, y Markov cierra el argumento.

  He reproducido todo esto con [H/2,H] literal.
* La coprimalidad de h y k tiene un uso doble y legítimo: hace distintos los índices y, en §5, convierte la colinealidad en H_P∈ℤ.
* **Hallazgo 3 (redacción).** La «Conclusión» dice «Todas sus ternas de índices no colineales». §3 sí dice con precisión «entre sus posiciones ocupadas». Conviene añadir *ocupadas* en la Conclusión.

### §4 · La muestra: correcta

* ρ ≫ n^−0,120 log n y σ ≪ n^−0,119 log n, que son correctas para celdas diádicas.
* El peso esperado de las apariciones ausentes es o(n) por linealidad.
* **Colisiones.** El muestreo sin reemplazo solo puede bajar la probabilidad condicional. La cota es σ·Σd_Ad_B(d_A+d_B−2) ≤ σM³ = n^0,991, porque cada terna de primos tiene a lo sumo un x. Es correcto.
* **Segunda poda.** Los exponentes 0,998, 0,995 y 0,997 son correctos. La regla global para (q,s) tiene margen polinómico nulo: w+2v+0,020=1, que el verificador codifica como igualdad. Aun así es o(n), gracias a los logaritmos: ρ^−2 ≪ n^0,24/log²n y |Q||S| ≪ n^0,74/log²n, lo que da O(n/log⁴n), mejor incluso que el O(n/log²n) declarado. **Observación, sin objeción:** si se cambiaran las constantes, este término sería el primero en romperse.
* Los cierres disjuntos, en número ≫ n^0,016, se obtienen por un argumento voraz válido mientras t < L′−1.

### §5 · Divisibilidad, colinealidad y disyuntiva: correcta dentro de su alcance

* Los lados opuestos de un rectángulo tienen longitudes distintas, y las diferencias orientadas no se repiten entre filas, porque cualquiera de esas igualdades exigiría que tres primos distintos dividieran un entero no nulo menor que n. Es correcto.
* **Colinealidad.** Que (x_i,y_i) estén alineados equivale a que m₁k=m₂h, donde y_i−y₀=qPm_i. Con gcd(h,k)=1 esto da y_i=y₀+qPH_Pk_i con H_P≠0. La cota |H_P|P ≪ Np se sigue de h ≥ H/2. Todo correcto.
* Con D=H_PP−p, la congruencia r_i | r₀a+Dk_i se cumple. a≠0 por la propiedad de parejas en x₀, y D≠0 porque P≠p. La familia Q′ produce las mismas congruencias. Lo he comprobado simbólicamente.
* **Paso que soporta el peso: la dirección común.** Se tiene r₁r₂ | aD′−a′D y |aD′−a′D| = O(n^0,630) < n^0,738, así que todas las soluciones de ambas familias son proporcionales. Al dividir por un mcd menor que n^u se conservan las congruencias. Los multiplicadores son distintos porque H_PP, con |H_P| ≪ n^0,002, determina P. Hay al menos (L₃−1)/2 multiplicadores distintos, de donde |A₀| ≪ n^0,239 y |B₀| ≪ n^0,351. Todo es correcto. Los 78 sistemas plantados confirman la proporcionalidad dentro de la caja y su fallo fuera de ella. La mención de que k₁ y k₂ son unidades módulo r_i es innecesaria, aunque inocua.
* **X_i.** Las identidades son exactas. X_i acierta en P, en Q′ y en r_i. Pertenece a [1,n] porque |X_i−y_i| ≪ NF = n^0,998 < n^0,999. Para i fijo, los X_i son distintos, porque H_PJ·PQ′ tiene un cofactor ≪ n^0,004 y P y Q′ están en franjas disjuntas. Correcto.
* **Centro.** C/B₀ es reducido y representa las clases indicadas. Los centros de las familias r y s son distintos, porque r₀A₀=s₀A′₀ con 0<|A₀|<s₀ es imposible. Correcto.
* **Alcance de la disyuntiva.** Vale para *una* esquina primitiva ocupada de una cuadrícula buena. La primera rama, con al menos (L₃−1)/2 alternativas no colineales en alguna de las cuatro orientaciones, no tiene consecuencias. La segunda rama produce enteros que pueden no pertenecer a la tabla, coincidir con otros contactos o repetirse entre esquinas. Ninguna rama da una contradicción con W=o(n). El informe dice esto mismo con exactitud («no se deduce una pérdida lineal ni una mejora de 1/e»), así que no hay exceso de afirmación.
* **Hallazgo 4 (cosmético).** La notación colisiona en varios puntos:
  * a es a la vez grado (§2), a_U y (y₀−x₀)/(qr₀) (§5);
  * D es a la vez grado total y H_PP−p;
  * C es a la vez tamaño de celda y numerador del centro;
  * H es a la vez escala de la cuadrícula y H_P;
  * A es a la vez la franja y A₀;
  * j es a la vez índice de la cuadrícula y tamaño del conjunto, cosa que el autor avisa.

  La palabra «colineal» también se usa con dos sentidos distintos: índices en ℤ² en §3 y puntos (x_i,y_i) en §5. Ambos están definidos, pero conviene renombrar uno.

### §6 · Control reproducible: lo descrito coincide con lo ejecutado

* **Hallazgo 5 (cosmético, alcance del control).** El negativo plantado solo cubre `projections`. Los componentes `budgets`, `prune`, `grids`, `directions` y `crossings` no tienen ningún negativo propio. Además:
  * `grids()` usa h,k∈[1,H] con min ≥ N y no el rango [H/2,H] del texto;
  * `directions()` solo explora cajas pequeñas;
  * en 17 de 162 sistemas hay al menos cuatro soluciones, y no hay ninguna prueba plantada de que la cota del determinante sea necesaria.

  No es un error, porque el informe presenta esto como «controles finitos de componentes». Mis comprobaciones 3 y 5 cubren el rango literal y el negativo. Usar `check()` en lugar de `assert` hace que los controles sigan activos con `-O`, lo cual es correcto.

## 4. Hallazgos

1. **[cosmético / laguna menor] §1, paso de g a d.** La corrección no está acotada por el número de puntos. **Reparación:** Σ_{D≥2}(2D−1) ≤ 4W = o(n). (Comprobada: sí, exhaustivamente para grados pequeños y algebraicamente.)
2. **[redacción] §1, «más generalmente, franjas prefijadas».** Hay que restringir la frase a franjas contenidas en (0,369; 0,370], porque los presupuestos dependen de ello. **Reparación:** añadir esa condición. (Comprobada: sí.)
3. **[redacción] Conclusión, «todas sus ternas de índices no colineales».** **Reparación:** añadir «de posiciones ocupadas», como ya dice §3. (Comprobada: sí.)
4. **[cosmético] Notación duplicada en §§2–5** (a, D, C, H, A, j y «colineal»). **Reparación:** renombrar. (No requiere comprobación.)
5. **[cosmético] Cobertura del control.** Solo hay negativo plantado para las proyecciones, y la cuadrícula se ensaya con un rango distinto del texto. **Reparación:** añadir negativos por componente y el rango [H/2,H]. (Mi script cubre ambas cosas: sí.)

No encuentro errores, contraejemplos ni excesos de afirmación sobre el problema original.

## 5. Veredicto final

**Sin objeción** al contenido matemático de B-58 en este digest, condicionado a W=o(n) y a las subfranjas de (0,369; 0,370]. Los hallazgos 1 a 5 son cosméticos o de redacción y tienen reparaciones comprobadas. Ninguno afecta a la validez de las conclusiones.

«Sin objeción» no equivale a «correcto». El resultado es un lema intermedio cuya disyuntiva final no está cerrada. No aporta ninguna cota nueva sobre εₙ, y el problema 688 sigue abierto.

## 6. Lo que no he comprobado

* No he hecho el cálculo de Mertens ni del teorema de los números primos con constantes explícitas. Acepto las formas asintóticas estándar, como O(1/log n) en los bordes de las celdas y los tamaños de celda de orden n^v/log n.
* No he hecho una auditoría global del proyecto ni he comprobado la coherencia de B-58 con otras entradas del mapa (WR, W, H3).
* No he ejecutado lean_gate. No aplica a este paquete.
* No he comprobado si existen perfiles con W=o(n), ni si es posible excluirlos.
* No he tratado de cerrar la disyuntiva, ni de acotar las alternativas no colineales o la reutilización de enteros entre esquinas.
* No he revisado los antecedentes más allá de leer 688.md y revision-2350.md como contexto.
* No he hecho ninguna búsqueda exhaustiva de contraejemplos a escala asintótica. Los ensayos son de componentes y con parámetros pequeños.

## Artefactos del revisor (en esta carpeta)

* `veredicto_inicial.md`: sha256 d2794ee23561ca583f8c0076028c99faacddfd970b26ac63f516aad92f0ad2a2, con fecha 2026-12-26T00:16:05Z.
* `recibo_revisor.json`: sha256 8ebadf8413a89277ceaef45686c51ed68f4a4619fce206fea1f92218b5445af2.
* `comprobaciones_revisor.py`: sha256 e34aa3ce5512b6a73e8e25e405e1d6565de9bb71ab65febb3da62d634e6f77c9. Su stdout tiene sha256 0f3a512f46c224e19aecb50a856c618fa09746af113f2dd380374d4dafc73952.
