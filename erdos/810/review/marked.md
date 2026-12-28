# Revisión independiente de las permutaciones marcadas

28 de diciembre de 2026. Revisión por un subagente de Codex ajeno a la autoría de [marcadas.md](../team/810/obstruccion/marcadas.md), sin el diálogo de investigación.

**Dictamen.** Acepto la construcción, los valores de la independencia y la capacidad en el rango enunciado, los tres casos pequeños y el número de permutaciones de las familias descritas. No encontré objeciones pendientes. La prueba cierra el problema auxiliar de capacidad para $q\ge4$. **El problema 810 sigue abierto en estos resultados.** Las cotas al recortar filas son específicas de estas familias y sus productos cartesianos. La revisión no acredita prioridad bibliográfica ni constituye una formalización en Lean.

## Del grafo original a las marcas

Cotejé el [enunciado de Formal Conjectures](../sources/ErdosProblems/810.lean), la [reducción inicial](columns.md), la primera sección de [la nota de conmutadores](../notes/commutators.md) y el grafo de [la nota semidefinida](../notes/marked-theta.md). El enunciado pide un mismo $\epsilon>0$ para todos los órdenes suficientemente grandes. El grafo es simple y se usan a lo sumo $n$ colores. Los ciclos tienen cuatro vértices distintos y pueden tener cuerdas. La coloración original puede repetir colores en un vértice.

Un corte retiene al menos la mitad de las aristas. Al completar las partes con vértices aislados se obtiene una tabla $n$ por $n$ de densidad $a$ acotada inferiormente si había densidad positiva. Dos filas solo pueden tener celdas del mismo color en una misma columna una vez, pues dos de esas columnas darían un rectángulo prohibido. Por ello la suma de cuadrados de las multiplicidades columna-color es a lo sumo $n^2+2\binom n2$ y análogamente por filas. Al descartar grupos de multiplicidad mayor que $L=\lceil 8/a\rceil$ se pierden a lo sumo $4n^2/L$ celdas. Descomponer cada color residual en $L$ emparejamientos por el teorema bipartito de Kőnig conserva los rectángulos arcoíris y da una coloración propia con $O(n)$ colores.

Con un dominio $D_i$ por fila, la ampliación de la nota de conmutadores construye biyecciones $P_i$ entre dos conjuntos del mismo tamaño $N=O(n)$ con
$$
                 P_iD_j\cap P_jD_i=\varnothing\quad(i\ne j).
$$
Una coincidencia en un color real exigiría dos celdas del mismo color en columna común o en la diagonal de un rectángulo lleno. Una coincidencia de colores auxiliares usaría dos veces la misma columna, ocupada y vacía en una de las filas. Es decisivo reservar un color auxiliar por columna. Una compleción arbitraria de las entradas reales puede fallar. La extensión posterior, enviando un conjunto común de colores al dominio de cada fila, da la formulación con conmutadores. Las constantes y los redondeos de esa reducción permiten todos los órdenes grandes.

Identificando los dos conjuntos de tamaño $N$, la condición de disyunción equivale a independencia de las marcas $(P_i,x)$, $x\in D_i$. Dentro de una permutación la igualdad de cruce solo puede darse si las marcas coinciden. Dos filas con la misma permutación tienen dominios disjuntos y pueden fusionarse, preservando la disyunción frente a las demás. Recíprocamente, las marcas independientes dan una tabla propia al escribir $P_i x$ en la columna $x$ de su fila. Toda coincidencia de color en un rectángulo lleno contradice la disyunción o la inyectividad. Si hay $\Omega(N^2)$ marcas en $O(N)$ filas se puede recortar a las $N$ filas mayores conservando $\Omega(N^2)$ marcas. Tomando $N=\lfloor n/2\rfloor$ y añadiendo vértices aislados se obtiene el grafo requerido, siempre que los datos existan para todos esos $N$. El solo número de marcas no garantiza el control de las filas.

## Independencia y producto

