# Mezcla en las fibras de una tabla latina

27 de diciembre de 2026. Esta nota trata una situación que puede tener simultáneamente energía escasa de las permutaciones de color y un operador global de pares con norma grande. La tabla base y las permutaciones interiores no tienen por qué proceder de grupos.

## 1. Definiciones y resultado

Particione las filas en $q$ fibras $X_r$ y las columnas en $q$ fibras $Y_u$, de tamaño $p$ cada una. Escriba $n=pq$. En el cociente, para cada símbolo $t\in[q]$ se tiene una permutación $L_t$ de $[q]$. Las $q$ permutaciones forman una tabla latina, es decir, dado $r,u$ existe un único $t$ con $u=L_t r$. Pedimos que, para cada $\alpha>0$, haya $c(\alpha)>0$ independiente del tamaño del cociente tal que para toda $B\subseteq[q]^2$ con densidad al menos $\alpha$,

$$
 \mathbb E_{r,s,t}
 1_B(r,L_t r) 1_B(s,L_t s)
 1_B(r,L_t s) 1_B(s,L_t r)\ge c(\alpha).
 \tag{1}
$$

En particular, sirve un cociente de traslaciones en grupos abelianos por [Solymosi, teorema 6](https://arxiv.org/abs/1309.0133).

Hay $k$ colores $(t,b)$ por símbolo, con $k\le Cp$ y $C\ge1$ fijo. Cada uno se da mediante biyecciones

$$
 \pi_{t,b,r}:X_r\to Y_{L_t r}.
$$

Las celdas que se ocupan con ese color se eligen dentro de esos gráficos y se exige una sola etiqueta por celda. Se permiten colisiones entre distintas permutaciones en las posiciones no seleccionadas para una de ellas.

Escribamos $P(A)=\{(a,b)\in A^2:a\ne b\}$. Para $r\ne s$, $u=L_t r$, $w=L_t s$, definamos el operador de $L^2(P(X_s)\times P(Y_u))$ a $L^2(P(X_r)\times P(Y_w))$ dado por

$$
 (T_{rst}F)(U,V)=
 \mathbb E_{b\in[k]} F(\pi_{t,b,s}^{-1}V,\pi_{t,b,r}U).
$$

Cada biyección se aplica en ambas coordenadas de su parámetro y se usa medida de probabilidad uniforme. Denotaremos por $J$ el operador que devuelve la media de la función en el espacio de origen como una constante en el espacio de llegada.

**Teorema.** Sean $q,p\to\infty$. Si se cumple (1) y

$$\mathbb E_{r\ne s,t}\|T_{rst}-J\|_{2\to2}=o(1),\tag{2}$$

toda selección de al menos $d n^2$ celdas con $d>0$ fijo contiene $\Omega(n^3)$ rectángulos distintos con un color repetido en diagonal. Las constantes dependen sólo de $C,d$ y de la función $c$ de (1).

## 2. Por qué se excluyen las diagonales

En los espacios completos de pares, una biyección siempre conserva la igualdad de las dos coordenadas. Por eso en (2) se trabaja en los espacios de pares ordenados de coordenadas distintas. Equivalentemente, en las cuentas con variables independientes descartamos primero los pares coincidentes, con coste $O(1/p)$ para integrandos de valor absoluto a lo sumo uno. No se afirma que la norma se reduzca en los subespacios de pares coincidentes.

## 3. Prueba

Sea $A$ la matriz de ocupaciones y, para $u=L_t r$, sea $a_{r,b}(x)$ el indicador de que $(x,\pi_{t,b,r}x)$ tiene color $(t,b)$, suprimiendo $t$ cuando está fijado. Dados $r\ne s$ y $t$, la cantidad que se cuenta es

$$
 \Lambda_{rst}=\mathbb E_{b,x\in X_r,x'\in X_s}
 a_{r,b}(x) a_{s,b}(x')
 A(x,\pi_{t,b,s}x') A(x',\pi_{t,b,r}x).
$$

Hay exactamente $kp^2$ elecciones por triple de fibras y símbolo. Además $k/p\ge d$ pues una clase cromática tiene a lo sumo $n$ aristas. Bastará una cota positiva para el promedio de $\Lambda_{rst}$ sobre $r\ne s,t$.

Escribamos $\lambda_{rst}=\|T_{rst}-J\|$. Repitiendo el cambio de variables de (4) en [mezcla.md](mezcla.md), el promedio análogo al anterior con $A$ sustituida por dos matrices $B,D$ de valor absoluto a lo sumo uno en los dos cruces, y con pesos diagonales arbitrarios de valor absoluto a lo sumo uno, tiene valor absoluto a lo sumo

$$
 (4\|B\|_\square+\lambda_{rst}+O(1/p))^{1/4}.
 \tag{3}
$$

En efecto, tras Cauchy–Schwarz y el descarte de los dos sucesos de coincidencia, se obtiene el producto escalar de la función de cuatro entradas de $B$ con $T_{rst}$ aplicado a la correspondiente de $D$. La media del primer factor es la cuarta potencia de su norma de caja más $O(1/p)$. Se puede permutar el papel de los dos cruces usando el adjunto. Por la misma prueba de los dos momentos de (5) en dicha nota se tiene, para $I\subseteq X_r$, $K\subseteq Y_u$,

$$
 \mathbb E_b |\mathbb E_{x\in X_r}1_I(x)1_K(\pi_{t,b,r}x)-(|I|/p)(|K|/p)|
 \le (3\lambda_{rst}+O(1/p))^{1/2},
 \tag{4}
$$

y lo mismo en la otra fibra.

Para cada $r,u$ con $u=L_t r$ elija $H_{ru}$, promedio de $A$ en un producto de particiones de $X_r,Y_u$ con error en norma de corte a lo sumo $\eta$ y a lo sumo $K(\eta)$ partes por lado. Elija después un promedio por bloques $D_{ru}(x,y,b)$ de $a_{r,b}(x)$ bajo la distribución $x,b$ uniformes e independientes, $y=\pi_{t,b,r}x$. Las particiones refinan las de $H_{ru}$ y satisfacen

$$
 \left|\mathbb E_{x,b}
 (a_{r,b}(x)-D_{ru}(x,\pi_{t,b,r}x,b))
 1_I(x)1_K(\pi_{t,b,r}x)1_W(b)\right|\le\tau
 \tag{5}
$$

para cualquier selección $I,K,W$. Ambas aproximaciones se obtienen refinando por un rectángulo testigo cada vez, hasta que el incremento de energía ya no sea posible. Hay $O_{\eta,\tau}(1)$ partes por factor en la segunda aproximación.

Por (3), cambiar las dos matrices cruzadas por $H_{rw},H_{su}$ cuesta en total a lo sumo $2(4\eta+\lambda_{rst}+O(1/p))^{1/4}$. Expandir los dos promedios en sus rectángulos cuesta a lo sumo $K(\eta)^4$ sumandos. En cada sumando sustituimos los pesos diagonales por $D_{ru},D_{sw}$ con coste de a lo sumo $2\tau$ en virtud de (5). En efecto, en el primer reemplazo, tras integrar en $x'$ el otro peso se vuelve una función de $[0,1]$ de $b$, a la que se aplica (5) por niveles. Lo mismo al intercambiar los dos índices.

Finalmente, expandiendo las cuatro funciones por bloques e introduciendo (4) en cada sumando, se pueden sustituir las columnas $\pi_{t,b,r}x,\pi_{t,b,s}x'$ por columnas independientes uniformes $y\in Y_u,y'\in Y_w$, también independientes de $x,x',b$. El coste es $O_{\eta,\tau}(1)(3\lambda_{rst}+O(1/p))^{1/2}$. La aproximación obtenida es

$$
 \mathbb E_{x,x',y,y',b}
 D_{ru}(x,y,b)D_{sw}(x',y',b)
 H_{rw}(x,y')H_{su}(x',y).
 \tag{6}
$$

Por (2) el coste medio total es a lo sumo $2(4\eta)^{1/4}+2K(\eta)^4\tau+o_{\eta,\tau}(1)$.

Elija ahora, independientemente, un representante uniforme $x_r$ por cada fibra de filas, $y_u$ por cada fibra de columnas y $b_t$ por cada símbolo. Marque $(r,u)$ con probabilidad

$$
 1_{H_{ru}(x_r,y_u)\ge d/4}\ D_{ru}(x_r,y_u,b_t)
$$

mediante monedas condicionalmente independientes. La densidad esperada de marcas es al menos $3d/(4C)-o_{\eta,\tau}(1)$. En efecto, con la distribución ligada por $y=\pi_{t,b,r}x$ la media de $D_{ru}$ en cualquier bloque de $H_{ru}$ es la de $a_{r,b}(x)$ por construcción. Al promediar en las fibras la masa de los colores seleccionados es $dp/k$ o más y la pérdida de bloques con $H<d/4$ es a lo sumo $dp/(4k)$. Esto usa que una celda tiene un único color. Al pasar a la distribución independiente se incurre sólo en $o_{\eta,\tau}(1)$ por (4) y (2).

Por (1), con probabilidad al menos $d/(4C)$, para parámetros suficientemente grandes, hay una proporción al menos $c(d/(4C))$ de cuadrados marcados. Descontar los casos $r=s$ resta a lo sumo $1/q$. Para $r\ne s$ el valor de (6) es al menos $(d/4)^2$ veces la probabilidad de que el cuadrado esté marcado. En efecto, los factores cruzados están por encima del umbral cuando las cuatro celdas se aceptan y los dos $D$ son cotas superiores de las probabilidades diagonales condicionales. Las dos filas y las dos columnas son distintas en el cociente y la diagonal usa el mismo $b_t$. Esta comparación no exige que los símbolos cruzados sean distintos.

Así el promedio de (6) es positivo de manera uniforme. Eligiendo primero $\eta$ suficientemente pequeño y después $\tau$ suficientemente pequeño se absorben los costes de aproximación. Como $kp^2q^3\ge d n^3$ y cada rectángulo se cuenta a lo sumo cuatro veces, se obtiene el resultado.

## 4. Aplicación a la construcción aleatoria

En [barrera.md](barrera.md) se tiene $q=p$, $L_t r=t+r$ y $k=\lfloor p/4\rfloor$. Para $r\ne s,t$ fijos los $k$ operadores de cada $b$ se forman con dos permutaciones uniformes independientes de las fibras. Su esperanza en pares de coordenadas distintas es $J$, por la transitividad doble del grupo simétrico. Sus partes centradas tienen norma a lo sumo dos y son independientes en $b$.

La desigualdad matricial de Bernstein, aplicada por dilatación autoadjunta a dimensión a lo sumo $2p^4$ y varianza acotada por $4k$, da que la norma del promedio centrado es $O(\sqrt{\log p/k})$ con probabilidad al menos $1-p^{-5}$, tomando una constante absoluta grande. Una unión sobre los a lo sumo $p^3$ triples de índices da (2) con probabilidad tendiendo a uno. La construcción descrita allí cae por tanto dentro del teorema de esta nota, aunque sus operadores globales tengan vectores de gran correlación.

La presencia de fibras de densidad positiva no se ha deducido de las hipótesis de 810. El criterio se aplica cuando se conoce el cociente y se verifica (2). En particular, el argumento no descarta que un posible contraejemplo carezca de cocientes de este tipo.
