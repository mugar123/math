# Revisión independiente de la descomposición en norma de caja y el ejemplo hereditario

28 de diciembre de 2026. Revisión matemática y computacional por un subagente de Codex ajeno a la autoría. No contacté con los autores de las notas. Los números de línea se refieren a los archivos identificados al final.

## Dictamen

**Acepto los cuatro resultados como avances parciales con la corrección documentada más abajo.** No quedan objeciones materiales pendientes en esas versiones.

* En la [descomposición](../team/810/orquestador/descomposicion_caja.md), las cotas de octaedros al restringir las columnas bastan para la truncación singular (2), su versión en tres tramos y la aproximación en corte (9). La incompatibilidad de arcos requiere además la condición arcoíris en el tablero original. Encontré una familia densa que muestra por qué esta precisión es necesaria.
* La [cota nuclear](../team/810/orquestador/rango_caja.md) vale incluso con el exponente mejorado $1/8$. Se trata de un rango de aproximación en media cuadrática. Para deducir independencia, esta prueba utiliza una condición adicional sobre la energía de la máscara.
* Acepto los [recuentos de patrones conjuntos](../team/810/orquestador/patrones_conjuntos.md) con los índices de capa independientes, el número de capas fijo en la aplicación y las normalizaciones de la nota.
* La [familia con defectos](../team/810/obstruccion/defecto_hereditario.md) reúne las cuatro propiedades simultáneamente. Incluso con muy pocos octaedros en todas las restricciones y una proporción evanescente de fallos, borrar celdas conservando los colores puede exigir perder casi toda la tabla.

**Estas pruebas dejan abierto el problema 810.** No hay deducción de densidad evanescente sobre una sucesión no acotada de órdenes ni una construcción válida de densidad uniforme para todo orden grande. Los controles computacionales finitos complementan la revisión matemática. No se verificaron estas notas en Lean ni se examinó su prioridad bibliográfica.

## Enunciado, cambios de ejes y antecedentes

Contrasté la [formulación de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) en la copia local. Se permite que sobren colores. El grafo es simple, puede tener cuerdas y sólo se piden los seis desacuerdos de colores al recorrer cada ciclo de cuatro vértices distintos. Podría haber pares de aristas incidentes de igual color.

La reducción a tablas propias conserva la pregunta de existencia. En un grafo admisible con $e\ge\delta n^2$ aristas, cada par incidente de igual color determina dos extremos exteriores que no admiten otro vecino común. Por tanto hay a lo sumo $\binom n2$ de estos conflictos. En una ordenación aleatoria de las aristas, las que preceden a todas sus vecinas de conflicto forman una familia propia de tamaño esperado al menos $e^2/(e+2\binom n2)\ge 2\delta^2n^2/3$, por Cauchy–Schwarz. Un corte retiene al menos la mitad en alguna realización. Completando con índices vacíos se obtiene una tabla de orden $n$, con a lo sumo $n$ colores y densidad al menos $\delta^2/3$. En sentido inverso, con tablas de densidad fija en todo orden grande $r$ y a lo sumo $Kr$ colores para $K$ fijo, basta usar $r=\lfloor n/\max(2,K)\rfloor$ y completar con vértices aislados.

En las tres notas analíticas, $X,Y$ son filas y columnas originales e $I$ son colores. Una terna es $(u,i,p_i u)$. Los gráficos disjuntos y la inyectividad parcial equivalen a que dos coordenadas determinen la tercera. En el tablero $X\times I$ cada letra $y\in Y$ ocupa un emparejamiento $P_y$. La cuenta ordinaria $\Omega$ suma cuadrados de multiplicidades de matrices de cuatro letras, con los dos ejes ordenados y permitiendo coincidencias. Su simetría cuenta las asignaciones a las doce posiciones $x_{ac}, i_{bc}, y_{ab}$ con las ocho ternas correspondientes, para $a,b,c\in\{0,1\}$. Cada permutación de ejes conserva multiplicidades. La propiedad arcoíris puede cambiar al intercambiar papeles.

Tomo como lemas el [resultado para cuadrados](../notes/octahedra.md) y el [resultado con una sola parte acotada](../notes/unbalanced-octahedra.md), en las versiones aceptadas en la [tercera revisión](octahedra.md) y la [cuarta revisión](unbalanced.md). Comprobé los hashes y las hipótesis de uso, sin repetir la revisión del argumento de grupos métricos. Para una tabla admisible del 810 y cualquier $S\subseteq Y$ de tamaño $s$, el segundo resultado da
$$
 \Omega(S)\le \eta(s)s^2\sum_{y\in S}d_y^2
 \le \eta(s)s^3n^2,\qquad \eta(s)\longrightarrow 0.
$$
Cada $d_y\le n$. Hay una sola función de error para todas las restricciones y órdenes. Al aplicar el antecedente se conserva $I$ como parte de los símbolos originales. Para $s=n$ se obtiene $\rho=\Omega/n^5=o(1)$.

## Objeción de alcance y resolución

En las líneas 7–11 de la [versión de entrada](versions/descomposicion-caja-input.md) se presentaba la cota (1) como hipótesis de toda la nota. La línea 160 usaba la incompatibilidad de arcos. Incluso la cota más fuerte $\Omega(S)\le 6n^2s^2$ permite que en toda clase de color estén activos **ambos** cruces de todas sus parejas distintas.

En efecto, sea $n>3$ primo con $n\equiv2\bmod 3$. Hay infinitos, pues tres veces un producto finito que incluya el dos, menos uno, tiene un divisor primo congruente con dos módulo tres que no divide el producto. En $\mathbb F_n$ el elemento $-3$ no es un cuadrado, ya que una raíz de $z^2+z+1$ daría un elemento de orden tres. Ocupemos todo el cuadrado de filas y columnas $1,\ldots,r$, con $r=\lfloor n/4\rfloor$, y demos a $(x,y)$ el color
$$
                          x^2+xy+y^2\pmod n .
