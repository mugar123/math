# Cuándo el ancla conserva el índice y cuándo fuerza coste lineal

Esta nota acompaña a `anclas.md`. El umbral para conservar índices se deduce por separación de enteros. El umbral para impedir una cobertura es una cuestión diferente. Damos una obstrucción con fases pequeñas aleatorias que tolera varios cambios de índice. No tratamos las fases adversarias por ese argumento.

## 1. Prueba determinista en la fila mayor

Dados residuos verdaderos, sean $R_q$ sus clases restringidas a $[1,n]$ y $A_q$ sus imágenes por biyecciones $h_q$ con $|h_q(t)-t|\le\eta q$, $0\le\eta<1/2$. Escribimos
$$ W=\sum_y (d_A(y)-1)_+,\qquad d_A(y)=\#\{q:y\in A_q\}.$$
Si hay cobertura, $W=\sum_q|R_q|-n=(\log(1/c)-1+o(1))n$ por Mertens y $\pi(n)=o(n)$ para las etiquetas primas $n^c<q\le n$.

Elijamos ciertos pares $p<q$. Para cada $t\in R_p\cap R_q$ exigimos un encuentro $y\in A_p\cap A_q$ a distancia **estrictamente menor** que $(B+1-\eta)q$ de $t$, con $B\ge0$ entero fijo. No se requiere inyectividad al elegir encuentros. En la progresión de $q$ el índice de $h_q^{-1}(y)$ difiere del índice de $t$ a lo sumo en $B$ pues su distancia es un múltiplo de $q$ menor que $(B+1)q$.

En cada fila $R_q$ marcamos los índices que pertenecen a algún $R_p$ con $p<q$ elegido para $q$. Sea $M_q$ el máximo número de marcas con distancias mutuas de índices mayores que $2B$. Resulta
$$ W\ge\sum_q M_q. \tag{1}$$
En efecto, dichos encuentros usan plazas distintas de $A_q$. Cada una de esas plazas cuenta para $W$ porque en su lugar hay una etiqueta menor. Exactamente una incidencia por lugar ocupado, la de la etiqueta mínima, queda fuera de $W$.

Para $B=0$ cuenta cada marca. Si se incluyen todos los pares $p<q$, aun cuando $pq>n$, se obtiene $W\ge W_R$, la redundancia verdadera. Una cobertura de este tipo implica inmediatamente una cobertura por las clases verdaderas. Basta conservar el índice de la etiqueta mayor. Si únicamente se incluyen los pares $pq\le n$, se cuenta en cada posición original toda etiqueta salvo la mínima y las etiquetas mayores cuyo producto con la mínima excede $n$.

Si la distancia al ancla es menor que $(1-\eta)p$, se conservan ambos índices. Si esto se exige para todos los pares, cada posición de la unión original tiene una imagen común. Una cobertura obliga a que dicha imagen sea una permutación de $[1,n]$. La periodicidad literal de los conjuntos de llegada aún no queda garantizada. Una transposición global de dos posiciones adyacentes preserva orden por etiqueta y todos los órdenes de coincidencia con desplazamiento a lo sumo uno. Si se intercambia un punto de una clase de tamaño al menos dos con su vecino, esa etiqueta deja de ser una clase de su módulo. Esta observación es condicional si se exige partir de una cobertura verdadera. La monotonía global de la permutación sí fuerza identidad, al igual que tolerancia absoluta estrictamente menor que uno para cada incidencia individual.

## 2. Cota típica simultánea para todas las filas

Fijemos $0<c<u\le 1/2$, con $c$ acotado lejos de cero. Para $n^c<p\le n^u$ las fases se eligen uniformes independientes. Las demás pueden depender de ellas de cualquier manera. Elegimos los pares
$$ n^c<p<q,\qquad p\le n^u,\qquad pq\le n.$$
Con probabilidad $1-o(1)$ se cumple simultáneamente para todas las fases restantes y todas las perturbaciones sujetas a §1 que
$$
 \frac Wn\ge I_B(c,u)-o(1),\qquad
 I_B(c,u)=\int_c^{1-c}\frac{w(x)}{1+2Bw(x)}\,\frac{dx}{x},
 \qquad w(x)=1-\frac c{\min(x,u,1-x)}. \tag{2}
$$

