# Acoplamiento de todas las posiciones de un torneo

28-XII-2026. Argumento de investigación sobre Erdős 810. Extiende la [selección de rectángulos](../obstruccion/giros_equilibrados.md) de Obstrucción y el [recuento de torneos](patrones_orientados.md). El objetivo es obtener permutaciones de las marcas con una ley de composición y una asimetría estricta entre sus dos sentidos. La consecuencia para grupos se enuncia al final. No se ha deducido la imposibilidad de densidad positiva.

## 1. Enunciado

Sean $t\ge 2$, $k\ge 1$ enteros fijos, $C\ge1$ fijo y $0<\epsilon<1$. Sean $A\subset X\times Y$ las marcas de una tabla propia sobre partes de tamaño $n$, $H$ sus huecos y $T$ la coloración de $A$ con a lo sumo $Cn$ colores. Todo rectángulo completo es arcoíris. Se admiten tipos arbitrarios $\chi:A\to[k]$.

En $[t]$ se fija un torneo $D$ y se prescribe una función arbitraria
$$
      \phi:[t]^2\longrightarrow[t],\qquad \phi(a,a)=a.
$$

Una copia es una lista ordenada de $t$ marcas distintas $e_a=(x_a,y_a)$ de un mismo color y de un mismo tipo, tal que
$$
 h_{ab}=(x_a,y_b)\in A\quad\text{si }a\to b\text{ en }D .
$$
En tal caso $h_{ba}\in H$ por la condición arcoíris. Las $t^2$ posiciones de una copia son distintas por propiedad de emparejamiento.

**Proposición.** Para $n$ suficientemente grande existe una partición $A=\bigcup A_j$, $H=\bigcup H_j$ con $t$ clases de marcas y $t$ de huecos, permitiendo clases vacías, y una familia de al menos $(|A|-\epsilon n^2)/t$ copias tales que

* la posición $h_{ab}$ de cada copia pertenece a la clase $\phi(a,b)$ correspondiente a su estado de marca o hueco,
* para cada $(a,b)$ fijo, las posiciones $h_{ab}$ de las copias son todas diferentes.

Se pueden tomar las clases de tamaños $|A|/t+o(n^2)$ y $|H|/t+o(n^2)$, respectivamente. Se puede prohibir de antemano cualquier colección de hasta $\gamma n^3$ parejas ordenadas de marcas del mismo color para que no se usen juntas en la diagonal de una copia. Aquí $\gamma>0$ depende sólo de $t,k,C,\epsilon$.

En particular las diagonales son disjuntas y cubren $A$ salvo a lo sumo $\epsilon n^2$ marcas. Cada posición marcada del torneo recorre la clase prescrita salvo a lo sumo $\epsilon n^2/t+o(n^2)$ marcas. Se permite que dos posiciones diferentes del torneo y de copias diferentes sean la misma casilla. Las clases pueden obtenerse asignando a cada casilla independientemente un índice uniforme en $[t]$, con probabilidad de éxito tendiendo a uno para cada elección previa de los demás datos.

## 2. Un promedio sobre emparejamientos

Se emplean parámetros $\tau,\nu,\rho,\kappa,\sigma>0$ fijos que se elegirán en ese orden salvo por las precisiones indicadas abajo. Los errores se miden en unidades de $n^2$. Dada una partición $\mathcal P$ de las filas en $K$ clases $S$, sea $F_{\mathcal P}$ el promedio de $F$ en las clases de filas para cada columna por separado. Ponemos $d_{Sy}=|S|^{-1}\sum_{x\in S}A(x,y)$, empleando también $A$ para su indicadora. Partimos $[\tau,1]$ en $L$ intervalos con extremo inferior $\beta$ y extremo superior a lo sumo $(1+\nu)\beta$.

Agrupamos las marcas de cada color por clase $S$ de su fila, intervalo de $d_{Sy}$ y tipo. Omitimos las de densidad inferior a $\tau$ y los grupos $G$ de tamaño $s=s_G<\rho|S|$. La pérdida es a lo sumo $(\tau+CLk\rho)n^2$. Para $e=(x_e,y_e)$ y $f=(x_f,y_f)$ marcas de $G$, escribimos $h(e,f)=(x_e,y_f)$. Usamos
$$
   \Delta_G(F)=s^{-2}\max_{U,V\subset G}
    \left|\sum_{e\in U,\ f\in V}(F-F_{\mathcal P})(h(e,f))\right|.
