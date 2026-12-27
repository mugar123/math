# Dos restricciones a la ampliación equilibrada

27-XII-2026. Se estudia la [ampliación por columnas](../../../review/versions/columns-input.md). Su parte combinatoria pasó [revisión](../../../review/columns.md). No se ha encontrado una transformación general que tenga además filas, columnas y paleta del mismo orden.

## Un separador en el soporte

Sean R,C las dos partes de una matriz B de ceros y unos. Supongamos que R se reparte en r bloques y C en s bloques, y en cada pareja de bloques el soporte de B es un rectángulo, posiblemente vacío. Todo emparejamiento sin cruces dobles tiene a lo sumo rs entradas. En efecto dos entradas de un mismo par de bloques tendrían los dos cruces ocupados.

Esta cuenta descarta una forma de combinar una ampliación con la traspuesta. Si la matriz ampliada A tiene n filas y M=n^q columnas, el soporte

    B((x,u),(v,y)) = A(x,v) A(y,u),

con x,y filas y u,v columnas de A, es cuadrado de orden nM. Fijados x,y queda un rectángulo. A densidad d de A, la nueva matriz tiene d²n²M² unos, y cualquier paleta admisible propia tiene al menos d²M² colores. Para q>1 y d fijo positivo el cociente entre paleta y orden tiende a infinito. El mismo argumento se aplica al uso de cualquier número acotado de rectángulos por pareja de bloques.

## El obstáculo a conservar un solo pivote por emparejamiento

Sea B una sucesión de matrices cuadradas de orden N que tiende a infinito. Sus unos se dividen en O(N) emparejamientos. Sea p fijo entre cero y uno. Supongamos que para cada emparejamiento M de la división, con filas S_M y columnas T_M, se verifica

    e_B(S_M,T_M) ≤ p |M|² + o(N²),                       (1)

con el error uniforme. Para transferir la cota a subbloques, supongamos también (1) para todo subemparejamiento de cada M. Entonces la densidad de B no supera p+o(1), incluso en submatrices lineales. Aquí no se exige a priori que B satisfaga 810.

En efecto, en la [prueba de acoplamientos](graphon.md), la cota 1/2 proviene sólo de contar los cruces dentro de cada emparejamiento y sus restricciones a bloques de filas. Se admiten pesos individuales w_e en [0,1] al fraccionar una celda. La misma desigualdad para la suma cuadrática ponderada de los cruces vale con error adicional O(N). Para verlo se conserva cada arista independientemente con probabilidad w_e y se aplica (1) al subemparejamiento obtenido. La varianza del tamaño es a lo sumo N y los términos diagonales en el recuento difieren en a lo sumo N. Para una partición diádica fija en k bloques y τ>0 fijo, se descartan de la cuenta los fragmentos de emparejamientos con masa inferior a εN, donde ε=τ/k, de masa total O(τ N²). Para cada fragmento restante de masa m la contribución normalizada está acotada por

    e_B(S,T)/m ≤ p m + o(N)/ε.

Se suma sobre a lo sumo O(kN) fragmentos, se toma el límite con k y τ fijos, se refina la partición y después se hace tender τ a cero. Esto permite sustituir 1/2 por p. Por Cauchy–Schwarz, la desigualdad para la energía total implica el resultado global. La localización se obtiene restringiendo los emparejamientos, igualando los tamaños de las dos partes como en [amplificacion.md](amplificacion.md) y repitiendo el resultado global.

En particular, sea α el supremo asintótico de densidad con cociente acotado entre paleta y orden, definido en [amplificacion.md](amplificacion.md). Cada matriz base cumple uniformemente e_A(S,T)≤α|S||T|+o(n²). Si el argumento de conservación del pivote en cada emparejamiento de una ampliación equilibrada imponía que **cada cruce ocupado** fuera un uno de una misma copia de A, el método anterior impide superar α. Basta que la copia asociada a cada emparejamiento cumpla la cota local con el mismo error uniforme. Se admite, por ejemplo, una reordenación independiente por clase de color o una proyección sobre una coordenada original con fibras iguales. En esta última situación las desigualdades para subconjuntos se extienden a pesos entre cero y uno por integración de conjuntos de nivel.

La prueba no descarta que dos cruces ocupados fuercen conjuntamente una contradicción sin que la presencia de **cada cruce por separado** implique la ocupación de un pivote prefijado. Ésta es una restricción al método de demostración y no una prueba sobre la existencia de ejemplos en el problema original.
