# Transporte de tres posiciones sin bloques anidados

28-XII-2026. Intento de sacar la [obstrucción de la mitad](transporte_mitad.md) de la hipótesis de bloques. Aquí sí hay un sistema de intercambios en tablas arbitrarias de densidad que tiende a 1/2. Se explica qué falta para deducir el acoplamiento que haría funcionar esa prueba.

## Igualdad y errores

Sea A el soporte de una tabla propia sobre n filas y n columnas, con a lo sumo Cn colores. El color a aparece sobre la biyección parcial p_a entre X_a e Y_a. Se supone la condición arcoíris. Escribamos

    S_a(x,u) = A(x,p_a u)           (x,u de X_a).

La diagonal vale uno. Fuera de la diagonal, S_a(x,u)+S_a(u,x)≤1. Llamemos error de a a un par ordenado (x,u) fuera de la diagonal en que la suma vale cero, y e_a al número de errores.

En una sucesión de densidad que tiende a 1/2,

    ∑_a e_a = o(n³).                                                  (1)

En efecto, la [cota local de densidad](../../../paper/rainbow.tex) implica que A−1/2 tiende a cero en norma de corte normalizada. Para la cota superior en cualquier caja de lados lineales basta restringirse a esa caja y, si hace falta, muestrear tantos índices del lado mayor como hay en el menor. Para la inferior se restan las otras tres cajas y se usa la densidad total. Por tanto el número de unos de S_a difiere de |X_a|²/2 en o(n²), uniformemente en a. Restar la diagonal y sumar da (1).

Para presentar la identidad conviene pensar primero que los e_a son cero. El argumento siguiente cuantifica el error sin esa simplificación.

## Dos colores y tres posiciones

Para a distinto de b tomemos

    I_ab = { x∈X_a∩X_b : p_b x∈Y_a },      q_ab x = p_a⁻¹ p_b x .

La inyección q=q_ab identifica las L de los dos colores. Cada x de I_ab da filas x,qx y columnas p_a x,p_b x con matriz de soporte

    1 1
    0 1

y colores a,b en la primera fila, a en la entrada inferior derecha. La entrada cero viene de la regla arcoíris para a. Para dos raíces x,u de I_ab, la matriz cruzada de las filas de la primera y las columnas de la segunda es

    W(x,u) = [ S_a(x,u)    S_a(x,qu)  ]
             [ S_a(qx,u)   S_a(qx,qu) ] .

Si x≠u y qx≠u, se cumple

    S_a(x,qu) = S_a(qx,u)                                            (2)

salvo que (x,u) sea un error de b o que (u,qx) sea un error de a. En efecto, por b la primera entrada es 1−A(u,p_b x)=1−S_a(u,qx), mientras que por a ésta es la segunda entrada. Así W(x,u) es simétrica salvo las excepciones. En particular no se puede reproducir la L de la diagonal en W(x,u). Para e_a=0 se trata de una afirmación exacta sobre esas parejas de raíces.

Hay O(n³)+o(n⁴) excepciones en el régimen (1), sumando sobre todos los parámetros a,b,x,u. Para cada a,b hay a lo sumo 2n parejas con x=u o qx=u. Un error de b aparece a lo sumo Cn veces, una por cada a. También ocurre con un error de a por la inyectividad de q para cada b. Y hay Ω(n⁴) parejas de raíces. En efecto,

    ∑_{a≠b} |I_ab| = ∑_a (∑_{x,u} S_a(x,u) − |X_a|) = Ω(n³),

por (1), ∑_a |X_a|=(1/2+o(1))n² y Cauchy. Otra aplicación de Cauchy da el resultado. El transporte (2) no necesita cocientes de colores ni coincidencias de tipos globales.

## Reversión de caminos

En la situación sin errores, respecto de la misma matriz S_a, cada inyección q_ab conserva la igualdad (2) allí donde ésta se aplica. Para una lista q₁,…,q_l de ellas,

    S_a(q_l ... q₁ x, u) = S_a(x, q₁ ... q_l u)

si ambas composiciones están definidas y a cada paso se evitan las dos excepciones diagonales de (2). El orden de aplicación a x es de derecha a izquierda. En el paso j se comparan la raíz q_{j−1} ... q₁ x y la raíz q_{j+1} ... q_l u. La afirmación se deduce aplicando (2) desde el último paso hasta el primero. Para una lista fija con ambas raíces en sus respectivos dominios, hay a lo sumo 2ln pares (x,u) que caen en las excepciones diagonales, por inyectividad.

En (1), para l fijo se añaden o(n^{l+3}) errores al contar sobre todos a,b₁,…,b_l,x,u. Basta elegir el paso j con error, usar la cota de dos colores y escoger los demás b_k. Para los índices ya elegidos las raíces de ese paso determinan x,u por inyectividad.

## Las dos orientaciones en una misma caja

Si todos los e_a son cero, fijar un color a con |X_a| lineal en n y trabajar en la matriz S_a. Los pares de filas y columnas se identifican con pares ordenados de X_a. Los unos off-diagonales se dividen en los emparejamientos x↦q_ab x para b≠a. Cada uno tiene signos cruzados opuestos entre dos posiciones distintas, por la igualdad para b. Los ceros se obtienen transponiendo esos emparejamientos.

Podemos partir cada emparejamiento transpuesto en tres para que también tenga signos cruzados opuestos. En efecto las aristas x→q_ab x forman caminos y ciclos orientados, sin lazos ni ciclos de longitud dos. Su grafo subyacente tiene grado máximo dos y se colorean sus aristas con tres colores sin que coincidan los extremos de dos de un mismo color. En cada parte, los dos cruces de dos aristas son off-diagonales, así que al transponerlas se invierten ambos signos. Esto conserva la oposición. La diagonal de S_a ya es otro emparejamiento con signos opuestos. De esta manera se obtienen ≤4Cn+1 emparejamientos de signo constante que cubren enteramente la caja y exigen inversión del signo en los cruces. No se afirma que la unión de un emparejamiento y su traspuesto mantenga esa exigencia.

## Por qué falta el acoplamiento

En la prueba para bloques con tipos finitos, las tres posiciones activas de la L pueden trasladarse juntas a otra copia por la coincidencia del macrocolor y de los colores internos. Los dos bloques cruzados tienen marginales prescritas. La posibilidad de tomar una de esas marginales en la propia L da la contradicción a la igualdad (2). Aquí (2) se mantiene, pero no se ha deducido la afirmación marginal.

Por ejemplo, las L con dos colores dados forman a lo sumo n bloques entre las n² posibles parejas de filas y las n² posibles parejas de columnas. La unión sobre todos a,b tiene a lo sumo C²n³ posiciones, de densidad O(1/n) en ese tablero de parejas. La hipótesis de densidad necesaria para obtener la marginal por [acoplamiento de bloques](../../../notes/block-coupling.md) falla. La aproximación en corte a 1/2 controla las cuatro entradas de W una por una en conjuntos grandes de raíces, pero no la correlación entre las dos off-diagonales. Esta correlación es precisamente lo que determina (2).

Por debajo de 1/2 se añade otra pérdida. Incluso si en una caja la norma de corte de A−p es pequeña, el déficit de S_a(x,u)+S_a(u,x) frente a 1 es entonces aproximadamente 1−2p sobre los pares de cada clase grande. En (2) la única desigualdad resultante sin errores controlados es que ambas entradas son ≤1−S_a(u,qx). Dos ceros en los cruces son compatibles con la condición original. No se ha eliminado esa pérdida ni se ha probado imposibilidad a densidad 1/2 para tablas arbitrarias.