$$

Para cualquier lista de $t^2+1$ funciones $F:X\times Y\to[0,1]$ se puede tomar $\mathcal P$ con $K\le K_0(C,t,k,\tau,\nu,\rho,\kappa)$ de modo que simultáneamente
$$
                          \sum_G s\Delta_G(F)\le\kappa n^2.         \tag{1}
$$

Detallamos la adaptación del lema de energía de [giros equilibrados](../obstruccion/giros_equilibrados.md). Si falla (1), para una de las funciones sumamos los rectángulos testigos de cada $G$ con el signo de su discrepancia y peso $1/s$. Esto da una matriz $W=\sum_i W_i$ agrupada por color $i$ tal que $\langle F-F_{\mathcal P},W\rangle>\kappa n^2$, donde el producto no se normaliza. Para cada $i$ los rectángulos tienen filas y columnas disjuntas, luego $\|W_i\|_F\le\sqrt{KLk}$. Se tiene $\|W\|_\infty\le1/\rho$ pues en una casilla de fila en $S$ cada contribución usa una marca distinta de su columna dentro de $S$.

Mantenemos fijos los testigos de esta ronda. Mientras una partición $\mathcal Q$ que refina $\mathcal P$ cumpla $\|F_{\mathcal Q}-F_{\mathcal P}\|_F\le\kappa\rho n/2$, algún color $i$ cumple $|\langle F-F_{\mathcal Q}, W_i\rangle|>\kappa n/(2C)$. Refinamos $\mathcal Q$ distinguiendo a qué rectángulo de $W_i$ pertenece la fila o si no pertenece a ninguno. Con el nuevo refinamiento las columnas de $W_i$ son constantes dentro de cada clase de filas. Por Cauchy y ortogonalidad el incremento de $\|F_{\mathcal Q}\|_F^2/n^2$ es al menos $\kappa^2/(4C^2 KLk)$. Este procedimiento supera en un número acotado de pasos el umbral inicial de la ronda. Reemplazamos $\mathcal P$ por la última $\mathcal Q$ y volvemos a formar los grupos. Como en cada ronda la suma de las energías de las funciones crece en al menos $(\kappa\rho/2)^2$ y está acotada por $t^2+1$, queda probado (1).

Omitimos ahora los grupos de clases $S$ con $|S|<\sigma n$. Se pierden a lo sumo $K_0\sigma n^2$ marcas más. Las cotas (1) siguen valiendo y $s\ge\rho\sigma n$. Para cada función no negativa de la lista,
$$
  \sum_G \frac{s}{\beta_G}\mathbb E_{e,f\in G} F(h(e,f))
         \le (1+\nu)\sum_{x,y}F(x,y)+\tau^{-1}\kappa n^2 .       \tag{2}
$$
La media usa dos elecciones independientes. Al pasar a $F_{\mathcal P}$ el error es el de (1) con el factor $1/\tau$. Dentro de una clase $S$ y una columna $y$ hay a lo sumo $d_{Sy}|S|$ segundas marcas posibles, cada una de peso $1/\beta_G\le (1+\nu)/d_{Sy}$. Se obtiene (2).

## 3. Masa fraccionaria por posición

Consideramos primero todas las copias sin la condición de clase $\phi$ y evitando las parejas prohibidas. Los vértices del hipergrafo son las parejas posición-casilla $((a,b),h)$, donde $h\in A$ si $a=b$ o $a\to b$, y $h\in H$ en caso contrario. Una copia da una hiperarista de tamaño $t^2$. No hay hiperaristas múltiples porque los $h_{aa}$ determinan la copia.

Sea $q=\binom t2$ y pongamos $D_0=\tau^{-q}(\rho\sigma)^{1-t}$. Damos capacidad uno a los vértices y $D_0 n^{1-t}$ a las hiperaristas. Afirmamos que la masa óptima de un emparejamiento fraccionario es al menos
$$
                              |A|-\epsilon n^2/8 .                 \tag{3}
