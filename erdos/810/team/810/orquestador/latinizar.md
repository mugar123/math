# Dificultad de imponer latinidad a las acciones

27-XII-2026. El agente principal observó una formulación de 810 mediante permutaciones g_i de un conjunto Ω y un conjunto común S de tamaño lineal. La condición es

    g_i g_j S ∩ g_j g_i S = ∅    para i≠j.                       (1)

La tabla asociada tiene dominio de fila B_i=g_i S y color g_i(y) para y∈B_i. Se puede llegar a (1) desde una tabla propia usando estados auxiliares para las columnas ausentes. Esta nota estudia el requisito adicional de que para todo y las imágenes g_i(y) sean distintas al variar i. Equivale a admitir las g_i como filas de una tabla latina tras completar el rectángulo latino por el teorema de König. Se prueba una barrera a imponerlo sin modificar los dominios de las filas.

## El problema exacto de las vacías

Sobre una matriz A de r filas y s columnas, llamemos compatible a un emparejamiento de celdas, ocupadas o vacías, tal que entre cualesquiera dos de ellas como máximo uno de los dos cruces está en A. El problema original propio consiste en dividir el soporte de A en O(r) emparejamientos compatibles, con s=O(r). Si las g_i son filas latinas en un conjunto de tamaño O(r), **también todas las celdas vacías** se dividen en O(r) emparejamientos compatibles. En efecto el color en cualquier celda (i,y) es g_i(y), tanto si y pertenece a B_i como si no. Repetir un color en (i,y),(j,z) cuando y∈B_j y z∈B_i contradice (1).

El recíproco es cierto cuando las filas tienen el mismo tamaño d≥r y s=O(r). Dar paletas disjuntas a los dos tipos de emparejamientos, ambos de cardinalidad total O(r). Preparar tres conjuntos disjuntos de estados, uno S de d elementos, uno Y para las s columnas, uno Z para todos los colores. Especificar g_i(y) como su color para todo y∈Y. Especificar g_i(S)=B_i mediante una coloración de las incidencias (i,y∈B_i) con d colores por König, que existe pues los grados son a lo sumo d. Para cada s₀∈S tomar g_i(s₀) igual al y de esa fila correspondiente al color s₀ de la coloración de König. Cada fila usa valores distintos y las entradas de cada columna son distintas. Todas las condiciones de (1) ya están fijadas y se cumplen.

Aumentar el conjunto de estados si es preciso hasta un tamaño M=O(r) con M−s−d≥2r. Completar las permutaciones una fila cada vez. Al asignar los M−s−d símbolos aún libres de esa fila a sus posiciones vacías, prohibir todo conflicto con las entradas ya prescritas o asignadas de las otras filas. En cada posición quedan a lo sumo r−1 valores prohibidos y cada valor tiene a lo sumo r−1 posiciones prohibidas, pues se trata de permutaciones parciales. El grafo bipartito restante tiene grado mínimo superior a media parte y por ello un emparejamiento perfecto. El rectángulo completado se amplía luego a un cuadrado latino por König.

Había propuesto inicialmente completar por Hall sin prescribir nada en las celdas vacías. El agente principal señaló el fallo. Las imágenes de los elementos de B_j que no pertenecen a B_i también aparecen en (1). Por tanto es necesario controlar esas posiciones antes de usar Hall.

## Un parche que sólo admite el requisito original

**Proposición.** Para todo r suficientemente grande existe una matriz de orden r con exactamente m=⌊r^(2/3)⌋ unos por fila tal que sus unos se dividen en O(r) emparejamientos compatibles, mientras que cualquier emparejamiento compatible, incluso uno de celdas vacías, tiene a lo sumo O(r^(2/3) log r) entradas. En consecuencia las celdas vacías necesitan Ω(r^(4/3)/log r) emparejamientos compatibles. Lo mismo vale en cualquier restricción a una proporción positiva de las filas.

**Demostración.** En cada celda tomar una variable uniforme independiente en [0,1]. Usar las m menores de cada fila para definir la matriz A. Con probabilidad que tiende a uno, las matrices A⁻ y A⁺ dadas por los umbrales

    p₋ = (1/2)r^(−1/3),         p₊ = 2 r^(−1/3)

