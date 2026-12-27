# Una barrera para el conteo por operaciones latinas formales

27 de diciembre de 2026. La observación concierne al caso general de 810. Explica por qué recurrir únicamente a identidades formales de las tres operaciones de una tabla latina no fuerza un rectángulo. No proporciona una construcción de órdenes finitos y densidad positiva.

## El grafo de las cruces

En un sistema lineal tripartito $H\subseteq X\times Y\times Z$, consideremos sobre el tablero **completo** $X\times Y$ un grafo $D$. Unimos $(x,y)$ con $(x',y')$ cuando $x\ne x'$, $y\ne y'$ y existen dos ternas

$$
 (x,y',z),\quad (x',y,z)\in H.
$$

Así, un conjunto independiente del tablero evita rectángulos con las dos diagonales indicadas por $H$, incluso si las otras dos posiciones de color $z$ no pertenecen a la selección. En particular, si $H$ es una tabla latina completa, colorear cada celda elegida con su símbolo original da una selección admisible para 810.

## Construcción libre

Empezamos con conjuntos de generadores de cada parte y ninguna terna. En cada paso tomamos dos vértices de partes distintas cuya pareja no pertenece todavía a una terna e introducimos la terna completando el par mediante un vértice **nuevo** de la tercera parte. Las tres posibilidades corresponden al producto de una tabla latina y a sus dos divisiones. Con generadores numerables, una enumeración justa de los pares aún pendientes lleva a una tabla latina numerable.

**Lema.** En cualquier construcción de este tipo el grafo $D$ es un bosque. Más aún, cada componente contiene a lo sumo una celda del tablero formado por los generadores iniciales de $X,Y$.

**Demostración.** Inicialmente las celdas están aisladas. Si se introduce un símbolo nuevo, su única aparición todavía no genera una arista de $D$. Si se introduce una fila nueva $x$ mediante $(x,y,z)$, todas las nuevas aristas de $D$ tienen la forma

$$
 \{(x,y'),(x',y)\}
 \qquad \text{para }(x',y',z)\text{ anterior}.
$$

Por linealidad hay a lo sumo una por cada columna $y'$. Así cada celda nueva tiene a lo sumo un vecino anterior y ninguna vecina nueva. El caso de una columna nueva es simétrico. No se crea un ciclo ni se unen dos componentes antiguas. En el límite numerable cualquier ciclo o camino finito que refutara la afirmación habría aparecido en una etapa finita. $\square$

## Consecuencia probabilística

Se bicolorea cada componente por paridad de la distancia, eligiendo independientemente con probabilidad $1/2$ el color de un vértice en cada componente. La ley resultante no depende de la elección de las raíces. Es invariante bajo todos los automorfismos del sistema que preserven las tres partes. La selección de un color tiene probabilidad marginal $1/2$ en **toda** celda y las selecciones en el tablero inicial de generadores son Bernoulli independientes de parámetro $1/2$. La selección sigue siendo admisible tras un adelgazamiento independiente de las celdas que reduzca la marginal a cualquier $\delta\in[0,1/2]$.

En particular, cualquier suma finita de pesos no negativos sobre celdas de la tabla libre admite una selección admisible de peso al menos la mitad del total. Tampoco basta imponer intercambiabilidad bajo automorfismos, marginales constantes y aleatoriedad independiente en todo tablero de generadores libres. Para cerrar la obstrucción en 810 hay que explotar identificaciones forzadas por la **finitud y el tamaño** de las partes, o alguna restricción global adicional que no sobreviva a este modelo.

La diferencia cuantitativa es grande. Un sistema finito creado por adiciones libres tiene a lo sumo $|X|+|Y|+|Z|$ ternas. El modelo no alcanza el régimen cuadrático ni prueba que sus distribuciones locales admitan aproximaciones por tablas latinas finitas de densidad positiva.