$$
Obsérvese que la escala en (3) es $|A|$ y que cada posición $(a,b)$ es una parte separada, incluso en la diagonal.

Por dualidad basta acotar inferiormente
$$
    B+D_0 n^{1-t}\sum_\omega \xi_\omega,
   \qquad B=\sum_{a,b}\sum_{h} g_{ab}(h),
$$
con pesos $g_{ab},\xi$ no negativos y $\sum_{a,b}g_{ab}(h_{ab})+\xi_\omega\ge1$ en cada copia $\omega$. Los pesos se pueden truncar a uno y extender por cero fuera de la correspondiente parte. Suponemos $B\le |A|$. Usamos (1) con $A$ y todas las funciones $g_{ab}$.

En cada grupo consideramos $t$ elecciones independientes $e_a$ y el producto
$$
          Z=\prod_{a\to b} A(h(e_a,e_b)).
$$
Para estimar su media sustituimos una a una las aristas por $\beta=\beta_G$. El error por arista en la media es a lo sumo $\Delta_G(A)+\nu$, pues al fijar las demás variables los factores restantes se separan en una función de cada extremo y se usa (1) dentro de ese grupo, con $|A_{\mathcal P}-\beta|\le\nu$. La extensión del máximo sobre subconjuntos a funciones con valores en $[0,1]$ resulta de integrar sus indicadores de nivel. La ausencia de aristas opuestas del torneo es importante en este paso.

Sumamos las medias de $Z$ con peso $s\beta^{-q}$ por grupo. En cada lista de $t$ marcas distintas que cumpla $Z=1$ se obtiene una copia, salvo las parejas prohibidas. Las coincidencias de dos de las $t$ elecciones cuestan en total $O_{t,\tau,\rho,\sigma}(n)$, pues la probabilidad en cada grupo es $O_t(1/s)$ y hay $O(n)$ grupos. Las parejas prohibidas cuestan a lo sumo $t(t-1)\tau^{-q}\gamma n^2/(\rho\sigma)$, porque una pareja está en un solo grupo y su masa, para dos índices prescritos, es $\beta^{-q}/s$. La masa total de las copias restantes es al menos
$$
 |A|-\big(\tau+CLk\rho+K_0\sigma+
  q\tau^{-q}(\kappa+\nu)+t(t-1)\tau^{-q}\gamma/(\rho\sigma)\big)n^2-O(n).
                                                                    \tag{4}
$$
Cada copia recibe peso $s^{1-t}\beta^{-q}\le D_0 n^{1-t}$.

Aplicamos a esta masa las desigualdades duales. La contribución del término $\xi$ queda acotada por su coste. Para $g_{aa}$ mayoramos por la suma sobre todas las listas ponderadas por $Z$, incluidas repeticiones. La misma sustitución de aristas, ahora con un factor adicional en un vértice, da a lo sumo
$$
        \sum_h g_{aa}(h)+q\tau^{-q}(\kappa+\nu)n^2.
$$
Para $g_{ab}$ con $a\ne b$ suprimimos el factor de $Z$ entre esos dos índices, lo que sólo puede aumentar la suma. En este paso es válido tratar $g_{ab}$ en huecos igual que en marcas. Sustituimos los otros $q-1$ factores por $\beta$ como antes. La función $g_{ab}$ no frena ninguna de estas sustituciones porque nunca depende a la vez de los dos extremos de una arista restante. El resultado se acota por (2) aplicado a $g_{ab}$, con un error adicional de a lo sumo $q\tau^{-q}(\kappa+\nu)n^2$.

En total, (4) está acotada por
$$
 (1+\nu)B+t^2\big(\tau^{-1}\kappa+q\tau^{-q}(\kappa+\nu)\big)n^2
                         +D_0 n^{1-t}\sum_\omega \xi_\omega .
$$
Se toma primero $\tau$ suficientemente pequeño, después $\nu$ y $\kappa$ suficientemente pequeños en función de $\tau$ y $t$, luego $\rho$ según $C,L,k$, después $\sigma$ según $K_0$, después $\gamma$ según $\tau,\rho,\sigma,t$, y por último $n$ grande, de modo que la suma de pérdidas sea a lo sumo $\epsilon n^2/8$. Esto demuestra (3).