Para probarlo fijemos $q\le n^{1-c}$ y **cualquier** residuo de $q$, sea $N=|R_q|\sim n/q$ y $x=\log q/\log n$. Para cada $p$ permitido, los índices marcados por $p$ forman una clase uniforme módulo $p$, independiente de las demás. En cualesquiera $l$ posiciones consecutivas con $l$ fijo y $n$ grande, la probabilidad de que un subconjunto prescrito de $j$ posiciones quede sin marca es
$$ \prod_{p\text{ permitido}}(1-j/p)=(1-w(x))^j+o(1). $$
El error es uniforme por Mertens y $\sum_{p>n^c}p^{-2}=o(1)$. Por inclusión-exclusión la ley de las $l$ marcas tiende uniformemente a la de Bernoulli independientes de parámetro $w(x)$.

En un bloque de $l$ posiciones independientes se examina de izquierda a derecha. Tras aceptar una marca se saltan las siguientes $2B$ posiciones. Si $J$ es el número examinado y $D$ el aceptado, $\mathbb E D=w\mathbb E J$ por independencia del estado de cada posición y la decisión de examinarla, y $l\le J+2BD$. Por tanto $\mathbb E D\ge lw/(1+2Bw)$. Concatenando bloques de longitud $l$ separados por $2B$ posiciones libres se obtiene
$$ \mathbb E M_q/N\ge \frac l{l+2B}\frac{w(x)}{1+2Bw(x)}-o(1). $$
Primero se toma $n$ grande y luego $l$ grande. El límite inferior es uniforme en $q$ y el residuo.

Al cambiar una fase pequeña varían a lo sumo $2\lceil N/p\rceil\ll N/p$ marcas por $pq\le n$. El máximo $M_q$ cambia a lo sumo en esa cantidad. McDiarmid con suma de cuadrados $O(N^2n^{-c})$ y desviación $N n^{-c/4}$ permite la unión sobre todos los $q$ y sus residuos. No se necesita independencia entre filas. Ahora sumamos (1), usando Mertens para integrar la función continua por tramos contra $dx/x$ y absorbiendo los redondeos por $\pi(n)=o(n)$. Esto prueba (2). El mismo argumento vale para $c_n\to c$ con $0<c<u$, por uniformidad de Mertens y continuidad de la integral.

## 3. Márgenes y comparación

* Para $c=9/25$, $u=3/8$ y $B=0$ se tiene
$$ I_0=(1-c)\log\frac{(1-c)u}{c(1-u)}+(1-c/u)\left(\log\frac{1-u}u-1\right)>\log(25/9)-1+0,000086.$$
Se integra dividiendo en $u,1-u$. Incluso con tolerancia $n^{-3/8}pq$ en los pares y $\eta=o(1)$ en los términos, se conserva esta obstrucción. En efecto, se omiten los $p>n^{3/8}/2$ en la selección de pares, lo que modifica las sumas de recíprocos en $o(1)$ uniformemente, y queda una distancia permitida de a lo sumo $q/2$.
* Para $c=9/25$, $u=1/2$ y $B=8$, por sustitución $x\mapsto1-x$ en la mitad derecha,
$$ I_8=\int_c^{1/2}\frac{1-c/x}{1+16(1-c/x)}\frac{dx}{x(1-x)}>\log(25/9)-1+0,0015.$$
Por tanto ni una tolerancia de $8q$ en **todos** los pares obligatorios permite cobertura para fases típicas de los primos hasta $\sqrt n$.
* Para $c_n\to1/e$, $u>1/e$ fijo hasta $1/2$ y $B$ fijo arbitrario, $I_B(1/e,u)>0$ mientras que la redundancia permitida tiende a cero. La tolerancia $n^{-u}pq$ también queda excluida, aplicando el primer recorte al exponente $u$.

El archivo `verificar_rigidez.py` comprueba ambos márgenes con fracciones. Para el segundo usa 256 subintervalos con el mínimo de cada factor por separado. Para $z\ge1$ usa los diez primeros términos de $2\sum_{j\ge0} t^{2j+1}/(2j+1)$ con $t=(z-1)/(z+1)$ y cola acotada por $2t^{21}/(21(1-t^2))$.

La construcción de `anclas.md` permite fases típicas para los activos, pues sus condiciones sobre esas fases se consiguen con probabilidad $1-o(1)$ junto con las marcas, y los emparejamientos y reparaciones existen para los datos buenos. Así las dos conclusiones admiten las mismas fases pequeñas. La obstrucción de §2 deja abierta la elección excepcional de fases y el régimen entre un número acotado de cambios de índice y una fracción pequeña fija de la longitud del período del par en la fila mayor.
