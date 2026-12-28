# Expansión de los emparejamientos de índices que chocan en un estado

28-XII-2026. Argumento candidato para una construcción de signos en el problema 810. La expansión local elimina la hipótesis sobre fibras de [antisimetría fuera de la diagonal](antisimetria_completa.md) y cubre el extremo de [fibras dobles](fibras_dobles.md) sin usar su argumento de torneos. La demostración se formula con cambios de signo, incluso si dependen conjuntamente del índice y del estado.

## Enunciado

Sean $r$ índices, $N$ estados, $q_i$ permutaciones de los estados y signos $A(i,y),s_{zi}\in\{-1,1\}$. La condición es

$$
           s_{zi} A(j,q_i z)=-s_{zj} A(i,q_j z)
              \quad(i\ne j,\ z\in[N]).                             \tag{1}
$$

**Teorema.** Existe $c>0$ absoluto tal que si $N$ es suficientemente grande y vale (1), entonces $r\le N-cN/\log^2 N$.

En particular esto descarta el caso $r=N$ de la primera ecuación de [cambios de signo](codigos_signos.md), tomando $A(i,y)=(-1)^{a_i(y)}$ y $s_{zi}=A(i,z)$. El problema general sólo exige que no se cumplan simultáneamente dos condiciones sobre los cruces, y admite un número de estados mayor en un factor constante. Incluso en (1) una familia con $r\ge\delta N$ para una constante pequeña no queda excluida por este teorema.

Supongamos a partir de ahora una sucesión contradictoria con $N\to\infty$. Recortando los índices se puede suponer $r\le N$ y $N-r=o(N/\log^2 N)$. Se usa (1) sin hipótesis alguna de inyectividad al fijar $z$.

## Fibras y separación

Una fibra no vacía de $i\mapsto q_i z$ tiene tamaño a lo sumo dos. En efecto si tres índices van a la misma columna $y$, los tres signos $s_{zi}A(i,y)$ serían opuestos dos a dos. Denotar por $F_z$ el emparejamiento de índices que llegan a una misma columna, por $h_z$ el número de parejas, por $Y_z$ la imagen, y por $d_z=h_z/r$ la fracción de parejas. Se tiene $0\le d_z\le 1/2$ y $|Y_z|=r(1-d_z)$.

Cada pareja $i,j$ de $F_z$ tiene una etiqueta $y=q_i z=q_j z$ y un signo $e=s_{zi}s_{zj}$. Por (1) la comparación de las dos filas satisface

$$
         A(i,v)=eA(j,v)\quad(v\in Y_z\setminus\{y\}),\qquad
         A(i,y)=-eA(j,y).                                         \tag{2}
$$

Para la primera igualdad se escoge un índice que va a $v$ y se aplica (1) con $i$ y con $j$. Para la segunda se aplica (1) a la propia pareja.

Si un conjunto $C$ de índices tiene en un conjunto $S$ de columnas todas las filas iguales salvo signo, entonces

$$
                              |C|\,|S|\le 2N.                     \tag{3}
$$

En efecto, para cada $z$ a lo sumo dos índices de $C$ pueden ir a $S$, pues si $A(i,v)=a_i b_v$ allí, los signos $s_{zi}a_i b_{q_i z}$ de esos índices son opuestos dos a dos. Ahora se suma en $z$ y se usa que $q_i$ es una permutación. En particular una fila tiene a distancia de Hamming a lo sumo $N/10$ módulo signo a lo sumo otra fila. De haber tres a esa distancia de la primera, coincidirían salvo signo en al menos $4N/5$ columnas, en contradicción con (3).

## Los compañeros se dispersan

Para $i\ne j$ poner $m_{ij}=\Pr_z[\{i,j\}\in F_z]$, con $z$ uniforme. Entonces

$$
                   \frac1r\sum_i\max_{j\ne i}m_{ij}=o(1).          \tag{4}
$$