## 4. Reparto de las casillas y redondeo

Para dos casillas distintas $h,h'$ fijadas hay a lo sumo $O_{C,t}(n^{t-2})$ copias que contengan a ambas, sin exigir que sus posiciones sean diagonales. En efecto fijemos esas dos posiciones en $[t]^2$. Si entre sus índices intervienen al menos tres de los $t$ índices, elegido el color común queda determinada cada marca con algún extremo conocido, por lo que hay a lo sumo $Cn\cdot n^{t-3}$ copias si $t\ge3$. Si intervienen sólo dos índices, o se conoce alguna marca diagonal o se conocen las posiciones transpuestas y por ello también una diagonal. El color queda determinado y restan a lo sumo $n^{t-2}$ posibilidades.

Fijemos una asignación fraccionaria $w_\omega$ de masa al menos (3) y sea $d=t^2$. Damos a cada casilla un índice uniforme e independiente en $[t]$. Conservamos cada copia que en todas sus posiciones cumple el índice prescrito por $\phi$, y multiplicamos su peso por $t^{d-1}$. La masa esperada es $\sum w_\omega/t$.

Condicionado a que una casilla $h$ tenga el índice apropiado para la posición $(a,b)$, la carga esperada de ese vértice es la original, a lo sumo uno. La varianza condicional es $O(1/n)$. En efecto dos copias que no tienen otra casilla en común tienen sucesos de conservación independientes bajo ese condicionamiento. Para una copia dada las que contienen además alguna de sus restantes $d-1$ casillas tienen peso original total $O(n^{t-2})D_0n^{1-t}=O(1/n)$. La suma de los pesos de las primeras copias es a lo sumo uno y el multiplicador es fijo. Si $h$ no tiene el índice apropiado la carga es cero.

Por Cauchy, en esperanza el total sobre todos los vértices de las desviaciones absolutas respecto de esas medias condicionales es $O(n^{3/2})$. Por ello la suma de los excesos sobre uno es $o(n^2)$ con probabilidad tendiente a uno. También la masa total es $\sum w_\omega/t+o(n^2)$ con esa probabilidad. En efecto basta sumar cargas en una parte fija, y las medias condicionales dentro de la parte son independientes y acotadas por uno. Se tienen a la vez los tamaños pedidos de las clases. Eliminando sucesivamente el exceso de carga en cada vértice obtenemos un emparejamiento fraccionario $w'$ de masa al menos $(|A|-\epsilon n^2/4)/t$ y peso en cada copia a lo sumo $D_1n^{1-t}$ con $D_1=t^{d-1}D_0$.

Sea $m=n^{t-1}/D_1$. Retenemos ahora independientemente las hiperaristas con probabilidades $m w'_\omega$. Por Chernoff y una unión sobre los $O(n^2)$ vértices, si $|A|>\epsilon n^2$ hay una realización con al menos $m(|A|-\epsilon n^2/2)/t$ hiperaristas y grado máximo a lo sumo $\Delta=\lceil m+m^{2/3}\rceil$. En el otro caso basta una familia vacía. El codegrado es $O(n^{t-2})=o(\Delta)$ por la cuenta anterior, y es cero para dos vértices de partes distintas que empleen la misma casilla.

