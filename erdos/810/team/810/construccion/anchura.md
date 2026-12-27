# Obstrucción a construcciones por dígitos de anchura acotada

27-XII-2026. **Resultado para una clase especial de construcciones bipartitas propias de 810.** No se exige que todas las posiciones usen la misma regla. El argumento usa Ramsey finito y un hecho elemental sobre semigrupos finitos, demostrado abajo.

## Enunciado

Fijar un alfabeto Σ de tamaño q≥2 y una anchura w≥1. Una tabla de orden n=q^m tiene las filas, columnas y símbolos indexados por palabras de m letras de Σ. Sean E las ternas (x,y,z) para las que se ocupa la celda (x,y) con el símbolo z. Se supone que dos coordenadas determinan a lo sumo una terna y que no existe un rectángulo completo con dos símbolos opuestos iguales.

Supóngase que E está reconocido por un grafo dirigido por capas de la 0 a la m, con a lo sumo w estados por capa. Cada arista de la capa i−1 a la capa i lleva una etiqueta (a,b,c)∈Σ³. Se acepta una terna si hay un camino desde algún estado inicial hasta algún estado final que lee las m etiquetas correspondientes, en orden. Se admite no determinismo, cambios arbitrarios de reglas entre posiciones y grafos distintos para cada m.

**Teorema.** Hay un entero B=B(w,q) tal que

    |E|/q^{2m} ≤ (1−q^{−2B})^{⌊m/B⌋}.

En particular este modelo no da densidad positiva uniforme. La cota es incluso una potencia negativa de n para q,w fijos, con un exponente que no se intenta optimizar.

## Grafo útil y relaciones

Se borran estados y aristas que no intervienen en ningún camino aceptado. Cada estado restante admite un prefijo desde el inicio y un sufijo hacia el final. Se pueden numerar los estados de cada capa por etiquetas distintas de [w], sin que tengan que significar lo mismo en las distintas capas.

Para un intervalo de posiciones (i,j] y una palabra u de j−i pares de letras de Σ, sea R_{ij}(u) la relación en [w]×[w] que contiene (a,b) si hay un camino del estado a en la capa i al estado b en la capa j cuya proyección sobre las dos primeras coordenadas es u. Denotaremos por producto de relaciones la concatenación de caminos de izquierda a derecha. Entonces

    R_{ik}(uv) = R_{ij}(u) R_{jk}(v).

Escribamos S_{ij} para el conjunto de relaciones que se obtienen al variar u. Hay a lo sumo 2^{w²} relaciones posibles y a lo sumo 2^{2^{w²}} valores posibles para S_{ij}. Siempre S_{ik}=S_{ij} S_{jk}, con producto de conjuntos.

## Un hecho de semigrupos

Sea S un semigrupo finito no vacío de relaciones en [w] en el que ninguna relación sea vacía. Existe e∈S idempotente tal que G=e S e es un grupo con identidad e. En efecto, sea I un ideal bilateral no vacío minimal por inclusión. Para x∈I alguna potencia es idempotente, pues la sucesión de potencias es eventualmente periódica y basta tomar un exponente suficientemente grande múltiplo del período. Llámese e a esa potencia. Para g∈e S e, el ideal S¹ g S¹, donde se permite adjuntar una identidad, está contenido en I, luego coincide con I. Así e=u g v para u,v∈S¹. Multiplicando por e a ambos lados se tiene e=(e u e) g (e v e) dentro del monoide finito e S e. En un monoide finito, si a b es la identidad entonces b a también lo es, por la sobreyectividad de la multiplicación a izquierda por a. Aplicado dos veces, esto muestra que g es invertible en e S e. Finalmente, como e no es vacía y e²=e, su grafo finito tiene un vértice a con (a,a)∈e. En efecto se pueden tomar caminos de longitud arbitraria en e porque e^l=e, luego hay un ciclo y por idempotencia se obtiene un lazo.

## No puede haber una ventana larga con proyección completa

Fijar L con q^L>2^{w²}. Sea K=2^{2w²}, de modo que K≥|G|² para cualquier grupo de relaciones como el anterior. Por el teorema finito de Ramsey existe un entero N tal que coloreando los pares de N puntos con hasta 2^{2^{w²}} colores se obtiene un subconjunto monocromático de tamaño 3K+1. Tómese B=N L.

