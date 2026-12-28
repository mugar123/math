# La prueba del tipo de ciclo en parejas de permutaciones

28-XII-2026. Argumento de investigación sobre una posible construcción de 810 por simetría. Las [permutaciones de las marcas](ordenes_marcas.md) actúan dentro de un producto de grupos simétricos grandes. Una compresión a sólo el tipo de ciclo del cociente de dos permutaciones no puede producir una máscara densa de la forma indicada aquí. El argumento usa certificados por menores de determinantes y no supone nada de la coloración.

## Enunciado

Sean $d_1,\ldots,d_s\ge2$, $G=\prod_j \operatorname{Sym}(d_j)$ y $N=|G|$. Se permiten tanto un factor como un número variable de ellos. Supongamos
$$
                D=\sum_j d_j=o(\log N), \qquad N\to\infty .
$$
En $G\times G$ se toma como soporte cualquier conjunto de parejas $(g,h)$ determinado sólo por las longitudes de los ciclos de cada coordenada de $g^{-1}h$, incluidos los puntos fijos. Si se puede colorear el soporte de manera propia con $O(N)$ colores y todo rectángulo completo es arcoíris, el soporte tiene $o(N^2)$ casillas.

Más aún, todas las parejas salvo un conjunto de $o(N^2)$ excepciones comunes forman una región tal que cualquier emparejamiento compatible con el soporte dado tiene a lo sumo $N^{o(1)}$ marcas en esa región. Las excepciones no dependen de la máscara. El ejemplo básico es un solo grupo simétrico de grado creciente.

## Certificados

Para una permutación $u$ de $d$ puntos, la matriz $P_u$ envía $e_i$ a $e_{u i}$. Se tiene un test entero de que $u$ es un solo ciclo, también para $d=1$. Se elimina la misma fila y columna de $I-P_u$ y se toma el determinante restante, con determinante vacío uno. El resultado vale uno para un ciclo y cero en los demás casos. En el primer caso, al cortar el ciclo queda una cadena, y la matriz se triangulariza por permutación simultánea de filas y columnas. En el otro caso, otro ciclo da un vector no nulo del núcleo.

En una coordenada fijemos $k$ bloques de una partición ordenada de $[d]$ y otros $k$ bloques de una segunda partición ordenada, exigiendo los mismos tamaños por índice. Restringimos las filas $g$ a las permutaciones que llevan la primera partición a la segunda, bloque por bloque. Restringimos las columnas $h$ de igual manera. Dentro de ese rectángulo $g^{-1}h$ preserva cada bloque de la primera partición. Probamos que en cada uno haya un solo ciclo y multiplicamos los resultados. Fuera del rectángulo tomamos cero.

Esta matriz de ceros y unos tiene rango real a lo sumo $4^d$. En efecto para un bloque de tamaño $l$ empleamos las matrices de las biyecciones de sus puntos al correspondiente segundo bloque. El menor de $I-P_g^\top P_h$ en las $l-1$ coordenadas conservadas es un producto de matrices de tamaños $(l-1)\times 2l$ y $2l\times(l-1)$, tomando las correspondientes filas del primer factor y columnas del segundo en
$$
   [I\mid P_g^\top]\begin{pmatrix} I\\-P_h\end{pmatrix}.
$$
Por Cauchy–Binet el determinante es suma de a lo sumo $\binom{2l}{l-1}\le4^l$ productos de una función de la fila por una de la columna. El producto en bloques y la extensión por cero dan la cota. Multiplicando además en las distintas coordenadas del grupo se obtiene rango a lo sumo $4^D$.

Cada certificado da un único tipo de ciclo por coordenada. Si el tipo está en la máscara, el soporte del certificado está contenido en ella. Fijado un emparejamiento compatible, restringimos el certificado a sus marcas en las que da uno. Si se ordenan filas y columnas por esas marcas, el producto entrada a entrada de la submatriz y su traspuesta es la identidad, por la compatibilidad. De la desigualdad elemental de rango para el producto entrada a entrada se sigue que ese certificado admite a lo sumo $16^D$ marcas. Esta es la cota de rango de un *fooling set* y sólo se usa aquí para una matriz binaria.

## Número de certificados

Sea $k_j$ el número de ciclos en la coordenada $j$ de $g^{-1}h$. Para $g,h$ uniformes independientes su media es $1+1/2+\cdots+1/d_j\le1+\log d_j$, por ejemplo insertando los elementos sucesivamente en ciclos. Por Jensen,
$$
  \mathbb E\sum_j d_j\log k_j
       \le \sum_j d_j\log(1+\log d_j)=o(\log N).
$$
La última cota se sigue separando $d_j$ acotados, cuyo coste es $O(D)$ con constante dependiente del umbral, y los restantes, para los que $d_j\log(1+\log d_j)=o(\log(d_j!))$. Por Markov podemos descartar $o(N^2)$ parejas y en las demás exigir $\sum d_j\log k_j\le o(\log N)$ con un umbral común.

Hay a lo sumo $\prod_j d_j\le e^D$ listas de números $k_j$. Fijada una, hay a lo sumo $\prod_j k_j^{2d_j}$ elecciones de las dos particiones ordenadas por coordenada. Todo par con esa lista pertenece a algún certificado, tomando primero los soportes de sus ciclos y después sus imágenes por $g$. En la región no descartada hay por tanto a lo sumo $N^{o(1)}$ certificados. Cada uno admite a lo sumo $16^D=N^{o(1)}$ marcas compatibles y queda demostrada la afirmación.

## Alcance

La máscara completa debe estar determinada por los tipos de ciclo. Si se quitan posiciones de ella antes de pedir la coloración, el paso del producto con la traspuesta puede fallar. En particular las condiciones de la nota sobre [órdenes de marcas](ordenes_marcas.md) dependen de las marcas individuales a lo largo de los ciclos, no sólo de sus longitudes. No se ha deducido una reducción del enunciado general a esta situación.
