# Sexta ronda. Tres primos altos y tres bajos

En el corte $n^{9/25}$ con $U\le0,00002n$ huecos se obtienen simultáneamente estas consecuencias para $n$ grande.

* Hay más de $n^{0,503}$ posiciones con al menos tres aciertos bajos de exponentes en $(0,36;0,4985]$, tres altos en $(0,5005;0,639]$ y al menos ocho en la unión de ambas franjas. En cada posición hay un $K_{3,4}$ o $K_{4,3}$ de cruces bajo-alto con producto $\le n^{0,999}$.
* Se pueden escoger $\gg n$ configuraciones de tres bajos y tres altos con los nueve cruces permitidos, en posiciones del tipo anterior. Ningún par alto se repite en toda la colección, ni ningún cruce en la misma posición. El número de configuraciones de cada etiqueta utilizada $p$ puede exigirse entre $\delta n/p$ y $2n/p$ para $\delta>0$ fija.
* Se pueden extraer $\gg n^{0,5005}$ configuraciones sin repetir altos ni posiciones, o bien $\gg n^{0,36}$ sin repetir ningún primo ni posición.

## Presión doble

Tomamos $a=0,36$, $b=0,5005$, $z=0,999$ en [r6_cuadros](r6_cuadros.md). Escribimos $A$ para el número de cruces permitidos en una posición, $j,k$ para los grados bajo y alto, $t$ para el grado total. Sea $P=(A-2(t-1)_+)_+$. Por [r6_tres_altos.py](r6_tres_altos.py), con la misma serie racional de r6_cuadros,
$$
 \int_a^{z-b}\log((z-x)/b)\,dx/x - 2(\log(1/a)-1)>0,000217.
$$
Al descontar $2U$ todavía hay un margen $>0,00017 n$ para $n$ grande. El recorte de [altaSinPerdida (4)](altaSinPerdida.md) permite retirar cualquier conjunto de $O(n^{0,503})$ posiciones con coste $o(n)$ en $A$. También basta la estimación de r6_cuadros (1) rebajando ligeramente el corte en el producto para el recuento inferior, por continuidad. En consecuencia $\sum_{m\notin E}P(m)>0,00017 n$ para esos conjuntos $E$.

Cuando $P>0$, necesariamente $A>2(j+k-1)$ y $A\le jk$. Por ello $j,k\ge3$ y $j+k\ge8$, ya que para $2\le j+k\le7$ con ambos positivos $jk\le2(j+k-1)$. Ordenando los bajos por tamaño, sus grados en el grafo de cruces son $k_1\ge\ldots\ge k_j$ y cada vecindad es un segmento inicial de los altos ordenados. Si faltaran tanto el $K_{3,4}$ como el $K_{4,3}$, entonces $k_3\le3$ y $k_i\le2$ para $i\ge4$. Así $A\le2k+3+2(j-3)<2(j+k-1)$, imposible.

## Selección lineal

En las posiciones con $P>0$ tenemos
$$
 P\le\sum_{i=3}^j(k_i-2)_+
 \le3\sum_{3\mid i,\ 3\le i\le j}(k_i-2)_+ .
$$
En efecto, los dos primeros bajos aportan a lo sumo $2k$, y agrupamos los restantes de tres en tres. Fijamos $B=10^6$ y omitimos los índices de la última suma con $k_i<j/B$, a coste a lo sumo $\sum j^2/B\le2n/B$.

Para cada índice retenido con $k_i\ge3$ usamos los bajos $i-2,i-1,i$. Entre los $k_i$ altos comunes prohibimos las parejas ya usadas $4B$ veces en la misma posición. En cada etapa tomaremos triples disjuntos de altos sin parejas prohibidas. Un alto ha aparecido en a lo sumo $j/3$ triples anteriores por posición, por tanto su grado en el grafo prohibido es $\le2j/(12B)\le k_i/6$. Una familia maximal de triples disjuntos permitidos deja a lo sumo $2+k_i/3$ altos sin utilizar. En efecto, con más vértices se pueden escoger tres sucesivamente evitando a los vecinos prohibidos de los anteriores. La familia tiene tamaño $\ge (2k_i/3-2)/3\ge(k_i-2)/9$ si $k_i\ge4$. Para $k_i=3$ el grafo prohibido es vacío y se usa un triple.

Se han construido así $\gg n$ configuraciones y cada cruce se usa una sola vez por posición. Como cada pareja alta acierta en una sola posición a lo sumo, cada tal pareja participa en $\le4B$ configuraciones globalmente. Escogiendo una configuración y eliminando todas las que contengan alguno de sus tres pares altos se pierden $\le12B$ por elección. Quedan $\gg n$ configuraciones sin repetir pares altos.

La poda y los emparejamientos de [r6_cuadros §4](r6_cuadros.md) se aplican sin cambios en los exponentes. Cada configuración que usa $p$ consume cruces distintos con posición y por tanto hay a lo sumo $2n/p$ configuraciones por primo. Se borran etiquetas con menos de $\delta n/p$ configuraciones, con pérdida $\le2\delta n$. Para exigir posiciones distintas en la selección de tamaño $\gg n^r$ se retiraron previamente las posiciones con $A>n^{1-r}$, en número $O(n^r)$ por la suma global de $A$. Tanto $r=0,36$ como $r=0,5005$ están por debajo de $0,503$. El coste de eliminar configuraciones con posición o alguna de las etiquetas restringidas en común es $O(n^{1-r})$ por elección. Esto prueba los tamaños anunciados.

La selección lineal fuerza muchos encuentros entre tres primos mayores que la raíz y tres menores. El coste en posiciones distintas sigue siendo sublineal y el argumento no da una contradicción para clases arbitrarias.
