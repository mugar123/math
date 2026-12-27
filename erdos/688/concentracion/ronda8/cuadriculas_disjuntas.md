# Cuadrículas disjuntas salvo los contactos, con núcleos anidados

Complemento de [cuadriculas](../ronda7/cuadriculas.md). Se gana disjunción incluso entre parejas diferentes al permitir que las cuadrículas vivan en un núcleo anterior. La profundidad puede ser cualquier entero **fijo**. No concluimos aquí que todos los contactos y todas las cuadrículas cumplan la nueva condición en un único núcleo cerrado.

## 1. Enunciado

Con las hipótesis de [incidencias](../ronda7/incidencias.md), para todo entero fijo $r\ge1$ se pueden obtener relaciones de incidencias
$$
 \mathcal I_0\supseteq\mathcal I_1\supseteq\cdots\supseteq\mathcal I_r
$$
en las que cada nivel tiene todas las propiedades del núcleo de cuadrículas sincronizadas, incluidos los más de $n^\gamma$ comienzos y los $m$ caminos de largo exacto $h$. Cambiamos la notación de la relación bruta inicial de incidencias §2 por $\mathcal I_*$. Conservamos los órdenes de $K,h$, con constantes que pueden depender también de $r$. Para cualquier $\delta>0$ fijo se puede exigir que $|\mathcal I_*\setminus\mathcal I_r|\le\delta |\mathcal I_*|$, ajustando las constantes según $\delta$.

Para $i\ge1$ cada incidencia de $\mathcal I_i$ es usada en una familia de caminos con todas sus incidencias de contacto en $\mathcal I_i$ y con las cuadrículas sincronizadas de sus contactos en $\mathcal I_{i-1}$, de modo que **entre todas las cuadrículas de esa familia la única intersección es la de las dos que comparten un contacto, y consiste exactamente en ese contacto**. La unión de las cuadrículas de la familia contiene $(2k^2-1)mh$ posiciones distintas. Esta familia adicional puede diferir de la que certifica la propiedad ordinaria de cuadrículas dentro del propio nivel.

## 2. Poda sobre transiciones

Usamos la única caja fija de incidencias §2 y sus $N_x$. Su masa $W_*=|\mathcal I_*|$ cumple $\eta n\le W_*\ll n$ y $N_x\ll M_x$ sobre el soporte inicial. Una transición elemental es un contacto $x$ y dos parejas disjuntas $e,f$ incidentes en él. Se escoge sin ordenar y su peso es $1/N_x$. En la matriz se usan ambos sentidos. Cada incidencia $(x,e)$ tiene peso de transiciones incidentes entre $1/6$ y $1$ al comienzo. Conservar una colección de transiciones define la relación de incidencias que siguen usándose en al menos una transición. Quitar todas las transiciones de una incidencia cuesta a lo sumo uno. Si se ha perdido peso $\lambda$ de transiciones, se han perdido a lo sumo $12\lambda$ incidencias por el grado inicial mínimo y por doble conteo.

La prueba de traza de incidencias §3 y cuadriculas §3 da la siguiente propiedad. Para cualquier $\epsilon>0$ fijo, toda colección de transiciones de peso $\ge\epsilon n$ contiene una familia de $m$ caminos simultáneos usando solo esas transiciones, para toda asignación de colores de un conjunto fijo a las incidencias. Se entiende que la aparición de una pareja en el camino se hace a través de su subestado de ventana y color, por lo que todos sus contactos llevan el mismo color. En efecto se estratifican los grados **originales** de los puntos y se conserva peso $\gg_\epsilon n/L^2$, se forman los subestados y se poda por grado ponderado. Todas las cotas matriciales siguen siendo válidas porque borrar transiciones no aumenta sus numeradores iniciales. Por tanto no hace falta que la colección tenga peso cercano al total. Se fija la constante $C$ de las ventanas suficientemente grande en función de $\epsilon$ y los colores.

## 3. Cuadrículas desde un máximo en el nivel anterior

Sea $\mathcal J$ una relación fija de incidencias de un nivel ya construido. En ella llamamos apta a una incidencia $(x,e)$ si hay una cuadrícula permitida de [cuadriculas §2](../ronda7/cuadriculas.md) en la relación $\mathcal J$ que la contiene y cumple
$$
 N_z\le N_x\quad\text{para cada posición $z$ de la cuadrícula}.
$$
Aquí y en adelante todos los $N$ son los del conjunto inicial $\mathcal I_*$. Para cada pareja, las incidencias no aptas de $\mathcal J$ no contienen una cuadrícula permitida. Si la contuvieran, una posición de peso máximo sería apta. Con el parámetro de densidad $\rho$ de cuadriculas §2 suficientemente pequeño hay por tanto menos de $\epsilon n$ incidencias no aptas en toda $\mathcal J$. Fijamos para cada incidencia apta una cuadrícula de este tipo y su color.

Este argumento es **estático**. Si se comprobara la condición de máximo solo al retirar la incidencia de una relación cambiante, la primera borrada en una cuadrícula de incidencias retiradas no tendría por qué ser un máximo.