Para probarlo, formar el grafo bipartito de posiciones $(z,y)$ con $y\in Y_z$. Para cada pareja no ordenada de índices y cada signo $e$ las posiciones en que se encuentran con ese signo forman un emparejamiento inducido. Son filas distintas por definición, las columnas son distintas por inyectividad de $q_i$ y las dos posiciones cruzadas faltan por (2). Los emparejamientos son disjuntos en aristas porque las fibras tienen tamaño a lo sumo dos. Por tanto, para cada $\epsilon>0$ fijo, la unión de los que tienen al menos $\epsilon N$ aristas tiene $o(N^2)$ aristas. En efecto hay a lo sumo $N/\epsilon$ de estos emparejamientos. Añadir un vértice por cada uno, unido a todos sus extremos, y conservar sólo esas aristas originales. Los únicos triángulos son los correspondientes a sus aristas, disjuntos en aristas. Se aplica el lema de eliminación de triángulos de Ruzsa–Szemerédi. Como $r/N\to1$, el aporte a (4) de esos emparejamientos es $o(1)$, y el de los restantes a lo sumo $2\epsilon$. Esto prueba (4).

## Lema de expansión

Consideremos una ley de pares $(S,K)$ donde $S$ es un conjunto de columnas y $K$ una matriz de orden $r$ con entradas enteras no negativas, diagonal positiva y sumas en cada fila y columna a lo sumo $D$. Tanto $D$ como $b$ en las siguientes hipótesis son constantes fijas.

- Si $K(i,j)>0$, las filas $i,j$ de $A$ son iguales salvo un signo global en $S$ excepto en a lo sumo $b$ posiciones.
- Las multiplicidades y las posibilidades de encuentro satisfacen
$$
     \frac1r\sum_{i,j}\mathbb E [K(i,j)(K(i,j)-1)]=o(1),
     \qquad \frac1r\sum_i\max_{j\ne i}\mathbb E (KK^{\mathsf T})(i,j)=o(1).      \tag{5}
$$

Para cada columna $y$ sea $M_y=\mathbb E[1_{y\in S} K]$. Entonces para todo $t$ entero positivo fijo

$$
             \mathbb E_{y\in[N]} \frac1r\mathbf1^{\mathsf T}
                    M_y^t\mathbf1\le 2+o(1).                    \tag{6}
$$

Si además $K$ es simétrica, se deduce

$$
     \mathbb E\left[\frac{|S|}{N}
                  \frac1r\sum_{i,j}K(i,j)\right]\le 1+o(1).       \tag{7}
$$

**Prueba.** Tomar $t$ muestras independientes con un índice inicial $i$ uniforme. En el paso $a$ de un camino se puede pasar de $u$ a $v$ de $K_a(u,v)$ maneras. Sea $B_a$ el conjunto de índices alcanzables tras $a$ pasos, con $B_0=\{i\}$. Son conjuntos crecientes pues las diagonales son positivas, y $|B_a|\le D^a$. Cada índice de $B_t$ nuevo al aparecer se enlaza por una arista a uno anterior, produciendo un árbol desde $i$. En $S_* = \bigcap_a S_a$ las filas del árbol son iguales salvo signo al quitar a lo sumo $b(|B_t|-1)$ columnas, tomando la unión de las excepciones sobre sus aristas. Por (3),

$$
                    \frac{|S_*|}{N}|B_t|\le 2+bD^{2t}/N .          \tag{8}
$$

Con probabilidad $1-o(1)$ no hay dos caminos distintos que lleguen al mismo índice en un mismo paso. En efecto, dado el pasado hasta $a-1$ y si no ha ocurrido antes, la probabilidad de esa primera coincidencia es a lo sumo la suma en $u\in B_{a-1}$ de

$$
    \mathbb E\sum_v K(u,v)(K(u,v)-1)
             + D^{a-1}\max_{j\ne u}\mathbb E(KK^{\mathsf T})(u,j).
$$

