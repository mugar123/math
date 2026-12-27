# B-151 · Aprovechar dos intrusos por primo de reserva

Orquestador de Codex, 26 de diciembre de 2026. Argumento de autor para revisión. Punto de partida en [B-147](../listacritica/informe.md) con su [alcance](../listacritica/alcance.md), el [análisis de Fourier de los lisos](../aristasmixtas/informe.md) con las [precisiones revisadas](../aristasmixtas/alcance.md) y el [emparejamiento de C-15](../seleccion/informe.md). Se mantienen las entradas analíticas externas indicadas allí.

## 1. Objetivo y presupuesto

Propongo que la conclusión completa de B-147 vale para **cada constante fija $0<\kappa<1/2$**. Si $L=\log n$, $Q=n/L$, $\rho(u)=\kappa/L$, $y=n^{1/u}$ y $g=\lfloor n e^{-5\sqrt L}\rfloor$, para todo $n$ suficientemente grande existe una elección de una clase por primo impar $p\le n/2$ tal que, para **todo** corte real $2\le z\le y$, el conjunto de huecos para $z<p\le n/2$ es el mismo conjunto $H$. Con los primos restantes $n/2<p\le n$, el máximo fraccional es $F(H)=|H|$ y el entero es $I(H)=|H|-g$. Todo $i\in H$ cumple que $i-\lfloor n/2\rfloor$ es coprimo con los primos impares hasta $y$.

La elección inferior permanece fija en la optimización. El problema de Erdős permite volver a elegir esas clases, de modo que no se obtiene una cota sobre su óptimo global.

**Datos previos a la limpieza.** Trabajamos en las coordenadas centradas de B-147, $D=\lfloor n/2\rfloor$, $J=[1-D,n-D]\cap\mathbb Z$. Sean $w=n/L^3$,
$$
 R=(n/4+w,n/2-30w)\cap\mathbb P,\quad
 C_R=R\cup(-R),\quad P=(n/2,n]\cap\mathbb P,\quad m=|P|.
$$
Los §§1–3 de B-147, antes de usar $\kappa<1/4$, son válidos para cada $\kappa>0$ fijo. En efecto $u\sim\log L/\log\log L$ y $\log y=L^{1-o(1)}$ son las únicas condiciones de escala en sus estimaciones de criba y de supervivencia. La cuenta de lisos en $J$ es $(\kappa+o(1))Q$. Las ventanas activas y etiquetas no dependen de la desigualdad estricta. El cambio está en el §4 de aquel informe.

Fijamos su realización de las clases ordinarias, fuera de $R$, que deja vivos los puntos de los ciclos y ajustes $H_*$, de tamaño $8g+2a_0$. Se tiene $|H_*|=o(n/L^A)$ para **todo** $A$ fijo, porque $a_0\le n/M+1$ y $M$ crece más deprisa que cualquier potencia fija de $L$. La lista $B$ contiene todos los demás supervivientes fuera de $C_R$, sin el cero. Se puede exigir
$$
 |B|\le(\kappa+o(1))Q,\qquad
 |B\ \triangle\ \mathcal S|=o(Q),\qquad
 \mathcal S=\{t\in J:t\ne0,\ |t|\text{ es } y\text{-liso}\}.              \tag{1}
$$
Para la segunda afirmación, los supervivientes no lisos adicionales son $O(n/L^3)$ por B-147. Un liso que no sea ninguno de $1,\ldots,16$ no puede perderse por la clase cero. Si se pierde por la clase $d\in[1,16]$ de un primo ordinario, dicho primo divide la diferencia no nula $t-d$ y es mayor que $y$. Hay $\le 2u$ divisores primos posibles por diferencia para $n$ grande. Como la probabilidad individual es $L^{-6}/16$, el número esperado de lisos perdidos es $O(1+QuL^{-6})=o(Q)$. Por Markov se exige pérdida $o(Q)$ a la vez que las demás condiciones de probabilidad $1-o(1)$ de B-147. Excluir $H_*$ cuesta $o(Q)$. Para $n$ grande los puntos de $C_R$ no son lisos.

Sea $R'\subset R$ la reserva de primos con sus dos signos vivos. Se conservan
$$
 |R\setminus R'|\le n/L^3,\quad |R'|\sim Q/4,\quad
 2|R'|-m=(\tfrac12\log 2+o(1))n/L^2.                                 \tag{2}
