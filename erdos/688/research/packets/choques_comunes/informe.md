# B-361 · Índices de los choques en un grupo y desplazamientos de cuatro posiciones

Codex, producción `choques_comunes`, lote 267, 28 de diciembre de 2026 UTC. Prueba escrita de autor. Copia `r20/choques_comunes`, estado, prioridad y catálogo **159/15/329**. Versiones y huellas en §8.

**Resultado.** En las clases verdaderas del #688 con el corte original de [B-355](../cuatro_posiciones/informe.md), puedo elegir **un origen distinto en cada progresión**, incluso después de ver las marcas. Salvo $O(n^{0.999962})$ marcas, dos productos de un mismo grupo que acierten la misma casilla tienen índices relativos cuya diferencia evita **cualquier lista de hasta $n^{0.005}$ enteros fijada por grupo**. La cota es uniforme, sin hipótesis de pérdida pequeña. Se aplica a grupos de hasta $n^{0.1141}$ filas. La división en grupos de ese tamaño cabe en el presupuesto de rango de A.3. Para $t=0.369$ se pueden usar subgrupos de $O(n^{0.1063})$ filas. En ellos, incluso contando todos los testigos, las listas de $n^{0.017}$ diferencias dan $O(n^{1.1049})$ pares ordenados, por debajo de los $\gg n^{1.1052394}$ requeridos por A.3. Tras retirar $o(n)$ marcas se evitan listas de $n^{0.020}$ diferencias entre las restantes.

En particular, en la selección creciente se pueden prohibir ventanas de índices distintas en **todas** las casillas de cada grupo. Para las llegadas se puede medir el índice desde la salida efectiva, cobrando la peor salida. En §6.2 obtengo además una restricción directa del segundo momento de B-355. En $t=0.369$ sigue siendo necesaria la divergencia incluso si **cada primer camino prohíbe en el segundo hasta $\lfloor n^{0.0252}\rfloor$ desplazamientos**, elegidos con todos los datos del primero, incluidos los dos visitantes. También vale la condición modular más general de (17a). En (18b) se consigue una poda única que limita a $O(1/\sqrt{\Lambda_{pq}})$ el peso de caminos en **cada** recta de (18) con la restricción de (17a).

En §7 construyo también una casilla de multiplicidad $\gg n^{0.1062}/\log n$ en un solo grupo, con igualdad de índices, testigos comprados en orden creciente y las progresiones por encima de cualquier corte fijo. Una sola casilla puede ser muy rica. Falta reunir una masa lineal de marcas en pocas casillas con la dispersión de índices demostrada aquí. **No he conseguido el margen constante en $1/e$.**

