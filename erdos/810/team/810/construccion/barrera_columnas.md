# Qué información debe conservar una prueba por tuplas

27-XII-2026. Observación para la ampliación de [la nota de columnas](../../../review/versions/columns-input.md). No resuelve 810.

Sea A la matriz inicial. En la fila x sea p_x la proporción de unos. Denótese por B la matriz después de ampliar a tuplas v de q columnas, por i el pivote y por u la tupla que queda al suprimir v_i. Se permite que las palabras prohibidas, las prioridades y las opciones de pivote dependan de x. Para cada (x,i,u) sea L_i(x,u) el indicador de que, al insertar un 1 en la posición i de la palabra dada por u en la fila x, la palabra se acepta con opción de pivote i. Se entiende que esta opción exige rechazar la palabra con un 0 en esa misma posición. Pueden coexistir varias opciones.

Cuando L_i(x,u)=1 se tiene exactamente B(x,v)=A(x,v_i), sea cual sea v_i. Si W_i es cualquier peso, incluso con signo, que se anula cuando L_i=0, y P_i W_i es su promedio al variar v_i, se sigue

    E [(B−1/2) ∑_i W_i]
       = ∑_i E [(p_x−1/2) P_i W_i]
         + ∑_i E [(A(x,v_i)−p_x)(W_i−P_i W_i)] .            (1)

Las esperanzas dan a cada fila y cada tupla el mismo peso. En particular, si W_i≥0, p_x≤1/2−c para todo x y la masa media total de los W_i es 1, se obtiene

    E [(B−1/2) ∑_i W_i] ≤ −c + (√q/2) (∑_i E |W_i−P_i W_i|²)^{1/2} .

Para ello basta Cauchy–Schwarz y p_x(1−p_x)≤1/4. Cuando p_x es constante y todos los W_i son independientes de v_i en cada fibra, la diferencia media es exactamente p_x−1/2 incluso con pesos de signos arbitrarios cuya suma media sea 1.

Todo peso sobre cruces de emparejamientos de la ampliación agrupado según i cumple la hipótesis de soporte de (1). En efecto, una fila que participa en dicho emparejamiento ha elegido el pivote i con esas mismas coordenadas u. Por tanto aproximar esos pesos por firmas que olviden la columna de pivote, pero sí conozcan la máscara de elegibilidad, devuelve exactamente la densidad original. El fenómeno persiste al promediar en familias de reglas aleatorias, con varias opciones de pivote o con subfamilias de coordenadas, pues (1) vale para cada regla individual. La concentración en palabras reparables al cambiar un cero es forzosa.

Esta identidad delimita la barrera. Las correlaciones útiles deben conservar información de la columna de pivote condicionada a la fila y al contexto u. Por ejemplo, tomar pesos dependientes de dos contextos distintos no queda descartado cuando uno contiene la columna de pivote del otro. Tampoco se descartan argumentos no lineales que acoplen emparejamientos de varias reglas.