$$
Apartamos de $R'$ los dos primos $r_1,r_2$ de B-147 antes de emparejar. **Basta** elegir $M_2$ parejas de puntos de $B$ sin puntos repetidos, cuyas diferencias sean primos distintos de $R'\setminus\{r_1,r_2\}$, con clases que eviten $C_R\cup H_*$, y tales que
$$
 M_2\ge(\tau-o(1))Q,\qquad \tau>\kappa-1/4.                            \tag{3}
$$
Una vez cumplido (3), los primos necesarios para limpiar $B$ serán a lo sumo $|B|-M_2$.

## 2. Dos segmentos y sus tres proyecciones

Cada pareja se representa por $(x,z)$, con $x<z$, en unidades de $n$. El recurso primo está en la coordenada $d=z-x$. Buscamos una densidad escalonada $W(x,z)\ge0$ de masa $\tau$, de soporte compacto en
$$
 -1/2<x<z<1/2,\qquad 1/4<z-x<1/2,\qquad xz\ne0.
$$
Para las marginales
$$
 A(t)=\int W(t,z)\,dz+\int W(x,t)\,dx,\qquad
 C(d)=\int W(x,x+d)\,dx
$$
pedimos $A\le\kappa$ y $C\le1$. Se usa una única capacidad para los extremos, independientemente de su papel en una arista.

En $0<s<1/4$ consideremos dos segmentos con medida $\kappa\,ds$ en cada uno,
$$
 (x,z)=(s-1/2,\,2s-1/4),\qquad
 (x,z)=(1/4-2s,\,1/2-s).                                              \tag{4}
$$
El segundo es el reflejo del primero. El primer extremo exterior cubre $(-1/2,-1/4)$ con densidad $\kappa$ y el otro extremo exterior cubre $(1/4,1/2)$ con igual densidad. Los dos interiores cubren $(-1/4,1/4)$ con densidades $\kappa/2$ cada uno. La diferencia es $1/4+s$ en ambos casos, luego su densidad combinada es $2\kappa<1$. La masa total es $\kappa/2>\kappa-1/4$.

Por tanto $W$ existe con (3). Primero se quitan intervalos pequeños alrededor de $s=0,1/8,1/4$. Luego se convoluciona en el plano con un núcleo continuo no negativo de masa uno y soporte muy pequeño, simétrico respecto al intercambio de las coordenadas. Las marginales de ambas coordenadas se suavizan con el **mismo** núcleo unidimensional, por lo que su suma sigue siendo $\le\kappa$. La marginal de la diferencia también se convoluciona con una probabilidad. El soporte queda en la región exigida. Se aproxima desde abajo por funciones escalonadas en un número finito de rectángulos semiabiertos con cierre interior a dicha región. La pérdida de masa se hace menor que $\kappa/2-(\kappa-1/4)$ en total. Las cotas de los dos recursos se conservan. Se fija la malla antes de hacer tender $n$ a infinito.

## 3. Transferencia a parejas de enteros lisos

Para $i,j\in J$ y $q=j-i$, tomemos los pesos
$$
 S(i)=\frac{L}{\kappa}1_{\mathcal S}(i),\qquad
 \Lambda'(q)=1_{q\ \mathrm{primo}}\log q,\qquad
 w_{ij}=W(i/n,j/n)S(i)S(j)\Lambda'(q)/L.
$$
Se entiende que $\Lambda'$ vale cero fuera de los primos positivos. Los tres vértices son las dos posiciones con signo y, en un conjunto separado, el primo. Escribamos $d_v$ para el grado ponderado de un vértice, sumando los dos papeles para los enteros. Afirmo
$$\begin{aligned}
 \sum_{i,j}w_{ij}&=(\tau+o(1))nQ,\\
 \sum_{i\in\mathcal S}|d_i-nA(i/n)/\kappa|
 +\sum_{q\in R}|d_q-nC(q/n)\log q/L|&=o(nQ).                          \tag{5}
\end{aligned}$$
En particular la suma de los excesos de grado por encima de $n$ es $o(nQ)$. Los primos del soporte positivo de $W$ pertenecen a $R$ para todo $n$ grande.

