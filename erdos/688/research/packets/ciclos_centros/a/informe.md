# A · Ciclos entre ocho filas distintas y reconstrucción de los centros

**B-384. Sexta sesión.** A, Codex. Base `0f922510abb15240da46558c4d06d6f1ef307d7b`, versiones 179/16/378. Reserva colectiva `2b6aff6b993a77267de900f225df0c0e689f7627`. Prueba escrita. Parto de [B-383 A, §§1–3](../../simultaneidad_r/a/informe.md) y su [revisión](../../simultaneidad_r/d/revision_a.md). Uso el argumento espectral de [B-340, §3.1](../../ciclos_cubos/informe.md) y [B-69, §3](../../hexagonos/informe.md), que detallo para dos etiquetas por vértice y tamaños distintos de los dos lados.

**Resultado para (D4).** Si el criterio tiende a cero, se puede escoger una sola columna por cada primo utilizado de $T$ y una misma elección de $q$ para todos los $p$ de cada centro $(x,r)$ retenido. Se agrupan casi todas las visitas en ciclos de dieciséis sitios. En cada ciclo hay **ocho filas $r$ distintas**, y los ocho saltos $kpr$ alternan con otros ocho $\ell p'q$ sin repetir ninguno de los 32 primos. Muchos grupos diferentes comparten la misma columna de $q$ en el mismo centro. Dados solo los nombres de las etiquetas $(p,r,p',q)$ de las visitas agrupadas, sin posiciones ni coeficientes, bastan las clases de $O(n^{.202})$ primos de $P$ para reconstruir los sitios de casi todas esas visitas. La descripción de las etiquetas sigue siendo necesaria. No se demuestra la cota positiva de (D4).

## 1. Dos enunciados para conjuntos arbitrarios de visitas

Sean $n=5^j\to\infty$ y $P,T,S$ los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$, $(n^{.4975},2n^{.4975}]$. Fijamos una clase por primo de $P,S$, con grados $d(x),s(x)$ en $[1,n]$ y masas recíprocas $a,\sigma$. Una visita $(p,r,x)$ exige las clases elegidas de $p\in P$ y $r\in S$. Por el resto chino hay $V=\sum ds\sim na\sigma\asymp n/\log n$. Para $q\in T$ se admite omitir el primo o fijar una clase de su lista $L_q$, con $1\le |L_q|\le(\log n)^C$ en cada primo utilizado y $C$ fijo positivo. Sea $u(x)$ el grado de las clases fijadas de $T$.

Tomemos cualquier subconjunto de las visitas con $u(x)\ge1$ y $s(x)\le d(x)\log n$. Escribo $J=\lfloor n^{.12}\rfloor$, $w=\lceil n^{.009}\rceil$. En cada una de las dos versiones se puede repartir ese subconjunto, salvo $O(n^{-.0002}V)$ visitas, en grupos disjuntos en visitas, cada grupo de $w$ caminos de igual longitud con el mismo par de vértices extremos.

* **Versión I.** Se exige $d(x)\le u(x)\log^2 n$. La longitud es ocho. Para cada visita los vértices llevan como etiquetas izquierdas $p,r$ y derechas $p',q$. Aquí $q$ acierta en $x$ con su clase fijada, y $p'\ne p$ es otro primo de $P$ que acierta. Si $d(x)=1$, queda solo $q$ a la derecha.
* **Versión II.** Se exige $d(x)\le n^{.054}$ en lugar de la condición sobre $d/u$. La longitud es siete. Solo se usa $q$ a la derecha, que puede estar prefijado arbitrariamente en cada visita entre los representantes que aciertan.

Cada arista es una visita y su marca es el sitio $x$. Dentro de cada grupo son distintas todas las marcas y todos los primos individuales, salvo el uso de los dos vértices extremos comunes por los caminos. Dos caminos del grupo dan un ciclo al recorrer uno de ida y el otro de vuelta. En un vértice izquierdo las marcas sucesivas difieren en $kpr$ con $0<|k|<J$. A la derecha difieren en $\ell p'q$ o $\ell q$ según sus etiquetas, con $0<|\ell|<J$ en I y $0<|\ell|<\lfloor n^{.367}\rfloor$ en II. En ambos sentidos de un salto izquierdo, la lista del $q$ asignado al destino excluye el residuo del origen.

