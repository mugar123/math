# Dos longitudes para detectar las coordenadas fijas

28-XII-2026. Argumento candidato que quita la restricción de dimensión de [las inversiones en coordenadas](inversiones_coordenadas.md). Sirve con conjuntos fijos de tamaño variable y sin suponer que un umbral cubra las gráficas. La dispersión de los gráficos completos sigue siendo una hipótesis.

## Modelo y resultado

Sean X,Y dos conjuntos de n palabras de longitud D sobre {−1,1}. Las columnas coordenadas son ortonormales para la medida uniforme en X. Se da una ley de matrices monomiales ortogonales U_i de orden D tales que

1. U_i envía X biyectivamente a Y. Escribamos p_i x=U_i x. También en Y las columnas son ortonormales.
2. U_i+U_iᵀ=2Π_i, con Π_i la proyección sobre un conjunto F_i de coordenadas. Las palabras de X restringidas a F_i son distintas entre sí.
3. Para toda pareja x,y, se tiene Pr_i(p_i x=y)≤C/n, con C constante. Por ejemplo, sirven al menos n/C biyecciones de gráficos disjuntos y equiprobables.

**Proposición.** El sistema es imposible para n suficientemente grande en función de C.

La idea será observar un producto de longitud polinómica en log n para detectar la parte del conjunto F_i que tiene pocas oportunidades de recibir ruido de cambios de signo. Si no basta, hay mucha entropía en los bits de F_i que suelen recibir ruido. Se trata de un conjunto fijo de coordenadas de tamaño polilogarítmico en n. Esas coordenadas tienen una probabilidad apreciable de seguir en un conjunto algo mayor, pero todavía pequeño, durante una palabra corta. Para detectar los bits con esas palabras basta registrar las imágenes de coordenadas que salen del conjunto mayor y terminan en él.

## Los pasos aleatorios

Escribimos m=log n, en nats, y trabajamos para m grande. Como en la [primera prueba](inversiones_coordenadas.md), la permutación π_i bajo U_i es involutiva, fija F_i y forma pares con signos opuestos fuera de F_i. Además

    a_l=Pr_i(l∈F_i),       ∑_l a_l²≤C,       H(F_i)≥log(n/C).            (1)

En efecto, la media de x_l y_l si x es uniforme e y=p_i x es a_l por ortogonalidad. Las funciones x_l y_l son ortonormales en X×Y con la medida producto, y la densidad de la primera ley respecto a esa medida está acotada por C por la tercera condición. Esto da la suma de cuadrados por Bessel. El conjunto F_i identifica p_i porque y=p_i x es la única palabra de Y que coincide con x en F_i. Por la tercera condición los átomos tienen masa a lo sumo C/n.

Un paso aleatorio J es inactivo con probabilidad 1/2 y con la otra mitad toma un índice i según la ley dada. Si es inactivo, sean F(J)=∅ y R_J,T_J,π_J las identidades respectivas. En otro caso tómese F(J)=F_i, π_J=π_i,

    R_J(x,y)=(U_iᵀ y,U_i x),      (T_J v)_l=(−1)^{1_{l∈F_i}}v_{π_i l}.

La acción de R_J sobre los productos coordenada a coordenada x_l y_l es la de −T_J si el paso es activo, y la de T_J en los demás casos. Por tanto el producto de T se conoce a partir del producto de R y la paridad del número de pasos activos. Dado J en una posición, el bit B_l=1_{l∈F(J)} está siempre en una coordenada fijada por π_J cuando vale uno. Por (1),

    H(F(J)) ≥ (m−log C)/2.                                             (2)

Para t pasos independientes pongamos q_t(l)=Pr[(T₁…T_t 1)_l=−1], donde 1 es el vector de unos. El uso de pasos inactivos es importante. Si P es la media de las permutaciones de los pasos activos, entonces

    K=E T_J=(I+P)/2−diag(a)

tiene entradas no negativas, porque P_{ll}=a_l, y sumas de fila 1−a_l. Así

    q_t=(1−K^t 1)/2,     0≤q_t≤q_{t+1}≤1/2,       ||q_t||₂≤ t √C/2.      (3)

La última cota usa (1), la telescópica y que K es contracción en norma euclídea. Esta norma no está normalizada.

## Qué se puede registrar

Para una palabra de L pasos independientes numerados de izquierda a derecha consideremos

    M=T₁…T_L,        Z=R_{J₁}…R_{J_L}.