$$
Completamos con índices vacíos a orden $n$. Si en una fila coinciden dos colores, $(y-v)(x+y+v)=0$, y el segundo factor está estrictamente entre cero y $n$. Lo mismo vale en columnas. La tabla es propia. Hay al menos $r^4/n-r^2$ pares ordenados distintos de igual color por Cauchy–Schwarz, todos con los dos cruces ocupados.

Para un rectángulo de filas $x,u$ y columnas $y,v$ de colores $\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$, pongamos
$$
 X_0=(x+u)/2,\quad Y_0=(y+v)/2,\quad D=x-u,\quad E=y-v,
$$
$$
 G=a-b-c+d=DE,\qquad
 A_1=(a+b-c-d)/2=(2X_0+Y_0)D,\qquad
 A_2=(a+c-b-d)/2=(X_0+2Y_0)E .
$$
Si $G\ne0$, para $C=(a+b+c+d)/4$ resulta
$$
 C=\frac{A_1^2/D^2-A_1A_2/G+A_2^2D^2/G^2}{3}
          +\frac{D^2+G^2/D^2}{4}.
$$
Tras multiplicar por $12D^2$ hay una ecuación de grado cuatro en $D$ cuyo coeficiente principal es $3+4A_2^2/G^2\ne0$. Cada raíz no nula determina $E$ y luego ambos puntos medios, pues el determinante es tres. Hay a lo sumo cuatro rectángulos ordenados no degenerados de cada matriz.

Restringiendo las columnas originales a $S$, cada uno de a lo sumo $n^2s^2$ primeros rectángulos no degenerados tiene a lo sumo cuatro copias. Para los degenerados hay a lo sumo $ns^2+n^2s$ primeros rectángulos y a lo sumo $s$ copias de cada uno, porque la primera celda del color indicado determina el resto por la propiedad latina. Con la simetría de ejes esto da $\Omega(S)\le6n^2s^2$ en (1). En cada pareja de filas distintas del dominio de un color, la expresión propuesta para la ausencia daba $-1$, cuando el indicador vale cero. El error persiste incluso en corte medio por la cota inferior del número de pares.

**Resolución.** Comparé los archivos completos. La versión corregida cambia las líneas 7, 11 y 160. Restringe la suficiencia de (1) a (2) y (9) e impone expresamente la condición arcoíris en $X\times Y$ coloreado por $I$ al interpretar los estados. Dos arcos opuestos entre filas distintas del dominio completarían un rectángulo no degenerado con diagonal de color $i$. La corrección cierra la objeción y deja intactos los pasos analíticos.

## Descomposición en tres tramos

**Líneas 29–50.** Escribo $\|\cdot\|_4$ para la norma de Schatten de orden cuatro. La entrada $(u,i)$ de $A_x(D,E(z,\cdot))$ es $n^{-1}D(x,p_i u)E(z,p_i u)$ dentro del dominio y cero fuera. Las cuatro entradas de una traza producen exactamente el $n^{-4}$ del promedio sobre $u,v,i,j$. El promedio sobre $x,z$ da el cuadrado de la media interior cuando $E=D$. La raíz cuarta de $J(D,E)$ es la norma $L^4$ en $x,z$ de las normas de Schatten de las matrices resultantes, por lo que satisface la desigualdad triangular en cada argumento por separado.

Para filas y columnas de norma a lo sumo $\sqrt n$, la norma de operador es a lo sumo uno por Cauchy–Schwarz y $\|P_y\|_{\rm op}\le1$. La norma de Frobenius al cuadrado es
$$
       n^{-2}\sum_y d_y D(x,y)^2 E(z,y)^2
       \le \mathbb E_y D(x,y)^2 E(z,y)^2 .
$$
Domina la cuarta potencia de Schatten. Al promediar primero una columna de cualquiera de los dos argumentos se obtiene (3). Para un vector $h$ fijo basta $\mathbb E_y h(y)^2\le1$ para que el promedio en $x$ sea a lo sumo uno.

**Líneas 52–87.** Si $\|D\|_{\rm op}\le C\sqrt n$, el complemento bajo la raíz es semidefinido positivo. Completar por filas conserva $A_x=CQ_x$ en las $n$ primeras posiciones y proporciona columnas ortonormales. Para matrices reales arbitrarias se tiene exactamente
$$
 \left\|\sum_x Q_x\otimes Q_x\right\|_4^4
 =\sum_{a,b,c,d}\operatorname{tr}(Q_aQ_b^\top Q_c Q_d^\top)^2
 \ge \sum_x\|Q_x\|_4^8 .
$$
Aquí son cuadrados de trazas reales porque el producto en ambas coordenadas es idéntico. La identidad de la traza cuarta del operador de cruces lleva en cambio una permutación de las esquinas.

Al sustituir la suma de tensores por $n^{-1}\sum_y h(y)^2P_y\otimes P_y$, la traza cuenta copias con pesos no negativos. Para el soporte comparable $S$ de tamaño $s$ y $p=\mathbb E_y h(y)^2$, cada peso es a lo sumo $4p/s$. Esto da $256 C^8\eta(s)p^4 n^2/s$ en (6). Es esencial separar después las filas por $t_x$. Se tiene $\sum_x t_x\le s$ y $\|A_x\|_4^4\le 4np^2t_x^2/s$. Las filas con $t_x<\alpha$ aportan a la media a lo sumo $4\alpha p^2$. Las otras son a lo sumo $s/\alpha$ y por (6) aportan a lo sumo $16C^4p^2\sqrt{\eta(s)/\alpha}$. Así se puede tomar
$$
 e_C(s)=\min\left(4,\ \inf_{0<\alpha\le1}
     \left[4\alpha+16C^4\sqrt{\eta(s)/\alpha}\right]\right).
$$
El límite es cero para $C$ fijo e independiente de la razón $n/s$.

