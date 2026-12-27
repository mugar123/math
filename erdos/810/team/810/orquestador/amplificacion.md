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

## Resultado más fuerte para una base cuasialeatoria

Sea 0<p<1/2 y A_n una sucesión de matrices binarias n×n con norma de corte normalizada de A_n−p convergente a cero. Fijemos k y una familia F de subconjuntos de [k]. En X^k × Y^k inclúyase una arista (u,v) exactamente si el conjunto de índices i con A_n(u_i,v_i)=1 pertenece a F. La densidad tiende a su medida p-sesgada μ_p(F).

**Proposición.** Si μ_p(F)>p, todo emparejamiento sin cruces dobles de esta nueva matriz de la forma

    u ↦ (π₁(u₁),…,π_k(u_k))       para u en un subconjunto U de X^k

tiene tamaño o(n^k), uniformemente en todas las permutaciones π_i y en U. En particular no se puede colorear el soporte con O(n^k) clases de esta forma. No se requiere que las permutaciones correspondan a los colores originales. Se permite que el dominio U dependa de todas las coordenadas simultáneamente.

**Prueba.** Para el índice i, sobre dos variables a,b de X, sea Q_i^{st}(a,b) el indicador de

    (A_n(a,π_i(b)), A_n(b,π_i(a))) = (s,t).

Las sumas Q_i^{10}+Q_i^{11} y Q_i^{01}+Q_i^{11} convergen a la constante p en norma de corte, uniformemente en las permutaciones. Por compacidad de los graphons, se puede extraer una subsucesión tal que cada kernel simétrico Q_i^{11} converge en corte a una función medible h_i, tras una reordenación de las dos copias de X en el índice i por la misma biyección. Esta reordenación se aplica también a U. Por sustracción las demás funciones convergen a

    q_i^{11}=h_i,    q_i^{10}=q_i^{01}=p−h_i,    q_i^{00}=1−2p+h_i.

Todos los límites son no negativos casi en todas partes, por integración en rectángulos.

En dos tuplas u,u' uniformes, fijada una pareja de patrones cruzados J,K, la probabilidad de u,u'∈U y de esos patrones es la integral

    ∫ 1_U(u)1_U(u') ∏_i Q_i^{J_i,K_i}(u_i,u'_i).

Aquí J_i y K_i son bits de pertenencia. Reemplazar cada Q por q cuesta o(1) en la integral, incluso si U varía. En efecto, se reemplaza un índice cada vez y para él se fijan todas las demás variables. Los dos indicadores de U restringen un rectángulo en las dos variables restantes.

Poner c=min(p/2,1−2p)>0. En cada pareja de puntos fuera de un conjunto nulo, sea E el conjunto de índices con h_i≥p/2. En esos índices pueden elegirse los dos estados iguales con pesos ≥c. En los restantes se puede elegir cualquiera de 00,01,10 con peso ≥c. Para cada E existe una pareja J,K en F con J∩E=K∩E y (J∩K) fuera de E vacío. En efecto, por condicionamiento sobre los bits de E hay una fibra de F en la que la medida p-sesgada en los índices restantes es mayor que p. Esa fibra contiene dos subconjuntos disjuntos por el argumento de orden circular de la sección anterior. Se permiten dos copias del vacío.

En consecuencia la suma de ∏ q_i^{J_i,K_i} sobre todas las parejas J,K de F es ≥ c^k en casi todo punto. Las integrales muestran que la probabilidad de u,u'∈U con ambas cruces presentes es al menos

    c^k (|U|/n^k)² − o(1).

Si el emparejamiento es admisible dicha probabilidad es ≤1/n^k por ser necesario u=u'. Esto contradice |U|≥ε n^k en cualquier subsucesión con ε fijo, lo que prueba la uniformidad. □

**Alcance.** La proposición resuelve el caso de la misma correspondencia de índices en el soporte y en los emparejamientos. Si para cada clase cromática se permite además una permutación de coordenadas, pueden aparecer ciclos de dos índices que emparejan el primer bit de una cruz con el segundo de la otra. Ya no se sigue de modo inmediato que la fibra elegida sea intersectante. Tampoco se requiere en 810 que las clases de una matriz ampliada actúen por coordenadas.

## Resultado para cualquier coloración de un soporte booleano completo

El siguiente argumento elemental elimina toda hipótesis sobre la forma de los emparejamientos de la sección anterior y permite bases no cuasialeatorias.

**Teorema.** Sean A_n matrices binarias n×n tales que para algún p<1/2 se cumple, uniformemente en todas las partes S,T,

    e_{A_n}(S,T) ≤ p |S| |T| + o(n²).

Fijemos k y una familia F de subconjuntos de [k]. En X^k × Y^k sea G_n el grafo que incluye exactamente aquellas celdas (u,v) para las que el conjunto L de índices i con A_n(u_i,v_i)=1 pertenece a F. Para cualquier patrón L∈F que contenga al menos un cero, todo emparejamiento sin cruces dobles en G_n contiene o(n^k) de sus aristas de patrón L.

**Demostración.** Si hubiera ε n^k aristas del mismo patrón L en un emparejamiento, fijemos i con L_i=0 y fijemos por promedio todos los índices de u distintos de i. Conservamos al menos ε n aristas. Los valores u_i son distintos por la propiedad de emparejamiento. Los valores v_i también han de ser distintos, pues en caso de repetir uno, cada uno de los dos cruces tendría exactamente el patrón L. En efecto en las coordenadas distintas de i las filas son iguales, y en i las columnas serían iguales.

Tomemos como S,T respectivamente los valores así obtenidos de u_i,v_i, con m=|S|=|T|≥ε n. Los m pares de S×T en el emparejamiento son ceros de A_n. En cada pareja de pares, al menos uno de los dos lugares cruzados ha de ser uno de A_n. En otro caso las dos cruces en G_n tendrían el patrón L, pues las filas coinciden fuera de i. Por tanto

    e_{A_n}(S,T) ≥ m(m−1)/2,

en contradicción con la hipótesis uniforme y p<1/2. □

Si G_n admite una coloración propia en O(n^k) colores con todos los cuadriláteros arcoíris, el número total de aristas de patrones distintos del de todos unos es o(n^{2k}). En particular, si la densidad de A_n tiende a un valor d>0, la inclusión en F de cualquier patrón distinto de todos unos sería imposible, ya que cada patrón L aporta densidad límite d^{|L|}(1−d)^{k−|L|} positiva. Se puede quitar la hipótesis de que la coloración sea propia sin eliminar aristas del soporte. En cada clase de color, extraer un emparejamiento tras marcar las aristas sobrantes por estrella como en graphon.md. Los emparejamientos supervivientes siguen siendo sin cruces dobles con respecto al soporte original porque las cuatro aristas del cuadrilátero estaban en él. La pérdida total es o(n^{2k}).

La hipótesis con p<1/2 se cumple para todos los ejemplos básicos si α<1/2, tomando p=α. En el caso α=1/2 el mismo argumento obliga a que, si se usara algún patrón con cero, hubiera bloques lineales de densidad tendiente a 1/2. Toda la conclusión trata soportes booleanos completos. Eliminar celdas de manera adaptativa antes de colorear puede quitar las cruces usadas en la prueba, así que esta variante sigue abierta.
