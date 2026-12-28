# Por qué las sustituciones por caras libres conservan la exclusión exacta

28 de diciembre de 2026. Barrera para una vía de ataque a Erdős 810. El [lema de estrellas](cubos_de_fila.md) fuerza muchas realizaciones de patrones que nacen al identificar filas, columnas o colores y luego separar esas variables. Aquí se estudia el paso lógico que intentaría obtener una contradicción finita únicamente por seguir imponiendo las sustituciones y las identidades de una tabla latina. La construcción es formal, sobre conjuntos infinitos. No afirma que los modelos libres sean límites de sistemas finitos densos.

## 1. Subtablas libres

Se fija la orientación original de las tres partes $X,Y,I$ y se trabaja en una tabla latina completa con las tres operaciones que determinan la tercera coordenada a partir de las otras dos. Para un conjunto de generadores $V$ con sus partes indicadas escribimos $Q(V)$ para la tabla libre. Se construye introduciendo, para cada par aún sin completar, un vértice nuevo de la tercera parte y la terna correspondiente, como en la [nota del bosque](bosque.md). Se admiten partes vacías si no hay pares para completar.

Cada aplicación de los generadores a otra tabla latina respetando las partes se extiende de manera única a una aplicación que preserva ternas, porque en cada paso la imagen del nuevo vértice viene determinada. Por esta propiedad universal se puede cambiar el orden de las adiciones, incluso completar primero una subtabla numerable entera y luego empezar la siguiente. En el caso de varias fases numerables basta tomar la unión al final de cada una. La subtabla generada por $U\subset V$ es $Q(U)$, que se puede construir primero.

Dadas dos listas de generadores $U,W\subset V$ se cumple
$$
                Q(U)\cap Q(W)=Q(U\cap W).
$$
En efecto se empieza por los generadores comunes y se completan todas sus operaciones. Se añaden los de $U$ que faltan y se completa $Q(U)$. Se añaden después los de $W$ que faltan y se hacen todas las completaciones internas de $W$. Un par interno de $W$ que ya estaba en $Q(U)$ sólo puede estar formado por dos vértices del trozo común y ya tiene resultado en éste. Los demás resultados agregados son nuevos. Esto prueba la igualdad y muestra que la unión de las dos subtablas es un sistema parcial propio. Se introducen los demás generadores de $V$ y se completan los pares pendientes hasta obtener $Q(V)$.

## 2. Ninguna infracción nueva entre dos subtablas

En el tablero completo de $Q(V)$ hay conflicto entre dos celdas $(x,y)$ y $(u,z)$ con $x\ne u,\ y\ne z$ si existe un mismo $i$ en $(x,z)$ y en $(u,y)$. Si se elige un conjunto independiente para este conflicto y se retienen en él los símbolos de la tabla latina, todos los rectángulos completos son arcoíris.

**Lema.** Si dos celdas en conflicto pertenecen respectivamente a los tableros de $Q(U)$ y $Q(W)$, alguno de estos dos tableros contiene a las dos.

**Demostración.** En la construcción del apartado 1 consideremos el momento en que ya se han generado $Q(U)$ y $Q(W)$, antes de completar los pares pendientes. Los cuatro vértices $x,y,u,z$ ya existen. El color común $i$ de las posiciones $(x,z),(u,y)$ tiene que existir en ese momento. Si se añadiera después, la primera de sus dos apariciones se haría completando una terna con los otros dos vértices antiguos e introduciendo $i$ como nuevo. La segunda ya no podría añadirse, pues los tres vértices serían antiguos. Por consiguiente $i$ pertenece a alguna de las dos subtablas, por ejemplo $Q(U)$. Como $x,y\in Q(U)$ y la subtabla está cerrada bajo las divisiones, también $z,u\in Q(U)$. El caso de $Q(W)$ es simétrico. $\square$

**Consecuencia.** En cualquier familia de subtablas generadas por subconjuntos de $V$, se pueden prescribir máscaras independientes para el conflicto, siempre que los valores de las máscaras coincidan en las intersecciones. Conservar su unión y dejar vacías las demás celdas da una máscara independiente en la tabla completa. Para todo conflicto entre dos celdas de la unión se aplicaría el lema a las dos subtablas respectivas, lo que contradice la independencia en una de ellas.

## 3. Aplicación a todos los cambios de una estrella

Tomamos generadores $x,y_1,\ldots,y_t$ y cualquier lista de generadores auxiliares $D$. Sean $i_a$ los resultados de las operaciones $(x,y_a)\mapsto i_a$ en esta tabla libre. Se prescribe cualquier máscara independiente $A$ en ella.

Pasamos a otra tabla libre con generadores
$$
            V=D\cup\{Y_a,I_a:1\le a\le t\}.
$$
Hay una aplicación de tablas $\pi$ de la nueva a la antigua dada por $Y_a\mapsto y_a,\ I_a\mapsto i_a$ y la identidad en $D$. Para una cara $F$ del [lema de estrellas](cubos_de_fila.md), con el par completo $Y_b,I_b$ y un extremo de cada otro par, la restricción de $\pi$ a $Q(D\cup F)$ es un **isomorfismo** con la tabla antigua. En efecto la inversa envía $x$ a la fila determinada por $Y_b,I_b$. Envía $y_a$ a $Y_a$ si está en la cara y, en caso contrario, a la columna obtenida de esa fila y de $I_a$. Las dos composiciones son la identidad sobre los respectivos generadores, lo que basta por la propiedad universal.

Por tanto se puede transportar a cada una de las $t2^{t-1}$ caras la máscara antigua, con el valor $A(\pi r,\pi s)$ en una celda $(r,s)$ de esa cara. Las prescripciones coinciden exactamente en las intersecciones. Por el apartado 2 su unión sigue siendo independiente para el conflicto de la tabla nueva. Aunque la aplicación $\pi$ global puede identificar vértices distintos, nunca se usó la independencia de la preimagen global de la máscara. El argumento sólo usa que cada restricción indicada es un isomorfismo.

Lo mismo funciona permutando las tres partes en el **cambio de generadores**, mientras se mantenga la orientación original de los conflictos. Se pueden conservar también relaciones auxiliares de cualquier aridad que sólo tengan que coincidir en las intersecciones. Basta transportarlas por $\pi$ sobre cada cara. Se permite repetir el paso cuantas veces se quiera si en cada ocasión las variables antiguas escogidas, incluidos los auxiliares, son un sistema de generadores libres. Un cambio previo de sistema de generadores por un isomorfismo no importa.

## 4. Alcance

La prueba explica un obstáculo para pasar de las dos orientaciones con etiquetas distintas a los dos sentidos de una misma etiqueta mediante nuevas sustituciones de estrellas. Una contradicción que sólo usara las identidades formales y la reunión de las condiciones de las caras persistiría en el modelo libre, y eso queda excluido. El argumento se extiende a cualquier esquema de caras cuyos generadores admitan una aplicación común a la tabla antigua que sea isomorfismo al restringirla a cada cara.

No se transportan los recuentos de realizaciones ni las cotas métricas, de entropía o de espectro sobre la totalidad de la tabla. Tampoco se descartan sustituciones con relaciones adicionales entre generadores que se fuercen por el tamaño finito. Una prohibición de un patrón dentro de una familia de densidad positiva puede obligar a una de esas relaciones aunque no la exijan las identidades latinas.
