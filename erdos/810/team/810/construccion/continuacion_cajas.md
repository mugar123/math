# Dirección pendiente después de la recurrencia en grupos

28-XII-2026. Programa de investigación para el caso general de 810. El único resultado demostrado en esta fase figura en [recurrencia por productos](recurrencia_diamantes.md).

## Cajas sobre las marcas de un color

Fijemos una clase de color $i$ de tamaño lineal, escrita $x\mapsto p_i x$ en $X_i$. Sobre sus filas ponemos $S(x,u)=A(x,p_i u)$. Son unos la diagonal y, para cada otro color $j$, las posiciones $(x,q_j x)$ de la aplicación parcial $q_j=p_i^{-1}p_j$ restringida a $X_i$ y con imagen en $X_i$. Para dos raíces distintas $x,u$ del dominio de $q_j$ se tiene exactamente
$$
          S(x,q_j u)S(u,q_j x)=0.
$$
Esta prohibición adicional se puede usar junto a $S(x,u)S(u,x)=0$ fuera de la diagonal. El objetivo es muestrear una caja con posiciones $X_v\in X_i$, de coordenadas $v_1,\ldots,v_d$, y estabilizar el par $(S(X_u,X_v),S(X_v,X_u))$ para $u<v$ por el conjunto de ejes que crecen. En los dos intervalos $H,K$ elegidos por el triángulo de la nota se obtienen cuatro filas distintas $x,u,v,y$. Los cinco arcos comparables
$$
      x\to u,\quad x\to v,\quad u\to y,\quad v\to y,\quad x\to y
$$
tienen el mismo par de bits. Queda sin controlar la pareja incomparable $u,v$.

Bastaría imponer por la caja la siguiente propiedad para los dos intervalos, ya sea siempre o en una colección de parejas de intervalos que por Ramsey contenga un triángulo monocromático para toda pintura. Exigir $u=q_j x$, $y=q_j v$ para algún $j$, junto con $S(v,u)=1$. Los dos arcos del color $j$ obligan entonces por estabilización a $S(x,y)=1$, lo que contradice la prohibición adicional. La última exigencia por sí sola es fuerte. Si se permite en su lugar $v=q_j x$, $y=q_j u$, se requiere $S(u,v)=1$.

## Dificultad del producto ingenuo

Al componer aplicaciones parciales $q_{a_d}\cdots q_{a_1}$, sólo el cambio en el último eje da un paso de color conocido, y eso si una de sus dos opciones es la identidad. El resto del producto conjuga el paso cuando el eje cambiado es anterior. En particular no se obtiene la propiedad para los dos intervalos arbitrarios elegidos por Ramsey. Además la pareja incomparable puede orientarse sistemáticamente al revés de la necesaria. Una ordenación lexicográfica de las direcciones ilustra que no basta conocer sólo los pasos que alteran el último eje.

El siguiente intento sería trabajar directamente en el conjunto de **todas** las marcas, en el que actúan tres grupos de permutaciones, los que conservan las filas, los que conservan las columnas y los que conservan los colores. La [selección de torneos](torneos_equilibrados.md) realiza simultáneamente muchos productos del tercer grupo por un elemento del primero y uno del segundo en una orientación prescrita. El primer objetivo concreto sería conseguir familias de cajas con varios cortes de eje que lleven una de las igualdades de colores anteriores y en las que los pasos en sentido inverso fuercen el bit de la pareja incomparable. Las cotas de [prismas](../orquestador/prismas.md) descartan que baste adivinar de una lista fija el color de la marca enfrentada a un hueco. No se ha deducido la existencia de las cajas requeridas, ni una solución de la pregunta general.
