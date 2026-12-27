# Restricciones y amplificación de densidad

27-XII-2026. Sea α el supremo, sobre constantes C y familias de ejemplos bipartitos propios de partes de tamaño n→∞ y a lo sumo Cn colores, de la densidad límite alcanzable. Se permiten subsucesiones. La pregunta afirmativa de 810 implica α>0, y α=0 bastaría para refutarla. El límite local da α≤1/2.

## Los bloques cercanos al supremo pueden ser casi uniformes

En toda sucesión con coste C fijo y densidad límite d, cada elección de S,T de medidas relativas acotadas inferiormente cumple densidad ≤α+o(1) en S×T. En efecto al igualar los tamaños de las partes en el tamaño menor por muestreo aleatorio de la parte mayor existe una restricción que conserva la densidad, y el cociente de colores entre tamaño de la parte sigue acotado. Si d≥α−ε, se sigue

    limsup sup_{S,T} |e(S,T)−α|S||T|| / n² ≤ ε.

Para la desigualdad superior basta extraer una subsucesión en la que ambas medidas relativas estén acotadas inferiormente o alguna tienda a cero. La desigualdad inferior se obtiene aplicando la superior a los otros tres rectángulos de la partición definida por S,T y restando de la densidad total. Esto deja un obstáculo a los incrementos de densidad por cajas macroscópicas. En una familia que alcanza α exactamente con C fijo, el límite de corte tiene que ser la constante α. Para familias que sólo se acercan, C puede depender de ε.

## Imposibilidad de amplificar sólo con coordenadas de color coincidentes

En una potencia finita de una matriz A de densidad d≤1/2, es natural definir el soporte en X^k × Y^k por una condición sobre la matriz M de estados M_{ij}=A(x_i,y_j). Para cada patrón aceptado L se puede escoger una permutación π_L con L_{i,π_L(i)}=1 y codificar la nueva arista por L y por los k colores de esas posiciones. El coste sigue siendo O_k(n^k) colores si el coste inicial era O(n). Para dos aristas diagonales del mismo patrón y colores, y con coordenadas distintas, los estados de las dos cruces en (i,π_L(i)) no pueden ser ambos uno. La condición puramente combinatoria que permite concluir usando sólo esta incompatibilidad es

    para cada patrón L aceptado, y para todo par de patrones U,V aceptados,
    existe i con U_{i,π_L(i)}=V_{i,π_L(i)}=1.                     (*)

Las coincidencias de coordenadas entre las dos aristas añadirían casos al verificar una construcción. Basta (*) para descartar el aumento de densidad de este criterio aun ignorando esos casos.

**Proposición.** Toda familia de patrones que satisface (*) tiene densidad a lo sumo d al evaluar M sobre tuplas uniformes independientes, incluso si se admiten criterios de aceptación adicionales que dependen de los vértices.

En efecto fije un solo L aceptado. Los subconjuntos de [k] que indican los unos de U en la transversal π_L forman, al variar U aceptado, una familia intersectante. Para la matriz M aleatoria, esos k indicadores son independientes Bernoulli(d) porque las coordenadas de filas y columnas se usan una sola vez. La medida p-sesgada de cualquier familia intersectante de subconjuntos de [k] es a lo sumo p para p≤1/2. Una prueba autocontenida consiste en tomar N→∞, m=⌊pN⌋ y los m-subconjuntos de [N] cuya intersección con [k] está en la familia. Esta familia uniforme también es intersectante. En cada orden circular de [N] aparecen a lo sumo m intervalos aceptados de longitud m. En efecto, dado uno de ellos que empieza en el índice cero, los demás deben empezar en uno de ±1,…,±(m−1), y los índices j y j−m no pueden ambos servir para cada 1≤j<m. Promediando un orden circular uniforme, la proporción aceptada es ≤m/N. La intersección con [k] tiende al producto Bernoulli(p), lo que prueba la cota. El caso p=0 es inmediato.

La proposición no excluye transformaciones que usen otras restricciones sobre las cruces, por ejemplo relaciones entre coordenadas distintas impuestas por el propio color. Sólo identifica dónde debería entrar información nueva.