Se puede registrar M con entropía O(m²), independientemente de L. En efecto D≤n por ortonormalidad. Una lista fija de k=O(log(2D)) palabras de X distingue las 2D columnas de coordenadas con sus dos signos. Con una muestra aleatoria con reemplazo la probabilidad de confundir dos columnas diferentes con sus signos es 2^{-k} y una unión sobre pares da la existencia. Se toma otra lista para Y. En Z las dos transformaciones monomiales se distinguen con las imágenes de estas listas y la paridad del intercambio. Las dos usan la misma permutación subyacente. El producto de sus signos y la paridad dan M. El coste es a lo sumo 2k log n+log 2.

Para un conjunto fijo S de a lo sumo m^{O(1)} coordenadas podemos registrar la submatriz M[S,S] con entropía O(m log m). Para justificar que las imágenes que se van fuera de S no confunden el registro, usemos dos listas aleatorias independientes de O(log m) palabras de X,Y. Registrar también las palabras de entrada cuesta O(m log m). Dada la palabra de pasos, cada una de las dos transformaciones de Z usa en una coordenada l de S una columna de la familia de entrada, con su signo. Se compara su firma de salida con las 2|S| firmas de entrada en S. Una coincidencia falsa, incluso si la columna usada es de fuera de S, tiene probabilidad a lo sumo 2^{-k} para listas de tamaño k. Se toman listas suficientes para que la probabilidad total de error sea ≤m^{-3} por unión sobre las dos transformaciones y los pares de S. Se almacena un bit de fallo y en caso de fallo se añade el registro completo anterior, cuyo coste es O(m²) incluso como cota del logaritmo del número de posibilidades. En caso de éxito se recupera la submatriz usando los signos en las coincidencias y dejando en cero las filas sin imagen interna. Esto prueba la cota de entropía del registro exacto. No se suponen invariantes los índices de S.

## Una estimación de información por bits

Sea B=(B_l) un vector de bits sobre un conjunto de r coordenadas y supongamos que los datos disponibles dan un bit de prueba W_l para cada una. Se revelan los B_l en orden. En una rama del árbol de valores anteriores sea p la probabilidad condicional de B_l=1. Si en esa rama las probabilidades de W_l=1 condicionando además a B_l=1 y a B_l=0 difieren en al menos una constante c>0, la información de W_l sobre B_l es al menos c² min(p,1−p)/2. En efecto, en la media de entropías relativas contra la ley de W_l, el resultado menos probable tiene una distancia en variación total de al menos c/2 respecto de la mezcla. Aplicar Pinsker. Para ramas de probabilidad determinista se usa la cota cero.

Para min(p,1−p)≥1/(2r), la entropía binaria h(p) es a lo sumo O(log(2r)) min(p,1−p). La suma en las restantes ramas, ponderada por la probabilidad de sus pasados y sumada sobre las coordenadas, es O(log(2r)). Por la regla de la cadena y procesamiento de datos, si el test funciona salvo en ramas con suma ponderada de min(p,1−p) a lo sumo b, se sigue

    H(B) ≤ O_c(log(2r)) · (I(B;datos)+1+b).                             (4)

El caso sin coordenadas no precisa esta estimación.

## Primer tiempo

Fijar ε=1/16 y t=⌈m⁴⌉. Separar

    A={l:q_t(l)≥ε},       A⁺={l:q_t(l)≥ε/4} .

Ambos conjuntos tienen cardinal O_C(m⁸) por (3). Observemos M en una palabra de longitud t con el registro completo. Para un paso j, los datos son el registro y los índices de pasos estrictamente anteriores. Con ellos se conoce la fila l del producto T_j…T_t, por inversión del prefijo. Tomemos W_l=1 si su entrada no nula tiene signo negativo.

Dado el paso J_j, para una coordenada de fuera de A la probabilidad de W_l=1 es ≥1−ε si B_l=1. En efecto π_{J_j} fija l y la cola independiente tiene probabilidad q_{t−j}(l)<ε de cambio. Para B_l=0 esa probabilidad es q_{t−j}(π_{J_j} l)≤1/2, por (3), incluso si la permutación la lleva a A. Las cotas persisten dados valores anteriores de otros bits de F(J_j). Por (4), con b=0,

    H(F(J_j)∖A) ≤ O(m) ( I(J_j;M | J₁,…,J_{j−1})+1 ).

Se usó independencia del prefijo y log(2D)=O(m). Para obtener una cantidad o(m) se afina el término 1 en (4) en este primer tiempo. Basta cortar la entropía binaria en min(p,1−p)≥1/(2n²) en vez de 1/(2r). Como r≤D≤n las ramas restantes contribuyen a lo sumo n h(1/(2n²))=O(m/n). Así

    H(F(J_j)∖A) ≤ O(m) I(J_j;M | J₁,…,J_{j−1}) + O(m/n).

El lado izquierdo es independiente de j. Al promediar en j, la información se suma a lo sumo a H(M)=O(m²), así que

    H(F(J)∖A) = o(m).                                                 (5)

