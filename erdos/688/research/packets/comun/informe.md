# B-63 · Seis contactos con un primo común

Codex-común, 26 de diciembre de 2026. Argumento en papel para revisión.

## Resultado

Sea $a=9/25$. Para cada primo $n^a<p\le n$ fijamos una clase cualquiera. Suponemos que en $[1,n]$ quedan como máximo $n/50000$ huecos. Para $n$ suficientemente grande se fuerzan **hexágonos de longitud exacta seis**. En cada uno hay siete primos distintos $q,p_0,\ldots,p_5$ y seis enteros distintos $x_i$. Entre esos siete, en $x_i$ aciertan exactamente $q,p_i,p_{i+1}$, con índices cíclicos. Además
\[
 p_i<q,\qquad q p_i^{4/3}\le n^{0.968},\qquad
 x_i-x_{i-1}=q p_i h_i,\qquad \sum_i p_i h_i=0.
\]
Se puede exigir que los contactos estén en un solo intervalo de longitud $\lceil n^{0.989}\rceil$, de modo que $0<|h_i|\le n^{0.989}/(q p_i)$. El primo común se obtiene por selección. No hay garantía para un primo prescrito.

Más precisamente se construye una tabla de aristas $(q,\{p,r\},x)$ con más de $0.00021n$ entradas inicialmente. Incluso tras borrar arbitrariamente hasta $0.0001n$ entradas quedan más de $0.0001n$ entradas en un núcleo con las siguientes propiedades simultáneas.

* Cada arista pertenece a al menos $L=\lceil n^{0.012}\rceil$ hexágonos del tipo indicado, íntegramente en el núcleo. Al retirar esa arista se obtienen caminos de cinco pasos con interiores disjuntos en primos y con los cinco contactos distintos entre todos los caminos. La ausencia de aciertos adicionales se garantiza dentro de cada hexágono.
* Se permiten en lugar de los intervalos hasta $O(n^{0.011})$ celdas arbitrarias por $q$, asignando una celda a cada arista y exigiendo una sola por hexágono. Cada arista puede además vetar hasta $L$ posiciones en el resto de su hexágono, con vetos dirigidos. Por ejemplo se pueden combinar intervalos y residuos si el producto de los números de clases cabe en ese presupuesto.
* Fijados $k\ge 3$ y $T\ge1$, para **ambas** filas $(q,p),(q,r)$ de cada arista hay cuadrículas de $k\times k$ contactos vivos de la misma fila que contienen $x$. Sus pasos $d,g$ son múltiplos de $qp$ en la primera fila, con $0<d\le Bqp$, $g>n/B$, $g>Td$, y análogamente en la segunda. En cada hexágono testigo las dos cuadrículas de una misma fila son traslaciones disjuntas, con el contacto en el mismo índice. Las celdas y vetos se aplican al hexágono, sin extenderse a los puntos auxiliares. Cada fila viva tiene al menos $10^{-4}n/(qp)$ contactos vivos.
* Contando sin raíz ni orientación hay $\gg n^{1.34}$ hexágonos en el núcleo con celdas y aciertos exactos, incluso con las condiciones de cuadrículas y vetos. Hay $\gg n$ hexágonos disjuntos en aristas por selección voraz. Esto permite reutilizar enteros entre hexágonos diferentes.

## 1. Presupuesto y orientación

Escribimos $H_x$ para los aciertos totales, $t_x=|H_x|$ y $h$ para los huecos. Por el recuento en una clase y la fórmula de Mertens para primos,
\[
 R=\sum_x(t_x-1)_+=\sum_p |R_p\cap[1,n]|-n+h
 \le (r+o(1))n,\qquad r=\log(25/9)-1+1/50000,
\]
pues cada clase $R_p$ aporta a lo sumo $n/p+1$ y $\pi(n)=o(n)$. En una banda con $t$ aciertos, usar todos los centros da $t\lfloor(t-1)/2\rfloor$ aristas (cero para $t=0$). El doble es al menos $t(t-1)-2(t-1)_+$ ya que se pierde a lo sumo uno por centro si $t\ge2$. En particular las parejas únicas cuando $t=2$ consumen una unidad de redundancia. La banda hasta $n^b$ da al menos $(\log^2(b/a)/2-r+o(1))n$ por CRT, restando la diagonal $o(n)$ y $O(n^{2b})$ de redondeos para $b<1/2$.