## 4. Traza para choques de posiciones auxiliares

Consideremos una colección de transiciones de peso $\ge\epsilon n$ cuyos dos extremos en el contacto son aptos con cuadrículas fijadas en $\mathcal J$. Ejecutamos §2 con sus colores de cuadriculas §3. La cadena reversible obtenida tiene pesos normalizados por un denominador $\ge b^{-1}$ en cada subestado, con $b=O_\epsilon(L^2/K)$. Para cada posición $z$ escribimos $C_z$ para la parte simétrica en pesos de la transición cuyo contacto $x$ tiene a $z$ en la unión de las dos cuadrículas fijadas de ese contacto.

Se tiene $C_z\mathbf1\ll_k b\mathbf1$ para cada $z$. Desde un subestado de una pareja $e$ hay dos fuentes posibles.

* Si $z$ pertenece a la cuadrícula de $(x,e)$, la ventana y el color fijan todas las diferencias entre $x$ y los otros términos. Por tanto hay a lo sumo $k^2$ posibilidades para $x$, y cada contacto cuesta a lo sumo $b$.
* Si $z$ pertenece a la cuadrícula de la pareja de destino $f$, esta es una de las $N_z$ parejas iniciales de $z$. Fijada $f$, su contacto con la ventana de salida es único si existe, porque $e,f$ son disjuntas y tres etiquetas distintas tienen a lo sumo un punto común. La copia de ventana de $f$ queda determinada en ese punto. Su coste es $\le b/N_x\le b/N_z$ por la elección de la cuadrícula. Se suma sobre $f$. Si $N_z=0$ no existe ese caso.

Como $\sum_z C_z\mathbf1\le 2k^2\mathbf1$, resulta
$$
 \sum_z C_z^2\mathbf1\ll_k b\mathbf1.
$$
Las matrices son autoadjuntas porque se marcan sin orientación las dos cuadrículas del paso. El cálculo de contacto repetido de [traza §3](../ronda7/traza.md), con $C_z$ en vez de $B_x$, acota el coste de repetir una posición auxiliar entre dos pasos distintos por $O_k(b)\operatorname{tr}(P^{2h-2})$. Dentro de un paso las parejas disjuntas solo pueden compartir el contacto por el producto de tres primos. La suma sobre pasos y la selección por puentes funcionan como en traza. Se obtiene la propiedad de §2 con la nueva disjunción, manteniendo las hipótesis de este apartado.

## 5. Iteración finita

Fijamos $\epsilon>0$ pequeño según $r,\delta,\eta$, elegimos $\rho$ para que cada presupuesto de cuadrículas sea menor que $\epsilon n$ y tomamos $C$ suficiente para ambos argumentos de traza después de elegir los colores. La cota de bloques es uniforme sobre todas las relaciones posibles porque se aplica por pareja en su clase entera.

Para el primer nivel empezamos con todas las transiciones. Se borran todas las que usan una incidencia sin cuadrícula viva ordinaria, o una transición que no interviene en ninguna familia sincronizada ordinaria con transiciones y cuadrículas vivas. Se da prioridad a la primera regla. La pérdida de la primera es menor que $\epsilon n$ por el primer borrado de la incidencia fallida. Para la segunda regla se necesita una precisión de orden temporal. En la colección de transiciones retiradas por la segunda regla, asignamos a cada incidencia un testigo que estaba vivo en el instante de la **última** retirada de esa colección que la usa. Existe por la prioridad de las cuadrículas, y se puede registrar actualizando el testigo en cada retirada. Si la pérdida fuese $\ge\epsilon n$, §2 daría una familia con colores de esos testigos. Al retirar su primera transición todos los testigos estarían vivos, pues cada uno se escogió en una retirada igual o posterior. Es imposible. Por tanto el coste total es inferior a $2\epsilon n$. La relación soportada por lo que queda es $\mathcal I_0$.

Para pasar de $i-1$ a $i$, fijamos $\mathcal J=\mathcal I_{i-1}$ y retiramos las transiciones que usan incidencias no aptas de §3, a coste menor que $\epsilon n$. Repetimos las dos reglas anteriores y añadimos la regla de retirar una transición que no figure en una familia de §4 con todas las transiciones aún vivas. Los testigos de §4 son los fijos en $\mathcal J$ y no se vuelven a condicionar al nivel en construcción. Las dos primeras reglas cuestan lo mismo que antes. La colección retirada por la tercera tiene peso $<\epsilon n$ por §4 y el primer borrado de una transición de la familia. Queda definida $\mathcal I_i$.

El coste acumulado de transiciones es a lo sumo $(2+4r)\epsilon n$. Tomamos $\epsilon$ de modo que $12(2+4r)\epsilon n<\min(\delta,1/2)W_*$. Las incidencias perdidas verifican entonces la cota elegida. Los comienzos se obtienen por la eliminación única de cuadriculas §4 en cada nivel, y las potencias del soporte por $N_x\ll M_x$. Esto prueba la afirmación con niveles anidados, sin pasar a una intersección infinita.