## Segundo tiempo

Tomemos L=⌈log³ m⌉ y registremos M[A⁺,A⁺] sobre palabras de longitud L. Sea η=ε²/100 y A₀={l:q_L(l)>η}. Por (3), |A₀|=O_C(L²). Para cada l∈A∖A₀, caminar desde l durante cualquier número s≤L de pasos por las permutaciones de los pasos lleva a A⁺ con probabilidad al menos ε. En efecto, escribiendo k para el punto alcanzado, la unión sobre un cambio en el primer tramo o el siguiente y la monotonía de (3) dan

    ε ≤ q_t(l) ≤ q_{s+t}(l) ≤ q_s(l) + E q_t(k)
      ≤ η + ε/4 + Pr(k∈A⁺)/2.                                       (6)

Lo mismo vale recorriendo a la inversa una palabra aleatoria por simetría de las permutaciones.

Fijemos j. Los datos son la submatriz registrada y el prefijo anterior a j. Desde una coordenada l de A∖A₀ se puede desandar el prefijo usando las permutaciones desde la última del prefijo hasta la primera. Si la coordenada inicial así obtenida pertenece a A⁺ y la fila correspondiente del registro tiene una entrada no nula, sabemos el signo del recorrido completo. Al quitar el signo del prefijo se obtiene el del trayecto desde l comenzando en j. Pongamos W_l=1 exactamente cuando se puede hacer esta lectura y el signo restante es negativo. En otro caso pongamos W_l=0.

Dado el paso J_j con B_l=1, el recorrido de ese paso deja fija l e invierte el signo. Por (6) el prefijo se puede desandar hasta una coordenada de A⁺ con probabilidad al menos ε. La cola independiente termina en A⁺ con probabilidad al menos ε y tiene probabilidad a lo sumo η de llevar signo negativo. Por tanto

    Pr(W_l=1 | J_j) ≥ ε(ε−η)               si B_l=1.

Para B_l=0 sólo se puede leer un signo negativo si la cola lo produce desde π_{J_j} l. Su probabilidad es ≤η salvo que π_{J_j} l∈A₀.

Apliquemos (4) a las coordenadas de A∖A₀. Dados los bits anteriores, pongamos v=Pr(π_{J_j} l∈A₀ | bits anteriores, B_l=0), con cero si el condicionamiento es nulo. Si v≤η, la probabilidad de W_l=1 dado B_l=0 en esa rama es ≤2η. La cota dada B_l=1 no cambia, pues prefijo y cola son independientes de todos los bits del paso. Por tanto hay una separación absoluta positiva. Las ramas con v>η tienen suma ponderada de min(p,1−p) a lo sumo

    η⁻¹ ∑_l E (1−p)v ≤ η⁻¹ ∑_l Pr(π_{J_j} l∈A₀) ≤ |A₀|/η .

Es esencial aquí que cada paso sea una permutación de las coordenadas, incluso si es un paso inactivo.

Por (4), log(2|A|)=O_C(log m) cuando A no es vacío. Al promediar en j y aplicar la regla de la cadena como antes,

    H(F(J)∩(A∖A₀)) ≤ O_C(log m) · ( m log m / L + 1 + L² ) = o(m).

Las coordenadas de A₀ cuestan O_C(L²)=o(m). Junto con (5) la subaditividad contradice (2). Queda probada la proposición.

## Alcance

La prueba descarta el modelo completo de permutaciones monomiales anterior incluso cuando D es comparable con n y aunque se permitan otras posiciones con producto escalar alto. No se ha supuesto que todos los F_i tengan el mismo tamaño. La dispersión requerida es de las biyecciones X→Y, sin quitar ninguna incidencia. Si se piden sólo marcas parciales y fuera de ellas las biyecciones se acumulan, (1) puede perder la cota de Bessel. Tampoco se sabe asignar coordenadas con estas propiedades a los emparejamientos de una tabla general.

## Comprobación finita

Ejecutar `python3 -B verifica_inversiones.py` desde esta carpeta. El [programa](verifica_inversiones.py), sin aleatoriedad, comprueba dos giros disjuntos entre listas de ocho palabras y cinco coordenadas. Se enumeran las palabras de pasos de longitud hasta cinco para la acción sobre los productos y la recuperación tras retirar el prefijo. Para las probabilidades se comparan las fórmulas con la enumeración exacta hasta longitud cuatro. Para ejercitar un registro restringido se usa ε=1/8, se elige con poca probabilidad uno de los dos giros y se registra sólo el par invariante de coordenadas 3 y 4. La [salida](verifica_inversiones.txt) documenta un control de las identidades finitas, sin sustituir el argumento asintótico.