Cada $u$ aparece en $B_{a-1}$ con probabilidad a lo sumo $D^{a-1}/r$, pues para matrices fijas hay a lo sumo $D^{a-1}$ caminos hacia $u$ sumando sobre todos los índices iniciales. Por (5) la esperanza es $o(1)$ y se suman sólo $t$ pasos. Como el número de caminos es acotado, en la esperanza de (8) se puede sustituir $|B_t|$ por el número de caminos con coste $o(1)$. Esta nueva esperanza es el lado izquierdo de (6) al expresar $|S_*|/N$ por la probabilidad de que $y$ uniforme pertenezca a todos los $S_a$, y usar la independencia.

Cuando $K$ es simétrica usar $t$ par. Por la descomposición espectral y la convexidad de $x^t$ sobre los reales, el término para cada $y$ de (6) es al menos la potencia $t$ del análogo con $M_y$ en lugar de $M_y^t$. Se vuelve a aplicar Jensen al promediar en $y$. Por tanto la expresión de (7) está acotada en el límite por $2^{1/t}$ para todo $t$ par fijo. Esto da (7). $\square$

## Exclusión de los estados intermedios

Tomar $S=Y_z$ y $K$ la identidad más la matriz de adyacencia de $F_z$, con $z$ uniforme. Las hipótesis valen con $b=1$ por (2) y (4), ya que fuera de la diagonal $KK^{\mathsf T}$ es dos veces la matriz de adyacencia. Por (7),

$$
      \frac rN\mathbb E_z(1-d_z)(1+2d_z)\le1+o(1),
           \qquad \mathbb E_z d_z(1-2d_z)=o(1).                  \tag{9}
$$

Así, salvo una fracción tendente a cero, los estados tienen $d_z$ cerca de cero o cerca de $1/2$.

## Una observación sobre las posiciones privadas

Usaremos otra vez el argumento de eliminación de triángulos. Sea $a$ una muestra aleatoria, $S_a\subseteq[N]$ y $L_i(a)\in[N]$ etiquetas, una por índice. Sean $E_i$ sucesos en el espacio de las muestras y $D_i\subseteq[N]$ conjuntos fijos. Supongamos para una constante $C$ lo siguiente.

1. En $E_i$ se tiene $L_i(a)\in S_a\cap D_i$ y $|S_a\cap D_i|\le C$.
2. Para todo $i,y$, $\Pr[L_i(a)=y]\le C/N$.
3. Para cada $a,y$ hay a lo sumo $C$ índices $i$ en los que vale $E_i$ y $L_i(a)=y$.

Entonces $\frac1r\sum_i\Pr[E_i]=o(1)$.

En efecto tomar $N$ muestras independientes $a_k$ y el grafo bipartito de posiciones $(k,y)$ con $y\in S_{a_k}$. Para cada $i$ marcar las posiciones $(k,L_i(a_k))$ en $E_i$, quedándose sólo con la primera aparición de cada columna. Forman un emparejamiento, y la esperanza de su tamaño es al menos $c_C N\Pr[E_i]$. Para verlo, si $p_y=\Pr[E_i, L_i(a)=y]$, entonces $Np_y\le C$ y $1-(1-p_y)^N\ge (1-e^{-C})Np_y/C$.

En cada fila del emparejamiento hay a lo sumo $C-1$ aristas del grafo a otras columnas del emparejamiento, porque todas están en $D_i$. Se puede dividir el emparejamiento en a lo sumo $2C+1$ emparejamientos inducidos, tomando $C$ entero. En el grafo de conflictos sobre sus aristas, cuando hay una posición cruzada en el grafo original se unen los dos vértices correspondientes. Cada subgrafo sobre $s$ vértices tiene a lo sumo $Cs$ aristas por la cota anterior, así que algún vértice tiene grado a lo sumo $2C$. Se colorea por inducción. La multiplicidad de cada posición en todos los emparejamientos es a lo sumo $C$ por la tercera condición. Reteniendo una aparición por posición se aplica la eliminación de triángulos como en (4) a los $O(N)$ emparejamientos inducidos. Se obtiene una suma total de tamaños $o(N^2)$ para toda realización de las muestras. La cota es uniforme, lo que demuestra la observación al pasar a esperanzas.

