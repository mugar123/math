# Extensiones de la obstrucción de anchura

27-XII-2026. Se usa el teorema y la notación de [anchura_soporte.md](anchura_soporte.md).

## 1. Partes de distinto tamaño

La prueba funciona con r=∏|X_i| filas y n columnas, sin relación prescrita entre r y n, siempre que m→∞, que el número de colores sea a lo sumo Cn, que la aproximación tenga o(rn) excepciones y que la conclusión buscada sea |A|=o(rn). En el apartado 3 de la prueba, la densidad media del dominio de un color en una fibra es |A|/(rN), y el promedio de la cota para las excepciones es |F|/(rN). Éstos son los únicos cambios. Si un soporte cuadrado denso se restringe a una selección de filas fijando arbitrariamente parte de sus dígitos, se puede escoger la fijación para conservar al menos la mitad de la densidad y que la fracción de discrepancias siga tendiendo a cero. Esto se sigue por promedio y Markov, pues todas las fibras tienen el mismo tamaño.

## 2. Un número acotado de lecturas por dígito

El teorema sigue siendo cierto para programas de anchura acotada con un orden de lectura prefijado común a todas las columnas, donde cada dígito de fila se lee a lo sumo b veces, con b fijo. Las transiciones pueden depender de la columna completa y de la posición. Se permiten niveles sin lectura, que se absorben en la transición siguiente o anterior.

**Prueba.** Existen cada vez más dígitos que tienen el mismo número a≤b de apariciones. Si a=0, se conserva solamente ese conjunto de dígitos y se fijan los demás como en el apartado 1. El programa es constante en las filas de esta restricción, que cae en la clase del teorema haciendo que cada paso sea la identidad y ajustando la aceptación por columna.

Para a>0, colorear cada pareja de dígitos i<j de ese conjunto por el orden relativo de sus 2a apariciones en el programa. Hay a lo sumo binom(2a,a) posibilidades. Por Ramsey se puede conservar un conjunto de tamaño tendiendo a infinito en el cual ese orden relativo sea siempre el mismo. Fijar los demás dígitos con la garantía del apartado 1 y absorber sus transiciones, que ahora dependen solo de la columna.

Denotar por t_{i,p} el momento de la p-ésima aparición del dígito i conservado. Para cada p, los tiempos t_{i,p} son estrictamente crecientes en i o estrictamente decrecientes. Para dos apariciones adyacentes p,p+1 hay exactamente dos situaciones posibles.

* Todas las apariciones p preceden a todas las p+1.
* Los intervalos desde t_{i,p} hasta t_{i,p+1} están ordenados por i, sin solaparse, en sentido creciente o decreciente. En efecto, si la primera situación falla, hay dos dígitos para los cuales esos intervalos ya están separados en alguno de los dos órdenes. Por homogeneidad esto sucede con cada pareja en el mismo sentido.

Separar los niveles p,p+1 en el primer caso, y unirlos en el segundo. En una clase contigua de niveles unidos todos los sentidos coinciden, porque comparten el sentido de la aparición intermedia. Además las apariciones de un dígito en la clase preceden a las del siguiente en ese sentido. Para comprobar la última afirmación por inducción, si los niveles p,…,q están agrupados en sentido creciente y q,q+1 también, para i<j<k se tiene

    t_{i,q+1} < t_{j,q} < t_{k,p}.

La homogeneidad en las parejas permite reemplazar i,k por dos índices cualesquiera en el mismo orden. El argumento decreciente se obtiene invirtiendo el orden de índices. Basta haber conservado al menos tres dígitos.

Así hay como mucho b pasadas, cada una de ellas monótona en uno de los dos sentidos, tras componer las lecturas agrupadas del mismo dígito. En una sola lectura creciente se puede almacenar para cada pasada la transformación parcial ya determinada en el monoide de funciones del conjunto de estados. Para una pasada creciente se multiplica a la derecha y para una decreciente a la izquierda. Al terminar se componen las pasadas en el orden del programa original. Con anchura inicial w esto requiere a lo sumo (w^w)^b estados de almacenamiento, una constante. Se aplica el teorema de [anchura_soporte.md](anchura_soporte.md) con el apartado 1 anterior. □

## 3. Varias reglas y disyunciones

Una función booleana arbitraria de un número acotado de tales programas de lectura acotada, todos con los mismos dígitos de fila pero con órdenes prefijados posiblemente distintos, se puede calcular concatenando sus programas y reteniendo los resultados. El número total de lecturas y la anchura siguen acotados. Se permite que la función booleana dependa de la columna, ya que el estado de aceptación puede elegirse por columna.

Si se toma una **unión** de un número acotado de soportes de los tipos anteriores, se pueden incluso usar identificaciones de los vértices por dígitos diferentes en cada soporte y decidir separadamente si se leen filas o columnas. En efecto, si A difiere de esa unión en o(n²) celdas y A es denso, uno de los soportes B de la unión contiene Ω(n²) celdas de A. La restricción A∩B sigue teniendo todos los rectángulos completos arcoíris y difiere de B en o(n²) posiciones. Se contradice el teorema para B, después de trasponer si procede. La misma observación permite decidir por fila si una regla que lee columnas interviene o no en la unión, pues la habilitación por fila se codifica en la aceptación del programa correspondiente.

Estas conclusiones no tratan órdenes de lectura arbitrariamente dependientes de la otra parte, ni estrategias que escojan el siguiente dígito según un cálculo anterior sin un calendario de lecturas de multiplicidad acotada.
