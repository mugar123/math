# Obstrucción para soportes de anchura acotada con coloración arbitraria

27-XII-2026. **Prueba propuesta para una clase especial de 810.** No se exige que el programa lea, calcule o reconozca los colores. La restricción es únicamente sobre la matriz de ocupación. Se permiten cambios en una fracción o(1) de las entradas.

## 1. Resultado

Sea X=∏_{i=1}^m X_i, con |X_i|≥2, e Y un conjunto arbitrario del mismo tamaño n. Consideramos m→∞. Fíjese w≥1. Para cada y∈Y se puede elegir un autómata distinto, que lee la fila x una sola vez en el orden de sus dígitos. Sus funciones de transición pueden depender libremente de y y del nivel i. En notación de funciones de [w] en [w], escribimos

    B(x,y) = 1[ s_y f₁(x₁,y) f₂(x₂,y) ⋯ f_m(x_m,y) ∈ D_y ].         (1)

El producto se aplica de izquierda a derecha al estado inicial s_y, y el conjunto final D_y es arbitrario. Se admite también no determinismo de anchura acotada, sustituyendo estados por subconjuntos para obtener un autómata determinista de anchura a lo sumo 2^w.

**Teorema.** Si un soporte bipartito A difiere de B en o(n²) celdas y admite una coloración propia con a lo sumo Cn colores, para C fijo, en que todo rectángulo completo es arcoíris, entonces |A|=o(n²).

No se requiere que Y se descomponga en dígitos. En particular se excluyen programas de anchura acotada que leen sincronizadamente dígitos de fila y columna y productos en grupos finitos no abelianos fijos leídos por coordenadas, con coloración totalmente libre. El método emplea el teorema finito de Ramsey, el principio del palomar y la monotonía del número de estados alcanzables por una transformación al concatenarla con otra.

## 2. Cortes con rango estable

Sea M el monoide de todas las funciones de [w] en [w]. Por rango de una función se entiende el tamaño de su imagen. Para a,b∈M se cumple rango(ab)≤min(rango(a),rango(b)).

Supongamos por contradicción que a lo largo de una sucesión |A|≥δn² para algún δ>0. Para cortes 0≤i<j≤m denotemos por b_{ij}(x,y) la transformación producto de (1) en el intervalo (i,j]. Sea h_{ij} la esperanza de su rango para una fila y una columna uniformes independientes.

Fijar un entero K suficientemente grande en función de |M|, como en el apartado 5. Se puede pasar a una subsucesión y elegir K+1 cortes con separación mínima tendiendo a infinito, tales que todos los h_{ij} entre cortes elegidos estén a distancia o(1) entre sí. En efecto, para cada entero r≥1 se colorean los pares de cortes múltiplos de r por la parte entera de r h_{ij}. Hay un número de colores acotado en función de r y w. Ramsey finito proporciona K+1 cortes homogéneos cuando m es bastante grande en función de r. Selecciónense tamaños crecientes al hacer tender r a infinito.

Los cortes delimitan K bloques sucesivos, que se llamarán 1,…,K. Para una pareja uniforme independiente (x,y), con probabilidad 1−o(1) se cumple la propiedad siguiente.

    Todos los intervalos no vacíos de bloques consecutivos tienen el mismo rango.     (2)

En efecto, el rango en cada intervalo es al menos el rango en el intervalo total de los K bloques. La esperanza de la diferencia es o(1), de modo que la probabilidad de desigualdad estricta es o(1) por integridad. Se toma una unión sobre un número fijo de intervalos.

Agrupar los dígitos de fila exteriores al intervalo de los K bloques en un índice adicional 0. Escribir X'_j para el conjunto de posibles valores de fila en el bloque j. Se tiene |X'_j|→∞ para 1≤j≤K, pues los bloques son cada vez más largos.

## 3. Una caja de filas dentro de un color

Cada color z de A es el gráfico de una biyección parcial y=p_z(x) sobre un dominio E_z⊆X. Agregar colores vacíos hasta tener N=⌈Cn⌉ colores, aumentando C a 1 si fuera necesario.

Fijar R grande en función de K,|M| como en el apartado 4. Elegir un color z uniforme, una componente exterior x₀ uniforme y R valores de fila uniformes independientes en cada X'_j, todos con reemplazo. Para cada a∈[R]^K, sea x(a) la fila de la caja construida eligiendo el valor de índice a_j en el bloque j y x₀ en el exterior.

Con probabilidad acotada inferiormente por una constante positiva **todas** las R^K filas de la caja pertenecen a E_z. En efecto, fijados z y x₀, sea d su densidad en la fibra correspondiente. La probabilidad es al menos d^{R^K}. Para ver esto se parte de una sola muestra en cada coordenada y se aumenta la multiplicidad a R en cada coordenada de una en una. Al hacer el cambio en una coordenada, condicionando todas las demás muestras, la probabilidad condicional anterior se eleva a la potencia R, de modo que se aplica Jensen. Al promediar en z,x₀ se aplica de nuevo Jensen, pues la densidad media es al menos δ/(C+1). Además con probabilidad 1−o(1) no hay repeticiones de muestras dentro de cada bloque.