**Líneas 89–119.** Para la partición diádica sólo hay un número finito de niveles no vacíos en cada instancia. El vector cero es inmediato. Hölder para la traza admite los exponentes $2,2,\infty,\infty$ en cualquier orden, de modo que se pueden reservar las dos normas de Frobenius a los niveles menores sin conmutar matrices. Con niveles ordenados $a\le b\le c\le d$, el producto de las cuatro normas tiene media acotada por
$$
 4\cdot 2^{a+b}\sqrt{p_cp_d}\sqrt{\mathbb E t_{x,c}\,\mathbb E t_{x,d}}
 \le 4\cdot 2^{a+b-c-d}p_cp_d .
$$
Esto sigue valiendo si se repiten niveles. Cuando $d-a>K$, se extrae $2^{-K/2}$ y queda una suma geométrica en $d-a,c-b$ para cada $c,d$, seguida de $\sum_{c,d}p_cp_d\le1$ y a lo sumo 24 órdenes. Para anchura a lo sumo $K$, Hölder en Schatten y en $x$, seguido de la media aritmética, permite fijar una de las cuatro posiciones y sumar a lo sumo $(2K+1)^3$ posibilidades para las otras. Los niveles con $s_l<S$ aportan a $\sum_l e_C(s_l)p_l^2$ a lo sumo $4S\max_y h(y)^2/n$. Los demás aportan a lo sumo $\sup_{s\ge S}e_C(s)$. El orden de elección $K,S$ y finalmente la difusión de $h$ prueba la uniformidad de (7).

**Líneas 121–148.** Fijado $\varepsilon$, la lista completa de umbrales depende sólo de $\eta,\varepsilon$ y se fija antes de $n$. Los intervalos son disjuntos, con extremos asignados de modo coherente. La energía total a lo sumo $n^2$ da uno con energía a lo sumo $\varepsilon n^2$. Las proyecciones en los subespacios singulares permiten acotar simultáneamente las normas de filas y de columnas de cualquier suma de tramos. Para $C,D$ de ese intervalo,
$$
 \operatorname{rank}L\le n/D^2\le\varepsilon^2 n,\qquad
 \|Q\|_{\rm op}\|L\|_*\le (C/D)n^2\le\varepsilon n^2 .
$$
La traza de la proyección izquierda $U$ es el rango de $L$. Como $L=UB$, fuera de a lo sumo $4n/(D^2\delta(C))$ filas se verifica
$$
 |R(z,y)|/\sqrt n\le n^{-1/2}+\|Ue_z\|\le\sqrt{\delta(C)}
$$
para $n\ge4/\delta(C)$. Basta tomar el máximo de esa lista finita de requisitos. Así $J(Q,R)\le2\varepsilon$, contando las excepciones con la cota para $h$ fijo, y $J(M,R)\le\varepsilon$ por (3). Minkowski en el primer argumento da la estimación de la línea 146. Elegir $\varepsilon$ decreciente por escalones a partir de los umbrales uniformes proporciona una misma truncación con todas las conclusiones de (2).

**Líneas 150–174.** Para cada par fijo $x,u$, un factor en cualquiera de los sentidos tiene segundo momento en su índice a lo sumo uno por la disjunción de los gráficos y la cota de filas. En un término telescópico se mantiene $R$ intacto. Anular las entradas de módulo superior a $T$ en los otros factores cuesta a lo sumo $(t-1)/T$ en esperanza de la media absoluta, porque cada factor descartado cuesta a lo sumo $1/T$ y los índices son independientes. Dos Cauchy–Schwarz acotan la cuarta potencia del corte por el promedio rectangular, incluso para matrices con signo. La esperanza del producto rectangular se factoriza por capas. Para la capa de $R$, al promediar el producto rectangular en su índice, elevarlo al cuadrado y promediar las cuatro variables del rectángulo, se obtiene $J(R)$ por intercambio de sumas. Tras otra Cauchy–Schwarz la esperanza del corte del término inicial queda a lo sumo
$$
                       (t-1)/T+T^{t-1}J(R)^{1/8}.
$$
Se suma sobre $t$ términos y se pasa primero al límite en $n$, luego en $T$. Los índices se muestrean con reemplazo. Las coincidencias accidentales no impiden la factorización previa al condicionamiento.

En cada monomio de los indicadores hay a lo sumo un sentido por índice independiente. La restricción a $U^2$ sólo reduce el corte y se hace **después** de la estimación. La diagonal cuesta $O_t(1/n)$ en media aun con $L$, por los segundos momentos puntuales. Cuando $\|L\|_F=o(n)$, un factor de $L$ tiene media absoluta a lo sumo $\|L\|_F/n$ al promediar también las posiciones, y los demás se acotan condicionalmente a esas posiciones. Esto justifica el último caso de la línea 162. En general no se obtiene una tabla de probabilidades acotadas entrada por entrada.

El operador $T$ es autoadjunto para el producto de Frobenius porque intercambia las posiciones cruzadas. Las tres normas se contraen por composición con emparejamientos, trasposición y promediado. La dualidad de las normas de operador y nuclear acota el producto con $Q$, y Cauchy–Schwarz acota el de $M$. La expansión de la línea 172 deja sin estimar $\langle R,T(R)\rangle$.

## Rango de las pruebas por parejas

**Líneas 5–57 y 78–80.** Para $Q_x=n^{-1/2}\sum_y W(x,y)H_y$ con $W$ ortogonal y $H_y$ emparejamientos con pesos reales de módulo a lo sumo uno, los dos sumatorios de matrices de Gram están dominados por la identidad. Cada uno se obtiene promediando matrices diagonales con entradas en $[0,1]$. La expresión tensorial $E$ cumple $\|E\|_4^4\le\Omega/n^4$ porque el valor absoluto de cada suma ponderada de rectángulos queda acotado por la multiplicidad sin pesos.