Para mejorar el exponente tomamos solo filas $p<q$ con $q p^{1+1/j}\le n^z$, $j=3$, $z=0.968$. En cada $x$ y para cada $q\in H_x$ se emparejan arbitrariamente los $d_q(x)$ primos menores de filas permitidas presentes, dejando a lo sumo uno. El menor primo de $H_x$ nunca pierde nada. Así el número total $m$ satisface
\[
 2m\ge \sum_{x,q} d_q(x)-R.
\]
Para cada $q$ esto da un grafo simple propiamente coloreado por $x$. En efecto, dos primos distintos además de $q$ determinan a lo sumo una posición, por $n^{3a}>n$. Esta unicidad también vale para aciertos que no se emparejaron.

La masa asintótica de las filas es
\[
 M_j(z)=\int_a^{z/(2+1/j)}
 \log\left(\frac{z-(1+1/j)u}{u}\right)\frac{du}{u},
 \qquad m/n\ge (M_j(z)-r)/2+o(1).
\]
En efecto, para exponentes $u$ de $p$ y $v$ de $q$ se integra $du\,dv/(uv)$ sobre $u<v\le z-(1+1/j)u$. Mertens da la medida de cada rectángulo fijo y la frontera tiene medida cero. Cada fila cuenta $n/(pq)+O(1)$ por CRT, y hay a lo sumo $n^{z-a/j}$ productos distintos. El cálculo con rectángulos de anchura $10^{-4}$ y serie racional da

| $j$ | $z$ | cota inferior de $M_j(z)$ | cota inferior de $(M_j(z)-r)/2$ |
|---|---|---|---|
| 3 | 0.967 | 0.02180391 | 0.00006633 |
| 3 | 0.968 | 0.02211704 | 0.00022290 |
| 3 | 0.980 | 0.02601213 | 0.00217044 |

La misma orientación para cuatro pasos pide $j=2$. Incluso $M_2(1)<0.01325<r$. Esto limita esta estimación de masa. No excluye cuadriláteros ni prueba optimalidad entre métodos distintos.

## 2. Lema de hexágonos con aciertos exactos

En un grafo de $N$ vértices cada color $x$ tiene un conjunto de portadores $S_x$ que incluye ambos extremos de todas sus aristas. Supongamos que éstas forman un emparejamiento por color y que dos vértices distintos son portadores conjuntos de a lo sumo un color. En la aplicación tomamos todos los aciertos de $x$ entre los vértices para $q$ fijo, solo para colores con acierto de $q$.

Con grado mínimo $\delta>0$ hay al menos
\[
 \frac{\delta^6}{12}\left(1-30 N^{1/3}/\delta-12N^{1/6}/\delta\right)_+
\]
hexágonos simples de colores distintos y sin portadores adicionales del ciclo en sus colores. En particular la ausencia de tales hexágonos implica $O(N^{4/3})$ aristas, pues con $e>0$ aristas se pueden podar vértices de grado menor que $e/N$ hasta dejar un subgrafo no vacío (el coste total sería estrictamente menor que $e$).

**Prueba.** Sean $B_{uv}=1/\sqrt{d_ud_v}$ sobre las aristas y cero fuera, y $T_j=\operatorname{tr} B^{2j}$. Por el autovector $\sqrt d$ de valor propio uno y Hölder en el espectro,
$T_3\ge1$ y $T_2/T_3\le (N/T_3)^{1/3}$. La traza $T_3$ pesa paseos cerrados numerados por el producto de las seis entradas. Definimos
\[
 E=\sum_u(B^2)_{uu}(B^4)_{uu}\le T_2/\delta
\]
ya que $(B^2)_{uu}\le1/\delta$.