En I se puede prefijar $q$ por visita si a cada $(x,q)$ se asignan $\le 2d(x)\lceil\log^3 n\rceil$ visitas. En particular basta que por cada $(x,r,q)$ se usen $\le \lceil\log^2 n\rceil$ visitas. También se puede elegir un mismo $q$ para todos los $p$ de cada $(x,r)$ usando $\le\lceil\log^3 n\rceil$ filas por $(x,q)$.

## 2. Grafo de bloques de progresiones

En I, para la elección común del último párrafo basta repartir en cada sitio las $s(x)$ filas equilibradamente entre las $u(x)$ opciones, pues $s/u\le\log^3 n$. En el caso de $q$ prefijados, dentro de cada $(x,q)$ asignamos a cada visita un par $(p',c)$ distinto con $p'\ne p$ y $1\le c\le 4\lceil\log^3 n\rceil$. Se hace sucesivamente, pues para $d\ge2$ hay $4(d-1)\lceil\log^3 n\rceil$ opciones por visita. Para $d=1$ solo hace falta asignar copias $c$ distintas.

Con la elección común, para $d\ge2$ podemos en cambio fijar $p'$ como el sucesor de $p$ en un orden cíclico de los $d$ primos incidentes y $c$ como el índice de la fila entre las asignadas a $(x,q)$. Cada par $(p',c)$ sigue siendo distinto en $(x,q)$. En II basta asignar copias distintas en $(x,q)$, hasta $\lceil n^{.108}\log n\rceil$, por $ds\le d^2\log n$.

Cada vértice izquierdo es un bloque de $J$ términos consecutivos de la progresión completa de $p,r$, con un último bloque posiblemente menor. A la derecha tomamos bloques análogos de la progresión de las clases elegidas de las etiquetas derechas, uno por cada copia $c$, usando como longitud $J$ en I y $\lfloor n^{.367}\rfloor$ en II. Unimos los dos bloques asignados a cada visita en su sitio. Los tamaños de los lados son
$$
 B_1\le n^{.88+o(1)},\qquad
 B_2\le
 \begin{cases}
 n^{.88+o(1)}&\text{en I},\\
 n^{.741+o(1)}&\text{en II}.
 \end{cases}
$$
En efecto, las incidencias de cada familia completa de progresiones suman $O(n)$ antes de las copias, por el resto chino y la acotación de las masas recíprocas. Los bloques finales cuestan a lo sumo $\#P\,\#S$, $\#P\,\#T+\#T$ y $\#T$ respectivamente antes de las copias. En II se usa $1-.367+.108=.741$.

Cada estrella tiene marcas distintas por construcción. Los vecinos de cualquier vértice llevan conjuntos de primos disjuntos dos a dos. En efecto, dos marcas distintas en un bloque difieren en un múltiplo del paso por un factor no nulo menor en módulo que $\min P$. Ningún primo vecino divide el paso. Compartir ese primo entre las dos visitas es imposible. Esto prueba también la simplicidad del grafo y cada arista une etiquetas disjuntas.

Retiramos grupos que satisfagan el enunciado mientras sea posible. Supongamos que quedan al menos $n^{-.0002}V$ aristas. En cada bloque izquierdo extraemos aristas sin conflictos de listas. Desde una arista se señalan las otras aristas cuyas marcas tienen residuo listado en el $q$ de la primera. Hay a lo sumo $(\log n)^C$ por distinción de residuos, ya que el paso $pr$ es invertible módulo $q$ y $J<q$. En cualquier subconjunto la media de grados del grafo de conflictos sin orientación es $\le2(\log n)^C$. Elegir sucesivamente una arista de grado mínimo y eliminarla con sus vecinas permite seleccionar una fracción al menos $1/(1+2(\log n)^C)$ libre de conflictos. Quedan $\ge n^{.9998-o(1)}$ aristas compatibles. Podar hasta grados mínimos $n^{.119}$ en ambos lados cuesta $\le(B_1+B_2)n^{.119}\le n^{.999+o(1)}$, de modo que subsiste un subgrafo no vacío. Solo se usa esta selección dentro del argumento por contradicción.

