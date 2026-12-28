# Pocos octaedros en todas las restricciones no permiten eliminar un número pequeño de violaciones

28 de diciembre de 2026. Obstrucción al uso de aproximaciones en el problema 810. El punto de partida es la [ampliación de los giros por bits de signo](../../../notes/signed-rotations.md). Añado un segundo nivel de colores para imponer una cota hereditaria fuerte de octaedros y pruebo que en este nivel toda restricción arcoíris es pequeña.

## Resultado

Hay tablas parciales propias de órdenes $N\to\infty$ con las cuatro propiedades siguientes.

1. Tienen densidad exactamente $1/2$ y a lo sumo $3N/2$ colores.
2. Hay $o(N^3)$ parejas de aristas de igual color con las dos posiciones cruzadas ocupadas.
3. En **toda** restricción $H$ a lo sumo a $s$ filas, $s$ columnas y $s$ colores, incluso permitiendo retirar celdas arbitrarias, el número de octaedros ordinarios satisface
   $$
                    O(H)=O\big(s^4\log(2s)\big).
                    \tag{1}
   $$
   Se cuentan degeneraciones. La constante es absoluta.
4. Si se conservan los colores originales y se quitan celdas hasta que todos los rectángulos completos sean arcoíris, quedan $o(N^2)$ celdas.

En particular, en la [estimación espectral](../../../notes/octahedra.md) el número de modos singulares superiores a cualquier umbral fijo es $O(\log(2s))$ en toda restricción cuadrada de ese tipo, pues $s^4\operatorname{tr}(L_H^4)\le O(H)$. La [extensión no equilibrada y su versión mixta](../../../notes/unbalanced-octahedra.md) se deducen igualmente para esta familia. En esa prueba basta la cota $o(s^5)$ cuando las tres partes están acotadas por $s$ para todas las restricciones, que aquí da (1).

La conclusión 4 trata de eliminación de celdas. No se impone ninguna afirmación si se permite recolorear. Tampoco se ha construido una tabla densa que satisfaga exactamente la condición de 810. El ejemplo obliga a aprovechar la prohibición exacta de cruces o alguna restricción adicional para pasar desde los modos grandes a la conclusión general.

## La tabla exterior

Sea $m\ge2$ par, $K=2^m$, $M=mK$. Tomamos $m$ índices $x$ y $m$ índices $y$ y los identificamos con $\mathbb Z/m\mathbb Z$. Fijamos una factorización del grafo completo en $m-1$ emparejamientos perfectos y llamamos $\lambda(x,x')$ al índice del que contiene $\{x,x'\}$. Por ejemplo se pueden renombrar los vértices como $\{\infty\}\cup\mathbb Z/(m-1)\mathbb Z$. El emparejamiento $j$ contiene la pareja $\infty,j$ y las parejas $j+u,j-u$ para $1\le u\le(m-2)/2$.