**Pregunta y primer ensayo.** En el [anexo A de la lectura de B-355](../../reviews/lectura_cuatro355/informe.md#anexo-del-lector) intenté coordinar $pr\equiv p'r'\pmod s$ mediante índices cercanos en ambas progresiones. Una igualdad de índices da una segunda congruencia, a la que se puede aplicar un determinante en el plano. El ensayo puede fallar si muchos puntos están en curvas de grado pequeño o si la elección de las primeras marcas evita los choques coordinados. Me propuse obtener una ganancia en el exponente o aislar una de esas obstrucciones con los mismos cortes y el mismo reparto, contrastándola con clases completas.

## 1. Dominio y enunciado cuantitativo

En $[1,n]\cap\mathbb Z$ hay una sola clase por primo. Escribo $z_p$ para su representante en $[1,p]$ y $X_p$ para la clase en el intervalo. En las filas de $P$ escribo también $L_p=X_p$. Uso los parámetros exactos de [B-350](../filas_compartidas/informe.md), con $s_I=\sum_{q\in I}1/q$ y todos los intervalos de primos abiertos por la izquierda y cerrados por la derecha.

\[
\begin{gathered}
u=0.3679,\quad v=0.3682,\quad a=0.583,\quad b=0.590,\qquad
P=(n^u,n^v]\cap\mathbb P,\\
M_p=1+\lfloor(n-z_p)/p\rfloor,\quad F_p=(M_p^a,M_p^b]\cap\mathbb P,\\
\ell=a(1-v)=0.3683394,\qquad h=b(1-u)=0.372939,\qquad
R_0=(n^\ell/2,2n^h]\cap\mathbb P .
\end{gathered}
\]

Eventualmente $F_p\subset R_0$ y $\min R_0>\max P$. Para $e=(p,r)$ con $p\in P,\ r\in F_p$, pongo $N_e=pr$, $z_e$ el primer entero positivo común a las clases, $K_e=M_p/r$, y $L_e$ el número de sitios $z_e+iN_e$ en el intervalo, $i\ge0$. Se tiene $|L_e-K_e|<1$. Por $3u>1$, cada $s\in F_p\setminus\{r\}$ marca a lo sumo un sitio de $e$. Retiro los sitios $H$ de grado $>n^{0.190}$ en **todo** $R_0$ y pongo
\[
 \mathcal T_e=\{(s,i):s\in F_p\setminus\{r\},\quad
             0\le i<L_e,\quad z_e+iN_e\in X_s\setminus H\},\qquad m_e=|\mathcal T_e|.
\]
Para cada $Z\ge1$ fijo uso exclusivamente
\[
              ZK_e<m_e\le C_2 B .                                      \tag{1}
\]
En el bloque diádico $P_1<p\le2P_1,\ R_1<r\le2R_1$ se toma $B^2=C_1\lceil n/(P_1R_1)\rceil (n/P_1)^b/\log n$ con las constantes fijas suficientemente grandes de B-350 §3. El corte (1) es (28) de aquel trabajo. Se calcula antes de elegir o retirar marcas. En particular
\[
\begin{split}
 n^{\kappa_-}\ll K_e\ll n^{\kappa_+},\qquad
 \kappa_-=(1-b)(1-v)=0.259038,\quad \kappa_+=1-u-\ell=0.2637606,\\
 \sum_e K_e\ll n,\qquad B\ll n^{0.31826235}/\sqrt{\log n}.              \tag{2}
\end{split}
\]
Aquí la suma puede recorrer todas las parejas. Las cotas salen de $M_p=n/p+O(1)$, la suma recíproca en franjas y $R_1\gg(n/P_1)^a$.

**Teorema.** Atribuyo cada pareja que interese de (1) a un único grupo $G$. Basta que haya $O(n^{0.369})$ grupos, cada uno con $O(n^g)$ valores distintos de $p$, donde $g=0.1141$. A cada $e$ le doy un sitio cualquiera $y_e=z_e+j_eN_e$ de su progresión, incluso si está en $H$. El índice relativo de una marca es $d=i-j_e$. La casilla es $(s,N_e\bmod s)$.

Para cada $G$ fijo un entero $b_G$. Cuento una marca $(s,i)\in\mathcal T_e$ si hay otra $(s,i')\in\mathcal T_{e'}$, de **otra** pareja del mismo grupo, con
\[
             N_e\equiv N_{e'}\pmod s,\qquad
             (i'-j_{e'})-(i-j_e)=b_G .                                \tag{3}
\]
Una marca cuenta una vez aunque tenga muchos testigos. Uniformemente en las decisiones, el número total es
\[
                      O(n^{0.994962}).                                \tag{4}
\]
Se pueden elegir los grupos, sitios y diferencias viendo toda la asignación. Con una lista $J_G$ de hasta $n^{0.005}$ diferencias por grupo, la cota pasa a $O(n^{0.999962})$ por unión sobre los índices de las listas, completando con ceros. El teorema es para todas las marcas de (1). En particular vale para toda subselección y para cualquier desempate en B-355.

Los [§§6.1–6.5 de B-218](../incidencias_altas/informe.md) ya usan el producto y el índice simultáneamente, también con un representante por pareja en (11). Allí se permite una pérdida de orden $N_*K$ en una banda de razón fija, y (16) trata ternas de multiplicidad grande. En (4) se paga incluso la **primera repetición**, con ahorro frente a $n$ en bandas de exponentes fijos. Uso la restricción de filas por grupo y el umbral uno de (1). La prueba no acota el $R_\beta$ global de B-218. Las posiciones de un grupo tampoco tienen por qué estar en una misma ventana del intervalo original.

## 2. Reconstrucción del anexo A y del cobro

### 2.1. Selección y segunda cuenta

Retengo la notación de B-355. Sea $\epsilon=1/16$, $\Lambda_{pq}=M_p/q$, $U_p=L_p\cap\bigcup_{q\in F_p}X_q$ y $\mathcal U=\sum_p|U_p|/n$. Se compra $r$ en orden creciente si los ya comprados cubren a lo sumo $\epsilon K_e$ sitios de su progresión en $L_p$. Cada compra añade $\ge K_e/2$ sitios nuevos eventualmente. Al rechazar $q$, se escogen $\lfloor\epsilon\Lambda_{pq}\rfloor$ sitios distintos, cada uno con un testigo comprado $r<q$. El cupo suma sobre **todos** los $r$ de la consulta. Así
\[
               \sum_{e\ \mathrm{comprada}} K_e\le 2n\mathcal U .       \tag{5}
\]
Se quitan consultas que tocan $H$ y luego las marcas con testigo fuera de (1). Llamo $S_e$ a las primeras restantes.

Para $\ell<t\le h$ fijo, solo en la minoración uso primeras de etiqueta $\le n^t$ y tomándolas también como segundas. Los datos anteriores no se recalculan. Se tiene
\[
 \begin{split}
 \rho_t=1-2t,\qquad k_t=\max\{\kappa_-,1-v-t\},\\
 T(t)=\int_u^v\left(\log\frac{\min(b,t/(1-z))}{a}\right)_+\frac{dz}{z}>0.
 \end{split}
\]
En efecto, la fórmula elemental $s_{(x^\alpha,x^\beta]}=\log(\beta/\alpha)+O(1/\log x)$, uniforme en compactos de exponentes positivos (B-350 §1), aplicada primero en $F_p$ y luego a particiones fijas de $[u,v]$, da $\sum_{p,q\le n^t}\Lambda_{pq}/n=T(t)+o(1)$, con $p\in P,\ q\in F_p$. Se usa la continuidad al vaciarse la franja. El integrando es positivo cerca de $v$.

La pérdida de primeras por compras, centros y corte bajo es $\le(3\epsilon+2Z)n\mathcal U+o(n)$. Para los centros, dos enteros distintos comparten a lo sumo dos primos. Si $D_H$ es la suma de grados en $H$, entonces $D_H^2/|R_0|\le D_H+2|H|^2$ y $|H|\le n^{-0.190}D_H$. Luego $D_H\le2|R_0|$ y las filas con dos centros pesan $O(|H|^2 n^{-u})=o(1)$. En una fila con uno, las clases de los visitantes por él son disjuntas fuera de ese sitio por $q q'>M_p$. Sus longitudes suman $\le |U_p|+O(|F_p|)$. Redondear cuesta $O(n^{v+h})=o(n)$ en total. Las otras dos pérdidas salen de (5).

Uso [B-350 §3, (8)–(9), y §6.5, (26)–(27)](../filas_compartidas/informe.md) con los orígenes verdaderos, multiplicador uno y sin sorteo. La cola alta paga $O(n^{0.95478705}/(\log n)^{3/2})$. Para una ventana de $\lfloor n^\omega\rfloor$ índices por pareja, $\omega=0.145314$, se cobran todas las partes pesadas de la partición regular antes de escogerla, $O((\log n)^2 n^{0.8958261})$. En las ligeras toca a lo sumo dos partes y se pierde $O(K_e/\sqrt{\log n})$ por pareja. Ambas retiradas cuestan $o(n)$. El mínimo $b_e^*$ de primeras restringidas que sobreviven al borrar una ventana cumple
\[
 \frac1n\sum_e b_e^*\ge\epsilon T(t)-(3\epsilon+2Z)\mathcal U-o(1).
                                                                    \tag{6}
\]

Un camino usa una primera de etiqueta $q$ y otra de etiqueta $s$ de $S_e$, con diferencia de índices de módulo mayor que $\lfloor(\lfloor n^\omega\rfloor-1)/2\rfloor$. Su peso es $1/K_e$. Para la consulta $p,q$, sea $a_{ys}$ la suma de pesos con llegada $y$ de etiqueta $s$, $P_{pq}=\sum_{y,s}a_{ys}$, $\sigma_{pq}=s_{F_p\setminus\{q\}}$. Sobre los caminos que se usen defino
\[
 D=\frac1n\sum_{p,q}P_{pq},\qquad
 E=\frac1n\sum_{p,q}\frac{\sigma_{pq}}{\Lambda_{pq}}
                  \sum_s s\sum_{y\ne y'} a_{ys}a_{y's}.
\]
En cada pareja se tienen al menos $(b_e^*)^2$ caminos antes de las podas adicionales. Cauchy con (5) da $(\sum b_e^*/n)^2\le2\mathcal U D$. Para las llegadas propias, un $y,s$ en la fila $p$ tiene un solo testigo de la selección, por los sitios distintos en la consulta $p,s$. Por ello $a_{ys}\le M_p^{b-1}$. Aplicando Cauchy con $1/s$ y separando $y=y'$ se obtiene
\[
 D^2\le(T(t)+o(1))(E+O(n^{-\omega}D)).
\]
En efecto la diagonal en $P_{pq}^2$ dividida por $\Lambda_{pq}$ cuesta a lo sumo $M_p^{3b-2}P_{pq}$. En los términos restantes las dos salidas son distintas, las llegadas no están en $X_q$ por unicidad y tampoco pueden compartir auxiliar. Se conservan las cuatro posiciones y los cinco primos de B-355 (2). Así, si $\mathcal U\to0$, sigue siendo necesario
\[
                 \liminf \mathcal U^2 E\ \ge\epsilon^4 T(t)^3/4 .     \tag{7}
\]

### 2.2. Rango, curvas y subfranja

Reconstruyo A.1 y A.2. En la tabla $f(s,a')\in[0,1]$ doy peso $1/s$ a cada columna, resto la media en cada módulo para obtener $f^0$ y llamo $\mu(f)$ a la suma de esas medias. La norma al cuadrado de $f^0$ es $\le\mu(f)$. Sea $\Delta_e$ la norma de la proyección de $s1_{a'=N_e\bmod s}-1$ en el espacio de las tablas centradas, de dimensión $R$. Las marcas con valor uno cuestan
\[
 \mu(f)+\sqrt{\mu(f)}\,\Delta_e,\qquad
             \sum_e\Delta_e^2\ll R(S^2+N) .                          \tag{8}
\]
Aquí $S$ es cota superior de los primos de las columnas y $N$ de los productos distintos. La primera expresión es cota superior por unicidad y Cauchy. Para la segunda, cada vector unitario centrado da por Fourier una suma de frecuencias $j/s\ne0$ de energía uno y separación circular $\ge S^{-2}$. En arcos disjuntos de longitud $S^{-2}$ la suma de cuadrados de los valores centrales de un polinomio trigonométrico de frecuencias $1,\ldots,N$ está acotada por su integral cuadrática multiplicada por $S^2+4\pi N$, integrando la derivada del cuadrado del módulo y aplicando Cauchy. Dualidad y suma en una base prueban (8).

Para las curvas de grado fijo $\le d_0$ de B-355 §6 se particionan las columnas en $S/2<s\le S$. Con $J$ curvas, los espacios restringidos de las pruebas por raíces de B-355 (13) tienen dimensión $O_{d_0}(J\log n)$, contando los bloques de $K_e$. Cada media restringida es $O_{d_0}(K_e/\log n)$ por los $O_{d_0}(K_e)$ residuos por primo y $\pi(S)\ll S/\log S$. La discrepancia total de cada prueba es $\ll_{d_0}\sqrt{K_e}W_e$, con
\[
 W_e=(\log n)^{-1/2}\sum_S\Delta_{e,S},\qquad
 \|W\|_2\ll_{d_0}\sqrt J\sum_S(S+\sqrt N)\ll_{d_0}\sqrt J\,n^h
\]
por la triangular con $N\le 2n^{v+h}$ y $v<h$. Las medias se suman sin modificación. El tratamiento de las especializaciones nulas de B-355 no cambia. En curvas no lineales queda la cota por el entero de curvatura salvo las excepciones pasadas a horizontales. En rectas largas quedan el coste del eventual cero fuera de $H$ y el descuento por factoriales de B-355 (14). Para $d_0\le18$ los términos anteriores a la discrepancia son $\le0.96 K_e$ salvo en rectas cortas. En (1), $0.04 m_e\ll_{d_0}\sqrt{K_e}W_e$ fuera de esas rectas. En las cortas se paga además $O_{d_0}(J n^{0.44+\kappa_+})$. Así se quita el $\log n$ de (11) y (12) de B-355 porque $0.44+\kappa_+<2h$. Para curvas particulares por etiqueta $q$ se aplica el mismo cálculo dentro de cada $q$. Cobrar el segundo camino cuesta $O(n^{0.113778})$ por el cupo compartido, y resulta $O(n^{-0.399382}\sum_q J_q)$ en $E$ como en A.1. En grado fijo arbitrario se mantiene $m_e\ll_{d_0}K_e+\sqrt{K_e}W_{e,q}$ en cada familia. Para las salidas cubiertas $\mathcal J$, sumando $m_e/K_e$ sale
\[
 O_{d_0}\left(|\mathcal J|+
       \sqrt{|\mathcal J|\,n^{2h-\kappa_-}\sum_q J_q}\right).
\]
Esto da $O(n)$ si $\sum_q J_q=O(n^{1-2h+\kappa_-})$, pues $|\mathcal J|=O(n)$. Si se quitan $u_e$ primeras de una pareja se tiene $\sum u_e^2/K_e\le\sum_{\mathcal J}m_e/K_e$. Con (5) basta para retirar esas marcas en ambas funciones en (7).

En A.2 la orientación $r<q\le n^t$ da $N_e\le n^{v+t}$ y $K_e\gg n^{k_t}$. Se repite (8) y el argumento por bloques con $t$ en lugar de $h$, contando solo las marcas restringidas. No se aplica el corte inferior al recuento restringido. Las tres reglas de [B-355 §4](../cuatro_posiciones/informe.md) permiten respectivamente rangos totales
\[
       O(n^{\rho_t}),\qquad O(n^{\rho_t+k_t}),\qquad
       O(n^{\rho_t+2k_t})
\]
con $\mu(f)\ll K_e$ por prueba. En la primera, (5) y (8) dan $O(n(\mathcal U+\sqrt{\mathcal U}))$ al sumar por compras el peor coste por pareja. En la segunda, sumando $\Delta_{e,q}^2/K_e$ por salidas se paga $O(n^{2t-k_t}\sum R_q)=O(n)$ por unicidad de $(e,q)$. Como hay $O(n)$ salidas, Cauchy limita la pérdida en $D$ a $O(1)$. En la tercera, si quedan $l_e$ primeras de la banda completa se exige la fracción fija de votos sobre **esas** primeras. Hay a lo sumo $l_e^2$ pares $q,w$ y $\sum 1/K_e\ll n^{1-2k_t}$ en las parejas relevantes. El coste de las proyecciones antes de dividir por $n$ es
\[
 \ll \Big(n^{2t}\sum_{q,w} R_{q,w}\Big)^{1/2} n^{(1-2k_t)/2}=O(n).
\]
Las medias cuestan $O(n)$. Las curvas anteriores se tratan con las marcas de etiqueta $\le n^t$ y los mismos límites de las dos primeras reglas en número de curvas. Así se conserva (7) por (6) con una resta $o(1)$ y por la sustitución de $D$ por $D+O(1)$. El cálculo confirma A.1 y A.2, incluido el paso $t\uparrow h$ **después** del límite inferior en $n$ para presupuestos originales multiplicados por $n^{o(1)}$. En la prueba nueva de §3 bastará (12) de B-355 con su logaritmo.

### 2.3. Qué exige A.3

Para la agrupación de B-355 §8, en cada bloque doble se parten las filas y se acredita cada pareja a un solo grupo. Si $K_G=n/(P_1R_1)$, las pruebas de coste $\le C K_G$ que señalan marcas de etiqueta $\le n^t$ pueden usar $\le C n^t K_G$ casillas por grupo. Si son $O(n^{\rho_t})$ grupos y se señalan $\gg n$ primeras, con $d_{G,s,a'}$ sus multiplicidades se necesitaría
\[
 \sum_{G,s,a'} d_{G,s,a'}(d_{G,s,a'}-1)
 \ \ge\ \frac{(\sum d_{G,s,a'})^2}{C n^t\sum_G K_G}-\sum d_{G,s,a'}
 \ \gg n^{1+t-\kappa_+}.                                             \tag{9}
\]
Se usó Cauchy en las casillas del mismo grupo, $K_G\ll n^{\kappa_+}$ y el cupo para $\sum d=O(n)$. Para $t=0.369$ da $1.1052394$. Una coincidencia exige dos filas distintas porque $r<s$. Tampoco se repite el par de productos por dos etiquetas $s,s'$, pues ambos productos son positivos menores que $ss'$. Bajo $\mathcal U\to0$ la posibilidad de esa agrupación ya contradiría (8) y (5). El objetivo del contraste siguiente es averiguar qué choques admitiría cualquier agrupación en clases verdaderas **sin** suponer $\mathcal U\to0$.

## 3. Separar las parejas que pasan por centros racionales

Fijo
\[
 \lambda=0.254,\qquad T=n^\lambda,\qquad \beta=0.190,\qquad
 \theta=0.238,\qquad g=0.1141.
\]
En cada grupo considero los puntos $P_e=(N_e,y_e)$ por sus representantes elegidos. Hay $\ll n^{g+h}$ puntos distintos y en todos los grupos juntos $\ll n^{1-\kappa_-}$ por (2).

Para cada racional reducido $c=A/D$ con
\[
                1\le D\le n^\theta,\qquad |A|\le n^{1+\theta},        \tag{10}
\]
sean $P_c$ los primos $p$ de $P$ con $D z_p\equiv A\bmod p$, y $R_c$ los de $R_0$ con la condición análoga. Escribo $P_{G,c}$ para la intersección de $P_c$ con las filas del grupo. Retiro toda pareja de $G$ cuyos dos primos estén respectivamente en $P_{G,c},R_c$ para algún $c$ con
\[
                         |P_{G,c}|\, |R_c|\ge T .                     \tag{11}
\]

**Coste de la retirada.** Las parejas retiradas suman $O(n^{0.9945})$ marcas de $\mathcal T_e$. Para verlo, dos centros distintos comparten a lo sumo cuatro primos entre las dos bandas, pues $0<|A D'-A'D|\le2 n^{1+2\theta}$ y $1+2\theta<5u$. En un universo de $m$ elementos, para conjuntos con esas intersecciones y tamaños $\ge H_1$ con $m/H_1^2=o(1)$, la suma $V$ de los tamaños es $\le2m$ eventualmente. Basta contar el segundo momento de las multiplicidades, $V^2/m\le V+4(V/H_1)^2$. Aplico la cuenta incluso si se admiten todos los centros de (10).

* Si $|R_c|\le n^\beta$, por (11) se necesitan $|P_{G,c}|\ge n^{\lambda-\beta}$ y $2(\lambda-\beta)>g$. Por grupo salen $O(n^{g+\beta})$ parejas. Usando el tope de (1) cuestan en total $O(n^{0.369+g+\beta+0.31826235})=O(n^{0.99136235})$ marcas.
* Si $|R_c|>n^\beta$, se tiene $\sum |R_c|\ll n^h$ en esos centros porque $2\beta>h$. Para aquellos con $|P_c|\le n^\beta$ bastan $O(n^{h+\beta})$ parejas en total. Aquí se usa que una pareja se acredita una vez.
* Si ambos tamaños exceden $n^\beta$, valen $\sum |P_c|\ll n^v$ y $\sum |R_c|\ll n^h$ en la colección. Para un centro fijo voy a cubrir **todas** sus parejas mediante $O(n^\theta(\log n)^2)$ rectas de B-355.

En efecto, para cada posición $y$ de tal pareja es entero $B_y=(D y-A)/N_e$. En su bloque doble se tiene $|B_y|\le 2n^\theta K_G$. Estas pendientes enteras avanzan en paso $D$ durante $L_e\ge K_G/8$ términos, pues $N_e\le4P_1R_1$. Pongo $L_0=\lfloor K_G/8\rfloor$. Entre esos términos hay alguno de la forma $b'+jD L_0$ con $0\le b'<D$ y $j$ entero, tomando $b'$ igual a la clase común de las pendientes. En la caja indicada hay $O(D+n^\theta K_G/L_0)=O(n^\theta)$ opciones. Las rectas
\[
                         D Y=A+(b'+jD L_0)X
\]
tocan así las progresiones en algún sitio, que puede diferir de $y_e$ y estar en $H$. Se usa una malla por bloque, con $O((\log n)^2)$ bloques. Pagar una recta por cada pendiente entera del intervalo perdería un factor de orden $K_G$.

Por [B-355 (12)](../cuatro_posiciones/informe.md) para esas rectas, la suma de $m_e^2/K_e$ en las parejas del centro que pasan (1) es $\ll n^{2h+\theta}(\log n)^3$, pues $0.44+\kappa_+<2h$. Es esencial que se haya medido $m_e>K_e$ sobre las etiquetas completas. Cauchy, primero por centro y luego entre centros, da para la última colección de la lista
\[
 \sum_c\sum_{e\ \mathrm{del\ centro}} m_e
 \ll n^{h+(\theta+\kappa_+)/2}(\log n)^{3/2}
                         \sum_c\sqrt{|P_c||R_c|}
 \ll n^{0.9943888}(\log n)^{3/2}.
                                                                    \tag{12}
\]
Esto prueba el coste. La suma de $|P_c|$ y la de $|R_c|$ se han acotado por separado solo cuando ambas familias superan sus umbrales.

## 4. Curvas de las parejas restantes

Probaré que en **cada** grupo, tras §3, toda curva plana irreducible sobre $\mathbb C$ de grado $d$ contiene a lo sumo $dT$ de los $P_e$. Los representantes son arbitrarios entre los sitios reales, de altura hasta $n$. El hecho de tener pocas filas $p$ permite usar la clase del propio $p$ para las cónicas y cúbicas.

### 4.1. Determinantes en arcos y en una clase regular

Explicito la versión del [apéndice de B-218](../incidencias_altas/informe.md#apéndice-recuento-de-los-factores-de-grado-grande) y de su [contraste §3.1](../../reviews/lectura_incidencias/informe.md) que necesito. Para una lista fija de $m\ge2$ monomios independientes en la curva, sea $A$ la suma de sus pesos si las dos coordenadas enteras de la caja tienen cotas $O(n^{w_1}),O(n^{w_2})$ y el monomio $X^iY^j$ pesa $iw_1+jw_2$. Pongo $b_m=\binom m2$. Supóngase que todo determinante no nulo de esos monomios en $m$ de los puntos tiene módulo $\ge n^{\sigma b_m}$. Entonces el número de puntos de la colección es
\[
                  O\left(d^2(1+n^{A/b_m-\sigma})\log n\right).       \tag{13}
\]
Las constantes pueden depender de la lista fija. Se supone $d\ge2$. Si la curva difiere de su conjugada basta Bézout. En otro caso tomo una ecuación real $G$ y reescalo la caja a tamaño acotado.

Fuera de $G_Y=0$ hay gráficas analíticas $Y=f(X)$. Se corta en el borde, en los ceros de $G_Y$, de los wronskianos iniciales de la lista y de las derivadas $f^{(j)}$ hasta orden $m$ que no se anulen idénticamente. Por derivación implícita con $\partial_X-(G_X/G_Y)\partial_Y$, los numeradores tienen grado $O_m(d)$ con constantes que admiten la lista fija. Ningún wronskiano inicial se anula en un arco entero. Una relación entre monomios allí contradice la independencia por Bézout, y al escalonar series de gérmenes independientes quedan órdenes iniciales distintos, con coeficiente inicial del wronskiano proporcional a su Vandermonde.

Hay $O(d^2)$ cortes por Bézout y también $O(d^2)$ arcos. En efecto, a un corte con multiplicidad $m_0$ en la fibra vertical llegan a lo sumo $m_0$ ramas por cada lado por continuidad de las raíces. El resultante en $Y$ de $G,G_Y$ tiene grado $O(d^2)$ en $X$ y no es nulo. Por la matriz de Sylvester su orden en cada fibra domina la suma de los $m_0-1$ allí, pues el factor común de los polinomios especializados impone ese defecto de rango, aun si cae el grado. Esto paga las ramas adicionales. Cada arco se proyecta monótonamente por $G_Y\ne0$ y termina en cortes por la monotonía de la gráfica y la continuación implícita.

En un arco ninguna combinación no trivial tiene $m$ ceros. Se divide por la primera función y se usa Rolle inductivamente en las derivadas de los demás cocientes, cuyos wronskianos iniciales son los anteriores divididos por potencias de la primera función. A distancia $\ge H_1$ de los extremos del dominio, la derivada de orden $j<m$ de cada monomio restringido es $O(H_1^{-j})$ en la caja reescalada. Para $f^{(j)}$ se toma una diferencia de orden $j$ de paso $H_1/(2j)$ en el sentido de módulo creciente de la derivada, usando signo fijo y la fórmula integral. Para los monomios se usa Leibniz. Se pagan $O(1)$ puntos por arco en las dos puntas de longitud de una unidad de la rejilla horizontal. En el resto hay $O(\log n)$ segmentos diádicos de longitud a lo sumo su distancia $H_1$ a los extremos. En una parte de longitud $w$, las diferencias divididas extraen el Vandermonde de las abscisas y dan para el determinante original una cota $O(n^A(w/H_1)^{b_m})$. Tomando $w/H_1$ igual a una constante suficientemente pequeña por $\min(1,n^{\sigma-A/b_m})$ no caben $m$ puntos en la parte, lo que prueba (13).

Se puede tomar $\sigma=0$ por integridad. También se puede tomar $\sigma=u$ si los puntos se reducen a un mismo punto regular de una ecuación entera módulo $p\in P$. Detallo la razón, también para su uso tras un cambio de coordenadas. Si la derivada en $Y$ es unidad, módulo $p^{b_m}$ se expresa $Y$ por un polinomio en $X-X_0$, donde $X_0$ representa la abscisa común. Primero se levanta la raíz simple en $X_0$ corrigiendo una cifra por vez. En los grados $1,\ldots,b_m-1$ se fija cada coeficiente para anular el término correspondiente de la ecuación, dividiendo por la derivada en $Y$ en la raíz levantada. Como $X-X_0$ es múltiplo de $p$, los demás grados no afectan al resultado. La solución es única en la clase, restando dos valores y usando que el cociente incremental es unidad. Con la otra derivada unidad se intercambian las coordenadas. El argumento vale en $\mathbb Z_{(p)}$, incluso para los monomios de coordenadas originales que sean polinomios sobre ese anillo en las nuevas. El determinante de valores de polinomios en un parámetro es múltiplo de su Vandermonde, luego es cero módulo $p^{b_m}$. La cota real sigue usando los pesos **originales**.

### 4.2. Grados al menos cuatro

Con pesos $1,1$ y grado de prueba $k$ se usan todos los monomios de grado $\le k$ que no son múltiplos de un término principal de grado $d$ de $G$ para un orden graduado. Son independientes por la multiplicatividad del orden. Si $H(j)=\binom{j+2}2$ para $j\ge0$ y cero en otro caso, $A(j)=2jH(j)/3$, en (13) se tiene
\[
           m=H(k)-H(k-d),\qquad A=A(k)-A(k-d)-dH(k-d).
\]
Para $k=256$ y $4\le d\le256$, $A/b_m\le131580/521731<0.253$. El máximo está en cuatro. Las cuentas son las de las tiras $i<d$ y cada tira tiene grado medio al menos $k/2$. Añadir una tira de grados a lo sumo $k$ no aumenta $A/b_m$. Para $d>256$ el cociente es $<0.011$. Así con $\sigma=0$ los primeros grados cuestan $o(T)$ y los segundos $O(d^2 n^{0.011}\log n)$. Basta tratar $d\ll n^{g+h-\lambda}$ porque el grupo tiene $O(n^{g+h})$ puntos. Como $g+h+0.011<2\lambda$, la última cota es $o(dT)$.

### 4.3. Cúbicas, incluso si hay un punto singular común

Para grado fijo $d=2,3$ con más de $d^2$ puntos se tiene una ecuación entera primitiva de altura $n^{O(1)}$. Las ecuaciones de grado $\le d$ son proporcionales por Bézout y un vector de menores de la evaluación da la cota. Para un $p$ fijo todos sus puntos se reducen a $(0,z_p)\bmod p$.

En cúbicas uso $k=64$, $A/b_m=6239/18336< u$ en (13) con pesos $1,1$. En cada reducción regular hay $O(\log n)$ puntos de ese $p$. Trato las reducciones singulares salvo un conjunto de $O(1)$ primos por curva. El polinomio $G(0,Y)$ es no nulo. Si $G(0,Y),G_X(0,Y),G_Y(0,Y)$ no tienen raíz común sobre $\mathbb C$, no la tienen módulo $p$ salvo en esos primos. Si la tienen, es única, pues es raíz múltiple de un polinomio de grado a lo sumo tres, y es racional $c=A_0/D_0$ por conjugación algebraica. Toda reducción singular en $X=0$ procede de ella salvo en los primos apartados. En ambas afirmaciones se usa una identidad de Bézout del máximo común divisor univariante. Al limpiar denominadores basta excluir los divisores de enteros no nulos de tamaño $n^{O(1)}$, porque los grados son acotados, los coeficientes tienen altura polinómica y el cálculo de la identidad usa sistemas lineales de orden acotado. Esto incluye los divisores de $D_0$.

En el segundo caso escribo $V=D_0Y-A_0$ y, al limpiar denominadores, la curva es $Q_2(X,V)+C_3(X,V)=0$ con las dos formas homogéneas de grados dos y tres. $Q_2\ne0$ por irreducibilidad de la cúbica sobre $\mathbb C$. Como $X=pr$ tiene exactamente un factor $p$ y $p\mid V$, se tiene $w=V/X\in\mathbb Z_{(p)}$ y
\[
                    Q_2(1,w)+X C_3(1,w)=0 .
\]
Si $Q_2(1,w)$ es constante no nula no hay soluciones, salvo primos apartados. Si es separable, se separan a lo sumo dos raíces simples módulo $p$, excluyendo los primos del coeficiente principal y del discriminante cuando corresponda. En cada raíz procede el caso regular de §4.1 en $(X,w)$, ya que $Y=(A_0+Xw)/D_0$. Si hay una raíz doble $w_0$, es racional y $C_3(1,w_0)\ne0$, pues de otro modo habría un factor lineal común. Salvo de nuevo $O(1)$ primos, el término cuadrático en la ecuación de $w$ es múltiplo de $p^2$ y el otro tiene valoración uno. Es imposible. Todos los coeficientes y números racionales usados aquí conservan altura polinómica.

En cada primo apartado uso $(r,(y_e-z_p)/p)$, coordenadas enteras de tamaño $O(n^{1-u})$ en una cúbica irreducible. La cota (13) con $\sigma=0$ da $O(n^{(1-u)6239/18336}\log n)=o(T)$. En total hay $O(1)$ de esos primos y $O(n^g)$ de los otros, de modo que la cúbica no admite $T$ puntos.

### 4.4. Cónicas y rectas

Una cónica irreducible sobre $\mathbb C$ tiene determinante proyectivo no nulo. Salvo $O(1)$ primos por curva que dividan el doble del determinante de una matriz entera de la forma, toda reducción es regular. Con $k=64$ se tiene $A/b_m=4160/8256$ en la caja $[1,n]^2$, de modo que $A/b_m-u<0.137$. Los primos regulares aportan $O(n^{g+0.137}\log n)=o(T)$.

Si hay término $Y^2$, para cada primo apartado paso de nuevo a $(r,(y_e-z_p)/p)$ con pesos $h,1-u$. Persiste el término cuadrático en la segunda coordenada. Tomo los siete monomios de grado a lo sumo tres sin múltiplos de ese término principal. El cociente en (13) es $(9h+3(1-u))/21<0.251$. Así los apartados también aportan $o(T)$. Si falta $Y^2$ y hay $XY$, la ecuación es $(A_1X+B_1)Y+C_1'X^2+D_1X+E_1=0$. El entero $A_1X+B_1$ divide $C_1'B_1^2-A_1B_1D_1+A_1^2E_1$, no nulo por irreducibilidad. Hay $n^{o(1)}$ divisores por la cota elemental para enteros de altura polinómica. Para cada $\epsilon'>0$ basta usar $j+1\le q^{\epsilon' j}$ en potencias de primos grandes y absorber los supremos de $(j+1)q^{-\epsilon' j}$ en los finitos pequeños.

Queda la parábola $Y=f(X)$ con $f$ racional de grado dos, es decir, un polinomio cuadrático sobre $\mathbb Q$. Si hubiese más de $2T$ puntos, algún primo apartado $p$ aportaría $\gg T$ de ellos. En esa fila escribo
\[
        \frac{f(pr)-z_p}{p}=\frac{a_0+a_1 r+a_2 r^2}{D_1},
        \qquad D_1>0,\quad\gcd(a_0,a_1,a_2,D_1)=1.
\]
El denominador es $\le n^{O(1)}$. Para cada potencia exacta $q^k\Vert D_1$ las raíces del numerador módulo $q^k$ ocupan a lo sumo dos clases módulo $q^{\lceil k/2\rceil}$. Tres raíces en clases distintas darían por Lagrange los tres coeficientes divisibles por $q$, pues cada denominador de interpolación tiene valoración $\le2(\lceil k/2\rceil-1)<k$. Por el resto chino y la cota de divisores, esos $r$ están en $n^{o(1)}$ clases de un módulo $\ge\sqrt{D_1}$. De una sola clase tomo tres separados dos a dos por $\ge\sqrt{D_1}n^{\lambda-o(1)}$, usando los extremos y la mediana. Se sigue
\[
 D_1\le n^{2(h-\lambda)+o(1)},\qquad
 |a_0|\le(n/p)n^{2(h-\lambda)+o(1)} .
\]
La segunda desigualdad se obtiene interpolando en cero, con valores de módulo $\le n/p$ y productos de diferencias $\ge D_1 n^{2\lambda-o(1)}$ en los denominadores.

Por tanto $f(0)=z_p+p a_0/D_1$ reducido satisface (10), ya que $2(h-\lambda)=0.237878<\theta$. Para todo punto de la parábola del grupo, sus dos primos pasan por ese centro. En efecto, los únicos divisores posibles de denominadores de los coeficientes de $f$ dividen $p D_1$, y $D_1$ es menor que todos los primos de las bandas. En el propio $p$ se usa directamente $f(0)\equiv z_p\bmod p$. Así se habría aplicado (11), contradicción.

Por último, una recta vertical admite a lo sumo un punto. Una recta con más de $T$ puntos se escribe $D Y=A+B' X$ con enteros, $D>0$ y $\gcd(D,B')=1$, usando un punto entero al reducir la pendiente. En alguna fila $p$ hay $\gg T n^{-g}$ puntos. Los pares $(r,(y_e-z_p)/p)$ de esa fila están en otra recta de la misma pendiente y sus diferencias son múltiplos enteros de $(D,B')$. Por la amplitud en $r$ y $y_e$ se tiene
\[
 D\ll n^{h+g-\lambda},\qquad |B'|\ll(n/p)n^{g-\lambda}.
\]
En consecuencia $|A|\le Dn+|B'|\,2p n^h\ll n^{1+h+g-\lambda}$. Al reducir $A/D$ queda un centro de (10), pues $h+g-\lambda=0.233039<\theta$. Ya antes de reducir $D$ es menor que los primos de las bandas. Todas esas parejas habrían salido en (11). Queda probado el límite $dT$.

## 5. Determinante que cobra una marca una sola vez

Demuestro algo más que (4). Para cada grupo se admiten dos polinomios enteros $F_G(X,Y),G_G(X,Y)$ de grado acotado y altura $\le n^{O(1)}$, cada uno de grado positivo en $Y$. Las constantes son uniformes. En lugar de la condición de índices de (3) se puede poner
\[
             F_G(N_e,y_e)\equiv G_G(N_{e'},y_{e'})\pmod s .          \tag{14}
\]
Se conserva la igualdad de casilla. Para (3) se toman $F_G=Y$ y $G_G=Y+b_G X$, pues
\[
                  y_e+(i-j_e)N_e\equiv z_s
                     \equiv y_{e'}+(i'-j_{e'})N_{e'}\pmod s .
\]
Si $|b_G|>2\max_{e\in G} L_e$ no hay nada que cobrar en (3). Por tanto la altura necesaria es polinómica. Para la extensión (14) impongo que los dos polinomios dependan de $Y$. Sin esto el caso $F_G=G_G=X$ admitiría todos los choques sin restricción.

Por cada grupo formo la unión, sin repetir puntos, de
\[
        (N_e,F_G(N_e,y_e))\quad\text{y}\quad (N_e,G_G(N_e,y_e))
\]
sobre las parejas que quedaron en §3. Distintas parejas dan siempre distintas abscisas. Si hay $m$ puntos en la unión, $m\ll n^{g+h}=o(T^2)$. Una curva de grado $d$ admite $O(dT)$ puntos de la unión. En cada imagen se sustituye el segundo polinomio de coordenada en la ecuación de la curva. Resulta un polinomio no nulo, porque sobre $\mathbb C(X)$ la sustitución en $Y$ es por un polinomio no constante. Su grado es $O(d)$ y basta sumar §4 sobre los factores.

**Interpolación.** Adapto [B-353 §3.1](../anclas_rigidas/informe.md) y [su lectura §3](../../reviews/lectura_anclas353/informe.md). Hay un menor de evaluación no nulo de orden $m$ con monomios de grado $O(T)$. En efecto, por dimensión pasa por los puntos una curva de grado $O(\sqrt m)$, cuyo polinomio sin factores repetidos escribo $G=\prod_i G_i$. Para el factor de grado $d_i$ con $h_i$ de los puntos elijo $H_i$ de grado a lo sumo $l_i=d_i+\lceil 2h_i/d_i\rceil$ que los anula sin ser múltiplo del factor. Es posible porque $H(l_i)-H(l_i-d_i)>h_i$ con la función de §4.2. Entonces $\sum_i(G/G_i)H_i$ se anula en los puntos, es coprimo con $G$ y tiene grado $O(T)$, usando $h_i\ll d_i T$.

Dos curvas coprimas de grados $a_1,a_2$ permiten interpolar en cualquier subconjunto de su intersección en grado $a_1+a_2-2$. Para verlo elijo en el plano proyectivo una recta en el infinito que evite la intersección finita. Las partes superiores de las dos ecuaciones afines son formas binarias coprimas. Sus múltiplos de grado $j\ge a_1+a_2-1$ generan todas las formas de ese grado pues
\[
 (j-a_1+1)+(j-a_2+1)-\max(0,j-a_1-a_2+1)=j+1.
\]
Así se va reduciendo el grado de cualquier interpolador, que existe de entrada tomando productos de rectas. En grado fijo la evaluación de formas homogéneas conserva su rango al cambiar las coordenadas proyectivas o los representantes de los puntos. Se vuelve a la carta original y se eligen $m$ columnas independientes. El caso $m=0$ se omite.

**Repeticiones.** El determinante entero $\Delta$ así obtenido tiene $\log|\Delta|\ll mT\log n$ por la altura de los puntos. Para cada primo $s\in R_0$ agrupo las filas por reducción de ambas coordenadas módulo $s$. En cada clase de tamaño $c$ resto a las demás filas la primera. Resulta
\[
           \#\{\text{filas en clases de tamaño}\ge2\}
             \le 2\sum_{\rm clases}(c-1)\le 2\,{\rm ord}_s\Delta .
\]
Sumando en $s$, como $\log s\gg\log n$, sale $O(mT)$ por grupo. Para cada $s$ hay a lo sumo una marca por pareja. Una marca fuente de (14) cuya pareja y cuya testigo sobrevivieron a §3 da una fila de ese tipo, pues se trata de dos abscisas distintas.

Las fuentes retiradas ya cuestan $O(n^{0.9945})$. Si una fuente sobrevive y su reducción es simple en la unión, todo testigo fue retirado. Le asigno una marca testigo de las retiradas. Es un cargo **inyectivo**, porque la testigo determina el grupo, $s$ y la reducción y solo hay una fila con ella. No se multiplica el coste de §3 por la riqueza de la casilla. El resultado sumando en los grupos es
\[
          O(n^{0.9945}+T n^{1-\kappa_-})=O(n^{0.994962}).
\]
Esto prueba (4) y (14). El mismo argumento con los grupos y representantes fijados admite $n^{0.005}$ pares de polinomios por grupo por unión.

### 5.1. Versión en la subfranja concreta de A.3

Para el uso de §6 se puede excluir una **lista más larga** si se retiran primero los centros de §3 y se cuentan los choques solo entre los restantes. En $t=0.369$ basta restringir las parejas a $r\le n^t$, como ocurre por la orientación cuando hay una primera restringida. Se mantiene (1) con todas sus etiquetas. Tomo grupos con $O(n^{0.1063})$ filas. Después de quitar en total $O(n^{0.99995})$ marcas se evitan entre las restantes las condiciones de (3) o (14) para **$n^{0.020}$ opciones por grupo**. En particular pueden elegirse según la casilla distintas progresiones de índices de ese orden de longitud con las diferencias de §6. Preciso los cambios de prueba.

Uso ahora $g=0.1063,\ \lambda=0.2426,\ \beta=0.188,\ \theta=0.253$. En (11) tomo $R_c$ dentro de $R_0\cap(1,n^t]$. Se mantienen $1+2\theta<5u$, $2\beta>t>v$ y $2(\lambda-\beta)>g$. Los dos primeros casos del coste dan exponente a lo sumo $0.369+g+\beta+0.31826235=0.98156235$. En (12) el exponente es
\[
             h+(\theta+\kappa_++v+t)/2=0.9999193 .
\]
Aquí el $h$ exterior sigue procediendo de las marcas completas. Se paga esta retirada una sola vez. Las rectas y las parábolas se controlan igual porque $t+g-\lambda=0.2327<\theta$ y $2(t-\lambda)=0.2528<\theta$. Para las cónicas regulares tomo $k=256$, con $g+257/513-u<\lambda$. Si hay $Y^2$, para las apartadas uso los nueve monomios de grado $\le4$ sin múltiplos de ese término principal. El cociente es $(16t+4(1-u))/36<\lambda$. Para las cúbicas sigue bastando §4.3. Para $d\ge5$ en §4.2 tomo $k=512$. Hasta $d=512$ el cociente es $<0.203$ y después es $<0.006$, con $g+t+0.006<2\lambda$.

Queda el grado cuatro. Si hay más de 16 puntos, de nuevo hay una ecuación entera primitiva de altura polinómica. Salvo $O(1)$ primos, la multiplicidad $\mu$ de la reducción en $(0,z_p)$ es a lo sumo tres cuando hay puntos. En efecto, todas las derivadas de órdenes cero a tres en $X=0$, vistas como polinomios en $Y$, no tienen raíz común sobre $\mathbb C$. Si la hubiera, trasladar a ella daría una ecuación homogénea, reducible. Se excluyen los primos pequeños y los de una identidad de Bézout igual que en §4.3.

En esa reducción, todo determinante de evaluación de $m$ monomios tiene valoración al menos $b_m/3-m$. Para probarlo traslado a $(0,0)$ y trabajo módulo $p^k$ con $k>b_m$. Los monomios de grado $\ge k$ se anulan en esos puntos. Entre los de grado $\mu$ de la ecuación elijo el primero con coeficiente unidad, en un orden por grado y después lexicográfico. Sus múltiplos de grado $<k$ se eliminan por las relaciones de la ecuación multiplicada por los monomios de grado $<k-\mu$, truncando en grado $k$. En las columnas eliminadas la matriz es triangular módulo $p$ con diagonal invertible, por la elección del primer término no nulo módulo $p$. Es invertible módulo $p^k$ aunque alguno de los coeficientes de grado menor sea múltiplo no nulo de $p$. Entre las columnas que quedan hay a lo sumo $\mu$ por grado y las de grado $j$ son divisibles por $p^j$. Por multilinealidad solo aportan $m$ columnas distintas y la valoración resulta $\ge\sum_{j=0}^{m-1}\lfloor j/3\rfloor\ge b_m/3-m$.

Así en (13), con los monomios de grado de prueba 256 de §4.2, $m=1022$ y $\sigma=u(1/3-m/b_m)$, el exponente después de sumar por filas es
\[
               g+131580/521731-\sigma<0.237<\lambda.
\]
Los primos apartados dan exponente $(1-u)131580/521731<\lambda$ al reescalar como en §4.3. Con esto queda probado de nuevo el límite $dT$.

Hay $\ll n^{1-k_t}$ parejas, $k_t=0.2628$. Como $g+t<2\lambda$, la interpolación se aplica sin cambio. Entre las parejas restantes el coste de todas las opciones por unión da exponente $1-k_t+\lambda+0.020=0.9998$. Junto con §3 y absorbiendo los logaritmos da el resultado. Aquí se permite que una marca conservada tuviera una testigo entre las descartadas. En (4) se cobraban también esas marcas.

## 6. Consecuencias para la agrupación y las cuatro posiciones

**Listas en las casillas.** Para el grupo $G$ fijo representantes y una lista $J_G$ como en §1. Para cada casilla $(s,a')$ de ese grupo se pueden proponer $L_{G,s,a'}$ conjuntos de índices relativos, cada uno con sus diferencias en $J_G$. Los conjuntos y sus traslaciones pueden ser distintos en cada casilla. Entre todas las marcas hay a lo sumo
\[
                    \sum_{G,s,a'} L_{G,s,a'}+O(n^{0.999962})          \tag{15}
\]
aciertos. En efecto, en un conjunto que tenga varias marcas, todas se cobran ya en el error de (15). Si los conjuntos se solapan se cobra la unión. Por ejemplo se pueden usar intervalos enteros de diámetro $\le\lfloor n^{0.005}/3\rfloor$. Por (14) también se admiten progresiones modulares en las que las diferencias se toman de una lista de $n^{0.005}$ valores polinómicos en $a'$ módulo $s$, de grado acotado y altura polinómica, común al grupo. Basta tomar $G_G=Y+X b_G(X)$ para cada polinomio de la lista. Aquí solo se usa la implicación de la diferencia modular a (14). Otro ejemplo es ensayar una lista de intervalos de residuos para $F_G(a',z_s-a'd)$, con $F_G$ como en §5 y $d$ el índice relativo. Las diferencias entre los ensayos de una misma casilla se cobran por (14) con segundo polinomio $F_G$ trasladado en el valor.

Para $t$ de §2, en la partición de filas por bloque doble de A.3 con $O(n^{\rho_t})$ grupos, se puede subdividir hasta que quepan $\lfloor n^g\rfloor$ filas en cada uno. Hay $O(n^v(\log n)^2)$ participaciones de filas antes de subdividir. El número adicional de grupos es $O(n^{v-g}(\log n)^2)=o(n^{\rho_t})$ porque $v-g=0.2541<0.254122\le\rho_t$. La tabla que acertaba cada marca sigue acertándola en su subgrupo. Los siguientes resultados son para esas divisiones, con libertad de elegir de nuevo las tablas, orígenes y listas después de dividir.

* Si $s\le n^t$, en **todas** las casillas hay $O(n^{\rho_t+2t}/\log n)=O(n/\log n)$ términos en la suma de (15) con una lista por casilla, por la cota de primos. Se pueden usar hasta $o(\log n)$ intervalos por casilla, con pérdida $o(n)$ **sin condición de coste** de los indicadores.
* Si por grupo las casillas activas tienen coste $\sum_{(s,a')\ \rm activa}1/s=O(n^\delta K_G)$ y se usan $O(n^{\gamma'})$ conjuntos por casilla activa, basta $\delta+\gamma'<t-\kappa_+$. En efecto hay $O(n^{\rho_t+t+\delta+\gamma'+\kappa_+})$ conjuntos. Por ejemplo, en $t=0.369$ se admiten simultáneamente $\delta=0.050$ y $\gamma'=0.055$. La suma es $O(n^{0.9997606})$.
* Para cualquier agrupación que acertase $\gg n$ primeras en A.3 se pueden quitar $o(n)$ de ellas, una vez elegidos los representantes y las listas, y aún se necesitarían **dentro de los subgrupos** $\gg n^{1.1052394}$ choques ordenados de (9) en $t=0.369$, todos con diferencias fuera de las listas prohibidas. Los choques obtenidos son también internos a los grupos originales. Si estos eran más grandes, la subdivisión no asegura que los choques entre distintas partes del grupo satisfagan la evitación. El argumento usa de nuevo (9) sobre las marcas conservadas y las tablas heredadas.

En el desempate por menor testigo disponible se pueden exigir además sitios distintos para estos choques, perdiendo solo $O(n)$ **pares**. Para cada sitio $x$ y fila $p$ que lo use, el menor testigo comprado por $x$ es el mismo en todas las consultas rechazadas que lo usan, por el orden creciente. Así, fijados $x$ y las dos filas, se fijan ambos productos, y por §2.3 solo hay una etiqueta posible para el choque. Si $D_P(x)$ cuenta las filas por $x$, se tiene $\sum_x D_P(x)^2=O(n)$ por $s_P=O(1)$, resto chino y $O(n^{2v})$ redondeos. Esta última conclusión sobre sitios usa el desempate indicado, mientras (4) es independiente de él.

En $t=0.369$ se puede usar §5.1 en los tres puntos anteriores, incluido (15) con error $O(n^{0.99995})$. Se subdivide con $g=0.1063$ pues $v-g=0.2619<\rho_t$. Se quitan primero las excepciones de §5.1. En lo restante cada conjunto con diferencias prohibidas acierta a lo sumo una marca. Así caben intervalos de diámetro $\lfloor n^{0.020}/3\rfloor$, o las diferencias polinómicas correspondientes.

**Poda por la peor salida.** Aplico (15) con suma de conjuntos $o(n)$ para borrar primeras señaladas, en ambas funciones. Para las llegadas desde la marca $(q,i)$ de $e$ fijo otra familia como en (15) y ensayo el índice de llegada $i'-i$. La familia puede depender de la casilla de llegada y del grupo, y ha de ser la misma al cambiar la salida. Sea $v_e$ el máximo número de marcas de llegada señaladas por alguna salida de $e$, o cero si no hay salidas. Para cada pareja elijo una salida que realice su máximo y uso su sitio como $y_e$ en (15). Se obtiene $\sum_e v_e=o(n)$. Esta es la utilidad de permitir orígenes independientes de la posición inicial de la progresión.

Si $u_e$ primeras restringidas de $e$ habían sido borradas en ambas funciones con la primera familia, quedan por lo menos $(b_e^*-u_e-v_e)_+^2$ caminos de esa pareja antes de las podas de A.2. En (6) solo se pierde $o(1)$ y se mantiene (7), también al añadir las reglas simultáneas de §2.2 con sus propios cargos. Por tanto **aun tras estas exclusiones** bastaría dejar $E=O(1)$ en una elección para un $Z$ fijo bajo $\mathcal U\to0$. También bastaría realizar la agrupación de A.3 para una masa fija de primeras en esa hipótesis. No he probado ninguna de las dos afirmaciones.

De cualquiera de ellas se seguiría $\mathcal U\ge d>0$ eventualmente para toda asignación, pues faltar tal cota daría una sucesión con $\mathcal U\to0$. Detallo el cobro de [B-355 §1.1](../cuatro_posiciones/informe.md). Al añadir las clases de primos $n^c<p\le n$ en orden decreciente, con $c<u$, cada sitio de $U_p$ ya está cubierto, aun contando varias filas por sitio. Luego la pérdida de incidencias $W$ cumple $W\ge n\mathcal U$. Por la suma recíproca y los $O(\pi(n))=o(n)$ redondeos, la proporción de huecos es $1+\log c+W/n+o(1)$. Tomando $c=\exp(-1-d/2)<1/e<u$ quedarían al menos $(d/2-o(1))n$ huecos. Por monotonía se obtendría $\limsup\varepsilon_n\le c$ sin precisar que se alcance un supremo.

### 6.1. Número de parejas de marcas con diferencias prohibidas

Para comparar directamente con (9), en $t=0.369$ toda partición con $O(n^{0.1063})$ filas por grupo y $O(n^{0.369})$ grupos admite a lo sumo
\[
                        O(n^{1.1049})                                                \tag{16}
\]
choques ordenados de primeras de etiquetas $\le n^t$ con la diferencia en una lista de hasta $n^{0.017}$ enteros por grupo, o que cumplan alguna de hasta $n^{0.017}$ relaciones (14) por grupo. Esta vez cuento **todos los pares**, también los que involucran alguna excepción. En efecto, en §5.1 cambio $\lambda,\theta$ a $0.244,0.2502$. Siguen valiendo las desigualdades estrictas, en particular $2(t-\lambda)=0.250<\theta$. El exponente de los centros antes de los logaritmos es $0.9985193$ y el otro es $1-k_t+\lambda+0.017=0.9982$. Por tanto se retiran $O(n^{0.9986})$ marcas para evitar esos choques. Cada retirada toca a lo sumo $O(n^{0.1063})$ pares en los dos órdenes por $r<s$, lo que prueba la cota. Se obtiene una potencia estrictamente inferior a la de A.3 incluso sin usar el coste de las casillas. Sigue siendo necesario controlar los pares con otras diferencias.

### 6.2. Una restricción directa del resto de $E$ sin agrupar las filas

Hay otra forma de aprovechar la orientación. En la misma consulta $p,q$, dos auxiliares distintos no pueden dar el mismo producto módulo la etiqueta de llegada $s$ cuando las llegadas son propias, pues ambos auxiliares son menores que $s$. Uso ahora el **índice de la salida en la consulta**, que es común como sistema de coordenadas al variar el auxiliar.

**Afirmación.** En los caminos restringidos de §2.1, incluso tras las podas de §§2.2 y 6 que preservan (7), fijo para cada $p,q,s$ un entero $J_{pqs}\ge1$ con
\[
                 \sum_{s\in F_p\setminus\{q\},\ s\le n^t} J_{pqs}
                          \ll \Lambda_{pq}^{3/2}.                    \tag{17}
\]
Para cada camino individual $x\to y$ de esos tres primos, con auxiliar $r$, sea $d=(y-x)/(pr)$. Puedo prohibir en el segundo camino del par **cualesquiera $J_{pqs}$ valores de $d'=(y'-x')/(pr')$**, incluyendo $d$ para excluir la diagonal. Pueden depender de todos los datos del primer camino y de la selección completa. Para el subrecuento $E'$ de $E$ que evita esos vetos sigue valiendo (7). No hay condición de grupo, de rango ni de coste por casilla en esta afirmación. Por ejemplo en $t=0.369$ se puede tomar $J_{pqs}=\lfloor n^{0.0252}\rfloor$ por $t+0.0252=3k_t/2$. En la banda completa se admite $\lfloor n^{0.015618}\rfloor$ por $h+0.015618=3\kappa_-/2$. Se pueden prohibir juntos desplazamientos próximos al propio y al opuesto.

Más generalmente, cada valor prohibido puede sustituirse por una condición con enteros $\delta,b'$,
\[
          (d'-\delta)r'\equiv b'\pmod s,\qquad
                  |\delta|\le C K_{(p,r')},                          \tag{17a}
\]
con $C\ge2$ fijo. La lista se elige conociendo el primer camino, sin renovarla para cada $r'$. Cuenta como veto solo si también se cumple la desigualdad de (17a). Se exige incluir el propio camino entre los vetados, por ejemplo con $(d,0)$. El caso de valores de $d'$ se obtiene con $b'=0$. Por la ecuación de cuatro posiciones de B-355 (2), si $x'-x=ipq$, la congruencia es $iq+\delta r'\equiv dr-b'\pmod s$.

**Prueba del coste para listas fijas por $p,q,s$.** Primero demuestro que, si se fija una sola lista de $J_{pqs}$ condiciones de (17a) por cada $p,q,s$, el peso de caminos que las cumplen, antes de dividir por $n$, es $O(\Lambda_{pq})$ en cada consulta $p,q$. Para esa cuenta individual escribo $r,d$ en vez de $r',d'$. Abrevio $\Lambda=\Lambda_{pq}$. Hay $m\le\epsilon\Lambda$ auxiliares iniciales, con salidas distintas en la progresión de $p,q$, de primer sitio $x_0$. Escribo
\[
                  x_r=x_0+pq\,t_r,\qquad P_r=(r,t_r).
\]
Los $t_r$ son enteros distintos y $K_{(p,r)}\ge\Lambda$ por $r<q$. Para cada $s$ y cada condición activa, los puntos pertinentes se reducen a la recta
\[
                      q t_r+\delta r\equiv(z_s-x_0)/p-b'\pmod s .           \tag{18}
\]
$1/p$ es la inversa modular. Hay a lo sumo un camino por $r,s$ de la consulta. Importa que en los caminos propios $r<s$.

Si $m=0$ no hay nada que probar. Tomo $D_0=8\lceil\sqrt m\rceil$. Como en [B-353 §3.3](../anclas_rigidas/informe.md), mientras haya una curva irreducible de grado $d_i$ con más de $d_iD_0$ puntos restantes, los separo como una parte. Las curvas usadas satisfacen $\sum_i d_i\le m/D_0$ y cada una tiene $>16d_i^2$ puntos. En el resto hay interpolación de grado $O(D_0)$ por §5. Tomo un determinante entero $\Delta\ne0$ de evaluación en ese grado. Si $h_s$ puntos del resto tienen camino señalado de $s$, sus filas módulo $s$ tienen rango $O(J_{pqs}D_0)$ porque al restringir a cada recta de (18) quedan polinomios univariantes. El defecto de rango da
\[
                    h_s\le O(J_{pqs}D_0)+{\rm ord}_s\Delta ,
\]
por eliminación de filas módulo $s$ y extracción de un factor $s$ de cada fila dependiente. Al sumar, (17) y $\log|\Delta|\ll mD_0\log n$ dan $O(\Lambda^2)$ caminos del resto. Su peso es $O(\Lambda)$. Si el resto es vacío el cargo es cero.

En una parte separada, si (18) no anula idénticamente la ecuación entera primitiva de la curva al sustituir $t_r$ en función de $r$, caben a lo sumo $d_i$ caminos en esa recta para ese $s$. En efecto, las abscisas son distintas módulo $s$ entre los que sirven. Sumando salen $O(\sum_i d_i\sum_s J_{pqs})=O(\Lambda^2)$ caminos, del mismo coste. Falta demostrar que la posible presencia de rectas enteras en la reducción tampoco rompe el presupuesto.

* Para una parte lineal escribo $D_1 t_r=A_1+B_1r$, con $D_1>0$, $\gcd(D_1,B_1)=1$ y $B_1\ne0$ por los $t_r$ distintos. Además $D_1<q$ por dos abscisas distintas menores que $q$, y $|B_1|\ll\Lambda$. Si (18) anula la ecuación, $s\mid q B_1+\delta D_1$. Este entero no es cero. En caso contrario $D_1\mid q$ y entonces $D_1=1$, $|\delta|\ge q$, imposible porque $|\delta|\le C K_{(p,r)}<q$ eventualmente. Tiene altura polinómica y por tanto solo $O(1)$ divisores primos de la banda. En cada $P_r$ hay $O(K_{(p,r)})$ opciones para $\delta$ por (17a) y se paga $O(1)$ de peso.
* Para grado $d_i\ge2$ uso la cota de altura $n^{O(d_i)}$ de [B-353 §3.2](../anclas_rigidas/informe.md), con puntos enteros de altura $\le n$. Recuerdo el argumento para controlar la uniformidad en el grado. Por Bézout hay una ecuación primitiva entera $F$ de grado $d_i$ ya que el núcleo en ese grado tiene dimensión uno. En grado $4d_i$ el rango de evaluación es a lo sumo $H(4d_i)-H(3d_i)$ y su cociente por la dimensión del núcleo es $\le7/9$. Por cajones en una base de filas independientes se obtiene un múltiplo entero no nulo de $F$ con coeficientes $\le n^{O(d_i)}$ en módulo. En detalle, con coeficientes entre cero y $n^{C d_i}$ se tienen a lo sumo $(H(4d_i)n^{(C+4)d_i}+1)^{\rm rango}$ imágenes, menos que listas para $C$ grande. El múltiplo se reconoce por Bézout y el lema de Gauss. Para recuperar la altura de $F$, la medida univariante $|c|\prod\max(1,|\alpha|)$ para $c\prod(T-\alpha)$ es multiplicativa, domina cada coeficiente tras multiplicarla por dos elevado al grado y está acotada por el máximo en el círculo unidad, reflejando las raíces exteriores y tomando el coeficiente principal. En la factorización $F F_1$ del múltiplo, para $|X|=1$ cada producto de un coeficiente de $F$ por uno de $F_1$ en la otra variable queda acotado por $2^{4d_i}$ veces el máximo del módulo del múltiplo en el toro. Tomo un coeficiente de $F_1$ no nulo como polinomio en $X$. Su medida es al menos uno por integridad. Aplicando las mismas cotas en $X$ se obtiene la altura afirmada.

   Para un punto de la parte expando en $T$
\[
                  F(r+T,t_r+WT)=\sum_{j=1}^{d_i} c_j(W) T^j .
\]
   Los $c_j$ son enteros de grados $\le d_i$, altura $n^{O(d_i)}$ y no tienen raíz común compleja, pues daría una recta en la curva. Hay una combinación polinómica entera que da una constante no nula $A_r$ de módulo $n^{O(d_i^2)}$. En efecto, para dar uno sobre $\mathbb Q$ bastan multiplicadores de grado $\le d_i$, reduciendo los de una identidad de Bézout módulo un $c_j$ no constante y ajustando el de ese $c_j$. Si hay constante no nula ya basta. El sistema tiene $O(d_i)$ filas y se limpian denominadores por un menor no nulo de ese orden. Si la recta de (18) por el punto anula la ecuación módulo $s$, todos los $c_j$ se anulan en $W=-\delta/q$ módulo $s$ y $s\mid A_r$. A lo sumo $O(d_i^2)$ primos sirven para ese punto. Por unicidad y $d_i^2\ll m\le\Lambda$, su peso es $O(1)$.

**Cota simultánea para cada recta.** Reúno los cargos sin imponer aún (17). El peso $W_{\rm lis}$ de la unión señalada por cualquier colección de $J$ condiciones, sumando en $s$ y permitiendo listas vacías, cumple con una constante fija $C_0$
\[
       W_{\rm lis}\le C_0\left(\Lambda+\frac{\sqrt m}{\Lambda}J\right).
                                                                    \tag{18a}
\]
En efecto, el resto por determinante paga $O((D_0 J+mD_0)/\Lambda)$, las intersecciones no idénticas $O(J\sum_i d_i/\Lambda)$ y las idénticas $O(m)$. Esto termina la prueba del coste $O(\Lambda)$ bajo (17).

Se puede hacer una sola poda previa con una garantía puntual. Mientras una condición de (17a) para alguna llegada $s$ señale peso restante $>2C_0\sqrt m/\Lambda$, retiro todos los caminos que señala. La lista de las $J$ condiciones usadas cubre exactamente lo retirado, cuyo peso supera $2 C_0 J\sqrt m/\Lambda$ si $J>0$. Por (18a), el peso retirado es $\le 2C_0\Lambda$. Por tanto se puede exigir para **cada** $s$ y toda condición de (17a) a la vez un peso
\[
                        \le 2C_0\sqrt m/\Lambda\ll 1/\sqrt\Lambda .
                                                                    \tag{18b}
\]
En particular, entre $r$ comparables a $q$ hay $O(\sqrt\Lambda)$ caminos de cada desplazamiento en esa llegada. El peso retirado, normalizado y sumado en todas las consultas, es $O(1)$ en $D$. El argumento usa tanto $r<q$ como $r<s$.

**Paso al segundo momento.** Con o sin la poda previa, sean $b_s$ el peso total de los caminos retenidos en $p,q,s$ y $c_s$ el máximo peso que se puede señalar ahí con una lista de $J_{pqs}$ condiciones de (17a). Por lo probado, $\sum_s c_s=O(\Lambda_{pq})$ uniformemente, incluso eligiendo las listas después de ver todos los caminos. Para cada primer camino el veto retira a lo sumo $c_s$ del peso del segundo. Los pares permitidos suman entonces al menos $b_s(b_s-c_s)\ge(b_s-c_s)^2$ en producto de pesos. Las llegadas distintas están garantizadas, pues si coinciden, la selección propia identifica $r$ y por tanto el camino, ya prohibido. Por Cauchy con $1/s$ en la consulta y con $\Lambda_{pq}$ entre consultas,
\[
            \left(D-\frac1n\sum_{p,q,s}c_s\right)^2
                              \le (T(t)+o(1)) E'.
\]
La resta es $O(1)$ y se concluye (7) para $E'$ igual que en §2.

Se puede exigir además que $|i|,|j|>n^{2k_t-t}$ en la notación de B-355 (2), $x'-x=ipq$, $y'-y=jps$. En efecto, cada valor de $i$ o de $j$ identifica a lo sumo un segundo camino de la consulta con esa llegada $s$, por los sitios distintos en cada selección. El peso adicional vetado en $s$ es $O(n^{2k_t-t}/\Lambda)$ y basta añadirlo a $c_s$, truncando en $b_s$. Al sumar en $s$ cuesta $O(n^{2k_t}/\Lambda)=O(\Lambda)$. En $t=0.369$ se obtiene $2k_t-t=0.1566$. Así se exige divergencia aun en pares con desplazamientos $d,d'$ separados **entre sí** además de alejados cada uno de cero, y con los otros dos saltos grandes. Esta conclusión no da una cota superior para $E'$.

### 6.3. Control de direcciones antes de exigir el impacto de llegada

Para precisar la parte sin estimar, conservo en cada $p,q$ los mismos $m$ puntos de salida $P_r$. En cada $s$ de (17) tomo de entrada **todos** los $r<s$ de esos puntos, aun si no hay camino de llegada. Pongo
\[
 c_s^*=(z_s-x_0)/p\bmod s,\qquad
          u_{r,s}=(c_s^*-q t_r)/r\bmod s .
\]
Si hay camino, $d\equiv u_{r,s}\pmod s$. Puedo elegir conjuntos de auxiliares $\mathcal R_s$ desde esta lista mayor con las dos garantías siguientes.

1. En cada $s$ y cada $w\bmod s$ hay $O(\sqrt m)$ miembros de $\mathcal R_s$ con $u_{r,s}=w$.
2. Exigir $r\in\mathcal R_s$ en los caminos cuesta $O(\Lambda)$ de peso total en la consulta, sumando en $s$. Se mantiene (7), incluso con las podas y vetos de §6.2.

En efecto, para cada punto en una parte separada de §6.2 lo retiro de la lista del primo $s$ si la recta $qT+u_{r,s} R=c_s^*$ en coordenadas $(R,T)$ anula su ecuación módulo $s$. En los caminos que se pierden $u_{r,s}$ se representa por el desplazamiento verdadero, luego los cargos de las rectas idénticas de §6.2 sirven sin cambio con $b'=0$. No se requiere esa representación pequeña para hacer el recorte, únicamente para contar el peso perdido.

Entre los que quedan, **en la lista mayor**, el número de puntos en cualquier elección de $J_s$ de esas rectas es $\le C_3\sqrt m J_s+{\rm ord}_s\Delta$, por la cota de rango y las intersecciones no idénticas de §6.2. Si el resto de la interpolación es vacío uso $\Delta=1$. Tomo todas las rectas con más de $2C_3\sqrt m$ puntos. Son disjuntas en esta cuenta porque $0<r<s$. Luego juntas cuestan $\le2\,{\rm ord}_s\Delta$ puntos. Los retiro también. En todos los $s$ se pierden así $O(m^{3/2})$ puntos, de peso de caminos a lo sumo $O(m^{3/2}/\Lambda)$. Esto da las dos garantías y la elección no ha comprobado si las llegadas son efectivas.

**Ensayo de Fourier.** En esta lista ya recortada sea $H_{r,s}=\lfloor s/(8K_{(p,r)})\rfloor$, que tiende a infinito uniformemente. Para $1\le j\le s/\Lambda$ escribo, con $e_s(z)=\exp(2\pi\mathrm i z/s)$,
\[
          A_{p,q,s,j}=\sum_{r\in\mathcal R_s}
                     (1-j/H_{r,s})_+\, e_s(j u_{r,s}).
\]
Si $E_0$ es la cuenta de cuatro posiciones tras el recorte, entonces
\[
 E_0 \ll 1 + \frac1n\sum_{p,q}\frac1{\Lambda_{pq}^2}
                      \sum_{s,j}|A_{p,q,s,j}|^2 .                   \tag{18c}
\]
En efecto, para un camino efectivo $|d|\le 2K_{(p,r)}$. Para $H=H_{r,s}$, el núcleo $H^{-1}|\sum_{l=0}^{H-1}e_s(l u_{r,s})|^2$ es $\gg H$ por la fórmula geométrica y $H|d|/s\le1/4$. Al dividir por $s$ se mayora hasta constantes el peso de ese camino. El núcleo es no negativo aun en los puntos sin llegada. Al expandirlo y sumar se obtiene para el peso $b_s$ de los caminos retenidos
\[
 b_s\ll \frac{m+\sum_j|A_{p,q,s,j}|}{s},
 \qquad
 \sum_s s b_s^2\ll m^2+\Lambda^{-1}\sum_{s,j}|A_{p,q,s,j}|^2
\]
por Cauchy y $s_{F_p}=O(1)$. Se concluye usando $m\le\Lambda$ y el factor $\sigma_{pq}/\Lambda$ original. En la energía de la derecha de (18c) la diagonal $r=r'$ cuesta por consulta, antes de dividir por $\Lambda^2$, $O(m n^{2t}/\Lambda)=O(n^{2t})$. Es $O(n^{-0.0504}\Lambda^3)$ para $t=0.369$. Por tanto toda divergencia aquí habría de proceder de los términos cruzados. Una cota $O(\Lambda^3)$ de la energía por consulta bastaría. Podría bastar mucho menos control puntual si se suma primero sobre $p,q$. Tomar módulos de cada frecuencia puede perder cancelación incluso para direcciones que no dan ninguna llegada.

## 7. Un choque de muchas filas con los dos cortes originales

Pruebo que la evitación de §1 necesita una cuenta **global**. Para $t=0.369$ y todo $Z\ge1$ fijo hay, para $n$ suficientemente grande, clases verdaderas y una misma casilla de primeras obtenidas con las compras y rechazos de §2.1, en un solo bloque doble y grupo, con
\[
             L=\lfloor c_0 n^{v-\rho_t}/\log n\rfloor
               =\lfloor c_0 n^{0.1062}/\log n\rfloor                 \tag{19}
\]
filas distintas y el mismo índice $1$ desde el primer sitio de cada progresión. La constante $c_0>0$ puede ser pequeña. Los primeros sitios de la consulta y el menor testigo disponible sirven de desempate. El tamaño de (19) es el orden del número medio de filas si se reparten $\asymp n^v/\log n$ filas de ese bloque en $n^{\rho_t}$ grupos. Los choques se dan a un coste de indicador $1/s$.

**Elección de los sitios.** Por [B-350 §1](../filas_compartidas/informe.md), para $C$ fijo suficientemente grande hay $\gg X/\log X$ primos en $(X,CX]$. Tomo filas en $(n^v/C,n^v]$ y auxiliares en $(n^t/C^5,n^t/C^4]$, en ambos casos dentro de un bloque diádico que retenga una proporción fija. Tomo un primo $s$ en $(n^t/C,n^t]$. Los auxiliares y $s$ están en todas las $F_p$ para $n$ grande, pues $a(1-u)<t<b(1-v)$. Por promedio hay $\gg n^v/(\log n)^2$ productos en una misma clase módulo $s$. Son disjuntos en filas y auxiliares, ya que cada factor es menor que $s$. Elijo $L$ de ellos, $N_i=p_i r_i$.

Fijo los $p_i,r_i$ por $1$ y $s$ por los $L$ enteros $x_i=1+N_i$. Cada $x_i$ es el primer sitio de $L_{p_i}\cap X_s$. Quiero comprar $r_i$ y rechazar $s$ en la fila $p_i$. En adelante $k=1-v-t=0.2628$. En cada fila reservo $\lfloor\epsilon\Lambda_{p_i s}\rfloor+1$ sitios de $L_{p_i}\cap X_s$ distintos de $x_i$ y fuera de las demás filas elegidas. Hay sitio, porque $\Lambda_{p_i s}\asymp n^k$ y cada otra fila quita a lo sumo un sitio, por $p_i p_j s>n$. Los sitios reservados son todos distintos. Por cada uno haré pasar un primo diferente de
\[
                         Q=(n^t/C^3,n^t/C^2]\cap\mathbb P.
\]
Estos primos tendrán que comprarse antes de $s$.

Para que $e_i=(p_i,r_i)$ pase el corte bajo, preparo además $\lceil (Z+1)K_{e_i}\rceil$ encargos de primos diferentes de
\[
                         V=(n^{0.371},n^{0.372}]\cap\mathbb P
\]
por cada $i$. Son posteriores a $s$. Sus sitios se reparten por turno entre los $1+jN_i$ de índices $j\ge2$ de la progresión, con $O_Z(1)$ encargos por sitio. Dos progresiones distintas de la lista solo se encuentran en $1$, pues $N_i N_j>n$ y son coprimos. Estos encargos tampoco usan sitios de $X_s$. Las dos reservas de primos están dentro de todas las $F_p$.

**Una realización simultánea.** Asigno a los sitios reservados primos de $Q$ por inyección uniforme y a los encargos primos de $V$ por otra inyección uniforme independiente. Cada primo toma la clase de su sitio. Los dos números de solicitudes son $O_{C,Z}(c_0 n^t/\log n)$, pues $v-\rho_t+k=t$. Como $|Q|\gg_C n^t/\log n$ y $|V|\gg n^{0.371}/\log n$, la proporción ocupada en cada reserva puede hacerse tan pequeña como se necesite fijando $c_0$. Para todo primo de $R_0$ aún libre elijo independientemente una clase uniforme entre las que evitan todos los $x_i$. Se excluyen a lo sumo $L$ residuos en cada primo. Las filas no elegidas de $P$ y los demás primos pueden fijarse de antemano.

Explicito los controles simultáneos para que los requisitos de compra y el corte alto no dependan de una hipótesis de independencia entre filas.

1. En cada $p_i$ pruebo toda intersección $A$ de la fila con cualquier clase de cualquier $w\in F_{p_i}\setminus\{s\}$. Tiene longitud $\Lambda+O(1)$ con $\Lambda=M_{p_i}/w\gg n^{\kappa_-}$ y hay solo polinomialmente muchas pruebas. Para una solicitud con sitio fuera de $A$ hay como máximo $2|A|$ primos que le hagan tocar $A$, pues deben dividir alguna diferencia no nula menor que $n$ y $3u>1$. En una inyección de $m$ solicitudes a $D$ primos, la probabilidad de que al menos $j$ de las que tienen sitio fuera de $A$ lo toquen es a lo sumo
\[
       \binom mj\left(\frac{2|A|}{D-m}\right)^j
          \le \left(\frac{2\,\mathrm e\, m |A|}{j(D-m)}\right)^j
\]
   para $1\le j\le m$, por exposición en orden y unión. Con $j=\lceil\epsilon\Lambda/4\rceil$ y $c_0$ suficientemente pequeño es $\le2^{-j}$. Por tanto, con probabilidad $1-o(1)$ en ambas inyecciones y todas las pruebas, hay a lo sumo $\epsilon\Lambda/4$ de esos primos por inyección. Entre los sitios reservados en $X_s$ a lo sumo uno está previamente en $A$, pues $p_i w s>n$. Para los encargos de $V$ solo necesitaré contar los previamente dentro de la propia progresión de $e_i$, que son los de $i$.
2. Para los primos libres de $F_{p_i}$ distintos de $w$, las indicatrices de tocar $A$ son independientes dadas las inyecciones. La suma de las medias es a lo sumo
\[
       |A|\sum_{q\in F_{p_i}}\frac1{q-L}
                  \le (1+o(1))\Lambda s_{F_{p_i}}\le 0.013\Lambda .
\]
   Usar el momento exponencial con parámetro uno acota la probabilidad de más de $\epsilon\Lambda/2$ aciertos por $\exp(((\mathrm e-1)0.013-\epsilon/2)\Lambda)$. El coeficiente es negativo. Se cumple simultáneamente la cota con probabilidad $1-o(1)$.
3. No hay centros $H$ con probabilidad $1-o(1)$. Para cada sitio por separado se repite el cálculo del punto 1 con el conjunto unitario y $j=\lceil 10\log n\rceil$, y el del punto 2 con todos los primos libres de $R_0$, media $O(1)$ y el mismo umbral $j$. La unión en $n$ sitios sigue costando $o(1)$. Se añaden los $O_Z(1)$ encargos o reservas previos en el sitio y a lo sumo $L+1$ clases fijas de $R_0$. En total es $o(n^{0.190})$.

En el suceso favorable, al recorrer la fila $p_i$, en la prueba de $r_i$ o de un primo de $Q$ asignado a ella, cada visitante anterior cubre a lo sumo un sitio de $A$ por unicidad. Los $r_j$ fijos cuestan a lo sumo $L$, los de $Q$ asignados a lo sumo $1+\epsilon\Lambda/4$ y los libres a lo sumo $\epsilon\Lambda/2$. Los de $V$ asignados vienen después de $s$. Como $L+1=o(\Lambda)$, se compran $r_i$ y todos los testigos reservados de su fila. Al llegar $s$ hay más de $\epsilon\Lambda_{p_i s}$ sitios cubiertos por ellos. Se rechaza $s$, con cupo positivo. El primer sitio $x_i$ tiene por menor testigo comprado a $r_i$. Los $r_j$ con $j\ne i$ no pasan por él, los libres lo evitan y los asignados de $Q$ son mayores que $r_i$.

En $e_i$ los encargos de $V$ aportan por sí solos $\ge (Z+1)K_{e_i}$ marcas de etiquetas distintas. Los demás aportan $O_Z(K_{e_i})$ por 1 y 2, por los $O(L+1)$ fijos y porque ningún encargo de otra fila estaba ya dentro de la progresión. Así
\[
             ZK_{e_i}<m_{e_i}\ll_Z K_{e_i}=o(B)
\]
por [B-350 (8)](../filas_compartidas/informe.md). No se pierde ninguna de estas primeras al comprobar (1) ni al excluir consultas por $H$. Queda probada (19), con $L(L-1)$ pares ordenados y diferencia cero usando $y_{e_i}=1$. El grupo se puede completar a una partición de las demás filas y bloques con $O(n^{\rho_t})$ grupos, dejando vacíos sus indicadores.

Se puede exigir además $\mathcal U\gg1$ en el ejemplo. Los primos de $(n^{0.3695},n^{0.3705}]$ siempre quedan libres y pertenecen a todos los $F_p$. Para cada sitio distinto de los $x_i$, a lo sumo $2L$ de esos primos excluyen su clase por los $x_i$, con masa recíproca $o(1)$. Los demás lo cubren con probabilidad al menos $1-\exp(-\log(0.3705/0.3695)+o(1))$. Así $\mathbb E\mathcal U$ está separada de cero por $\sum_p M_p/n\to\log(v/u)$ y $L|P|=o(n)$. Como $\mathcal U=O(1)$, también se puede elegir tal realización en el suceso favorable. El ejemplo descarta en particular la cota puntual $D_0\le n^{0.05467665}$ de la discusión de [B-355 (18)](../cuatro_posiciones/informe.md), para estas primeras y este grupo. No fuerza masa lineal de primeras ni da el régimen de pérdida pequeña.

## 8. Fuentes, controles y relevo

### 8.1. Copia y crédito

Trabajo local de Codex `choques_comunes`, encargo B-361 del lote 267 en `r20/choques_comunes`. Reserva sobre `4e4b6322c2d10c889f771d61fee323a5f7ea79fe`, cabeza `662e918540eba93e2561d31caae5e376f4aaa6e2`, versiones **159/15/329**. Entre ambas solo cambia la reserva en el catálogo, cuyo SHA-256 en la copia es `e3d302f033011c5274dc83a1333db07eae7b7bb08e3bcf03d1745bc6981ebd02`. Sin remoto configurado. En el cotejo con `main` local `d21d90016ecfa38dcf2d45631fe3bc83815c2fc6`, versiones **160/15/334**, no cambian las entradas matemáticas ni los controles que uso. La incorporación de B-359 al estado no interviene en la prueba. No cambié la copia de referencia.

Las siete primeras entradas siguientes coinciden con las huellas de la ficha. Las demás precisan los antecedentes auxiliares.

| Fuente | SHA-256 |
| --- | --- |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-355, alcance](../cuatro_posiciones/alcance.md) | `f97749078fc0d01b36ba2422dc19b00358d5f229ebbe18dfd288fc1f7a1db26e` |
| [B-355, informe](../cuatro_posiciones/informe.md) | `c985a0eb2b517196dee93904cde30ffefe986a0d037fcd94963df5aeed9dba3a` |
| [B-355, revisión y anexo](../../reviews/lectura_cuatro355/informe.md) | `996302b85ae9a8a9b4fc64f3a89030a7a3cfc775fb983faabed126a1c9b601a2` |
| [B-350, alcance](../filas_compartidas/alcance.md) | `e1cdc97cde1ef7f0f283dba0db5be006958c97b0e4cba6543eeec289bc381eb9` |
| [B-350, informe](../filas_compartidas/informe.md) | `f1d27be6682dbdff28ff1332208b26805d0373b51e4859824f4a04ed62c03eba` |
| [B-352, alcance](../sumas_en_fila/alcance.md) | `80a5d1761ece68eb8061172799f39971e9e2ad3fe66c576a75fa92455c53e2fd` |
| [B-350, revisión y anexo](../../reviews/lectura_compartidas350/informe.md) | `2e38a872829203a5833a8cfdc53123aaadc596bf89b4af14a98015f273a459e2` |
| [B-218, informe](../incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-218, revisión](../../reviews/lectura_incidencias/informe.md) | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [B-353, informe](../anclas_rigidas/informe.md) | `811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429` |
| [B-353, revisión](../../reviews/lectura_anclas353/informe.md) | `bea887ddb474df52885ad5e5106049a86bdd00cf06433d4e75f2261e74fbd11d` |

Crédito a `filas_compartidas` por las bandas y los recortes, a `lectura_compartidas350` y `cuatro_posiciones` por la selección y la energía y a `lectura_cuatro355` por A.1–A.3. El §2 reconstruye ese anexo dentro de este trabajo de producción. La prueba de §3 usa directamente B-355 (12), con el logaritmo admitido en su alcance. De `incidencias_altas` y su lectura adapto los centros racionales de §6 y el recuento en arcos del apéndice, de `anclas_rigidas` y su lectura la interpolación, la altura y el reparto por curvas. Los resultados nuevos propuestos son las cotas de §§1 y 5–6 y la construcción de §7. B-352 aporta contexto sobre rango, sin usar sus hipótesis de mensajes en el argumento.

Las lecturas de antecedentes fuera de la ficha fueron parciales, centradas en las secciones indicadas y sus pruebas. Para B-350 se usan §§1–3 y §6.5 sobre clases verdaderas. No se aplica el régimen de ofertas ni el de muestras. El contraste de §2 no constituye una revisión del presente paquete.

### 8.2. Verificación reproducible

Python 3.12.14, solo biblioteca estándar. Para el control propio usé estos comandos desde la raíz, también con límites de siete segundos y 2 000 000 000 bytes por ejecución.

```sh
python3 -B research/packets/choques_comunes/verificar.py
python3 -B -O research/packets/choques_comunes/verificar.py
python3 -B research/packets/choques_comunes/verificar.py --self-test
python3 -B -O research/packets/choques_comunes/verificar.py --self-test
```

El [verificador](verificar.py) tiene SHA-256 `8c5b1520e3be1264bbe3a77f321fd2ea73ee2eb5f79d30ea433d53ddc1099c5f`. Salidas literales, la primera con estado 0 y la segunda con estado 10, idénticas byte por byte al activar `-O`, sin salida de error. Máximos observados en la serie final de cuatro ejecuciones, 2,815 s de pared y 32 492 KiB de memoria residente.

```text
CONTROL_OK ('497481/500000', '621493/625000', '19827247/20000000', '131580/521731', '9999193/10000000') (5289, 5698) ((15, 9, 21), (15, 9, 21), (15, 9, 21)) (604, 1616, 80442, (369, 109)) (132264, 36, 111613, ((105601, 8), (7354, 3), (105631, 7), (7412, 2)), -5)
VIOLATION: diferencia relativa 1 -4 0
```

* Se contrastan las potencias con fracciones, 5289 polinomios módulo potencias de primos para la parábola y 5698 mallas de pendientes para los centros. En la cúbica $Y^2=X^2(1+X)$ se obtiene valoración 15 del menor de seis puntos en una rama contra 9 al mezclarlas. En la cuártica $Y(Y-X)(Y-2X)=X^4$, trasladada por $(p,-p)$, se obtiene 21 para un menor de orden diez con punto triple módulo $p$. Se usan $p=11,13,17$.
* El ensayo local de (17a)–(18b) con $n=10^6$, $p,q,s=101,149,151$ prueba una recta entera $12t+r=151$, $12d-q=s$, y otra congruencia con determinante entero $604=4s\ne0$. Se hacen 1616 comprobaciones de los vetos y se cuentan productos de pesos con el denominador común retirado. Es un contraste de las identidades y de la poda, sin exigir a esos primos las bandas ni el corte.
* Para el choque con el corte verdadero se usa $n=10^{19}$, $p,p'=9774857,9774859$, $r,r'=10044547,10047571$ y $s=10235039$. Las dos $F_p$ coinciden y tienen 132264 primos, comprobados por criba y potencias enteras. Hay $p'r'-pr=2890s$. Se ponen $p,p',r,r'$ por $1$, $s$ por $x=1+pr$ y $x'=1+p'r'$. Se reúnen 6248 testigos comprados comunes a las dos consultas de $s$, con sitios distintos en cada una. Se hace pasar cada testigo $w$ por $x+ips$ y $x'+(i-d)p's$ resolviendo $2i\equiv dp'-2890\bmod w$. Los testigos y $r,r'$ se compran por la cota del número de visitantes anteriores. El cupo es 6247 y se rechaza $s$. En los primeros sitios de ambas consultas se comprueba la unicidad del testigo anterior.
* Primos posteriores a $s$ completan las dos progresiones simultáneamente por $i' p'r'\equiv i pr\bmod w$. Las clases no especificadas pasan por cero. Se revisan los grados de los sitios en las cuatro progresiones usadas, incluidas las dos de consulta. Fuera de la franja común se cuentan a lo sumo tres divisores de cada entero y los dos primos de fila, incluso si pertenecen a $R_0$ a esta escala. Ningún sitio comprobado está en $H$. Con $Z=1$ se tienen 105601 y 105631 marcas en las dos progresiones, pasando incluso el tope alto con $C_1=C_2=1$. Es una instancia de dos filas, no un muestreo de $\mathcal U$.
* Ambas marcas tienen índice uno. Tras mover el segundo representante a $1+5p'r'$ la diferencia correcta es $-5$. La mutación olvida mover la referencia del segundo índice en la congruencia de §5, lo que produce el fallo indicado. También se ensayan las imágenes cuadráticas de (14).

Para los nueve controles antecedentes ejecuté los mismos cuatro modos, sustituyendo la ruta, con los mismos códigos esperados, comparación binaria y errores vacíos. Todas las comprobaciones pasaron. Máximos observados incluidas las repeticiones, 3,073 s y 97 612 KiB. En la tabla doy los prefijos de 16 dígitos de SHA-256 del archivo y de sus dos salidas para facilitar el cotejo. Los directorios cuelgan de `research/packets` para las producciones con `verificar.py` y de `research/reviews` para las lecturas con `control.py`.

| Directorio | Programa | Positiva | Negativa |
| --- | --- | --- | --- |
| `cuatro_posiciones` | `fd13f1c612544df4` | `27364c1fbdf25c19` | `154f0a329b0b1bd9` |
| `filas_compartidas` | `215187ca898cd364` | `71b83147470af576` | `5c0a6caeeb90002f` |
| `sumas_en_fila` | `a229a7db4a27b16c` | `a65710c6da4e1877` | `e6bf7916893e0166` |
| `lectura_cuatro355` | `167e68c791b75d72` | `4ae267c404901abf` | `1a25c22f717ef47d` |
| `lectura_compartidas350` | `435c4a221130cbd8` | `17527db62612b0ab` | `68311f7ccdb3a20c` |
| `anclas_rigidas` | `08139c536fa6cb36` | `6d50914db60c7ff2` | `02da72a7de6c13fd` |
| `incidencias_altas` | `43d4ad128e487c48` | `2fbcea7b199147ba` | `5c61f9579d3b6913` |
| `lectura_incidencias` | `51645caa863389b7` | `48982fc9ba700f49` | `5837d42326d550de` |
| `lectura_anclas353` | `3aae80689370c684` | `fe2c863f66392da5` | `83b2eaaa4ebac64b` |

También ejecuté `git diff --check` y `python3 tools/check_public.py`, ambos con estado 0. Este último informó `3159 archivos, 531 módulos, 331 lemas y objetivos, 219 investigaciones y 4 reservas. Control local OK.` Puesto que los dos archivos son nuevos, contrasté cada uno con `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con estado 1 por la diferencia. La comprobación `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choques_comunes --allow-no-receipt --strict-warnings` dio `PASS` sin errores ni avisos. Solo comprueba aquí la forma del verificador, sin recibo ni manifiesto de constantes.

### 8.3. Límite y ensayo siguiente

El primer fallo del intento de A.3 es que sincronizar índices en los productos del mismo grupo no proporciona los choques necesarios, aun después de mover independientemente las referencias. La riqueza de una sola casilla no detecta esta obstrucción. El argumento no excluye choques con diferencias dispersas ni garantiza que se puedan reunir a coste bajo. La cuenta (7) sigue sin cota superior en su parte restante. El margen general del #688 queda abierto. Son pruebas escritas de autor pendientes de revisión independiente, sin comprobación en Lean.

El siguiente ensayo que propongo es en $t=0.369$ y en las listas de §6.3. Al expandir (18c) separaría primero los términos $r\ne r'$ con $u_{r,s}=u_{r',s}$. Para ellos la identidad exacta es
\[
           (r'-r)c_s^*=q(r't_r-r t_{r'})\pmod s .
\]
En una sola consulta, si $N_s$ cuenta estos pares ordenados, basta $\sum_s s N_s=O(\Lambda^4)$ para que esa parte de la energía previa al denominador $\Lambda^2$ sea $O(\Lambda^3)$, pues hay a lo sumo $s/\Lambda$ frecuencias. El tope puntual de §6.3 solo da $N_s=O(m^{3/2})$, insuficiente cuando $m\asymp\Lambda$. Hay ya dos extremos que se pueden quitar en este ensayo. Para cada racional reducido $A/D=(r't_r-r t_{r'})/(r'-r)$ llamo $l_{A/D}$ al número de primos de llegada con $s\nmid D$ y $D c_s^*\equiv q A\bmod s$. Si $l_{A/D}\le\Lambda^2/n^t$, los pares correspondientes cuestan entre todos a lo sumo $m^2 n^t\Lambda^2/n^t\le\Lambda^4$ en la suma ponderada. En efecto $s\nmid D$ en cada par contabilizado por $r,r'<s$.

Fijado $\alpha>0$, también se pueden eliminar de entrada las listas de llegada de los centros con $l_{A/D}\ge\alpha S_q$, donde $S_q$ es el número de primos de (17). Para $t=0.369$ se tiene $S_q\to\infty$ uniformemente. Como $D<q$ y $|A|\ll n^t\Lambda$, dos racionales distintos comparten a lo sumo dos primos, por $2t+\kappa_+<3\ell$ aplicado a la diferencia de productos cruzados. Solo hay $O_\alpha(1)$ racionales así, por la misma cuenta de segundo momento de §3. Para cada uno y cada camino perdido en $r$,
\[
                 s\mid q(A-D t_r)-D r d .
\]
El entero es no nulo, pues su anulación implicaría $q\mid d$, imposible por $0<|d|<q$ y $D,r<q$. Tiene altura polinómica. Al variar $d$ se pierden $O(K_{(p,r)})$ caminos por ese centro y auxiliar, de peso $O(1)$. Por tanto la retirada total cuesta $O_\alpha(\Lambda)$ en cada consulta, admisible en §6.3.

Queda como primer ensayo acotar las contribuciones de los centros de frecuencia intermedia $\Lambda^2/n^t<l_{A/D}<\alpha S_q$ usando conjuntamente las parejas que aportan y los primos compartidos. Aun en caso favorable habría que controlar las direcciones distintas y la posible pérdida al tomar módulos.