La igualdad $\sigma y=\tau x$ se cumple también al comparar un vértice consigo mismo. En la potencia fuerte, dos palabras distintas son adyacentes si y solo si todas sus coordenadas cumplen la igualdad, incluidas las coordenadas idénticas. La fibra determinada por $(x,\sigma x)$ es una clique. Sus productos particionan los vértices en $q^{2k}$ cliques. Un conjunto independiente de tamaño $q^2$ en una coordenada alcanza esa cota por producto, pues en alguna coordenada de cada par distinto falla la igualdad. Resultan la independencia $q^{2k}$ y la capacidad de Shannon $q^2$ para $q\ge4$.

En el árbol con etiqueta $x$ y raíz $z$ cada letra distinta de $z$ es el extremo hijo de exactamente una arista. Los $q-1$ índices $y\ne x$ enumeran las aristas, así que las imágenes, con $\sigma_{xz}x=z$, forman una biyección. Con marcas iguales se distinguen las raíces. Con marcas diferentes la disyunción de los dos conjuntos de extremos excluye la igualdad de cruce.

* Para $q\ge5$, intercambiar $1$ y $-1$ permuta los inicios de las aristas del camino $x+1,x+2,\ldots,x$. Dos aristas se tocan únicamente si la diferencia de inicios es $0$ o $\pm1$. Para $d\notin\{0,\pm1\}$ la diferencia es $d$, incluso para el elemento de orden dos si existe. Para $d=\pm1$ es $-3d$. Ninguno de $2,3,4$ es divisible por $q\ge5$, lo que cubre también el borde $q=5$.
* Para $q=4$, intercambiar las dos primeras y las dos últimas entradas conserva la paridad. Luego $S_{xy}$ y $S_{yx}$ son complementarios. Las tres terminaciones pares al fijar $x$ son rotaciones de la misma terna, de modo que se usan una vez las tres hojas de la estrella.

La frase final de [marked-theta.md](../notes/marked-theta.md) sobre lo que su valor semidefinido deja abierto es correcta respecto de ese cálculo por sí solo. La construcción posterior demuestra la igualdad para la capacidad sin restricción de filas. También da una certificación semidefinida sencilla al tomar la matriz exterior del indicador del conjunto independiente y dividirla por su tamaño. La matriz tiene traza uno, es positiva semidefinida, tiene entradas no negativas y se anula en las aristas. No se precisa revalidar el certificado espectral de la [revisión anterior](product.md).

## Recuento de filas y casos pequeños

Para $q\ge5$, al evaluar en $x+1$ todas las marcas $u\notin\{x,x+1,x+2\}$ fuerzan una imagen en $\{x+1,x+2\}$, incompatible con la marca $x$. Al evaluar en $x-1$ se excluyen todas las marcas $u\notin\{x,x-1,x-2\}$. Ambos conjuntos de excepciones solo comparten $x$. Por ello hay $q^2$ permutaciones distintas.

En la estrella de orden cuatro la raíz $x$ produce un punto fijo y un ciclo de longitud tres. Cambiar la raíz a $z\ne x$ transpone las imágenes $x,z$ e inserta $x$ en el ciclo de los otros tres puntos. Para un ciclo de cuatro escrito empezando por $x$, la marca $x$ lo produce exactamente cuando la lista de cuatro entradas es par. Las cuatro rotaciones alternan paridad, así que cada uno de los seis ciclos recibe dos marcas. Junto con los cuatro ciclos de tres hay diez filas. En un producto las permutaciones se distinguen por sus coordenadas y las multiplicidades se multiplican. Para $N=q^k$ el peso máximo por fila es $1$ si $q\ge5$ y $2^k=\sqrt N$ si $q=4$. De ahí las cotas $O(N)$ y $O(N^{3/2})$ para las marcas tras conservar $O(N)$ filas. Esto no restringe familias arbitrarias en la potencia fuerte. La [cota por rango](../notes/tensor-rank.md) para acciones por coordenadas de alfabetos hasta cinco tiene hipótesis y prueba propias.