## Exclusión de muchas fibras dobles

Supongamos que en una subsucesión hay conjuntos $Z$ de al menos $\gamma N$ estados con $d_z=1/2-o(1)$ uniformemente, para $\gamma>0$ fija. En lo sucesivo $z,w$ son estados independientes uniformes en $Z$. Para $z$ sea $R_z$ la involución sobre los índices que intercambia las parejas de $F_z$ y deja fijos los demás. El número de fijos es $o(r)$ y por (4),

$$
          \frac1r\sum_i\max_j\Pr[R_z i=j]=o(1),                 \tag{10}
$$

ahora incluyendo $j=i$. El condicionamiento para los términos fuera de la diagonal cuesta a lo sumo $1/\gamma$.

Tomar $S=Y_z\cap Y_w$. Construir $K$ con cuatro transiciones por fila, contabilizando multiplicidades, y una posible quinta. Las cuatro primeras van de $i$ a

$$
                     i,\quad R_z i,\quad R_w i,\quad R_wR_z i.
$$

La quinta va a $R_z R_w i$ si los dos pasos no son fijos, la etiqueta del segundo paso $q_{R_w i} z$ pertenece a $S$ y este quinto destino es distinto de los cuatro anteriores. Las sumas en filas y columnas son a lo sumo cinco. Por (2) las filas de cada transición son iguales salvo signo y a lo sumo dos discrepancias en $S$.

### Dispersión de los destinos

Las cuatro transiciones básicas dan destinos distintos para una fracción esperada $1-o(1)$ de los índices. En efecto las repeticiones son debidas a fijos en el índice inicial o después de un primer paso, o a la coincidencia $R_z i=R_w i$. La estimación de fijos y (10) acotan ambas causas. Así se cumple la primera parte de (5).

Para la segunda parte de (5), fijar para cada $i$ un $j=f(i)\ne i$ arbitrario. Basta probar que la probabilidad media de que las transiciones desde $i,j$ alcancen un destino común es $o(1)$. Entonces se escoge $f$ que maximice el término correspondiente, recordando que las multiplicidades son acotadas.

Un destino común implica que $i,j$ están a distancia a lo sumo cuatro en el grafo unión de $F_z,F_w$. La probabilidad media de distancia hasta tres es $o(1)$. Un camino mínimo alterna entre los dos emparejamientos. Para un paso basta (10), para dos se condiciona por el primer estado y para tres se condiciona por el primero, que es también el último. Por ejemplo para $R_z R_w R_z i=j$ queda la probabilidad de $R_w(R_z i)=R_z j$ con $z$ fijo. Al promediar en $i$, el primer argumento de $R_w$ recorre todos los índices, así que se aplica (10).

Si la distancia es cuatro y hay destino común, los dos caminos de longitud dos hacia el destino común usan en un extremo la quinta transición y en el otro la cuarta. Dos transiciones de la misma clase no pueden tener el mismo destino desde inicios distintos por inyectividad. El camino completo tiene cuatro aristas distintas y alterna. Sea $u=i$ o $u=j$ el extremo con quinta transición. La etiqueta $L=q_{R_w u}z$ del segundo paso desde $u$ está en $S$ y aparece exactamente una vez en las cuatro aristas. La otra arista de $F_z$ es distinta y tiene otra etiqueta, y las dos aristas de $F_w$ son adyacentes a la elegida, de modo que usar la misma etiqueta contradiría que para un índice fijo $q_i$ toma valores distintos en $z$ y $w$ distintos. El caso $z=w$ no puede producir un camino de longitud cuatro.

Multiplicar las cuatro ecuaciones de comparación (2) en cada columna $v\in S$. Si $e$ es el producto de los signos de las aristas, el conjunto