## 3. Traza y repeticiones de primos individuales

En ese subgrafo sean $\delta=n^{.119}$, $A$ la matriz de adyacencia, $D$ la diagonal de grados y $B=D^{-1/2} A D^{-1/2}$. Pongo $T_j=\operatorname{tr}(B^j)$, $m=8$ en I y $m=7$ en II. Los recorridos cerrados de longitud $2m$ tienen como peso el producto de sus entradas de $B$.

El vector de raíces de grados tiene valor propio uno. Además $(B^2)_{vv}\le1/\delta$, y la bipartición da $T_2\le2B_2/\delta$ contando desde la derecha. Por Hölder en los valores propios,
$$
 T_{2m}\ge1,\qquad
 \frac{T_{2m-2}}{T_{2m}}
 \le (T_2/T_{2m})^{1/(m-1)}\le(2B_2/\delta)^{1/(m-1)}.
$$

Para $M$ simétrica real y $b,l$ pares con $0\le b<l/2$, la traza de $MB^jMB^{l-j}$, $b\le j\le l-b$, se acota superiormente por la misma traza con $j=b$. En base ortonormal propia de $B$ se suman $(M'_{uv})^2\lambda_u^j\lambda_v^{l-j}$. Tomar módulos e interpolar por la media aritmética ponderada entre las potencias extremas da la cota, porque en los extremos los exponentes son pares y las dos sumas iguales.

* Para un primo $\pi$, sea $M$ el proyector diagonal de los vértices que llevan $\pi$. Para dos posiciones del recorrido a distancia $j$ con $2\le j\le2m-2$, sumamos esas trazas en $\pi$ con $b=2,l=2m$. A distancia dos, compartir primo obliga a coincidir como vértice, por la disjunción en las vecindades. Cada vértice lleva a lo sumo dos primos. El peso con alguna etiqueta repetida en esas dos posiciones es por tanto $\le 2T_{2m-2}/\delta$. Los vecinos inmediatos no comparten primo.
* Para cada marca $x$ usamos $M=B$ restringida a sus aristas. Al ser emparejamientos, $\sum_x M^2$ es diagonal de entradas $(B^2)_{vv}$. Con $l=2m-2,b=0$ y $j$ el número de pasos entre las dos aristas, el peso de repetir marca en ese par es $\le T_{2m-2}/\delta$.

La fracción ponderada de recorridos con alguna repetición es
$$
 \ll_m \delta^{-1}(2B_2/\delta)^{1/(m-1)}
 =
 \begin{cases}
 O(n^{-.072/7+o(1)}) & \text{en I},\\
 O(n^{-.092/6+o(1)}) & \text{en II}.
 \end{cases}
$$
En ambas versiones es $o(1/w)$. Condicionamos en los dos vértices opuestos. Por simetría y $T_{2m}=\sum_{v,z}(B^m_{vz})^2$, la ida y la vuelta invertida son dos caminos aleatorios independientes de igual ley, proporcional a los productos de pesos. Hay un par de extremos con probabilidad condicional de repetición $o(1/w)$. Sorteamos $2w$ caminos independientes con esta ley. El número esperado de pares con repetición es $o(w)$. En una realización con menos de $w$ pares defectuosos eliminamos a lo sumo un camino por cada uno. Quedan $w$ caminos como se exige, en contra de la maximalidad de la retirada. Quedan probadas ambas versiones.

## 4. Aplicación a (D4) y uso entre grupos

Usamos las listas deterministas y la hipótesis $\mathcal D_n(P)\to0$ de [B-381 D, §4](../../compatibilidad_listas/d/informe.md), con las clases minimizadoras de $S$. En concreto $L_q$ se define por $\sum_{x\equiv z\bmod q} d(x)1_{d(x)\le3}\le .05\,na/q$, y la hipótesis es que tiendan a cero tanto
$$
 \frac1n\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0}
 \quad\text{como}\quad
 \frac1V\sum_x\frac{d(x)s(x)}{1+\sum_{q:L_q\ne\varnothing}1_{x\bmod q\in L_q}/|L_q|}.
$$

