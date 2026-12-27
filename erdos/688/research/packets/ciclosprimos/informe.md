# B-116 · Una pérdida creciente con todos los primos de la mitad superior

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Sea $P$ el conjunto de **todos** los primos de $(n/2,n]$ y $m=|P|$. Para $H\subseteq[1,n]\cap\mathbb Z$ llamamos $I(H)$ al máximo número de puntos de $H$ que se pueden cubrir eligiendo una sola clase por cada $p\in P$. Para cada primo se puede también repartir una unidad de masa entre sus clases, y llamamos $F(H)$ al máximo de $\sum_{x\in H}\min(1,d_x)$, donde $d_x$ es la suma de las masas incidentes en $x$.

**Teorema.** Para todo $n$ suficientemente grande existe un conjunto $H$ y un entero $g=g(n)$ tales que
$$
 \log g=(\log 2+o(1))\frac{\log n}{\log\log n},\qquad
 |H|=F(H)=m+4g,\qquad I(H)=m+3g . \tag{1}
$$
La pérdida no está acotada por ninguna potencia fija de $\log n$. Su tamaño en esta construcción sigue siendo $o(n/\log n)$. No se afirma que $H$ sea el conjunto de huecos de una selección de clases de los primos bajos del #688. El objetivo es aislar lo que ocurre al final del proceso, incluso conservando todos los primos grandes.

## 2. Un bloque que pierde exactamente un punto

Una clase de un primo de $P$ alcanza a lo sumo dos puntos en el intervalo. Si alcanza a dos, su diferencia positiva es $p$. Formamos un grafo de puntos de $H$ uniendo los pares de diferencia perteneciente a $P$ y dando a cada arista el color de su diferencia. Sea $\nu$ el mayor número de aristas sin extremo ni color repetido. Entonces
$$
 I(H)=\min(|H|,m+\nu). \tag{2}
$$
Asignando cada acierto a un solo primo, los primos que se apuntan dos aciertos forman un emparejamiento de este tipo. En sentido inverso, se eligen las clases de las aristas de tal emparejamiento y se usa cada primo libre para apuntar a un punto restante. Este argumento funciona para cualquier subconjunto de los primos de la mitad superior.

Dados tres primos $p,p-h,p-2h$ en $P$ con $h>0$, tomemos dos puntos bajos y dos altos
$$
 X=\{x,x+h\},\qquad Y=\{x+p-h,x+p\}.
$$
Las cuatro aristas de $X$ a $Y$ tienen colores
$$
 \begin{pmatrix}p-h&p\\p-2h&p-h\end{pmatrix}.
$$
Supondremos que los puntos se encuentran en $[1,n]$ y en sus respectivas mitades. Dos aristas sin coincidencia de color ni de extremo en este ciclo deben usar $p$ y $p-2h$. Tomemos dos ciclos con el mismo $p$ pero con pasos $h_1,h_2$ tales que $\{h_1,2h_1,h_2,2h_2\}$ tenga cuatro elementos. Si no existen aristas entre los ciclos, el máximo conjunto sin coincidencias tiene tamaño tres. No se pueden tomar dos en cada uno a la vez porque se necesitaría $p$ dos veces. Se logran tres tomando las de colores $p,p-2h_1$ en el primero y una de color $p-h_2$ en el segundo.

En cambio la suma de media unidad sobre la clase de **cada arista** del bloque cubre fraccionariamente sus ocho puntos. Ningún color gasta más de una unidad. La masa gastada es cuatro unidades, con dos medias unidades disponibles en $p-2h_1$ y $p-2h_2$.

Si tenemos $g$ bloques de este tipo, sin aristas entre ciclos distintos y con listas de cinco colores disjuntas entre bloques, añadimos $m-4g$ puntos aislados. La masa restante se asigna a esos puntos de uno en uno, completando una unidad con las dos medias disponibles de cada bloque o con un primo entero sin usar. Se obtiene $F=|H|=m+4g$. Por (2) se tiene $I=m+3g$. Falta construir los colores, evitar las aristas adicionales y dar espacio a los aislados.

## 3. Elección de los colores

