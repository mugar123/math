# Familias sin sumas mixtas y elección de pasos primos

Consulta del 26 de diciembre de 2026. Se buscaron antecedentes sobre conjuntos libres de progresiones, emparejamientos aditivos, eliminación de triángulos, configuraciones de formas lineales en primos y emparejamientos con diferencias primas. Se consultó OpenAlex y se contrastaron directamente dos textos de arXiv. El resultado de la búsqueda es parcial. No se afirma prioridad.

## Entradas para la comparación

* Green y Tao, [*Linear equations in primes*](https://doi.org/10.4007/annals.2010.171.1753), [versión consultada](https://arxiv.org/abs/math/0606088v2), corolario 1.7. El artículo enuncia su teorema general con hipótesis adicionales en la fecha de esa versión. El corolario 1.7 ya da incondicionalmente los sistemas de complejidad a lo sumo dos. En [B-132](../packets/treslistas/informe.md) se usan cinco formas en tres variables, de rango tres, sin dos vectores proporcionales. Se ha comprobado también la partición de complejidad uno y la positividad de los factores locales para este sistema concreto.
* [Aaronson](https://arxiv.org/abs/1612.04172) estudia la relación de los emparejamientos aditivos con los lemas de eliminación. Aquí se usan tres listas en los enteros y se incluye una dirección en la que se imponen pasos que son primos de la mitad superior del intervalo. La [búsqueda de la ronda 16](reparacion-y-emparejamientos.md) recoge otros vínculos con los grafos de distancias primas.
* [Elsholtz, Hunter, Proske y Sauermann](https://arxiv.org/abs/2406.12290) mejoraron la construcción clásica de Behrend. [Elsholtz y Roth](https://arxiv.org/abs/2611.40206v1), teorema 1.2 del preprint de noviembre de 2026, enuncian $r_3(N)\ge N\,2^{-(C+o(1))\sqrt{\log_2N}}$ con $C<2{,}60685$. Se comprobó el enunciado publicado en arXiv, sin rehacer su demostración. La implicación de [B-132](../packets/treslistas/informe.md), de confirmarse, transferiría ese exponente a $G^*$ con un factor polilogarítmico, absorbible en el $o(1)$. Esta aplicación usa el preprint como premisa externa. No es una afirmación de que el conjunto tenga una representación en una esfera de cifras equilibradas.

## Dos problemas diferentes

Se puede elegir la lista de primos en la transferencia de emparejamientos aditivos. Para mantener **todos** los primos altos, los pasos ajenos a la lista elegida pueden mejorar el óptimo entero. El argumento de [B-118](../packets/todosaltos/informe.md) los asigna a sus propias parejas y protege los colores iniciales. En [B-131](../packets/cifrasesfera/informe.md) se estudia el coste de esta protección en la construcción por esfera. En unidades de $\sqrt{\log_2 n}$, la constante clásica de la esfera es $2\sqrt{2}$, que supera la de los preprints mencionados. No se infiere que los métodos recientes conserven la protección al introducir todos los primos.

## Identificación de las fuentes consultadas

Las versiones completas pueden recuperarse de los enlaces indicados. Las sumas SHA-256 de los dos PDF consultados son

~~~text
4cc772cfa6f2f9fa2af82d07b6323669c8150ac1911e83a245cc667f956500f5  math/0606088v2
b74011480b869573358fda30ee24013962652d13a0aa4a71305c52ca678d43a5  2611.40206v1
~~~