Por [B-383 A, hasta (A1)](../../simultaneidad_r/a/informe.md) se pueden fijar representantes de listas de talla a lo sumo $\log^3 n$ que, salvo $o(V)$ visitas, dan
$$
 K_n\le d(x)\le n^{.054},\qquad d(x)\le\lceil4\log n\rceil u(x).
$$
Aquí $K_n\to\infty$ con $K_n\ge3$ para $n$ grande, por el §1 de ese informe. También se puede pedir $s\le d\log n$, pues $\sum s^2=O(n\sigma)$ por el resto chino y la masa perdida es a lo sumo $\sum s^2/\log n$. Todos los cortes dependen solo de $x$. Aplicamos la versión I con la elección común de $q$ y el sucesor cíclico $p'$.

Quedan $(1-o(1))V$ visitas agrupadas. En cada grupo cualquier par de caminos da
$$
 \sum_{i=1}^{8}k_i p_i r_i+\sum_{j=1}^{8}\ell_j p'_j q_j=0,\qquad
 0<|k_i|,|\ell_j|<J,
$$
con todos los primos individuales distintos. Emparejando caminos sin reutilizarlos se obtienen al menos $(1-o(1))V/16$ ciclos disjuntos en visitas. En un mismo grupo las $w-1$ relaciones contra un camino de referencia son independientes como relaciones formales en los productos, pues cada camino nuevo tiene un vértice interior exclusivo.

Casi todo $(x,r)$ en la marginal de las visitas conserva una fracción $1-o(1)$ de sus $p$, por Markov. Estos $p$ están en grupos diferentes por distinción de marcas, todos con el mismo $r$ y $q$ en el centro. Los destinos del salto izquierdo desde ese centro en cualquier elección de un ciclo por cada $p$ llevan $q$ distintos. Una coincidencia exigiría $q\mid k_1p_1-k_2p_2$ con diferencia no nula de módulo $\le2n^{.489}<q$. Los destinos de los saltos derechos llevan filas $r'$ distintas entre sí por la misma prueba con $\ell_1p'_1-\ell_2p'_2$, ya que los sucesores son distintos y ahora el factor común es $q$.

## 5. Reconstrucción sin las posiciones ni los coeficientes