Comprobé las dos demostraciones. Para la primera, si $a_x,b_x$ son vectores singulares unitarios del valor máximo $\sigma_x$, entonces $\sigma_x^2a_xa_x^\top\preceq Q_xQ_x^\top$, también cuando $\sigma_x=0$. Por monotonía del producto tensorial con un factor positivo, las matrices de columnas $\sigma_x a_x\otimes a_x$ y $\sigma_x b_x\otimes b_x$ son contracciones. La compresión de $E$ tiene diagonal $\sigma_x^2\sum_z(a_x^\top Q_zb_x)^2\ge\sigma_x^4$. La cuarta potencia de Schatten domina la suma de las cuartas potencias de las entradas diagonales, tomando primero la diagonal de la matriz de Gram. Se sigue $\sum_x\sigma_x^{16}\le\Omega/n^4$.

La identidad de tensores de la descomposición da directamente $\sum_x\sigma_x^8\le\sum_x\|Q_x\|_4^8\le\Omega/n^4$. La ganancia en el exponente se conserva, ya que
$$
 |\langle W,C\rangle|
 \le n^{-1/2}\sum_x\|f(x,\cdot)\|_2\|g(x,\cdot)\|_2\sigma_x
 \le n^{3/2}\left(n^{-1}\sum_x\sigma_x^8\right)^{1/8}
 \le n^{3/2}\rho^{1/8}.
$$
El máximo sobre matrices ortogonales reales es la norma nuclear por descomposición singular. La cola de energía después de $r$ valores es a lo sumo $\|C\|_*^2/r$, pues cada valor de la cola es a lo sumo $\|C\|_*/r$. Con $r=\max(1,\lceil n\rho^{1/8}\rceil)$ el error cuadrático normalizado es a lo sumo $\rho^{1/8}$, uniformemente en la prueba. Si $\Omega=0$ la tabla está vacía.

**Líneas 59–76.** Por el emparejamiento de cada letra se obtiene $|C(x,y)|\le1$ incluso con las meras cotas de filas de $f,g$. La correlación vale $n^{-2}\langle B,C\rangle$. Se usa Frobenius para los primeros $r$ valores de $B$ y la cota $n/\sqrt r$ en norma de operador para el resto. Así se prueba (4) con cualquiera de los dos exponentes. En el cubo de ocho factores, fijadas las tres variables primadas, sólo el factor de la esquina inicial depende de las tres variables libres. Los demás son productos de funciones de pares acotadas por uno. Se puede aplicar (4) y promediar.

Con el exponente original $1/16$ y $\rho=o(1)$, tomar $r=\max(1,\lceil n\rho^{1/16}\rceil)$ hace que el segundo término sea a lo sumo $\rho^{1/32}$. Si $J(B)\ge\eta>0$, tomar $r=\lceil 4n\rho^{1/8}/\eta^2\rceil$ lo reduce a $\eta/2$, forzando $E_r(B)\ge\eta^2/4$. En ese régimen $1\le r\le n$ para $n$ grande. El exponente mejorado permite incluso sustituir aquí $\rho^{1/8}$ por $\rho^{1/4}$. La hipótesis de energía debe valer para todas las sucesiones sublineales de rangos, incluso las que tienden a infinito.

## Patrones conjuntos

**Líneas 5–49.** Sean $\mu(y)$ las multiplicidades ordenadas de cuádruplas de letras y $\Lambda(y)$ la media del producto de las cuatro entradas de una misma fila de $B$. Al elevar al cuadrado la media en $i$ del producto rectangular se introducen dos índices $i,i'$. Las filas $x,x'$ se promedian independientemente, dando
$$
 \mathbb E F^2=n^{-4}\sum_y\mu(y)\Lambda(y)^2,\qquad
 \sum_y\mu(y)^2=\Omega,\qquad
 \sum_y\Lambda(y)^2=n^2D(B).
$$
Así $\mathbb E F^2\le(\Omega D(B)/n^6)^{1/2}$ por Cauchy–Schwarz y $|\Lambda|\le1$. Una sola capa controlada introduce otra raíz. Dos copias independientes de la misma matriz permiten aplicar Cauchy–Schwarz a ambas medias y mantener el exponente $1/2$, incluso con sentidos distintos. En (2) la suma lleva $\Lambda$ en vez de $\Lambda^2$. Por eso sirve directamente la última identidad. Para varias filas independientes se obtiene un producto de medias y basta controlar una de ellas.

**Líneas 51–67.** Se tiene $D(B)\le\|BB^\top\|_F^2/n^2$ porque cada correlación normalizada es de módulo a lo sumo uno. Si $\|B\|_{\rm op}=O(\sqrt n)$, esto da $D(B)=O(n)$. La convergencia de $B$ a cero en corte da $D(B)=o(n^2)$, ya que el promedio rectangular centrado está acotado por $4\|B\|_\square$ fijando dos variables y descomponiendo las funciones con signo en conjuntos de nivel. Esto basta en el caso $\Omega=O(n^4)$.

Con la hipótesis (3) se expanden los tres estados bajo la condición arcoíris y se usa (1) en cada monomio no constante. Por Markov y unión finita, para $t$ fijo una fracción $1-o(1)$ de las tuplas funciona para todos los patrones a la vez. Se fija un factor por pareja **después** de agrupar sus $t$ estados. Fijadas las otras filas, los demás factores se separan en dos funciones univariadas acotadas por uno. Esto permite el recuento telescópico para $h$ fijo. Descartar coincidencias cuesta $O_h(n^{h-1})$. Los errores se normalizan por $n^2$ y $n^h$, incluso si $U$ es pequeño. Para densidad $d$ acotada inferiormente por una constante positiva, $\mathbb E|U|/n\ge d^t$ por convexidad, y $|U|\le n$ da una proporción positiva de tuplas con $|U|\ge d^t n/2$.

**Líneas 69–75.** Al restringir a $s$ letras se conserva el denominador $n^4$ para las cuatro posiciones. Se tiene $\sum_{Y_0^4}\Lambda^2=s^4D_0/n^2=O(s^3)$. Junto con $\Omega(S)=o(s^3n^2)$, Cauchy–Schwarz da $o((s/n)^3)$ para las dos medias indicadas. En el grafo restringido hay a lo sumo $ns$ primeras celdas y dos elecciones adyacentes de a lo sumo $s$ posibilidades cada una. Esto da la escala trivial $ns^3/n^4$. No hay control relativo para probabilidades mucho menores.