Para $M$ simétrica, $\operatorname{tr}(MB^iMB^{s-i})$ con $s$ par e $i\in[b,s-b]$, $b$ par, se acota superiormente por la misma expresión con $i=b$. En base propia se suman $M_{uv}^2\lambda_v^i\lambda_u^{s-i}$. Tomando módulos y aplicando media geométrica-aritmética ponderada entre los dos extremos se obtiene la cota, pues ambos extremos son pares y dan sumas iguales por simetría. Esto incluye directamente el caso de intervalo puntual.

Dos aristas a salto $g$ del mismo color cuestan a lo sumo $E$ al sumar sobre colores con $M=B_x$ restringida al color, $s=4,i=g-1,b=0$. En efecto $\sum B_x^2$ es la diagonal de $B^2$ por los emparejamientos. Dos vértices repetidos a distancia de 2 a 4 cuestan a lo sumo $E$ usando los proyectores individuales con $s=6,i=g,b=2$. No hay bucles. La unión cuesta a lo sumo $30E$.

En un paseo ya simple y de colores distintos un vértice $a$ no puede portar el color de la segunda arista desde él, por unicidad con su primer vecino. Lo mismo al invertir el sentido. Quedan doce conflictos posibles, por rotación y reflexión del tramo $a,b,c,d$ donde $a$ porta el color de $cd$. Fijado $a$, los pares dirigidos $(c,d)$ con $a\notin\{c,d\}$ de este tipo forman una biyección parcial. En efecto $a,c$ determinan el color y el emparejamiento determina $d$, y recíprocamente. Por Cauchy el peso de este conflicto es a lo sumo
\[
 \sum_{a,c,d\ \mathrm{en\ conflicto}}(B^2)_{ac}B_{cd}(B^3)_{da}
 \le \delta^{-1}\sqrt{T_2 T_3}.
\]
Se han usado las sumas de cuadrados de las entradas de $B^2,B^3$, sin multiplicidad gracias a la biyección. Restamos los pesos malos, usamos $T_3\ge1$ y dividimos por $12\delta^{-6}$, pues cada ciclo tiene doce escrituras de peso individual a lo sumo $\delta^{-6}$. Esto demuestra el lema sin hipótesis sobre el tamaño de $S_x$.

## 3. Poda con alternativas y vetos

Para cada $q$ usamos $N_q=\lceil\min(q,(n^z/q)^{3/4})\rceil$ como cota de vértices, omitiendo los centros sin filas. Entonces $N_q\ge n^a$ y
\[
 \sum_q N_q^{4/3}\ll n^z\sum_{q\le n}1/q\ll n^z\log n.
\]
Se trabaja por centro y celda. Admitimos además un tipo de entre un número constante de opciones en cada extremo de cada arista, y exigimos que coincidan los dos tipos usados en cada vértice del hexágono. Permitimos listas de $O(L)$ colores ajenos vetados por arista.

En un historial de borrados sucesivos, consideremos solo los borrados por falta de $L$ hexágonos compatibles con los requisitos de disjunción del resultado. Para cada arista así borrada registramos una familia maximal de tamaño menor que $L$. Sus interiores y sus colores fuera de la arista dan dos conjuntos de corte de tamaños $\le4L,5L$. Todo hexágono admisible por esa arista en ese momento toca alguno de los cortes fuera de ella. Los tipos y listas se pueden registrar al borrar, siempre que los datos que tendrán las aristas borradas más tarde ya fueran opciones válidas en el momento anterior. La prueba usa solo la compatibilidad dentro de cada hexágono y la disjunción de los caminos fuera de la arista fijada.

