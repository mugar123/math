# La densidad límite 1/2 en bloques latinos

28-XII-2026. Argumento candidato para 810 basado en el [acoplamiento de bloques](../../../notes/block-coupling.md). En el extremo de densidad 1/2 se obtiene igualdad exacta en los acoplamientos finitos. Esto elimina la hipótesis espectral de [la iteración de bloques](../../../notes/block-iteration.md) sólo en ese extremo.

## La obstrucción en un nivel finito

Fijemos un entero K y una constante B. Los tipos D son máscaras binarias en un cuadrado de orden K con una coloración propia de los unos en una paleta común de a lo sumo BK colores internos. Sólo se consideran tipos con todos los rectángulos completos arcoíris. Escribamos f_D(e) para el bit en una posición e. Para un color interno z de D, con emparejamiento parcial y=p_z x, el intercambio R_z^D actúa en el producto de filas y columnas del emparejamiento y envía

    (x,y) ↦ (p_z^{-1}y,p_z x).

En particular toda posición activa de D es punto fijo de algún intercambio.

Sea μ una ley de tipos. Para cada D con μ(D)>0 supongamos que existe un acoplamiento de U,V con marginales μ tal que para toda pareja en su soporte

    f_V(e)+f_U(R_z^D e) ≤ 1                                    (1)

para cualquier z y cualquier posición de su dominio. Escribamos m_e para la probabilidad de actividad de e bajo μ. Si es positiva, escoger un D en que e esté activa. El intercambio que fija e da 2m_e≤1. Por tanto la densidad media es a lo sumo 1/2.

**Si la densidad media vale 1/2, todos los tipos de probabilidad positiva son uniones de emparejamientos inducidos en sus propios unos.** En efecto, entonces m_e=1/2 para toda e. Por esperanza, (1) es igualdad en todo su dominio, para todo acoplamiento elegido y toda pareja de su soporte. Para D dado, escoger una pareja con U=D. Esto es posible porque el nivel es finito y μ(D)>0. Si e está activa en D, el intercambio que fija e da f_V(e)=0. En consecuencia f_D(R_z^D e)=1 para cualquier otro intercambio aplicable. Pero en el dominio de un mismo color, las dos posiciones interconectadas por un intercambio no pueden estar activas simultáneamente salvo en los puntos fijos, por la condición arcoíris. Así no puede haber ni un cruce activo entre aristas distintas del mismo color.

Para K suficientemente grande en función de B, ninguna máscara de densidad ≥1/2 admite tal descomposición por Ruzsa–Szemerédi. También se deduce aplicando [el lema de localización](patrones_orientados.md) al torneo con dos vértices. Como las leyes μ admisibles forman un compacto de dimensión finita, para cada uno de esos K su densidad media está acotada por 1/2−c(K,B) con c(K,B)>0. La compacidad se puede ver tomando un límite de leyes y de sus acoplamientos para los D que mantienen masa positiva, cuyo número es finito.

## Transferencia a una familia grande

Considérese un tablero de orden mK dividido en bloques de orden K, con un macrocolor en cada bloque, formando una tabla propia sobre los bloques, con a lo sumo Cm macrocolores. Supóngase que las aristas de cada bloque se colorean con pares formados por ese macrocolor y un color interno de una paleta común de tamaño BK, y que se satisface la propiedad arcoíris.

Tomar como tipo el bloque entero con sus colores internos. Dos bloques de igual tipo D y mismo macrocolor dan las restricciones (1) sobre los tipos U,V de los bloques cruzados. En efecto, para e=(x,p_z x') se toman en esos dos bloques diagonales las aristas de posiciones (x,p_z x) y (x',p_z x'), ambas del mismo color global. También se permite x=x', porque las macrofilas y macrocolumnas son distintas. Así se obtienen las restricciones incluso para los puntos fijos.

Al hacer m→∞ con K fijo, por el [lema de acoplamiento](../../../notes/block-coupling.md) todo límite de leyes de tipos es mezcla de leyes admisibles. En particular para cada K suficientemente grande y fijo la densidad límite es ≤1/2−c(K,B). Esto incluye órdenes anidados con B=C=1, eligiendo un solo nivel interno suficientemente grande antes de pasar al límite exterior.

El mismo razonamiento da una restricción local cuando sólo algunas posiciones tienen m_e=1/2. Si e está activa en D y m_e=m_{R_z^D e}=1/2, ambos pasos de igualdad se conservan. Por tanto los dos extremos de un intercambio no fijo con uno de ellos activo en D no pueden tener ambos marginal 1/2. Para m_e<1/2 en todas partes queda un margen en (1). Elegir U=D puede entonces concentrar toda la masa de una excepción, porque μ(D) puede ser muy pequeña. La prueba no lleva la densidad a cero.