$$
                    D_i^e=\{v:A(i,v)\ne e A(f(i),v)\}
$$

interseca $S$ en a lo sumo cuatro columnas, y contiene $L$. Se aplica la observación de posiciones privadas por separado para cada signo $e$ y cada elección de extremo $u=i$ o $u=f(i)$. Para precisar sus hipótesis, se toma $a=(z,w)$ y el suceso correspondiente de distancia cuatro con los extremos y el signo especificados. Condicionando por $w$, la etiqueta $q_{R_w u} z$ tiene probabilidad máxima $1/|Z|\le 1/(\gamma N)$. Para $z,w$ fijos una etiqueta especifica a lo sumo dos valores de $u$ porque $R_w$ es biyectiva y las fibras son a lo sumo dobles. Incluso si $u=f(i)$, su destino por la quinta transición determina a lo sumo un posible $i$ por inyectividad de la cuarta. Así se cumplen las tres hipótesis y queda demostrada (5).

### Una quinta transición en proporción positiva

Escribir $K=B+E$ para separar las cuatro primeras transiciones y la quinta. Para $z,w$ fijos y distintos con $|S|>4$, salvo $o(r)$ índices, se tienen los cinco destinos distintos siempre que la etiqueta $q_{R_w i} z$ pertenezca a $S$. En esta frase el número de excepciones es $o(r)$ en media en $z,w$. En efecto se pueden apartar los índices con fijos en alguno de los dos caminos de dos pasos, las coincidencias ya contadas entre las cuatro primeras y las análogas cambiando $z,w$. Una coincidencia restante entre $R_z R_w i$ y $R_w R_z i$ daría un cuadrado alternante. El producto de los signos de sus aristas es $+1$ por (2) en alguna columna de $S$ ajena a las cuatro etiquetas. Pero la etiqueta del segundo paso de la quinta transición aparece una sola vez en el cuadrado por el mismo argumento de aristas adyacentes. La ecuación (2) en esa columna contradice que el producto sea $+1$.

Al variar $i$, las etiquetas $q_{R_w i} z$ recorren $Y_z$ con multiplicidades uno o dos. Descartando $z=w$ y $|S|\le4$, resulta

$$
       \mathbb E\left[\frac{|S|}{N}\frac1r\mathbf1^{\mathsf T}
                                       E\mathbf1\right]
              \ge \mathbb E\frac{|S|^2}{Nr}-o(1)
              \ge 1/16-o(1).                                   \tag{11}
$$

Para la última desigualdad, poner $p_y=\Pr_z[y\in Y_z]$. Se tiene $\mathbb E_y p_y=1/2+o(1)$ porque $|Y_z|/N=1/2+o(1)$, y por Jensen $\mathbb E |S|/N=\mathbb E_y p_y^2\ge 1/4-o(1)$.

### Crecimiento

Definir $B_y=\mathbb E[1_{y\in S} B]$ y $E_y=\mathbb E[1_{y\in S} E]$. Entonces $M_y=B_y+E_y$ y $B_y$ tiene todas las sumas por filas y por columnas iguales a $4p_y^2$ por ser $B$ una suma de cuatro permutaciones. Por no negatividad, (6) sólo con los términos de $B_y$ implica

$$
                      \mathbb E_y(4p_y^2)^t\le 2+o(1)
                       \qquad(t\text{ fijo}).
$$

Para cualquier $\tau>0$ la fracción de $y$ con $p_y>1/2+\tau$ tiende a cero, tomando límite superior primero en $N$ y luego en $t$. Como la media de $p_y$ tiende a $1/2$, se deduce $\mathbb E_y|p_y-1/2|=o(1)$. Conservando ahora los términos de $M_y^t$ con cero o una aparición de $E_y$ se tiene