Como en [giros equilibrados](../obstruccion/giros_equilibrados.md), regularizamos antes de aplicar el teorema de Pippenger y Spencer. Tomamos un primo $p>\max(d,\Delta)$ y $dp$ copias del hipergrafo indexadas por $(j,z)$ con $0\le j<d$, $z\in\mathbb F_p$. Para cada vértice original de déficit $l$ hasta $\Delta$ elegimos $l$ pendientes diferentes. Por cada una de esas pendientes $b$ y cada $a\in\mathbb F_p$ añadimos la hiperarista de las copias de dicho vértice con índices $(j,a+bj)$. Cada copia adquiere el grado adicional pedido y los codegrados entre copias distintas son a lo sumo uno, por interpolación. Se cumplen así las hipótesis del [teorema sobre índice cromático de hipergrafos de Pippenger y Spencer](https://doi.org/10.1016/0097-3165(89)90074-5). Se obtienen a lo sumo $(1+o(1))\Delta$ emparejamientos. Al restringir al hipergrafo inicial, uno de ellos tiene al menos $(|A|-\epsilon n^2)/t$ hiperaristas por promedio. Esto demuestra la proposición.

## 5. Una ley de composición y sus límites

Tomemos $\phi(a,b)=a$. Identificamos $[t]$ con cualquier grupo finito $G$ de orden $t$ y tomamos $S\subset G$ con $S\cap S^{-1}=\varnothing$. Orientamos $a\to ga$ para todos los $g\in S$ y $a\in G$, completando las aristas restantes de modo arbitrario. No hay colisiones de sentidos por la condición sobre $S$.

Definimos una acción $U_g$ sobre $A$. En cada lista de diagonales envía $e_a$ a $e_{ga}$ y en el resto fija todas las marcas. Preserva los colores y los tipos y es libre salvo en a lo sumo $\epsilon n^2$ marcas. Sean $r(e)$ y $c(e)$ la fila y columna de $e$. Para cada $g\in S$ fijo se tiene lo siguiente.

* El mapa $e\mapsto (r(e),c(U_g e))$ de las diagonales seleccionadas toma valores en $A$. Es inyectivo. Entre copias con el mismo $a$ se usa el balance de la posición $(a,ga)$ y para valores distintos de $a$ se usan clases de casillas distintas.
* El mapa $e\mapsto (r(e),c(U_{g^{-1}}e))$ de esas diagonales toma valores en $H$ y es igualmente inyectivo.

En particular, hay permutaciones $R_g$ que conservan las filas de las marcas y $C_g$ que conservan sus columnas tales que
$$
      U_g e=C_g R_g e
$$
en todas las diagonales seleccionadas. Basta extender el primer mapa a una permutación en cada fila y extender el mapa que lleva $(r(e),c(U_g e))$ a $U_g e$ en cada columna. Por el segundo punto ninguna factorización de $U_{g^{-1}}$ en ese mismo orden puede acertar en una sola diagonal seleccionada. No se afirma que $R_g,C_g$ satisfagan las leyes grupales por separado.

Para $G=\mathbb Z/(2b+1)\mathbb Z$ y $S=\{1,\ldots,b\}$ se obtiene una única permutación $U$ que conserva los colores. Es producto de ciclos de longitud $2b+1$ salvo en el resto. Para cada $1\le j\le b$ valen las dos afirmaciones anteriores con $U^j$ en el primer punto y $U^{-j}$ en el segundo. La versión con un torneo no necesariamente de Cayley da los mismos hechos para cualquier permutación $\pi$ de los índices tal que $a\to\pi a$ para cada $a$.

Las clases de la partición de casillas también permiten repartir las imágenes por otras reglas. Por ejemplo, si $\phi(a,b)=1$ para todos los arcos, cada posición correspondiente a un arco es una biyección entre el conjunto de copias y un subconjunto de $A_1$ con déficit de a lo sumo $\epsilon n^2/t+o(n^2)$. Es una condición simultánea para todos los arcos del torneo. Las imágenes de los arcos inversos se pueden repartir de manera independiente mediante $\phi$.

Estas conclusiones heredan la posibilidad de prohibir pares. En particular, por la [cota de prismas](../orquestador/prismas.md), para otro etiquetado de las marcas con suma de cuadrados de tamaños de clase $O(n^3)$ se pueden prohibir listas de etiquetas del arco positivo dependiendo del hueco inverso, siempre que la suma de las longitudes de lista sea $O(n^2)$. Una restricción así sobre cualquiera de los $\binom t2$ arcos sólo cuesta $o(n^3)$ pares prohibidos en total.

**Límite.** Incluso con las leyes de composición no se dispone de una contradicción. El hecho de que $U^j$ se pueda escribir casi siempre como producto de dos tipos de permutaciones para $1\le j\le b$ no implica que se pueda hacer para $U^{-1}$. Para aplicar el resultado con una cantidad de índices que crezca habría que controlar la pérdida en el lema de energía y en el redondeo o aprovechar sólo un número fijo de aplicaciones. Los parámetros anteriores permiten hacer crecer $b$ arbitrariamente despacio.
