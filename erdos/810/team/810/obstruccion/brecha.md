# La expansión de un paso en la formulación por conmutadores

27 de diciembre de 2026. Argumento de reducción para el caso general de 810. Complementa [primitivas.md](primitivas.md) con una ampliación distinta. No se presupone que existan ejemplos densos. Si existen, esta prueba los transforma en otros con expansión en potencias cartesianas de longitud casi lineal. El coste en densidad impide concluir la respuesta con una desigualdad cualitativa de expansión.

## 1. Enunciado

Partimos de una tabla propia con $r$ filas, $n$ columnas y $m$ colores, sin rectángulos completos con diagonal repetida. Suponemos $cn\le r\le Cn$, $m\le Cn$ y al menos $dn$ entradas por fila, donde $c,d>0$ y $C\ge1$ no dependen de $n$. Una sucesión positiva para 810 da estas hipótesis tras el recorte habitual. A su vez, [la reducción del principal](../../../notes/commutators.md) convierte una familia de permutaciones con las densidades pedidas en tablas de este tipo.

Fijemos $0<\alpha,\epsilon\le1$. Existe una ampliación con $M=O_{C,\epsilon,\alpha}(n)$ puntos $W$, un conjunto $S$ de tamaño $\Omega_{d,\epsilon,\alpha}(n)$ y $r$ permutaciones $h_i$ de $W$ con las propiedades siguientes.

* Para $i\ne j$ se tiene $h_i h_j S\cap h_j h_i S=\varnothing$, y $h_i,h_j$ generan todo $\operatorname{Sym}(W)$.
* Dados $0\le k,l\le n/(\log n)^2$ enteros, sea $W_{\ne}^k$ el espacio de tuplas ordenadas de puntos distintos. Se toma medida uniforme sobre $W_{\ne}^k\times W_{\ne}^l$, con un solo punto para un bloque de longitud cero. Para $I\subseteq [r]$, $|I|\ge\alpha r$, ponemos
$$
 (P_{I,k,l}f)(x,y)=\mathbb E_{i\in I} f(h_i x,h_i^{-1}y),
 \qquad J f=\mathbb E f .
$$
Entonces, para $n$ suficientemente grande en función de los parámetros fijos,
$$
 \sup_{|I|\ge\alpha r}\|P_{I,k,l}-J\|_{2\to2}\le
 \epsilon.
 \tag{1}
$$
Una única ampliación vale para todas esas longitudes $k,l$.
* Además, en el sentido de (5) abajo, una sola elección de la ampliación da las mismas estimaciones para toda proporción fija positiva de los índices, con un error que tiende a cero para vectores uniformemente acotados.

La mezcla puede imponerse en un solo paso y en ambos sentidos simultáneos. Por tanto tampoco basta una brecha singular estrictamente positiva en estas acciones para negar la existencia de ejemplos en (1) de la [nota de conmutadores](../../../notes/commutators.md). Una comparación **cuantitativa** con la densidad puede dar información distinta.

## 2. Recorte y cadenas

Sea $\theta=\epsilon^2/16$. Elegimos en cada fila, de forma independiente y uniforme sin reemplazo, $s=\lfloor d\alpha\theta n/8\rfloor$ de sus entradas. Llamamos $B_i$ a las columnas retenidas y $L_i(y)$ al color retenido en $y\in B_i$.

Usamos conjuntos disjuntos $S,Y,Z,D$ de tamaños $s,n,m,Ln$, donde $L=\lceil8/(\alpha\theta)\rceil$ y $D$ consta de puntos $(y,b)$ con $y\in Y$ y $1\le b\le L$. Sea $Q$ primo entre $s+n+m+Ln+2r$ y el doble de esa cantidad, y $M=Q+2$. Completamos a un conjunto $W$ de ese tamaño con puntos nuevos y reservamos en ellos $r$ parejas disjuntas $p_i,q_i$.

Para cada $i$ prescribimos una inyección desde $S\sqcup Y$ a $W$ por las reglas
$$
 h_i(S)=B_i\quad\text{mediante una biyección cualquiera},\qquad
 h_i(y)=
 \begin{cases}
 L_i(y) & y\in B_i,\\
 (y,b_{iy}) & y\in Y\setminus B_i.
 \end{cases}
$$
Los $b_{iy}$ son uniformes independientes entre $1$ y $L$, sorteados independientemente del recorte. Fijada la parte prescrita llamamos $T_i$ a su imagen, $V_i=W\setminus T_i$ y $U=W\setminus(S\sqcup Y)$. Tenemos $|T_i|=s+n\le\theta M$ y $|U|=|V_i|$.