satisfacen A⁻⊆A⊆A⁺. En efecto el número de celdas bajo cada umbral en cada fila es binomial y la probabilidad individual de falla es exp(−Ω(r^(2/3))) por Chernoff.

Para A⁻, fijado un emparejamiento de t celdas de la tabla completa, los pares de cruces de sus diferentes parejas usan celdas disjuntas. La probabilidad de compatibilidad es exactamente (1−p₋²)^(t(t−1)/2). Existen a lo sumo r^(2t) emparejamientos. Tomando t=⌈32 r^(2/3) log r⌉, con logaritmo natural, la probabilidad de que alguno de tamaño t sea compatible tiende a cero. Esto da el mismo tope para A por monotonía.

Para A⁺ dividir las r² celdas del tablero en r diagonales, tomando el desplazamiento cíclico entre la fila y la columna como índice. En cada diagonal retener sólo los unos de A⁺. Sus tamaños M son simultáneamente a lo sumo 3r^(2/3) con probabilidad que tiende a uno, de nuevo por Chernoff. Fijada una diagonal y condicionadas sólo sus entradas, unir dos unos de ella si los dos cruces están ocupados en A⁺. Resulta exactamente el grafo aleatorio independiente G(M,p₊²), por la disjunción de las celdas de cruce. No se requiere independencia entre distintas diagonales.

Fijemos K=100. En un grafo así, un conjunto de u vértices con grado mínimo inducido al menos 2K tiene u≥2K+1 y abarca al menos Ku aristas. La probabilidad de que exista uno de tamaño u se acota por

    binom(M,u) binom(u(u−1)/2,Ku) p₊^(2Ku)
    ≤ [ (e M/u) (e u p₊²/(2K))^K ]^u
    ≤ [ e (6e/K)^K (u/(3r^(2/3)))^(K−1) ]^u.

El último paso usa M≤3r^(2/3) y p₊²=4r^(−2/3). Para u≤r^(1/3) el corchete es O(r^(−33)) y para u>r^(1/3) está acotado por una constante fija menor que 1/2. Al sumar sobre u y las r diagonales la probabilidad sigue tendiendo a cero. Los grafos de conflicto admiten por ello una coloración con 2K colores, eliminando un vértice de grado menor que 2K cada vez y reinsertando en orden inverso.

Con paletas separadas por diagonal se obtienen a lo sumo 2Kr emparejamientos compatibles para los unos de A⁺. Restringirlos a los unos de A da el primer resultado. En cualquier proporción positiva de filas hay Ω(r²) celdas vacías, y todo emparejamiento compatible sobre ellas sigue estando acotado por t, lo que da la última afirmación. □

## Efecto sobre hipotéticos ejemplos densos

Supóngase que existe una familia densa para 810. El corte, la reducción a propia y el recorte de filas permiten retener r filas lineales de tamaño común d≥r y O(r) columnas, con O(r) colores. A la derecha de cada una de esas tablas añadir un parche de la proposición sobre r columnas nuevas y con colores nuevos. Las filas siguen siendo del mismo tamaño. La densidad y el cociente entre paleta y número de filas siguen siendo de orden constante. Un rectángulo con repetición de color tendría ambas columnas en el mismo bloque, lo que es imposible.

Por la proposición, ninguna familia latina de O(r) estados puede conservar exactamente estos dominios, ni siquiera tras restringir a una proporción positiva de filas. El parche sólo tiene o(r²) unos, así que **eliminar más celdas** sí podría esquivar esta barrera. Esta observación critica la extensión universal con dominios fijos y deja abierta la obtención de una tabla distinta, de densidad positiva, que admita el requisito latino. Tampoco resuelve 810.

## Control finito independiente del parche

El programa `python3 latin_template.py` busca plantillas donde sí se cumple el requisito latino. Para D_i={i,i+1} sobre seis residuos encuentra una tabla latina L que satisface L(i,D_j)∩L(j,D_i)=∅ en i≠j. El programa comprueba las condiciones del testigo al encontrarlo. Las potencias directas dan otros ejemplos con densidad (1/3)^k que tiende a cero. Este ensayo sólo distingue la barrera asintótica de una prohibición formal para cualquier orden.