**Comprobación de la limitación en la línea 67.** Las dos estimaciones separadas $\Omega=o(n^5)$ y $D(A-p)=o(n^2)$ pueden coexistir con $\Omega D(A-p)/n^6\to\infty$ en tablas admisibles. He aquí un ejemplo de densidad decreciente. Fijemos $b=2^{17}$, $q=2b+1$, $G=(\mathbb Z/q\mathbb Z)^k$, $n=q^k$. Sea $S$ una capa de igual suma de cuadrados de cardinal máximo en $\{0,\ldots,b-1\}^k$. No contiene progresiones no constantes de tres términos, por ausencia de acarreos modulares y estricta convexidad del cuadrado de la norma. Su densidad $d$ satisface
$$
       \frac{(b/q)^k}{1+k(b-1)^2}\le d\le (b/q)^k,\qquad
       d\to0,\qquad nd^{16}\to\infty
$$
porque $b^{16}>q^{15}$. En la celda $(x,y)$ ponemos $x+y$ cuando $y-x\in S$. Una diagonal repetida en un rectángulo completo daría las diferencias $z,z-h,z-2h\in S$ con $h\ne0$, imposible.

Hay al menos $d^4n^4$ rectángulos ordenados por dos aplicaciones de Cauchy–Schwarz, y a lo sumo $n^3$ matrices de colores porque la cuarta entrada está determinada por las otras tres. De ahí $d^8n^5\le\Omega\le dn^5$, usando para la cota superior la elección de las tres esquinas vecinas de una terna. Basta $p=0$ para obtener $n^2d^8\le D(A)\le n^2d^4$ por convexidad y regularidad de las filas y columnas.

También se puede centrar en $p=d$. El carácter de frecuencia uno en la primera coordenada tiene suma sobre $S$ de módulo al menos $c_q|S|$, pues sus argumentos están en un arco fijo de longitud menor que $\pi$. Aplicando $B=A-d$ al vector de ese carácter se obtiene $\|B\|_{\rm op}\ge c_qdn$. Por Cauchy–Schwarz, $D(B)\ge\|BB^\top\|_F^4/n^6\ge c_q^8d^8n^2$, y $D(B)\le n^2d^4$ por la norma de cada fila. Este ejemplo sólo separa las hipótesis de las estimaciones.

## El residuo de los dos sentidos del mismo color

Verifiqué los argumentos del [ejemplo de desfase](../team/810/obstruccion/desfase.md) que se invocan en las dos notas, incluyendo la cuenta de rectángulos. A continuación doy el detalle de uso y dos precisiones adicionales. El ejemplo cumple (1) de la descomposición en todas las restricciones de columnas. Una variación del conjunto de trazas produce el signo contrario para la correlación residual.

Sea $p=7$, $Q=p^m$ para $m\ge3$ impar y $\mathrm{Tr}$ la traza a $\mathbb F_p$. Se usan $r=Q-Q/p$ filas de traza $t\ne0$ y $r$ columnas fuera de $\mathbb F_p$. Se marca la celda si $s=\mathrm{Tr}(xy)\in S$, con $S=\{0,1,3\}$ en el ejemplo o $S=\{0\}$ en la variación. Para $L_z x=zx^p-(zx)^{p^{m-1}}$,
$$
 \mathrm{Tr}(uL_zx)=\mathrm{Tr}\big(z(ux^p-xu^p)\big).
$$
En particular la forma es alternante. Para $x\ne0$, elevando a $p$ se obtiene que el núcleo en $z$ es $\mathbb F_p x^{-(p+1)}$. La imagen es por tanto todo el hiperplano ortogonal a $x$. Se puede elegir $z\ne0$ con $y=L_zx+s/t$, ya que $y\notin\mathbb F_p$. En la variable $x$ el núcleo de $L_z$ es una recta para $z\ne0$. En efecto $\gcd(p^2-1,Q-1)=p-1$ y la ecuación no nula $x^{p^2-1}=z^{1-p}$ tiene $p-1$ soluciones. Así una forma lineal $\psi_z$ no nula en esa recta separa las soluciones. El color $(t,s,z,\psi_z(x))$ define un emparejamiento, con $O(r)$ colores en total.

Para cuatro colores con parámetros $a,d$ en la primera fila y $b,e$ en la segunda, la igualdad de las columnas en ambas filas exige las dos ecuaciones de las líneas 78–83 de la nota de desfase. Si $ae\ne bd$, se despejan $x^{p^2},u^{p^2}$ en términos afines de $x,u$. Si en la primera ecuación aparece $u$, la sustitución en la segunda da grado $p^4$ con término principal no cancelable. Si no aparece, hay a lo sumo $p^2$ opciones de $x$ y para cada una $p^2$ para $u$. Para $ae=bd$, escribiendo $d=\lambda a,e=\lambda b$, la resta indicada en la nota fija $ax-bu$ si $\lambda\notin\mathbb F_p$. El coeficiente restante $a^p-b^p(a/b)^{p^2}$ sólo se anula si $a/b\in\mathbb F_p$. Son excepcionales a lo sumo $O_p(r^2)$ matrices, por la restricción sobre $\lambda$ o sobre $a/b$ y el número acotado de parámetros secundarios. Las filas determinan las columnas. Al retener $l$ columnas originales, cada matriz excepcional tiene a lo sumo $l$ copias por la propiedad latina, y hay a lo sumo $r^2l^2$ primeros rectángulos para las demás matrices. Resulta
$$
                           \Omega(S_{\rm col})=O_p(r^2l^2).
$$
Este cálculo incluye degeneraciones y vale para los dos conjuntos de trazas.