Se puede exigir simultáneamente que, para **toda** pareja a,a', se cumpla (2) y coincidan A y B en la celda

    (x(a'), y(a)),     donde y(a)=p_z(x(a)).

En efecto, sea F el conjunto de celdas que incumplen (2) o en las que A y B difieren, de modo que |F|=o(n²). Para a,a' fijos, condicionar todas las muestras de fila y promediar en z. Si x(a)∈E_z, sus posibles columnas y(a) son distintas para distintos z por la unicidad del color de una celda. La probabilidad del evento x(a)∈E_z y (x(a'),y(a))∈F es, dada la caja, a lo sumo el número de celdas de F en la fila x(a') dividido por N. Al promediar la fila uniforme x(a') se obtiene |F|/(nN)=o(1). El número de parejas a,a' es fijo. Una unión finita de sucesos de probabilidad o(1) no elimina todas las cajas del evento inicial de probabilidad positiva. Fijemos una caja que cumpla lo anterior, con filas distintas.

## 4. Reducción a dos opciones por bloque

Usamos la forma producto del teorema de Ramsey finito. Si los productos de familias de subconjuntos de tamaños prescritos 1 o 2, uno por cada una de K partes grandes, se colorean con un número acotado de colores, se pueden restringir las partes a dos elementos cada una de forma que el color sea constante. Se permiten simultáneamente un número fijo de tales coloraciones. Para una sola coloración, por inducción en K, se fijan en las primeras K−1 partes tamaños suficientes para aplicar la inducción. A cada subconjunto admisible de la última parte se le asigna como color su vector de colores sobre los conjuntos de las otras partes ya fijadas. Ramsey ordinario en la última parte homogeneiza ese vector, y la inducción concluye. La misma prueba funciona si se exige un tamaño final mayor que dos y por ello se pueden homogeneizar sucesivamente varias coloraciones.

Denotar por b_j(x_j,y) la transformación producto en el bloque j. Primero se colorea cada a∈[R]^K por el vector de todos sus productos de bloque b_j(x_j(a),y(a)). Después, para cada j, se colorean las elecciones de un índice por bloque excepto en el bloque j, donde se eligen dos índices u<v. Dejando fijos los otros índices, sean a y a' las tuplas con u y v respectivamente en el bloque j. El color es la pareja

    ( b_j(x_j(a'),y(a)), b_j(x_j(a),y(a')) ).

Hay un número acotado de colores por |M| y K. Tomado R suficientemente grande, se obtiene así una caja binaria en la que para cada bloque j hay tres constantes A_j,B_j,C_j∈M. El producto al usar la propia fila de la columna es A_j, independientemente de las demás coordenadas. El producto al cambiar la fila de la opción inferior a la superior, sin cambiar la columna asignada a la inferior, es B_j. En el cambio inverso es C_j. Estas descripciones también valen al cambiar a la vez varios bloques, pues cada producto b_j solo lee su propio bloque de fila y la columna que se ha retenido.

## 5. Un tramo de cambios sin efecto

Sea H=|M|². Tomar K tan grande que la coloración de los pares de cortes de la sucesión A₁,…,A_K por el producto de su intervalo, con |M| colores posibles, siempre admita 2H+2 cortes monocromáticos. Esto se logra por Ramsey finito. En el tramo entre el primero y el último se tienen 2H+1 segmentos con producto común e, que es idempotente al comparar dos segmentos sucesivos y su unión. Dejar los segmentos impares como separadores. Para cada segmento par, de índice 2h, sean B'_h y C'_h los productos de los B_j y C_j de ese segmento, respectivamente.

Las transformaciones e B'_h e y e C'_h e pertenecen al grupo de unidades de e M e, cuyo elemento neutro es e. En efecto, tomar dos filas de la caja binaria con opciones opuestas exactamente en el segmento 2h, inferior en una y superior en otra. La pareja de cada fila con la columna de la opuesta cumple (2). El producto en el tramo de tres segmentos 2h−1, 2h y 2h+1 tiene por tanto el mismo rango que el del primer separador e. Cada una de las transformaciones e B'_h e y e C'_h e es así de rango igual al tamaño de la imagen de e. Como empieza y termina por e y e²=e, su restricción a esa imagen es una permutación. En e M e las transformaciones están determinadas por su restricción a la imagen de e y todo elemento de rango completo allí tiene inverso, por ejemplo una potencia suya.

Escribamos G para ese grupo de unidades, de tamaño a lo sumo |M|. Considérense en G×G los H elementos

    (e B'_h e, e C'_h e),    h=1,…,H.

Por el principio del palomar, dos de los H+1 productos prefijos, incluyendo el vacío, son iguales. Por cancelación, el producto de esos pares en un tramo no vacío de índices h es (e,e).

Tomar como primera fila la que usa la opción inferior en toda la caja y como segunda la que usa la opción superior exactamente en los segmentos pares de ese tramo. Las dos filas son distintas y sus columnas asignadas por p_z también lo son. En cada cruce la transformación entre los cortes extremos sigue siendo e, ya que cada cambio se intercala con los separadores e y el producto en el grupo resultó la identidad. Fuera del tramo de esos cortes la fila usada en el cruce no cambia respecto a la fila original de la columna que se ha retenido. Por tanto el producto global del cruce coincide con el de esa entrada original en (1). Ambos cruces se aceptan en B y por la elección de la caja ambos están presentes en A.

Las dos aristas originales tienen el mismo color z. Se ha obtenido un rectángulo completo con un color repetido en una diagonal. Contradicción. □

## Alcance

La limitación central es que el número de estados se mantenga fijo. No se ha deducido de la densidad ni de la condición de rectángulos que toda matriz general admita una representación o aproximación de ese tipo. La prueba no clasifica los programas cuya anchura crece sin cota.