Retenemos independientemente vértices y colores con probabilidad $s=c/L$ para $c>0$ pequeño y elegimos independientemente un tipo uniforme por vértice. De este historial conservamos una arista si sobreviven sus extremos y su color, coinciden sus tipos y no sobrevive ningún elemento de sus cortes ni de su lista. La probabilidad es $\gg s^3$ por unión condicional. No queda hexágono del lema, pues sus tipos y vetos serían válidos y la primera arista borrada tendría un camino que evita ambos cortes. Con $N=N_q$, el número $V$ de vértices muestreados (rellenando con aislados) cumple $\mathbb E V^{4/3}\le(\mathbb E V^2)^{2/3}\ll (Ns)^{4/3}$ porque $Ns\ge1$ para $n$ grande. El lema acota por tanto los borrados de esta clase por $O(N^{4/3}L^{5/3})$. En conjunto cuestan
\[
 O(n^{0.968+0.011+5(0.012)/3}\log n)=O(n^{0.999}\log n)=o(n).
\]
En general basta $z+\tau+5\ell/3<1$ con $O(n^\tau)$ celdas y $L=\lceil n^\ell\rceil$, $0\le\ell<a$.

## 4. Recurrencia en el mismo núcleo

Usamos la forma finita de Szemerédi para longitud fija. Para $\rho=10^{-4}$ existe $B$ tal que todo subconjunto de densidad al menos $\rho$ del cuadrado entero $[0,B)^2$ contiene un producto de dos progresiones de longitud $k$. En efecto se toma anchura suficiente para densidad $\rho/2$. Al menos una fracción $\rho/2$ de filas tiene esa densidad y alguna progresión horizontal se repite en una fracción positiva fija de las filas. Basta altura suficiente para aplicar Szemerédi a esas filas. Un múltiplo común de anchura y altura sirve por partición.