Con $\theta=|S|/p$, la matriz centrada en el cuadrado activo $B_0=A-\theta$ tiene norma de operador $O_p(\sqrt r)$ por expansión en los caracteres no triviales de $\mathrm{Tr}(xy)$. Cada matriz de carácter completa tiene norma $\sqrt Q$ por ortogonalidad. En particular la densidad es $\theta+O_p(r^{-1/2})$. Para filas $x,u$ del mismo color las trazas de los cruces son $s\pm\mathrm{Tr}(xL_zu)$. En ambos ejemplos se marcan las dos exactamente cuando la segunda parte vale cero. En cualquier dominio $D_i$, cada valor de $\mathrm{Tr}(xL_zu)$ aparece $|D_i|^2/p+O_p(\sqrt Q\,|D_i|)$ veces. La matriz completa de cada carácter no trivial de esta forma tiene producto con su adjunta igual a $Q$ veces el indicador de pertenencia a una misma clase de $\ker L_z$. Su norma es $\sqrt{pQ}$. Esta estimación se aplica incluso a los dominios resultantes de elecciones arbitrarias de $z$.

Rellenemos a orden $n=147r$, suficiente para los tres ejes, y extendamos $B_0$ por cero. Con $T$ normalizado por $n$,
$$
 \frac{\langle B_0,T(B_0)\rangle}{n^2}
 = (1/7-\theta^2)\frac{\sum_i|D_i|^2}{n^3}+O_p(n^{-1/2}).
$$
El cociente que multiplica a $1/7-\theta^2$ está acotado inferiormente por una constante positiva por Cauchy–Schwarz. En efecto $\sum_i|D_i|=\Theta(n^2)$ y hay a lo sumo $n$ índices. Los coeficientes son $-2/49$ y $6/49$. La cota de operador da $D(B_0)=O(n)$. El recuento anterior dio $\Omega=O(n^4)$, luego $J(B_0)=o(1)$ por la estimación de $\mathbb E F^2$ en patrones conjuntos.

Incluso para $B=A-\theta$ centrada sobre **todo** el tablero rellenado, se trata de un residuo de truncación. Se tiene $B=B_0+P$, donde $P$ vale cero en el cuadrado activo y $-\theta$ fuera. Tiene rango dos, con ambos valores singulares de orden $n$ por las proporciones fijas de las partes. Si $L$ conserva los dos primeros valores de $B$, entonces $R=B-L$ satisface $\|R\|_{\rm op}\le\|B_0\|_{\rm op}=O(\sqrt n)$. La diferencia $R-B_0=P-L$ tiene rango a lo sumo cuatro y norma de Frobenius $O(\sqrt n)$. Por (3) de la descomposición y la desigualdad triangular en ambos argumentos, $J(R)^{1/4}\le J(B_0)^{1/4}+o(1)$, aplicando (3) a $(R-B_0)/2$ cuando corresponda. Además $\|R\|_{\rm op}\|L\|_*=O(n^{3/2})$. La contractividad de $T$ en Frobenius permite sustituir $B_0$ por $R$ en la correlación normalizada con error $O(n^{-1/2})$. Por tanto (1), (2) y (9) admiten residuos de cualquiera de los signos con magnitud macroscópica. Estas dos tablas tienen muchos fallos de la condición arcoíris original. La posible fuerza adicional de su cumplimiento exacto queda abierta.

## Defecto hereditario y eliminación

**Líneas 23–40.** La factorización para $m$ par usa la invertibilidad de dos módulo $m-1$ para hallar el punto medio de cada pareja finita. Para $m=2$ se emparejan los dos únicos vértices. En una fila exterior, $i$ fija $y$ y las $m-1$ etiquetas de emparejamientos incidentes en $x$ leen una vez cada bit de $v$. Esto distribuye exactamente todo el soporte $r_y=t_x$. Para un color fijo, $y$ recupera $x$ y los bits de $t$ recuperan los de $r$, dando una biyección. Si los primeros índices de fila difieren, los dos desajustes de bits suman uno módulo dos. Exactamente uno de los cruces está ocupado. Dentro de cada bloque, en cualquier historial previo, hay al menos $q+2$ etiquetas disponibles, por lo que la probabilidad condicional de una etiqueta completa prescrita es a lo sumo $1/q$. Esta afirmación se aplica en el orden de exposición, incluso si las celdas que interesan no son consecutivas.

Los bloques preservan la propiedad latina, la densidad $1/2$ y la cota $3N/2$ de colores. Para un color e índice $x$ hay a lo sumo $Kq=N/m$ celdas. La cota $3N^3/(2m)$ para los fallos ordenados se sigue sumando sobre esos grupos. También se puede acotar por abajo el número de fallos de las tablas iniciales. Subdividamos cada grupo por el bit $r_{x+i}$. Cada pareja distinta en un mismo subgrupo tiene ambos cruces ocupados. Hay a lo sumo $3mN$ subgrupos para $N^2/2$ celdas, luego hay al menos $N^3/(12m)-N^2/2$ fallos por Cauchy–Schwarz. Este argumento se refiere al soporte antes de borrar, ya que las posiciones cruzadas pueden desaparecer al restringirlo.

**Líneas 42–68.** Para $s<100$, $s^2\le100s$ es suficiente. Para $100\le s\le q^{1/3}$, las listas de índices pueden ampliarse hasta $s$ usando la paleta completa. Se escogen previamente $100s$ posiciones distintas. En cada una, dada la historia, la probabilidad de que el color quede en la lista es a lo sumo $s/q$. La regla del producto y la unión sobre elecciones dan la cota de la nota, a lo sumo
$$
              q^{6s}(e/100)^{100s}q^{-100s/3}\le q^{-10s}.
$$
Al sumar sobre $s$ el error tiende a cero. Cada terna inicial tiene a lo sumo $s^3$ opciones de las tres ternas en posiciones vecinas del cubo, que fuerzan el resto por la propiedad latina. En particular $O(H)\le100s^4$ simultáneamente.