Filas y columnas exteriores son $\alpha=(x,r)$ y $\beta=(y,t)$ con $r,t\in\mathbb F_2^m$. El soporte viene dado por $r_y=t_x$. Los $M/2$ colores son $(i,v)$ con $i\in\mathbb Z/m\mathbb Z$ y $v\in\mathbb F_2^{m-1}$. Para cada uno usamos la biyección
$$
      (x,r)\longmapsto (x+i,t),\qquad
      t_{x'}=r_{x'+i}+D^v_{xx'},
$$
donde $D^v_{xx}=0$ y $D^v_{xx'}=1[x>x']+v_{\lambda(x,x')}$ si $x\ne x'$. La comparación usa un orden total fijo. En una fila dada la elección de $i$ fija $y$ y la elección de $v$ determina biyectivamente los bits libres de $t$. Por tanto se reparten todas las posiciones del soporte. Dos aristas de igual color con primeros índices de fila $x,x'$ distintos tienen exactamente un cruce activo. En efecto la suma módulo dos de los dos desajustes de bits es $D^v_{xx'}+D^v_{x'x}=1$.

## Colores dentro de los bloques

Fijamos $q=\lceil \exp(M^4)\rceil$. La tabla final tiene orden $N=Mq$. Las filas son $(\alpha,a)$ y las columnas $(\beta,b)$, donde $a,b\in[q]$. Un bloque $\alpha,\beta$ está entero ocupado o entero vacío según el soporte exterior. Cuando está ocupado, el color contiene el color exterior y una etiqueta interna en $[3q]$.

En cada bloque ocupado se recorren sus posiciones en un orden fijo. Se elige una etiqueta interna uniforme entre las que todavía no se han usado en la misma fila ni en la misma columna de ese bloque. Siempre hay al menos $3q-2(q-1)>q$ elecciones. Se procede independientemente entre bloques. Para una celda concreta, dada toda la historia de la generación anterior a ella, la probabilidad de cualquier color completo especificado es a lo sumo $1/q$. La tabla es propia, pues lo es dentro de cada bloque y también lo es exteriormente. Usa a lo sumo $(M/2)3q=3N/2$ colores.

Los bloques completos conservan la densidad $1/2$. En toda pareja contada en el punto 2 tiene que coincidir el índice $x$ de las dos filas, por la propiedad exterior. En cada color y para cada $x$ hay a lo sumo $Kq=N/m$ entradas. Por tanto hay a lo sumo $(3N/2)\cdot m\cdot(N/m)^2=3N^3/(2m)$ parejas ordenadas. Tomaremos $m\to\infty$.

## Restricciones pequeñas

Si $1\le s\le q^{1/3}$, con probabilidad tendiendo a uno se tiene simultáneamente $|H|\le C s$ para todas las restricciones del punto 3 en este intervalo, con $C=100$. Si $s<C$ es inmediato. En los demás casos se fijan las tres listas de a lo sumo $s$ índices, completándolas si hace falta, y $Cs$ posiciones distintas. La probabilidad de que todas reciban un color de la lista es a lo sumo $(s/q)^{Cs}$ por exposición sucesiva, ya que cada probabilidad condicional lo es a lo sumo $s/q$. La probabilidad de fallo para $s$ fijo queda acotada por
$$
   (3N)^{3s}\binom{s^2}{Cs}(s/q)^{Cs}
      \le (3N)^{3s}\left(\frac{e s^2}{Cq}\right)^{Cs}.
$$
Para $m$ grande es a lo sumo $q^{-10s}$, pues $3N\le q^2$. La suma tiende a cero.

Para cada una de las $|H|$ elecciones de la primera esquina de un octaedro, tres ternas adyacentes en la descripción cúbica del [recuento de octaedros](../../../notes/unbalanced-octahedra.md) determinan todo lo restante, por la propiedad latina parcial. Hay a lo sumo $s$ opciones para cada una de ellas. Así $O(H)\le s^3 |H|\le C s^4$ en este intervalo.

## Restricciones grandes

Una matriz prescrita de cuatro colores aparece con alta probabilidad en a lo sumo $O(\log q)$ rectángulos ordenados no degenerados de la tabla completa, uniformemente en todas las prescripciones. Para verlo, sean $k=\lceil100\log q\rceil$ y $P$ una prescripción fija. La probabilidad de que haya $k$ rectángulos con esa matriz y disjuntos en celdas es a lo sumo
$$
             \frac{N^{4k}}{k!}\, q^{-4k}
          \le \left(\frac{eM^4}{k}\right)^k .
$$
En efecto se eligen sin orden $k$ rectángulos internamente ordenados y se imponen los $4k$ colores prescritos, con probabilidad condicional a lo sumo $1/q$ en cada nueva celda. La cota sigue siendo $o(1)$ tras multiplicarla por $(3N)^4$, ya que $M^4\le\log q$.

Fijar una celda y su esquina dentro de un rectángulo de la matriz $P$ determina todo el rectángulo por ser propia la tabla. Por tanto cada celda aparece en a lo sumo cuatro de esos rectángulos. La existencia de $16k$ rectángulos implicaría la de $k$ disjuntos en celdas por elección voraz. Esto prueba la cota uniforme.

Para $s>q^{1/3}$, cualquier primer rectángulo no degenerado de $H$ tiene a lo sumo $16k$ posibles segundas copias. Por la propiedad latina, si una copia tiene dos filas o dos columnas iguales, sucede lo mismo en la otra. Hay a lo sumo $2s^3$ primeros rectángulos degenerados y a lo sumo $s$ segundas copias de cada uno, porque dar la posición del primer color fija la copia. Resultan
$$
           O(H)\le(16k+2)s^4 = O\big(s^4\log(2s)\big).
$$
Las dos estimaciones simultáneas demuestran (1).

## La eliminación de celdas no basta

Para una máscara de $e$ unos en un bloque de orden $q$, la [cota (2) de certificados](certificados.md) implica que hay a lo sumo
$$
                 \exp(C_0 q^2)\, q^{e/2}
$$
coloraciones propias arcoíris de esa máscara en sus $3q$ etiquetas, con $C_0$ absoluto. La cota se obtiene especificando las clases como emparejamientos admisibles mediante selección voraz en el grafo de conflictos, y da una pérdida de un factor $q^{e/2}$ respecto al exponente trivial.

Para una máscara y una coloración prefijadas, la probabilidad de acertar las $e$ etiquetas en este bloque es a lo sumo $q^{-e}$. Con $d_q=1/\sqrt{\log q}$, la probabilidad de que algún bloque admita una restricción arcoíris de tamaño al menos $d_q q^2$ queda acotada por
$$
                 M^2\,2^{q^2}\exp(C_0 q^2)\, q^{-d_q q^2/2}=o(1).
$$
Cualquier restricción global arcoíris lo es en cada bloque. Salvo este suceso de probabilidad tendiendo a cero, quedan a lo sumo $d_q M^2 q^2=d_q N^2=o(N^2)$ celdas. Se elige en cada orden grande una realización que verifique simultáneamente este punto y (1). Esto demuestra las cuatro propiedades. $\square$

## Verificación complementaria

El comando `python3 -B verifica_defecto_hereditario.py`, ejecutado en esta carpeta con semilla 810281 y la biblioteca estándar de Python, produce [estas cuentas](verificacion_defecto_hereditario.txt). Para órdenes pequeños se comprueban las factorizaciones, la densidad, la propiedad latina, la orientación de los cruces y la cota del número de fallos. Hasta orden 24 se verifica además la simetría en las tres partes del recuento de octaedros y la selección voraz de rectángulos disjuntos. Los parámetros $q$ de esta prueba son pequeños para permitir la enumeración. Las afirmaciones asintóticas se demuestran en el texto y no dependen de la simulación.
