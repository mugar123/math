# Inversión de signos por permutaciones de las coordenadas

28-XII-2026. Argumento candidato para el modelo geométrico de [giros con signo](../../../notes/signed-rotations.md). Se permiten dos listas distintas y un conjunto de coordenadas fijas distinto en cada giro. La prueba combina la información que se conserva sobre cada uno de esos conjuntos con el coste de describir un producto de giros usando unas pocas palabras de la lista.

## Modelo

Sean X,Y dos familias de n palabras de longitud D sobre {−1,1}. Las D columnas coordenadas son ortonormales para la medida uniforme en X. Se da una ley de matrices monomiales ortogonales U_i de orden D con las propiedades siguientes.

* U_i envía X biyectivamente a Y. Escribamos p_i x=U_i x. También en Y las columnas son ortonormales.
* U_i+U_iᵀ=2Π_i, con Π_i la proyección sobre un conjunto F_i de coordenadas. Las palabras de X restringidas a F_i son distintas entre sí.
* Para toda pareja x,y, se tiene Pr_i(p_i x=y)≤C/n con C constante. Por ejemplo, sirven al menos n/C biyecciones de gráficos disjuntos y equiprobables.

No se requiere que |F_i| sea constante en el primer resultado. La segunda condición implica que U_i tiene puntos fijos con signo + en F_i y pares intercambiados con signos opuestos en el resto. Sea π_i su permutación subyacente, que es involutiva.

**Proposición.** En el modelo anterior se cumple

    log n ≤ O_C( log⁵(2D) ).                                         (1)

En particular no hay familias con D polilogarítmico en n. Al final se descarta también D arbitrario si el umbral del producto escalar contiene exactamente el soporte de las gráficas y todas tienen la misma altura.

## Pocas coordenadas de frecuencia grande

Póngase a_l=Pr_i(l∈F_i). Si x es uniforme en X y y=p_i x, por ortogonalidad se tiene

    E_{x,i} x_l y_l = Pr_i(l∈F_i) = a_l .

En X×Y con medida producto, las funciones x_l y_l son ortonormales. La densidad de la primera ley de pares respecto de la ley producto está acotada por C por la tercera condición. Por Bessel,

    ∑_l a_l² ≤ C.                                                      (2)

Por otra parte F_i determina p_i. En efecto, para cada x, y=p_i x es la única palabra de Y igual a x sobre F_i. La unicidad se sigue de la inyectividad sobre X y de la biyección. Por la cota de átomos en cada fila,

    H(F_i) ≥ log(n/C),                                                 (3)

donde H denota entropía en nats.

## El producto que se registra

En el rectángulo de palabras usemos los intercambios R_i(x,y)=(U_iᵀ y,U_i x). Sobre el vector c(x,y) de productos coordenada a coordenada actúan por una permutación con signos g_i. En las coordenadas fijas se mantiene el valor, en cada par se intercambian los valores y se les cambia el signo. Por ello T_i=−g_i satisface

    (T_i v)_l = (−1)^{1_{l∈F_i}} v_{π_i l}.                            (4)

Tomar índices independientes i₁,…,i_L y registrar Z=R_{i_L}…R_{i₁}. Entonces

    H(Z) ≤ O(log(2D) log n).                                          (5)

En efecto, una lista de k=O(log(2D)) palabras de X basta para distinguir las 2D columnas de coordenadas con sus dos signos. Muestreadas con reemplazo, dos columnas diferentes con sus signos coinciden sobre toda la muestra con probabilidad 2^{-k} por ortogonalidad, y las dos versiones de la misma columna nunca coinciden. Una unión da la existencia. Se fija también una lista para Y. En Z cada coordenada del rectángulo se transforma monomialmente desde una sola de las dos familias, determinada por la paridad. Las imágenes de las dos listas determinan las dos matrices monomiales completas y sólo hay n^{2k} posibilidades.

Con Z y el prefijo i₁,…,i_{j−1} se conoce la composición R_{i_L}…R_{i_j}. Se conocen también las dos matrices que actúan sobre sus palabras, pues las listas las determinan sin ambigüedad. Actúan con una misma permutación subyacente en las dos palabras, así que se conoce la matriz con signos del producto coordenada a coordenada y, ajustando la paridad, se conoce T_{i_L}…T_{i_j}. Trasponer y aplicar al vector de unos da

    V = T_{i_j} T_{i_{j+1}} … T_{i_L} 1.

Se usa aquí que cada T_i es simétrica.

## El ruido en cada bit

Para una palabra aleatoria de t índices independientes, sea q_l(t) la probabilidad de que (T₁…T_t 1)_l sea −1, usando subíndices abreviados. Si P es la media de las permutaciones π_i, una unión en (4) da, entrada a entrada,

    q(t+1) ≤ a + P q(t),            ||q(t)||₂ ≤ t √C.                  (6)