Para rectángulos no degenerados de un patrón fijo, $k=\lceil100\log q\rceil$ copias disjuntas en celdas permiten aplicar la cota condicional $4k$ veces. La división por $k!$ cuenta colecciones sin orden de rectángulos internamente ordenados. Tras unión sobre patrones se obtiene un error a lo sumo $q^8(e/100)^k=o(1)$ para $m$ grande, usando $M^4\le\log q$ y $3N\le q^2$. Una celda y su posición entre las cuatro determinan los dos vecinos y el resto de la copia. Por ello una celda afecta a lo sumo a cuatro rectángulos y la elección voraz de uno descarta a lo sumo 16, incluido él mismo. Así la multiplicidad es menor que $16k$. Si hay filas o columnas repetidas en una copia, la propiedad latina fuerza la misma degeneración en la segunda. Esto da a lo sumo $2s^3\cdot s$ pares degenerados. Para $s>q^{1/3}$, $\log q<3\log s$ convierte la otra contribución en $O(s^4\log(2s))$. Todas estas cotas siguen siendo válidas al retirar celdas arbitrarias.

**Líneas 70–82 y dependencia de la cota de certificados.** Revisé por separado el [apartado 4 de certificados](../team/810/obstruccion/certificados.md), líneas 93–123. Para una máscara fija de orden $q$, los emparejamientos admisibles son conjuntos independientes en el grafo que enfrenta celdas de una misma línea y esquinas opuestas de un rectángulo de la máscara. Entre $a\ge 4q^{3/2}$ vértices, la suma de los números de vecinos comunes de las parejas de filas en ese subconjunto es al menos $a^2/(4q)$. La media es al menos dos. Por convexidad, hay al menos $c a^4/q^4$ rectángulos para una constante absoluta $c>0$. Cada pareja opuesta determina su rectángulo y sigue en conflicto en la máscara original, por lo que el grado máximo inducido es al menos $c' a^3/q^4$.

En cada paso se consulta un vértice de grado máximo con desempate fijo, eliminándolo y, si pertenece al conjunto independiente, eliminando además a todos sus vecinos. Con $L=4q^{3/2}$ se termina al alcanzar a lo sumo $L$ candidatos. Mientras la lista esté en $(2^jL,2^{j+1}L]$, hay como máximo $2^{j+1}L$ consultas. Cada respuesta afirmativa elimina al menos $c'(2^j L)^3/q^4$ candidatos. El número $a_j$ de afirmativas es por tanto $O(q/4^j)$. Para reproducir la trayectoria se codifican los números y las posiciones de las afirmativas en cada fase. No hace falta registrar por separado la duración de cada fase, pues la determina el tamaño de la lista reconstruida. La contribución al logaritmo por las posiciones es a lo sumo
$$
       \tfrac12 a_j\log q+a_j\log(C\,2^j q/a_j)
$$
con la convención de contribución cero cuando $a_j=0$. Los segundos términos suman $O(q)$ porque $a_j/q=O(4^{-j})$. La lista final admite la misma cota con $j=0$ y el número de selecciones finales. Los enteros de todas las fases cuestan $O((\log q)^2)$. En total hay a lo sumo $\exp(O(q))q^{s/2}$ emparejamientos admisibles de tamaño $s$, uniformemente en la máscara. Para las $3q$ clases y $e$ posiciones a colorear, el número de vectores de tamaños es a lo sumo $(q+1)^{3q}$. El producto de los recuentos puede sobrecontar por falta de disjunción, lo que deja intacta la cota superior $\exp(C_0q^2)q^{e/2}$.

En una máscara fija de un bloque, para cada coloración prescrita la probabilidad de acertar las $e$ etiquetas es a lo sumo $q^{-e}$. Con $d_q=(\log q)^{-1/2}$, la unión sobre bloques y máscaras para $e\ge d_qq^2$ cuesta a lo sumo
$$
   \exp\left(2\log M+q^2(\log 2+C_0-\tfrac12\sqrt{\log q})\right)=o(1).
$$
La restricción de una tabla arcoíris a cualquier bloque sigue siendo arcoíris. Por tanto quedan a lo sumo $d_qN^2$ celdas. La unión de las probabilidades de fracaso en esta prueba y en las dos escalas anteriores tiende a cero. Se puede fijar una realización para cada $m$ par suficientemente grande. Los órdenes producidos son $N=m2^m\lceil e^{(m2^m)^4}\rceil$. Nada de este razonamiento decide qué se podría hacer al recolorear.

**Líneas 19–21.** La normalización del operador de cruces en una restricción de tres tamaños a lo sumo $s$ es $1/s$, completando con índices vacíos. La traza cuarta cuenta matrices de colores con la permutación de esquinas de la [fórmula revisada](../notes/octahedra.md). Por Cauchy–Schwarz, $s^4\operatorname{tr}(L_H^4)\le O(H)$. Por autoadjunción el número de valores singulares mayores que cualquier umbral fijo $\tau>0$ queda acotado por $O(\tau^{-4}\log(2s))$.

Para usar la extensión a tamaños desiguales no se puede invocar directamente la hipótesis arcoíris en estas tablas. Se aplica el **argumento** del antecedente a la familia de todas sus restricciones, cerrada bajo borrado y relleno vacío. Para dos partes acotadas por $s$, podar los índices de grado inferior a $\alpha s$ de la tercera cuesta a lo sumo $8\alpha s^5$ octaedros por la cuenta de esquinas vecinas. Quedan a lo sumo $s/\alpha$ índices en esa parte. Para $\alpha$ fijo se aplica ahora la cota hereditaria a tamaño $\lceil s/\alpha\rceil$, obteniendo $o_\alpha(s^5)$. Al dejar $\alpha$ tender a cero se obtiene $B_s=o(1)$ uniformemente en esa familia. El paso a una parte acotada usa sólo esta cota, las restricciones a vecindades y la propiedad latina. El paso a pesos y a una segunda tabla usa de nuevo restricciones de etiquetas, Cauchy–Schwarz y comparaciones de grados. Así se conservan las conclusiones (1), (4) y (5) de la nota de tamaños desiguales, sin exigir la condición arcoíris a la familia ni a la segunda tabla.

## Reproducción y versiones

