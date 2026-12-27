# Ampliación de columnas con cobertura de todo el tablero

27-XII-2026. Partimos de una tabla propia con r filas, n columnas y a lo sumo Cn colores, sin rectángulos completos con diagonal repetida. Supondremos que cada fila tiene exactamente pn unos, con p≥p₀>0. De una tabla densa se obtiene esta situación por recorte de filas y de unos. El grafo de las cruces usa únicamente los unos.

**Proposición.** Para cada q≥2 entero y M=n^q hay una tabla con las mismas r filas y M columnas, cuyo número de unos en **cada** fila es al menos

    (1−K/q) M,

con K dependiente sólo de p₀. Las rM celdas, **incluidas las vacías**, se dividen en (Cq+⌈r/n⌉+1)M o menos emparejamientos compatibles. En particular las permutaciones de las filas pueden elegirse latinas tras aumentar el espacio, por [latinizar.md](latinizar.md), cuando las filas amplificadas tienen tamaño al menos r. Para r de orden n y q fijo suficientemente grande esta última hipótesis es automática si n es grande.

Esta es una variante de la [ampliación de columnas del principal](../../../review/versions/columns-input.md). El coste lineal en q para colorear está en el orden mínimo compatible con la proporción de celdas vacías.

## Una familia de palabras

En el cubo booleano de q coordenadas se busca una familia D con las propiedades siguientes.

* D contiene la palabra cero y todas las palabras de peso uno.
* Cada palabra de peso positivo admite algún predecesor en D, obtenido cambiando un único uno a cero. También se exige para las propias palabras de D.
* La medida de D en la ley producto de Bernoulli(p) es a lo sumo K/q.

Hay una prueba por bloques. Sea a=exp(−p₀/2), b=1−a. Se usan L bloques disjuntos sucesivos de tamaños

    m_j = ⌊q b a^j⌋,         0≤j<L,

donde L es el primer índice con q b a^L<1. Su suma es a lo sumo q, y no hacen falta los índices sobrantes. En cada bloque j se escoge una familia D_j incluyendo cada palabra local independientemente con probabilidad 1/m_j. Las elecciones son independientes entre bloques. Una palabra completa tiene éxito en el bloque j si al cambiar un solo uno a cero en él se obtiene una palabra local de D_j. En un vector Bernoulli(p), la probabilidad media de fracaso, contando también la elección aleatoria de D_j, vale

    (1−p/m_j)^{m_j} ≤ exp(−p₀) = a².

Incluimos en D toda palabra que en algún j esté localmente en D_j y haya fracasado en todos los bloques anteriores. Si una palabra tiene algún éxito, al efectuar el cambio del primero llega a D. Para cada palabra no nula sin éxitos añadimos a D uno cualquiera de sus predecesores. Por último incluimos el cero y los pesos uno.

El coste medio de la primera parte es como máximo

    ∑_{j<L} a^{2j}/m_j ≤ 2/(q b²),

pues m_j≥q b a^j/2. Al añadir manualmente los predecesores de los fracasos totales, la masa de cada predecesor es (1−p)/p veces la de la palabra, si p<1. Para p=1 la masa añadida en este paso es cero. El coste medio es por ello a lo sumo

    a^{2L}/p₀ ≤ 1/(p₀ q² b²).

La masa del cero y los pesos uno está acotada por (q+1)(1−p₀)^{q−1}. Esto demuestra la existencia de D con las tres propiedades.

## Colorear los ceros y los unos

Para una fila x y una tupla v de q columnas, la palabra w indica en qué coordenadas la fila x tenía un uno. Se acepta la celda si w∉D. La distribución de w en una fila al recorrer las tuplas, incluidas las repeticiones, es la del enunciado anterior.

Para cada w no nula, aceptada o no, se elige un pivote i con w_i=1 cuyo predecesor esté en D. Como etiqueta se usa i, la tupla sin v_i y el color de la entrada original (x,v_i). Hay a lo sumo CqM etiquetas. Cada una es un emparejamiento, y para que los dos cruces de dos celdas suyas estuvieran aceptados ambos bits en i tendrían que seguir siendo uno. En tal caso en la tabla original habría un rectángulo completo con diagonal repetida.

Para w nula se usa otra paleta, con etiquetas (v₂,…,v_q,x+v₁ mod m), numerando desde cero filas y columnas y tomando m=max(r,n). Son emparejamientos. En un cruce de celdas de la misma etiqueta la palabra tiene como máximo un uno, así que ninguno de los cruces está aceptado. El coste es m n^{q−1} etiquetas. Esta prueba controla los conflictos de todas las celdas vacías, incluso las que proceden de palabras no nulas.

## Por qué el coste de la paleta es esencial

En cualquier tablero de r por M, si se cubren **todas** las celdas con L emparejamientos compatibles y la fracción de vacías es η, entonces

    M/L ≤ 2η + 1/r.

En efecto, sean d_z los tamaños de los emparejamientos. Cada pareja de celdas de uno de ellos necesita al menos una vacía en los dos cruces. Cada vacía puede usarse de esta forma para a lo sumo r etiquetas, pues al fijar su columna hay r celdas y cada una tiene una sola etiqueta. En una misma etiqueta determina a lo sumo una pareja, pues la fila y la columna especificadas aparecen a lo sumo una vez. Por Cauchy–Schwarz,

    ((rM)²/L − rM)/2 ≤ ∑_z binom(d_z,2) ≤ r² M η.

La misma cuenta para una cobertura sólo de las celdas aceptadas da (1−η)² M/L ≤ 2η+(1−η)/r. En ambos casos η=O(1/q) y r≥q exigen Ω(qM) etiquetas. Por tanto no cabe hacer tender η a cero conservando una constante uniforme en la paleta. La ampliación sigue siendo rectangular y no implica el resultado en anchura lineal requerido por 810.