Supóngase por contradicción que en una ventana de B posiciones consecutivas toda palabra de B pares de letras se realiza como proyección de algún camino en el grafo útil. También en cada subintervalo se realiza toda palabra de pares, pues se la puede prolongar a la ventana completa. Elíjanse en ella N cortes distanciados por L posiciones, coloreando los pares i<j por S_{ij}. Por Ramsey hay 3K+1 cortes consecutivos en el orden de la selección, no necesariamente en las capas originales, tales que para cualesquiera dos de ellos S_{ij}=S es el mismo conjunto. Como S S=S y ninguna de sus relaciones es vacía, se aplica el hecho de semigrupos. Fíjense e,G,a como arriba.

Agrupar los 3K intervalos sucesivos entre cortes seleccionados en K bloques de tres intervalos. En cada bloque efectuamos la construcción siguiente, independiente de los demás.

1. En el intervalo central de longitud l≥L, alguna relación r∈S se realiza en más de q^l palabras u de pares, ya que q^{2l}/|S|>q^l.
2. En el intervalo izquierdo se elige una palabra de pares con relación e. En el derecho se elige otra con relación g, donde g es el inverso de e r e en G. Ambas existen por la homogeneidad de los cortes. Como e r g=(e r e)g=e, hay estados c,d tales que (a,c)∈e, (c,d)∈r y (d,a)∈g. Fijamos caminos con esas etiquetas de pares y con esos extremos en los dos intervalos exteriores del bloque.
3. Para cada una de las más de q^l palabras del intervalo central que producen r se elige un camino de c a d. Dos de esas palabras distintas, digamos (x,y) y (x',y'), tienen la misma palabra de símbolos por el principio del palomar. Deben verificarse x≠x' e y≠y'. De lo contrario, al añadir un mismo prefijo y sufijo aceptables a ambos caminos se obtendrían dos ternas globales distintas con dos coordenadas iguales. Así el bloque da dos caminos de a a a con la misma palabra de símbolos y diferentes palabras de filas y de columnas.
4. Si se cruzan las dos palabras de pares en el intervalo central, las relaciones resultantes son s,t∈S. Manteniendo las palabras exteriores de pares, los cruces tienen en todo el bloque relaciones e s g y e t g. Éstas pertenecen a G, pues e s g=(e s e)g y lo mismo vale para t. No se exige que los colores de los cruces coincidan con los de los caminos iniciales.

Hemos obtenido K elementos de G×G en el orden de los bloques, uno por pareja de relaciones cruzadas. Entre los K+1 productos prefijos, incluyendo el vacío, hay dos iguales. En el grupo, el producto en el tramo no vacío entre esos dos prefijos es por tanto (e,e). A través de ese tramo se concatenan las dos opciones originales, ambas de a a a, para obtener dos caminos con la misma palabra de símbolos. Las dos palabras cruzadas se realizan también por caminos de a a a porque (a,a)∈e. Fijamos el mismo prefijo global hasta el primer estado a del tramo y el mismo sufijo desde el último estado a. Son posibles por utilidad de los estados. Las cuatro ternas aceptadas dan un rectángulo completo con símbolos iguales en una diagonal. Las filas y columnas son distintas por el paso 3. Contradicción.

## Conteo

En consecuencia, en cada ventana de B posiciones consecutivas falta al menos una palabra de B pares en la proyección. Tomar ⌊m/B⌋ ventanas disjuntas da la cota anunciada, porque toda palabra global de pares aceptada evita en cada ventana su patrón ausente, y cada palabra de pares determina como mucho una de símbolos. □

## Ejemplos y limitaciones

El modelo comprende reglas por dígitos con acarreo en un conjunto fijo de estados y condiciones de soporte verificables con memoria fija. También cubre relaciones reconocibles con aristas no deterministas, sin que haga falta recuperar los colores en línea. El parámetro B depende de w y q y puede ser enorme. No hay aquí una cota para coloraciones arbitrarias, que pueden requerir anchura creciente bajo cualquier orden de lectura de los dígitos.