En Python 3.12.14 y NumPy 2.3.5 reproduje sin cambios las tres salidas archivadas. El primer programa usa aritmética de enteros en matrices de objetos, semilla 81028113, 36 tablas y 1.426 términos mixtos. El segundo usa la semilla 810281 y seis órdenes de 8 a 192, con recuento de octaedros hasta el orden 24. El tercero es determinista y examina el ejemplo de desfase de orden 294. Su último cociente impreso es ilustrativo. Las comparaciones de conteos que justifican las aserciones se hacen con enteros.

Mi [programa independiente](box-check.py) sólo usa la biblioteca estándar y aritmética exacta. La [salida](../outputs/box-review.txt) incluye los siguientes controles.

* Se recorrieron 2.000 tablas propias parciales de órdenes uno a tres, tomando un representante por renombrado de las letras de $Y$. Se compararon expansiones de trazas para pesos con signo y la cota dual con exponente $1/8$ para una reflexión y elecciones óptimas de signos por fila dentro de esa prueba. La enumeración no recorre todas las matrices ortogonales.
* En 3.444 combinaciones de tabla y matriz se contrastaron tres expresiones de $J$, los cortes exactos de una y dos capas con sentidos opuestos y los cortes al fijar una fila. Para órdenes hasta dos se usaron todas las matrices ternarias de entradas $-1,0,1$. En orden tres se tomó $2A-1$. Por separado se comprobaron 1.250 trazas mixtas de niveles diádicos con entradas de módulo mayor que uno.
* Para el contraejemplo cuadrático se probaron ocho primos y 1.202 restricciones no vacías de las columnas activas, exhaustivas para lados activos hasta diez. Se comprobaron también 324.644 combinaciones de pareja ordenada de índices exteriores y vector de bits. La enumeración del bloque de lado dos produjo 630 tablas propias y 1.447 sucesos de probabilidad positiva al prescribir etiquetas en subconjuntos, incluido el caso sin prescripciones.

Los comandos siguientes se ejecutan desde la raíz de este directorio de investigación.

```bash
set -e
mkdir -p outputs/scratch/box
OPENBLAS_NUM_THREADS=1 python3 -B team/810/orquestador/verifica_descomposicion.py > outputs/scratch/box/descomposicion.out
cmp outputs/scratch/box/descomposicion.out team/810/orquestador/verifica_descomposicion.out
python3 -B team/810/obstruccion/verifica_defecto_hereditario.py > outputs/scratch/box/defecto.txt
cmp outputs/scratch/box/defecto.txt team/810/obstruccion/verificacion_defecto_hereditario.txt
python3 -B team/810/obstruccion/verifica_desfase.py > outputs/scratch/box/desfase.txt
cmp outputs/scratch/box/desfase.txt team/810/obstruccion/verificacion_desfase.txt
python3 -B review/box-check.py > outputs/scratch/box/independiente.txt
cmp outputs/scratch/box/independiente.txt outputs/box-review.txt
```

Los SHA-256 identifican por orden los dos estados de la descomposición y las demás notas arbitradas, los antecedentes empleados y los archivos de verificación. La formulación en Lean pertenece a la caché local de fuentes.

```text
29f678f31be8542fc11febed52adb95fe4d67fa51c970addf568f1b1d551c009  review/versions/descomposicion-caja-input.md
bd36e8952ea7e8de1504e60e5a1bf47acc5cd7c8d8c0813d0d238683d9f574ec  team/810/orquestador/descomposicion_caja.md
cb9f0c87a20d4ee2d5da617b9601c94512abb90176fb3b349b3a41ec2bbfd41d  team/810/orquestador/rango_caja.md
e1702f486c0915b32ca1d1418d4441b6be35ddb9d5f16681db376c89bd6cb653  team/810/orquestador/patrones_conjuntos.md
ec7306673b677ca5d344518eb3bc8b9a62bc64df54661eab0331a0d3fef10189  team/810/obstruccion/defecto_hereditario.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
59f281e9a6028d8e16f2b4d251440c1383527f7e711cb59951593255ae12ceea  notes/octahedra.md
3afb5943696eb6656a3c7141cc34c9367819158bc8639f8351a520320a6188f1  notes/unbalanced-octahedra.md
cbbf490c1a0e6d22a118f164aeb9d5f2ec52e5ab80f979b7f1d6e1e43e29de9e  review/octahedra.md
d7b6ca4a4b562d2430438bb8d120e3c420f3217a0c27081dd858266d35474e4f  review/unbalanced.md
9e3688c68931393719e2c6d04e4ec7c4bad2f27e76db768addc49a016837c818  team/810/obstruccion/certificados.md
d376bf74dc8788ce2dab1780cdf00ebe3306e722896cafa21ed45d9acce55b6c  team/810/obstruccion/desfase.md
6a176ea36c937a930162ebb8fa1f1d1feba2a52ff6be79406b6d7a50574faae7  team/810/orquestador/verifica_descomposicion.py
69bc03c4e73a718d6a1a4e8252b2699ff9eb7f6a3b362229dcc9e11cdb08da87  team/810/orquestador/verifica_descomposicion.out
5e4c3eae201736de6d1024b172d54f045eca042d9f2292180eaf82d1a0d86b79  team/810/obstruccion/verifica_defecto_hereditario.py
67ed979bcd0c50927c7878ff43d8855dffdce093c67a79b972c7314ffe01cedf  team/810/obstruccion/verificacion_defecto_hereditario.txt
fc370180a2ba171a059f0001797a59e69a561ea13ddc824a4d4cba7d38d4afc6  team/810/obstruccion/verifica_desfase.py
0fdb473793a27d8a0a5841792ea18eebe32426f7d74e1aa902c7076ef5ef6da7  team/810/obstruccion/verificacion_desfase.txt
51d4fe115b7663a9c539d3c45512ef270f150ce91046856a3e0c370813dae74d  review/box-check.py
548cc5229fed109c9e4f60d4d065de1027c1ba3d09bc265e1f8e4c794131c4fc  outputs/box-review.txt
```