Para $i\ne j$, si $h_i(B_j)$ y $h_j(B_i)$ comparten un punto de $Z$, en las columnas comunes de ambas filas hay una repetición prohibida. Si comparten un punto $(y,b)$, entonces $y$ tendría que pertenecer a la vez a $B_i\setminus B_j$ y a $B_j\setminus B_i$. Así se obtiene la condición de los dos productos. La prueba no exige completar con entradas latinas en las celdas vacías.

Cada cadena prescrita va de $S$ a $Y$ y luego a $Z$, o de $Y$ a $D$. Los puntos restantes son cadenas unitarias. Excluimos $p_i,q_i$ y conectamos las cadenas restantes en orden cíclico uniforme independiente para cada $i$. Cerramos con la transposición $(p_i\ q_i)$. Como en la sección 2 de [primitivas.md](primitivas.md), cada par genera $\operatorname{Sym}(W)$. En la parte no prescrita hay un ciclo aleatorio de $|U|-2$ etiquetas de cadenas, con una identificación de las etiquetas con los finales y otra con los principios.

Para cada punto de $Y,Z,D$, la probabilidad de pertenecer a $T_i$ es a lo sumo $\alpha\theta/8$. Se usa aquí la inyectividad de los colores en cada fila. Por independencia entre filas y la cota de Chernoff, con probabilidad tendiendo a uno
$$
  |\{i:w\in T_i\}|\le\alpha\theta r
  \qquad(w\in W).
$$
En particular, podemos fijar elecciones con
$$
 \mathbb P_{i\in I}(w\in T_i)\le\theta
 \qquad (w\in W,\ |I|\ge\alpha r).
 \tag{2}
$$

## 3. Modelo medio

Manteniendo las flechas prescritas, en el modelo auxiliar completamos mediante una biyección uniforme $U\to V_i$ y usamos otra biyección independiente para el sentido opuesto. Sea $A_{i,k}$ el promedio del operador directo sobre $W_{\ne}^k$ y sea $B_{i,k,l}=A_{i,k}\otimes A_{i,l}^*$ el promedio auxiliar mixto. La concentración de las secciones 4 y 5 de [primitivas.md](primitivas.md) da para una elección de los ciclos
$$
 \sup_{|I|\ge\beta r}
 \left\| P_{I,k,l}-\mathbb E_{i\in I} B_{i,k,l}\right\|=o_{\beta}(1)
 \tag{3}
$$
uniformemente en $0\le k,l\le n/(\log n)^2$, para cada $\beta>0$ fijo. En efecto, aquella prueba sólo necesita que la parte libre tenga tamaño lineal, que sus finales y principios admitan las identificaciones indicadas con etiquetas de cadenas y que los pares reservados sean disjuntos. No usa en esa comparación que los conjuntos de llegada de las biyecciones libres sean iguales para índices diferentes. Las estimaciones de variación total por fila y por columna se hacen para cada $i$ por separado, con excepciones sólo en $p_i,q_i$. La prueba es uniforme en las partes prescritas ya fijadas.

Precisamos la dependencia en la longitud. Basta tratar $k=l=b=\lfloor n/(\log n)^2\rfloor$, pues los demás espacios se incluyen isométricamente como funciones que sólo usan los primeros lugares de cada bloque. Para esa longitud mejoramos dos pasos de la nota anterior.

**Comparación por Schur.** En los momentos primero y segundo del operador de tuplas, cada bloque directo o inverso tiene a lo sumo $2b$ coordenadas. Se permiten coincidencias entre las dos copias en el segundo momento. Comparamos el ciclo aleatorio de cadenas con una biyección uniforme en la que se usa la misma biyección en los dos sentidos, fijando todavía el par reservado. En una fila de la matriz de transición, especificar todos los valores de salida equivale, si son compatibles, a prescribir $t\le4b$ flechas distintas de la permutación de las cadenas, aunque alguna aparezca a la vez en una de las prescripciones directas y en una de las inversas. Si las flechas forman un ciclo, la probabilidad en el modelo cíclico es cero. En los demás casos, la razón de probabilidades es $m'/(m'-t)$ con $m'=|U|-2$, contrayendo los caminos. La suma de los excesos positivos de probabilidad es por tanto $O(b/m')$ sin descartar los casos en que coincidan prescripciones. Vale lo mismo para las columnas. Incluir en la biyección uniforme los puntos del par reservado cambia las probabilidades en distancia total $O(b/|U|)$ fuera de las filas o columnas que tocan el par. Estas excepciones cuestan $O(b/r)$ después de promediar en $i$, ya que los pares reservados son disjuntos. El criterio de Schur por sumas absolutas de filas y columnas controla así la norma del error del promedio.