Para $P=qp$ numeramos desde cero las posiciones de la fila en orden creciente. Escribimos el índice como $u+Rv$, $0\le u<R$, con $R=\lfloor n/(BP)\rfloor+1+\lceil T\rceil B$. Caben en $0\le v<B$. Partimos $u$ en bloques de ancho $B$, rellenando con vacíos. Un producto de progresiones en un bloque da los pasos $d=bP,g=b'RP$, $1\le b,b'\le B$, con las cotas anunciadas. El tipo de una incidencia es $(b,b',i,j)$ con los índices de la posición en el producto. Para una misma fila el tipo y el contacto determinan la cuadrícula por traslación. Para evitar solapamientos con otra de igual tipo se añaden a la lista de la arista los contactos distintos obtenidos sumando diferencias de offsets de esa cuadrícula en ambas filas, a coste $\le2k^4$.

Borramos de una en una aristas que incumplan alguna regla hasta estabilizar.

1. Si una fila viva tiene menos de $\rho n/P$ contactos, se puede borrar una arista suya.
2. Si falta una cuadrícula viva en alguno de sus extremos, se borra la arista.
3. En los demás casos exigimos los $L$ testigos de §3, permitiendo elegir cuadrículas vivas como tipos y sus correspondientes vetos. La arista base puede exigir una misma elección propia para todos sus testigos. Si falla, registramos una elección cualquiera para ella y los cortes de una familia maximal con esa elección. En las otras aristas de cada hexágono se permite cualquier elección entonces viva. Las registradas más tarde ya eran válidas por monotonía.

Por fila, la primera regla cuesta a lo sumo $\rho n/P$. Los contactos cargados a la segunda en cada bloque no contienen un producto, pues el primero borrado lo habría tenido vivo. Cuestan en total por fila a lo sumo $\rho B(R+B)\le\rho(n/P+O_{B,T}(1))$. El emparejamiento asegura que una incidencia de fila y posición solo paga una arista. Como $M_3(0.968)<0.023$, las dos reglas juntas cuestan menos de $0.000005n$ para $n$ grande. La tercera cuesta $o(n)$ por §3. Esto deja el núcleo anunciado incluso tras el borrado inicial. Además los centros vivos tienen masa recíproca separada de cero, pues cada $q$ aporta a lo sumo $\sum_{p}(n/(qp)+1)\ll n/q$ sumando solo filas permitidas, donde $pq<n$. En particular hay $\gg n^{0.36}$ centros.

## 5. Número de testigos

En el núcleo final fijamos una cuadrícula viva arbitraria en cada extremo. Para contar, repetimos el muestreo de §3 sin cortes y sin muestrear vértices, eligiendo tipos uniformes y reteniendo colores con probabilidad $s=c/L$. Se pierden aquí potencias si se usa directamente el número de ciclos muestreados. Detallamos la recuperación.

En una celda de $e$ aristas y cota $N=N_q$, quedan en esperanza $\ge c_0se$ aristas por compatibilidad y vetos. Con $f$ aristas retenidas, el lema tras poda da al menos $c_1((f/N-CN^{1/3})_+)^6$ hexágonos para constantes absolutas adecuadas. Por convexidad y porque un hexágono de seis colores sobrevive con probabilidad a lo sumo $s^6$, había al menos
\[
 c_1\big((c_0 e/N-C N^{1/3}/s)_+\big)^6
\]
testigos. Las celdas con $e<n^{0.020}N^{4/3}$ llevan en total $O(n^{0.999}\log n)=o(n)$ aristas. En las demás la cota es $\gg(e/N)^6\ge e n^{0.100}N^{2/3}\ge e n^{0.34}$. Para la selección disjunta, una familia maximal deja un resto sin testigos y la misma estimación se aplica al resto con los tipos y cuadrículas ya fijados en el núcleo. Por tanto quedan $o(n)$ aristas fuera de la familia.

## 6. Comparación, controles y límite

En la búsqueda local en `concentracion/ronda*` los ciclos de ronda 7 (`ciclos`, `traza`, `rectangulos`, `nucleo`, `incidencias`, `cuadriculas`) usan parejas disjuntas entre estados. Allí se obtienen ventanas más cortas y otras exigencias de multiplicidad. `franja_completa` trata pasos entre posiciones y `ronda8/rutas_libres` construye trayectorias con etiquetas nuevas. No encontré allí una conclusión equivalente de seis contactos con el mismo primo. La comparación más directa es con `research/packets/bloques/informe.md`, §4, que usa caminos de 3 o 5 pasos en una muestra bajo pérdida sublineal en otra banda. Aquí se usa el presupuesto fijo de huecos en 0,36, se obtiene longitud exacta, se excluyen aciertos cruzados dentro del ciclo y se repiten cuadrículas en sus propias filas. No se transfiere el control de cargas de bloques. El recuento de banda y la interpolación de `catorce` se han vuelto a demostrar para este grafo. En particular la biyección parcial de §2 usa la unicidad triple incluso fuera del emparejamiento.

`python3 verificar.py --self-test` detectó la falsa anulación de $E$ en una arista aislada, con `VIOLATION:` y código 10. `python3 verificar.py` dio `CONTROL_OK grafos 1354` y código 0 en unos 1,2 segundos. Para los logaritmos suma 21 términos de $2\operatorname{atanh}((p-q)/(p+q))$ a escala $10^{14}$, acotando el resto por serie geométrica. Comprueba los perfiles orientados hasta siete aciertos y la desigualdad básica hasta cien. Enumera grafos sin aislados hasta cinco vértices con colores privados y una muestra determinista sobre seis con un bloque de tres, cuatro o cinco portadores y máscaras de las demás aristas múltiplos de siete. Usa la matriz entera $\operatorname{mcm}(d)D^{-1}A$, similar a $B$ escalada, para comparar pesos de paseos cerrados con las cotas de colisión. Son controles finitos. La recurrencia arbitraria usa Szemerédi y las masas usan Mertens. Quedan pendientes revisión independiente y formalización Lean.

La identidad lineal obtenida admite cancelaciones y pierde las clases al suprimir los contactos. Falta excluir las configuraciones aritméticas con toda su recurrencia. No se deduce una contradicción, una mejora incondicional del corte ni una solución de Erdős 688.