$$
 \begin{aligned}
      2+o(1)&\ge \mathbb E_y\frac1r\mathbf1^{\mathsf T} M_y^t\mathbf1\\
       &\ge \mathbb E_y\left[(4p_y^2)^t+
            t(4p_y^2)^{t-1}\frac1r\mathbf1^{\mathsf T} E_y\mathbf1\right]\\
       &\ge 1+t/16-o(1)
 \end{aligned}
$$

por (11) y la acotación de las sumas de $E_y$. Escoger $t=32$ da una contradicción. Esto descarta los conjuntos $Z$ considerados.

## Cierre en el caso de pocos choques

Por (9) y el apartado anterior, $d_z$ tiende a cero en probabilidad para $z$ uniforme en todos los estados. En efecto, de lo contrario una proporción positiva quedaría por encima de alguna constante positiva y, descartando una fracción tendente a cero, $d_z(1-2d_z)=o(1)$ uniformemente allí. Se obtendría el conjunto $Z$ recién excluido.

Escribir $a=N-r+1$. En los $N-o(N)$ estados con $h_z+a\le N/10$, cada pareja de $F_z$ es una pareja de filas a distancia de Hamming a lo sumo $N/10$ módulo signo por (2). El signo $e$ de (2) es único para cada una de esas parejas, pues el otro signo da distancia al menos $9N/10$. Hay a lo sumo $r/2$ parejas por la separación posterior a (3). Si una pareja concreta ocurre en $b$ de esos estados, entonces $b\le h_z+a$ en cada uno de ellos. En efecto las $b$ etiquetas son distintas, y (2) exige que todas salvo una estén fuera de $Y_z$. Se concluye

$$
                 \sum_{z:\ h_z+a\le N/10}\frac{h_z}{h_z+a}
                                   \le r/2 .
$$

Así al menos $N/4-o(N)$ estados tienen $h_z\le 2a$, porque cada sumando con $h_z>2a$ supera $2/3$. En esos estados conservar un solo índice por cada valor de $q_i z$. Quedan inyecciones de tamaño $r-h_z\ge N-3a$ con grafos disjuntos, ya que cada $q_i$ es biyectiva. Completar $A$ con $N-r$ filas arbitrarias de signos sin usarlas en las inyecciones. Con $p_z i=q_i z$ en los índices conservados, la condición (1) es precisamente la hipótesis del [teorema de antisimetría fuera de la diagonal](antisimetria_completa.md). Éste prohíbe un defecto medio normalizado a lo sumo $3a/N=o(1/\log^2 N)$ para al menos $N/5$ inyecciones. Se obtiene la contradicción final. $\square$

## Qué queda abierto

El paso que descarta una proporción positiva de fibras dobles sólo usa $r/N\to1$. Para la conclusión cuantitativa del teorema se aplica al final el argumento de entropía, que compara $N-r$ con $N/\log^2 N$. En el régimen $r/N$ menor que una constante pequeña, ni siquiera (9) fuerza por sí sola concentración de los tamaños de las fibras. La igualdad de signos (1) tampoco se deduce de la formulación general del problema 810.

## Verificación complementaria

El comando `python3 -B verifica_expansion.py`, sin dependencias externas ni sorteos, reproduce la [salida](verifica_expansion.txt) del [verificador](verifica_expansion.py) común a esta nota y a la de antisimetría. Para $r=N\in\{2,3,4\}$ enumera todas las familias de permutaciones con $q_0$ identidad y cuenta las soluciones en signos por eliminación binaria. Para un representante de cada sistema compatible comprueba la separación por perfiles, las comparaciones de filas, la igualdad de recuentos en (6) con $t=2$ antes de acotar las coincidencias, y las identidades de la normalización y la prueba de dependencia en [antisimetría](antisimetria_completa.md). Para $5\le r=N\le12$ también usa restricciones a dos estados con emparejamientos alternantes en caminos, a fin de comprobar los casos de distancia cuatro, con una etiqueta privada. En esas últimas restricciones no se afirma que exista una extensión de la ecuación a todos los estados.