Para cada marca $x$ se admiten como máximo $q$ permutaciones por inyectividad de la evaluación en $x$ dentro de una familia independiente. Al alcanzar $q$, la imagen de cualquier $y\ne x$ no puede ser constante pues ese valor también se alcanza en $x$ por alguna de las permutaciones. En orden dos se excluye entonces la otra marca, y si ninguna satura hay a lo sumo dos vértices. En orden tres, para superar seis las cantidades deberían ser $3,2,2$ en algún orden. Si $x$ recibe tres, cada una de las otras marcas fija una sola imagen de $x$ por la disyunción de los soportes opuestos. Las dos permutaciones de cada una de esas marcas han de discrepar en ambas posiciones restantes. Los soportes opuestos entre ellas tendrían ambos tamaño dos, imposible. Las construcciones alcanzan los valores $1,2,6$ para $q=1,2,3$. La proposición en esos casos solo trata una coordenada.

## Comprobaciones

Con Python 3.12.14, desde la raíz del proyecto, ejecuté

~~~sh
python3 -B team/810/obstruccion/verifica_marcadas.py | cmp - team/810/obstruccion/verificacion_marcadas.txt
python3 -B review/marked-check.py | cmp - outputs/marked-review.txt
~~~

El [programa del autor](../team/810/obstruccion/verifica_marcadas.py) recorre las aristas por expansión desde la raíz. Su búsqueda para $q\le3$ separa conjuntos que omiten el último vértice de los que lo usan y deben omitir a sus vecinos. El [control independiente](marked-check.py) prueba todos los subconjuntos para $q\le3$, construye las permutaciones por corte de caminos o ciclos explícitos y comprueba la disyunción por conjuntos de imágenes hasta $q=64$. En la tercera potencia verifica directamente las marcas de los ejemplos de órdenes cuatro y cinco. Solo al final compara las listas completas con las del autor hasta $q=32$ y reproduce la salida byte a byte.

En orden cuatro, al alcanzar 16 marcas todos los conjuntos $S_{xy}$ de imágenes para $x\ne y$ tienen tamaño al menos dos y son complementarios a los opuestos. Para cada par no ordenado hay seis elecciones. El [control](../outputs/marked-review.txt) recorre las $6^6$ asignaciones. Para cada $x$ prueba las 24 permutaciones contra las tres restricciones correspondientes y comprueba que si las cuatro raíces son posibles, hay una única permutación por raíz. Sin presuponer forma de árbol se obtienen 2112 familias máximas etiquetadas. Se distribuyen entre 10, 12, 13, 14 y 16 filas con frecuencias 48, 576, 576, 432 y 480, respectivamente. Ninguna usa una permutación más de dos veces. El mínimo de diez filas en una coordenada es una comprobación finita adicional.

## Versiones examinadas

Huellas SHA-256 de los archivos examinados, los apoyos directos y los dos controles de esta revisión.

~~~text
ff68025da31fafbc5619f276192c126130231a52b3339473b23efd26e721617b  team/810/obstruccion/marcadas.md
63ea5f6e692e49c88e886c68cf39ebf3d5e61db724cfd62367c7614419de34cf  team/810/obstruccion/verifica_marcadas.py
cf36673781af800be6686c179757f8452a79c89fa7f96c1ddfcd26c96779fad1  team/810/obstruccion/verificacion_marcadas.txt
9aa1b9dfe2a02bad021dc5d63c5177d350c12163c947a25d01e143e7ca1aa2c1  notes/marked-theta.md
aacc6f902d04f50d14f27959784d7cb52848b22a37d6735663b2ab79cc89768a  notes/commutators.md
55252d4ecff8437bf7e10b381f940bd190f6c2bf481e22049fbb1f70733c6008  notes/tensor-rank.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
6e480923b83178fe79cbe96698606a1059f17fee4d82d68516bbf298cb17a82b  review/columns.md
50679b2a2905b5043321ac3c55ac261cc2ba8dd5fc8666cab63f5a3c750b4866  review/marked-check.py
1b4edbf0a673beb51cc5b493bc4734403d880df02b8ac2da365687a535a52a32  outputs/marked-review.txt
~~~