Siguiendo la pregunta de [B-340, §5.2](../../ciclos_cubos/informe.md), aquí damos solo la tabla de cuádruplas $(p,r,p',q)$ de las aristas agrupadas en el §4. Se omiten los sitios, la partición en grupos, los números de bloque y los saltos. A partir de la tabla se pueden elegir $O(n^{.202})$ primos de $P$ cuyas clases bastan para determinar los sitios de $(1-o(1))V$ cuádruplas. La determinación es común a toda realización con una clase por primo que tenga esa misma tabla y esas clases iniciales.

### 5.1. Recuperar las dos familias altas

Para cada $(q,r)$ leemos las cuádruplas como arcos $p\to p'$. Hay a lo sumo una entrada y una salida por primo. En efecto $pqr>n$ fija un sitio si existe, y en él se usó la permutación cíclica. Dos arcos sucesivos corresponden por ello al mismo sitio en cualquier realización. Sus tres primos de $P$ son distintos ya que el ciclo original de sucesores tenía longitud al menos tres. Antes de retirar las visitas sobrantes había una cadena de dos arcos por visita. Cada retirada rompe a lo sumo dos cadenas, por lo que sobreviven $(1-o(1))V$.

Llamemos abundante a cada $v\in T\cup S$ que figura en al menos $n^{.502}$ cadenas. Las etiquetas restantes cuestan $o(V)$ cadenas, por $(\#S+\#T)n^{.502}=O(n^{.9995})$. Para una etiqueta abundante con $E$ cadenas valen estas dos cotas entre sus ternas de primos de $P$.

* Un primo interviene en $O(n^{.142}\log^3 n)$ ternas. Hay a lo sumo $n/(pv)+1$ sitios. En cada uno, si $v=r$ hay un único $q$ escogido para esa fila, y si $v=q$ hay a lo sumo $\lceil\log^3 n\rceil$ filas asignadas a esa columna. En el ciclo de una fila cada primo interviene a lo sumo en tres cadenas.

* Dos primos fijados juntos intervienen en $O(\log^3 n)$ ternas, porque con $v$ determinan a lo sumo un sitio.

Sorteamos cada primo de $P$ con probabilidad $\theta=n^{-.167}$ independientemente. El número $Z$ de ternas enteramente sorteadas, contando multiplicidad, satisface
$$
 \mathbb E Z=E\theta^3,\qquad
 \operatorname{Var}Z\ll E\log^3 n\big(\theta^3+n^{.142}\theta^4\big).
$$
Las parejas con ternas iguales como conjuntos de primos, incluida la diagonal, dan el primer término. Las demás con algún primo común requieren al menos cuatro primos y las disjuntas tienen covarianza cero. Al dividir por $(\mathbb E Z)^2$ la cota es $O((n^{-.001}+n^{-.026})\log^3 n)=o(1)$. Así la probabilidad de no recuperar ninguna terna es menor que $1/2$ para $n$ grande, uniformemente en $v$.

La unión de $\lceil3\log n\rceil$ sorteos independientes toca una terna completa por cada etiqueta abundante simultáneamente con probabilidad $1-o(1)$. Su tamaño esperado es $O(n^{.202})$, pues $\#P\ll n^{.369}/\log n$. Por Markov podemos fijar una unión con ambas garantías, elegible por búsqueda sobre la tabla. Con las clases de los tres primos de una terna se halla el sitio único por el producto de los tres primos mayor que $n$. De ese sitio se leen las clases de $q$ y $r$. Así quedan determinadas todas las etiquetas abundantes.

### 5.2. Propagación en la primera familia

Tomar las cuádruplas que inician una cadena con $q,r$ abundantes. Usar sus arcos como multigrafo no dirigido en $P$. Conociendo la clase de cualquiera de sus extremos, las de $q,r$ determinan el sitio y con él la clase del otro extremo. Una pareja no ordenada tiene multiplicidad
$$
 O((n^{.264}+1)n^{.054}\log n).
$$

Hay a lo sumo $n^{.264}+1$ sitios por la pareja, y en cada uno $\le n^{.054}\log n$ filas, con a lo sumo dos orientaciones por fila. Podar hasta grado mínimo $n^{.630}$ en el multigrafo pierde a lo sumo $n^{.630}\#P=o(V)$ arcos. Cada componente superviviente tiene $\gg n^{.312}/\log n$ vértices, luego hay $O(n^{.057}\log n)$ componentes. Dar una clase más por componente y propagar termina la reconstrucción. Las cuádruplas determinadas se pueden reunir en caminos completos salvo pérdida $o(V)$, porque una arista indeterminada rompe a lo sumo un camino de longitud ocho. Descartar los grupos que pierdan más de la mitad de sus caminos sigue costando $o(V)$.

## 6. Límite y comprobaciones

El punto pendiente es acotar el número o la capacidad de **tablas admisibles**. El §5 no da una cota sobre su número. En particular, dar todas las cuádruplas directamente puede requerir del orden de $V\log n$ bits, más que dar las clases. El método de la traza solo utiliza la disjunción local de etiquetas y una cota de tamaños, sin controlar el coste de la tabla. Para un intento posterior habría que separar la compatibilidad de las mismas etiquetas de $P$ entre cuádruplas y la condición de bajo coste en sus listas. No se mejora aquí $1/e$.

El [control finito](control.py) contrasta las trazas, los márgenes de exponentes y la recuperación en arcos sucesivos, con un caso de fallo por etiqueta repetida. Ejecutado como `python3 -B control.py` con y sin `-O` da `CONTROL_OK 1316 trazas y 10 arcos`, código 0. Añadir `--self-test` hace que dos vecinos compartan etiqueta y produce `VIOLATION: primo repetido a distancia dos` y código 10 en ambos modos. En la copia inicial pasaron `git diff --check`, `python3 -B tools/check_public.py` y los veinte procesos de `research/packets/simultaneidad_r/comprobar.py`. La reserva solo cambió el registro y las hojas de pares. Se usaron el §3 de B-69 y los §§3 y 5 de B-340 para los métodos indicados, sin nueva revisión de sus resultados completos. Sin ejecución de Lean.