Para pasar de la biyección uniforme común a las dos independientes usamos ahora ortogonalidad de Schur en vez de variación total. Identificando los conjuntos de origen y llegada por una biyección fija, hay que comparar
$$
 \mathbb E_{g}\,\rho(g)\otimes\sigma(g^{-1})
 \quad\text{con}\quad
 (\mathbb E_g\,\rho(g))\otimes(\mathbb E_g\,\sigma(g)),
$$
salvo factores unitarios fijos a izquierda y derecha. Aquí $g$ es uniforme en el simétrico de $|U|$ elementos y las dos representaciones permutan hasta $2b$ coordenadas cada una, tras reagrupar las copias del segundo momento. Ninguna contiene el signo pues $2b\le |U|-2$. En bloques irreducibles distintos el primer promedio es cero. En dos bloques del mismo tipo y dimensión $a$, identificados por una isometría, es el intercambio de factores dividido por $a$, por la fórmula de ortogonalidad. Los dos promedios coinciden sobre el trivial y el resto de dimensiones son al menos $\lfloor |U|/2\rfloor$, como en la sección 4.1 de la nota anterior. Así, la diferencia tiene norma $O(1/|U|)$ para cada $i$. Ello controla los dos momentos. En los productos de un solo factor aleatorio por el promedio auxiliar determinista se aplica el mismo argumento al factor aleatorio. Las dos comparaciones dan el análogo de (5) de [primitivas.md](primitivas.md) con error $O(b/|U|+b/r)=o(1)$.

**Concentración.** En la sección 4.3 de la nota anterior, la dimensión tras dilatación es a lo sumo $2M^{4b}$. En la traza de la potencia $2t$, las palabras sin índices aislados usan a lo sumo $t$ índices. Para $t\le r$ su número es a lo sumo $\binom rt t^{2t}\le (ert)^t$ completando a $t$ posibles índices y eligiendo luego cada letra. Tomando $t=\lceil 8b\log M\rceil$, la probabilidad de superar $(\log n)^{-1/4}$ en (6) de aquella nota se acota por
$$
 2M^{4b}\left(\frac{64et\sqrt{\log n}}{r}\right)^t=o(1),
$$
porque $t/r=O(1/\log n)$. El segundo momento auxiliar de la sección 4.1 sigue siendo $O(1/|U|)$, usando de nuevo que los estabilizadores contienen transposiciones. Se concluye (3) por la misma estimación entre vectores unitarios que allí.

Denotemos por $\Pi_{V_i,k}$ la proyección ortogonal obtenida promediando sobre las permutaciones de $V_i$ que fijan su complemento. Componiendo cualquier completación fija por la izquierda con estas permutaciones, se ve que
$$
   \|A_{i,k} f\|_2=\|\Pi_{V_i,k}f\|_2 .
$$

## 4. Proyecciones a invariantes con una cota independiente de la longitud

Se usará un argumento válido para cualquier representación unitaria $\rho$ de $\operatorname{Sym}(W)$ en dimensión finita. Escribamos $J_W$ para la proyección a invariantes y $\Pi_V$ para la proyección a invariantes de las permutaciones de $V\subseteq W$ que fijan el resto. Definamos
$$
 H_V=\sum_{\{u,v\}\subseteq V}(\operatorname{Id}-\rho((u\ v))).
$$
Cada sumando es semidefinido positivo. Se tiene $H_V\Pi_V=0$ y $H_V\le H_W$. El operador $H_W$ conmuta con toda la representación por ser la suma sobre todas las transposiciones y su núcleo son los invariantes, pues las transposiciones generan el simétrico. En particular $H_W$ conmuta con $\Pi_V$ y $H_V$. De aquí
$$
 H_V=(\operatorname{Id}-\Pi_V)H_V(\operatorname{Id}-\Pi_V)
 \le H_W(\operatorname{Id}-\Pi_V).
$$
Por (2), para cada par de puntos la probabilidad de que ambos estén en $V_i$ es al menos $1-2\theta$. Promediando se obtiene
$$
 (1-2\theta)H_W
 \le\mathbb E_{i\in I}H_{V_i}
 \le H_W(\operatorname{Id}-\mathbb E_{i\in I}\Pi_{V_i}).
$$
En el complemento de los invariantes podemos conjugar por la inversa de la raíz de $H_W$. Deducimos
$$
 \mathbb E_{i\in I}\|\Pi_{V_i}f\|_2^2
 \le \|J_W f\|_2^2+2\theta\|f-J_W f\|_2^2.
 \tag{4}
$$
Aplicamos esto a permutaciones de tuplas distintas. Los invariantes son las constantes por transitividad. Por la identidad de la sección 3, la media de $\|A_{i,k}f\|_2^2$ en media cero queda acotada por $2\theta\|f\|_2^2$ para todo $k$.