Usamos la cota de Kelley y Meka para conjuntos sin progresiones de longitud tres, por ejemplo [Bloom y Sisask, teorema 1, p. 1](https://arxiv.org/pdf/2302.07211v3). Hay $c>0$ absoluto tal que si $A\subseteq\{1,\ldots,N\}$ no contiene ninguna progresión aritmética no constante de longitud tres, entonces
$$
 |A|\le N\exp(-c(\log N)^{1/12}). \tag{3}
$$
Además del teorema de los números primos, es el único resultado analítico de tamaño que necesitaremos.

Escribimos $L=\log n$, $\ell=\log L$, tomamos
$$
 k=\left\lfloor(1-\ell^{-1/2})L/\ell\right\rfloor,\quad
 R=\prod_{j=1}^k r_j,\quad
 g=\left\lfloor \frac12\binom{k}{\lfloor k/2\rfloor}\right\rfloor,
$$
donde $r_1,\ldots,r_k$ son los primeros $k$ primos. Entonces $\log g$ tiene el tamaño de (1) por $\binom{k}{\lfloor k/2\rfloor}\ge 2^k/(k+1)$. Por el teorema de los primos $r_k\le 2L$ para $n$ suficientemente grande. Así
$$
 \log R\le k(\ell+\log 2)\le L-\frac{L}{2\sqrt\ell}.
$$
En particular $R=o(n)$.

El intervalo $[3n/5,5n/8]$ contiene $\gg n/L$ primos. En alguna clase módulo $R$ hay $\gg n/(RL)$ de ellos. Todos son coprimos con $R$. Escribiendo la clase como $a+Rj$ con $1\le a\le R$, sus índices positivos forman un conjunto $A$ en $[1,N]$, $N=\lfloor n/R\rfloor$, de tamaño $\gg N/L$. Tenemos $\log N\ge L/(2\sqrt\ell)-o(1)$, luego el lado derecho de (3) es $o(N/L)$, y $g=o(N/L)$.

En cualquier subconjunto de $A$ que conserve al menos la mitad de sus elementos se encuentran dos progresiones de tres términos con el mismo extremo mayor y sin otro elemento común. En efecto, en caso contrario, para cada extremo mayor $j$ todos los pasos positivos $a'$ de tales progresiones tendrían los conjuntos $\{a',2a'\}$ intersectándose dos a dos. Fijado uno de los pasos, cada otro tendría que ser el doble o la mitad de ese paso. En particular hay a lo sumo tres opciones por extremo y el número total de progresiones es a lo sumo tres veces el tamaño $M$ del subconjunto. Reteniendo cada punto con probabilidad $1/4$ de forma independiente y quitando un punto de cada progresión que sobreviva, se obtiene un conjunto sin progresiones de tamaño esperado al menos $M/4-3M/64$, en contradicción con (3).

Elegimos un par de progresiones, quitamos sus cinco índices y repetimos $g$ veces, pues $5g=o(|A|)$. Al volver a los primos obtenemos $g$ listas disjuntas de los cinco colores requeridos y los dos pasos de cada lista son múltiplos de $R$. Cada uno satisface $0<h_i\le n/80$ porque $2h_i$ es a lo sumo la longitud del intervalo.

## 4. Separación de todos los ciclos a la vez

Usamos $2g$ etiquetas distintas, una por ciclo, elegidas entre los subconjuntos de tamaño $\lfloor k/2\rfloor$ de $\{r_1,\ldots,r_k\}$. Para el ciclo de etiqueta $S$ y color mayor $p$ elegimos por el teorema chino de los restos un entero $1\le x\le R$ tal que
$$
 x\equiv -p\pmod r\quad(r\in S),\qquad x\equiv0\pmod r\quad(r\notin S)
$$
para los $k$ primos auxiliares. Dado que $R\mid h$, cada punto de $X$ tiene exactamente los divisores primos auxiliares de la lista complementaria de $S$, y cada punto de $Y$ tiene exactamente los de $S$. La igualdad de esas listas con los divisores se debe a $r\nmid p$. En particular son distintos los puntos bajos de ciclos distintos, y lo mismo vale para los puntos altos.

Uniformemente, los puntos bajos están entre 1 y $R+n/80$, y los altos entre $3n/5$ y $R+5n/8$. No hay aristas dentro de ninguna de las dos mitades. Para una diferencia entre un punto alto del ciclo de etiqueta $S'$ y uno bajo del ciclo de etiqueta $S\ne S'$, se elige $r\in S'\setminus S$, posible por la igualdad de cardinales. Ambos puntos son divisibles por $r$. Su diferencia es mayor que $r$ para $n$ suficientemente grande, así que no es prima. El argumento funciona en las dos orientaciones. Por tanto las únicas aristas son exactamente las cuatro de cada ciclo.

Todo entero de $[3n/10,2n/5]$ dista menos de $n/2$ de cada extremo y de cada otro entero de ese intervalo, para $n$ grande. Como $m\sim n/(2L)$ y $g=n^{o(1)}$, se pueden escoger allí los $m-4g$ puntos aislados. Concluye la prueba de (1).

## 5. Qué limita la separación por congruencias

Supongamos que en un esquema de separación se exige solo que para cada una de $s$ parejas $(x_i,y_i)$ ninguna de las $k$ congruencias $x_i\equiv y_i\bmod r_j$ se cumpla, y para todo $i\ne l$ al menos una se cumpla entre $x_i,y_l$. Entonces $s\le2^k$. En efecto, definamos $u_{ij}=x_i\bmod r_j$, $v_{lj}=y_l\bmod r_j$ como representantes enteros. La matriz sobre los racionales
$$
 A_{il}=\prod_{j=1}^k(u_{ij}-v_{lj})
$$
es diagonal con diagonal no nula. Al expandir el producto hay a lo sumo $2^k$ sumandos, cada uno de rango a lo sumo uno porque separa las variables de las filas y columnas. Por tanto su rango $s$ no supera $2^k$. Si los módulos se exigen primos distintos con producto a lo sumo $n$, $k\le(1+o(1))L/\ell$ porque $k!\le n$. El exponente principal de la construcción es por ello óptimo dentro de este esquema. El argumento no cubre métodos que descarten diferencias por divisores ajenos a la lista, ni aquellos que eviten la necesidad de aislar todos los ciclos.

## 6. Reproducción finita

El [programa](verificar.py) usa una criba elemental, busca las progresiones con pasos divisibles por $R$, resuelve las congruencias y enumera todas las aristas entre los extremos. Verifica los aislados por su intervalo completo y prueba por enumeración el máximo de cada bloque. Para el control finito se permiten clases distintas módulo $R$ en los distintos bloques porque la separación solo requiere $R\mid h$ en cada ciclo. Los casos con $n=10^5,2\cdot10^6,3\cdot10^7$ y $k=4,5,6$ producen respectivamente $g=3,5,10$. La opción de prueba negativa duplica una etiqueta. La opción de cruce introduce una arista prima no permitida entre ciclos distintos. El programa solo comprueba esas instancias. La existencia asintótica es una demostración escrita bajo (3).