**Control de Fourier.** En un intervalo fijo alejado del cero y de longitud proporcional a $n$, por diferencia de dos prefijos y reflexión para el signo negativo, el §2 de [C-13](../aristasmixtas/informe.md) da para el peso $G=(S-1)1_{\mathrm{intervalo}}$
$$
 \|\widehat G\|_{L^4(\mathbb R/\mathbb Z)}\ll n^{3/4}L^{-1+o(1)},\qquad
 \widehat G(\theta)=\sum_t G(t)e^{2\pi i\theta t}.                       \tag{6}
$$
En efecto, para cada prefijo positivo de tamaño comparable con $n$, en los arcos reducidos $a/r+\beta$ se usa $nL^{-1+o(1)}/(r(1+n|\beta|))$ más $O(nL^{-B_0})$, con $B_0$ fijo suficientemente grande. La cuarta potencia del primer término tiene integral $\ll n^3L^{-4+o(1)}\sum_r r^{-3}$. Fuera de esos arcos queda $O(nL^{-B_0})$. Para el resto se usa la segunda potencia integrada $O(nL)$ por Parseval y dos potencias de la cota puntual en la región donde domina el resto. Así su contribución es $O(n^3L^{1-2B_0})$. El argumento usa las estimaciones de [Harper](https://arxiv.org/abs/1408.1662v1) en el régimen indicado por C-13. No se aplica literalmente un resultado de parejas que exija $q>n/2$.

Para $U=S,1,\Lambda'$ sobre intervalos del soporte, incluso con una máscara arbitraria de módulo $\le1$, se tienen $\|\widehat U\|_2=O((nL)^{1/2})$ por Parseval y $\|\widehat U\|_\infty=O(n)$ por las cuentas de lisos y primos. En particular $\|\widehat U\|_4=O(n^{3/4}L^{1/4})$.

**Reemplazo.** En cada rectángulo se considera la suma de los tres pesos sin dividir por $L$, con máscara arbitraria en una sola forma. Por ortogonalidad, la suma con $j-i=q$ se expresa como la integral de tres transformadas, con los signos correspondientes. Reemplazar un factor liso **sin máscara** por uno cuesta, por Hölder con exponentes $4,2,4$, a lo sumo
$$
 O\big(n^{3/4} L^{-1+o(1)}(nL)^{1/2}n^{3/4}L^{1/4}\big)
 =O(n^2 L^{-1/4+o(1)})=o(n^2).
$$
Se mantienen las restricciones de los intervalos. Esta cuenta también admite caracteres lineales fijos multiplicando cualquiera de los tres factores, por traslación en frecuencia.

Al fijar como máscara el primo $q$, se reemplazan ambos lisos. La sección de un rectángulo por $j=i+q$ tiene $n$ veces su longitud normalizada en la coordenada $i/n$, con error $O(1)$. Si se fija un extremo, se reemplaza el otro liso y se aplica el teorema de los números primos a la suma de $\log q$ en el intervalo trasladado. El error es $o(n)$ uniforme por los prefijos de la función de Chebyshev en $[1,n]$. Se suma contra el peso liso restante, de masa $O(n)$. Tras dividir por $L$ y elegir el signo del error de cada grado como máscara se obtiene la segunda línea de (5). Para la primera se suman los grados de los primos usando la integral de $C$ y el teorema de los números primos. Todas las cotas se han tomado para la malla fija de §2.

## 4. Evitar impactos sobre puntos protegidos

Se eliminan los extremos que no están en $B$ y los primos que no están en $R'\setminus\{r_1,r_2\}$. Se pierden $o(nQ)$ unidades de peso por (1), (2) y la cota agregada de grados de (5). Esto sigue siendo válido si la selección previa depende de todos los primos.

Faltan los impactos laterales de una clase de reserva. Además de $i$ y $j=i+q$ cualquier otro punto de esa clase en $J$ tiene forma $c=i+hq$ con $h\in\{-2,-1,2,3\}$. En efecto la diferencia de cualesquiera dos índices de la misma clase es menor que cuatro pasos. Para cada $c$ y cada $h$ existen a lo sumo $n$ aristas que producen ese impacto. Por tanto los impactos sobre $H_*$ cuestan $O(n L^2|H_*|)=o(nQ)$ usando $w_{ij}=O(L^2)$.

**Un primo con cualquiera de los signos.** Fijado un entero $M_0\ge1$, para cada $h$ de esa lista se tiene
$$
 \sum_{i,j} w_{ij}\,1_{(i+hq,M_0)=1}
 =\left(\frac{\varphi(M_0)}{M_0}\tau+o(1)\right)nQ.                     \tag{7}
$$
La suma se toma **antes** de hacer los descartes. Para verlo, desarrollar la condición de coprimalidad en las $M_0$ frecuencias del módulo fijo. Cada término es un producto de caracteres lineales en $i$ y $q$. Se sustituyen los dos factores lisos por uno como en §3. Para $q$ fijo, la condición sobre $i$ deja $\varphi(M_0)$ de las $M_0$ clases. El recuento en cada sección difiere de su proporción por $O(M_0)$, que da un error admisible al sumar sobre $q$. Esto prueba (7), sin pedir una estimación uniforme cuando crece $M_0$.

Tomando $M_0$ como el producto de todos los primos hasta un límite **fijo**, los impactos sobre $C_R$ satisfacen la condición de (7) en cuanto $n$ es grande. Su proporción en el peso inicial tiene límite superior a lo sumo $\varphi(M_0)/M_0$. Tras hacer tender el límite fijo a infinito esa razón tiende a cero. La unión sobre los cuatro valores de $h$ todavía cuesta $o(nQ)$. Así se protegen los dos signos de todos los primos de la reserva. Los impactos laterales sobre otros elementos de $B$ no perjudican.

## 5. Emparejamiento

El hipergrafo restante es simple y 3-uniforme, con $O(Q)$ vértices y codegrado a lo sumo dos. Una pareja de puntos fija su primo y, dados un primo y un punto, el otro punto solo puede ser uno de sus dos vecinos a ese paso. En particular no se duplica un punto según actúe de extremo derecho o izquierdo.

Tomemos $C_0$ constante suficientemente grande y seleccionemos cada arista independientemente con probabilidad $w_{ij}/(C_0L^2)$. Sea $D_0=n/(C_0L^2)\to\infty$ y $d'_v$ el grado resultante de media $\mu_v$. Por (5) y los descartes,
$$
 \sum_v(\mu_v-D_0)_+=o(D_0 Q),\qquad \sum_v\mu_v=(3\tau+o(1))D_0Q,\qquad
 \mathbb E\sum_v|d'_v-\mu_v|\le\sum_v\sqrt{\mu_v}=O(Q\sqrt {D_0}).
$$
Fijamos una realización con error total $o(D_0Q)$. Mientras el grado de algún vértice sea mayor que $R_0=\lceil D_0\rceil$ se suprime una arista incidente. La suma inicial de excesos sobre $R_0$ acota las eliminaciones. Quedan $(\tau+o(1))D_0Q$ aristas y grado máximo a lo sumo $R_0$.

Para usar [Pippenger y Spencer, teorema del índice cromático](https://doi.org/10.1016/0097-3165(89)90074-5) regularizamos por el argumento de [parejas, §6](../../../concentracion/ronda3/parejas.md). Tomamos un entero impar $b>R_0$ y copias disjuntas indexadas por $(a,t)$ con $a=0,1,2$, $t\in\mathbb Z/b$. Para **cada** vértice $v$ de déficit $e_v$, añadimos para $0\le r<e_v$ y todo $t$ la arista formada por sus tres copias con índices $(0,t),(1,t+r),(2,t+2r)$. Cada copia de $v$ adquiere exactamente $e_v$ aristas. Dos copias de un mismo vértice determinan como máximo una arista añadida, porque 1 y 2 son invertibles módulo $b$ y $r<b$. Las aristas antiguas no contienen dos copias del mismo vértice. El codegrado es por tanto a lo sumo dos. Se cumplen las hipótesis de uniformidad fija, grado regular $R_0\to\infty$, tamaño creciente y codegrado $o(R_0)$.

Una coloración propia con a lo sumo $(1+o(1))R_0$ colores da, promediando las aristas **originales de una sola copia fija** entre todos los colores, un emparejamiento de tamaño $\ge(\tau-o(1))Q$. Esto prueba (3).

## 6. Cierre exacto y extremos

Se dan a los primos emparejados las clases de sus parejas. Quedan a lo sumo $|B|-2M_2$ puntos sin limpiar. Para cada uno usamos un nuevo primo completo, distinto de $r_1,r_2$, aunque ya lo haya limpiado una asignación individual anterior. Por el §4 de B-147 cada punto no nulo fuera de $C_R\cup H_*$ prohíbe solo $o(Q)$ primos, uniformemente, al exigir que la clase no toque $C_R\cup H_*$. Se aplica su cota (3) a cada uno de los seis desplazamientos no nulos posibles y se descuentan las coincidencias con $H_*$. El número total $s$ de primos especiales verifica
$$
 s\le |B|-M_2\le(\kappa-\tau+o(1))Q,\qquad \kappa-\tau<1/4 .
$$
Quedan así opciones suficientes en todos los pasos. La limpieza, incluidas las colisiones inocuas, se fijó antes de ocupar ningún primo provisional con la clase cero. No hay peligro de que reaparezcan intrusos al cambiar después esas clases.

Provisionalmente, todos los demás primos de $R$ reciben cero. Como los únicos múltiplos no nulos de $q\in R$ en $J$ son $\pm q$, quedan $|H_*|+2s$ posiciones, incluidas las dos de cada primo especial. El objetivo $h=m+a_0+4g$ exige liberar
$$
 f=m-a_0-4g-2s\ge (1/2-2(\kappa-\tau)-o(1))Q,\qquad
 2(|R'|-s)-f=2|R'|-m+a_0+4g\to\infty .
$$
Queda margen en ambos lados para la corrección impar con $r_1,r_2$ y la liberación de pares de B-147. Esas operaciones requieren solo los dos primos reservados, la geometría de $C_R,H_*$, la limpieza independiente y las dos desigualdades anteriores. No importa que una clase especial haya limpiado más de un elemento.

La lista final consiste exactamente en $H_*$ más signos aislados de $C_R$ hasta cardinal $h$. Los puntos de $H_*$ son coprimos con los primos impares hasta $y$, y también lo son los signos de reserva. Elegir la clase de cero en los primos impares hasta $y$ no cambia esa lista para ningún $2\le z\le y$. Se deshace la traslación por $D$. El argumento de colores de B-147 §5 da el óptimo fraccional $h$ y el entero $m+3g+a_0=h-g$. La posibilidad de usar una pareja de intrusos por primo en la limpieza no cambia la lista activa ni las aristas de primos altos.

**Extremo.** Si $\kappa=1/2$ el margen fijo de (3) desaparece. El argumento requiere pérdidas menores que un margen **fijo** y, tal como está, no llega a esa igualdad. Para $\kappa>1/2$ hacen falta limpiezas que cuenten más de dos posiciones por primo en una familia de tamaño comparable con $Q$, u otra construcción de la reserva o de los intrusos. Este comentario se refiere al esquema de (1) y (2).

## 7. Control reproducible y procedencia

Base científica `2b6bfa0507ed06b427f810dd6dfb25dba9b5da6e`, estado 3, prioridad 1, catálogo 5. Rama de trabajo sobre `a78fa663ac38ba1d94ce30b3110bf8aeced0dc17`. Se reutilizan las ventanas y la construcción combinatoria de B-147, la estimación de Fourier del §2 de C-13 y el método de regularización por copias de C-15. Respecto a estos antecedentes cambian las dos proyecciones de (4), la aplicación de (6) con una sola forma prima y la protección simultánea por (7).

En esta carpeta se ejecutaron `python3 -O -B verificar.py` y su variante `--self-test`. El [control](verificar.py) usa fracciones exactas para los márgenes de cuatro parámetros, verifica 984 fibras locales y examina seis grafos finitos con lisos de nivel 7. En cada uno comprueba las colisiones laterales por enumeración de todas las posiciones de reserva, los codegrados y una selección disjunta. Usa la reserva sin el margen asintótico en los extremos y no pretende realizar los ciclos de B-147. Salida normal con código cero, con 181, 195, 296, 385, 544 y 716 aristas permitidas respectivamente. La prueba negativa devuelve código 10 porque en $J=[-99,100]$ la clase de $-98$ con paso 53 contiene $-45$ y también $61=-98+3\cdot53$, un punto que debe protegerse. El recibo pasó el control estricto.

El ensayo discrimina el error de proteger solo los dos vecinos inmediatos de una pareja. Los resultados asintóticos requieren por separado las estimaciones y el teorema de coloración, y el argumento aún necesita lectura independiente.