Para el operador mixto se descompone ortogonalmente en funciones de media cero en el primer bloque para cada valor del segundo y funciones constantes en el primero. Ambos espacios se preservan por todos los operadores. En el primero se aplican Jensen y las estimaciones anteriores en el primer bloque, usando que el segundo factor es una contracción. En el segundo se tiene el adjunto del promedio directo de longitud $l$, con la misma norma en media cero. Se omiten los espacios triviales si un bloque tiene longitud cero. La comparación (3) concluye (1).

## 5. Subfamilias de proporción arbitraria

Se pueden imponer a la vez, para cada $\beta>0$ fijo, las cotas
$$
 \sup_{|I|\ge\beta r} \|(P_{I,k,l}-J) f\|_2
 \le
 \epsilon\|f-Jf\|_2+o(1)\|f\|_\infty.
 \tag{5}
$$
Aquí los términos $o(1)$ son uniformes en $f$ y $0\le k,l\le n/(\log n)^2$ para $\beta$ fijo. Se explica la diferencia con (1) porque una subfamilia pequeña puede repetir una misma flecha desde una posición vacía a su copia, impidiendo una brecha de norma en vectores puntuales.

Para ello basta que (2) valga para $|I|\ge\beta r$ salvo en un número acotado de puntos según $\beta,\theta$. En efecto, fijado $H$ de $h$ puntos de uno de los conjuntos $Y,Z,D$ y fijada la fila $i$, tenemos
$$
 \mathbb E\exp(|H\cap T_i|)\le
 \exp((e-1)h\theta/8).
$$
Para $Y$ y $Z$ lo da el muestreo sin reemplazo, expandiendo $\prod_{w\in H}(1+(e-1)1_{w\in T_i})$ y usando que la probabilidad de incluir $t$ puntos dados es a lo sumo $(\theta/8)^t$. Para $D$ se usa el mismo desarrollo, ya que las elecciones de las copias son independientes para columnas distintas y mutuamente excluyentes para una sola columna. Por independencia de las filas y Markov, la probabilidad de que todos los puntos de $H$ pertenezcan a $T_i$ para más de la fracción $\theta$ de índices de un $I$ dado es a lo sumo $\exp(-h\theta |I|/2)$. Eligiendo $h>4/(\beta\theta)$ y uniendo sobre $2^r$ conjuntos $I$, tres tipos de puntos y a lo sumo $M^h$ opciones de $H$, la probabilidad tiende a cero. Quedan a lo sumo $3h$ excepciones. Por diagonalización se cubren todos los $\beta>0$ fijos, y se puede conservar (2) para el $\alpha$ declarado.

Sea $W'$ el complemento de los puntos excepcionales. En (4) restringimos la representación a $\operatorname{Sym}(W')$ y usamos la estimación $\|\Pi_{V_i} f\|_2\le\|\Pi_{V_i\cap W'}f\|_2$. Ahora el invariante $J_{W'} f$ es constante sobre todas las tuplas que evitan las excepciones. Si $J f=0$, entonces $\|J_{W'} f\|_2^2=O(kh/M)\|f\|_\infty^2$, pues las tuplas que tocan alguna excepción tienen probabilidad $O(kh/M)$ y el promedio fuera de ellas es $O(kh/M)\|f\|_\infty$. Esto da las estimaciones directas de las secciones 3 y 4 con error aditivo $o(1)\|f\|_\infty$ en la norma. Para el adjunto se usa que el promedio directo $A$ y su adjunto son contracciones en norma supremo. Si $Jf=0$ y la cota directa es $\|Ag\|_2\le\gamma\|g\|_2+o(1)\|g\|_\infty$ para $Jg=0$, entonces
$$
  \|A^* f\|_2^2
  \le \|A A^* f\|_2\|f\|_2
  \le \gamma\|A^* f\|_2\|f\|_2+o(1)\|f\|_\infty^2 .
$$
La misma cota para $A^*$ sigue resolviendo la desigualdad cuadrática. La descomposición ortogonal del caso mixto cambia las normas supremo a lo sumo en un factor dos para cada proyección. Aplicar (3) prueba (5).

## 6. Límite cuantitativo

Con $c,d,C,\alpha$ fijos y $\epsilon$ pequeño, esta implementación da $M=\Theta(n/\epsilon^2)$, $|S|/M=\Theta(\epsilon^4)$ y $r/M=\Theta(\epsilon^2)$ una vez que $n$ es grande. La capacidad de elegir $\epsilon$ pequeño con densidad positiva no equivale a hacer que la norma tienda a cero mientras la densidad permanece acotada inferiormente. Tampoco se deduce que la mezcla en tuplas de longitud casi lineal controle palabras que reutilizan un mismo índice de modo dependiente.