La norma es la euclídea sin normalizar y se usa (2). Fijemos j. Denotemos por B_l el bit de pertenencia de l a F_{i_j} y por W_l el indicador de V_l=−1. En lo sucesivo q=q(L−j). Por (4), dado i_j la probabilidad de error W_l≠B_l es q_{π_{i_j}l}. Si B_l=1 esta probabilidad es q_l, pues π_{i_j} fija l.

Se revelan los B_l en orden. Sea S={l:q_l>1/8}, de tamaño ≤64CL². Dado el pasado b=(B₁,…,B_{l−1}) escribamos

    p = Pr(B_l=1|b),       v = Pr(π_{i_j} l∈S | b, B_l=0),

con v=0 cuando p=1. Para estas cantidades dependientes de l y del pasado se verifica

    ∑_l E (1−p)v ≤ ∑_l Pr(π_{i_j}l∈S) = |S|.                            (7)

En una rama con l fuera de S y v≤1/8, las probabilidades de observar W_l=1 dados B_l=1 y B_l=0 son respectivamente ≥7/8 y ≤1/4, siempre que los condicionamientos tengan probabilidad positiva. La primera cota usa que π_{i_j} fija l en el primer caso. La segunda usa el coste de llegar a S más la cota 1/8 fuera de S. Por Pinsker, la información mutua de B_l con W_l en esta rama es al menos c min(p,1−p), con c absoluto positivo. En efecto, en la media de entropías relativas contra la ley de W_l, el resultado menos probable tiene una distancia en variación total de al menos (7/8−1/4)/2.

Denotemos la entropía binaria por h(p). Para min(p,1−p)≥1/(2D) se cumple h(p)≤C₀ log(2D) min(p,1−p). La suma de entropías en las ramas restantes, con sus respectivas probabilidades, es O(log(2D)), porque cada coordenada aporta a lo sumo h(1/(2D)) en ellas. Las coordenadas de S cuestan a lo sumo |S| log 2 y, por (7), las ramas con v>1/8 cuestan O((1+|S|) log(2D)).

La regla de la cadena en los bits de F=F_{i_j} y el procesamiento de datos dan por tanto

    H(F) ≤ C₁ log(2D) · I(F;V) + O_C((1+L²) log(2D)).                 (8)

En detalle, I(F;V) es la suma de las informaciones de B_l con V condicionadas al pasado en orden. Cada término es al menos la información estimada usando W_l, que es función de V.

## Comparación

Por independencia del prefijo de índices y porque V se conoce a partir de él y de Z,

    I(F_{i_j};V) ≤ I(i_j;Z | i₁,…,i_{j−1}).

Sumar (8) sobre j y usar la regla de la cadena en los índices, (3) y (5), da

    log(n/C) ≤ C₂ log²(2D) log n / L + O_C((1+L²) log(2D)).

Eligiendo L el primer entero por encima de 2C₂ log²(2D) se obtiene (1).

## Aplicación al umbral completo de altura h

Supongamos |F_i|=h y que el producto escalar B(x,y)=⟨x,y⟩ nunca excede h en X×Y. Este último supuesto se verifica si todos los pares con B≥h se cubren con gráficos de los giros anteriores, porque B(x,U_i x)=h. Entonces D≤9h². En efecto,

    B(e)+B(R_i e) = 2 ∑_{l∈F_i} x_l y_l ≥ −2h

implica B(e)≥−3h, y por ortonormalidad E_e B(e)²=D. Por la [cota de entropía para los giros](../../../notes/signed-rotations.md), o por su versión siguiente, h es a lo sumo polilogarítmico en n. Esto contradice (1) cuando n tiende a infinito.

Para la versión directa, los intercambios generan un grupo de tamaño H con log H=O(log(2D) log n), por la misma codificación que en (5), añadiendo un bit de paridad. Con f=clip(B/h) acotada por uno, el valor en cada gráfico es 1, y

    E_i || f+f∘R_i ||₂² ≤ 4/h

por ortonormalidad, pues los D productos de coordenadas son ortonormales. La [desigualdad para grupos de orden H](../../../notes/swap-entropy.md) da h=O_C(1+log H). Como D≤n por ortonormalidad, esto da h=O_C(log²(2n)). El paso anterior D≤9h² concluye la contradicción.

## Alcance

Se excluye el modelo descrito para cualquier altura cuando se cubre el umbral entero. El argumento de los bits por sí solo admite alturas variables y no precisa una cota sobre B. La cota (1) todavía permite D de orden n. Se ha usado dispersión de los gráficos **completos** al aplicar Bessel. Si sólo se marca una parte de cada gráfico y hay mucha multiplicidad fuera de las marcas, el promedio de x_l y_l sobre esa parte ya no vale necesariamente cero en los pares de coordenadas intercambiadas. No se ha eliminado esa hipótesis. Las tablas arbitrarias de 810 tampoco tienen dados los giros monomiales.
