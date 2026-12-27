# Cuadrículas sincronizadas en las ventanas de cada familia

Se puede reforzar [incidencias](incidencias.md) sin modificar los exponentes ni los órdenes de $h,K$. Las constantes pueden depender de $k$. Se conserva la malla interior o, indistintamente, la variante exterior de §5.

## 1. Enunciado

Cada incidencia viva $(x,e)$ pertenece a una cuadrícula completa
$$
 \{x_0+i d+j g:0\le i,j<k\}
$$
de $k^2$ posiciones distintas, todas con la misma pareja viva $e$. Las diferencias $d,g$ satisfacen las cotas de [nucleo](nucleo.md). En particular $d\le BP_e$, $g>Td$, $g>n/B$, y ambas son múltiplos de $P_e$. Más de $n^\gamma$ posiciones se realizan como la esquina $x_0$ de una de estas cuadrículas.

En la familia de $m$ caminos que atestigua cada incidencia se eligen además cuadrículas simultáneas para las dos parejas adyacentes a cada contacto. **Para una misma pareja de la familia, todas las cuadrículas de sus contactos son traslaciones exactas entre sí y mutuamente disjuntas**. El contacto tiene los mismos índices $(i,j)$ en todas ellas. Esto se aplica en particular a los $m$ contactos de cada pareja extrema. No se asegura disjunción entre cuadrículas de parejas diferentes. Se mantiene la validez inducida en los contactos de las rutas.

## 2. Un bloque de dos coordenadas

Dados $\rho>0$ y $k$, existe un entero $B$ tal que cada subconjunto de densidad al menos $\rho$ de $[0,B)^2$ entero contiene un producto de dos progresiones de longitud $k$ y diferencias positivas. Basta Szemerédi unidimensional. Tomamos primero un largo de fila $B_1$ suficiente para densidad $\rho/2$. En un rectángulo de anchura $B_1$ y altura $B_2$, al menos una fracción $\rho/2$ de las filas tiene esa densidad si el total llega a $\rho$. Una misma progresión horizontal aparece en al menos una fracción $\rho/(2B_1^2)$ de las filas por palomar. Elegimos $B_2$ suficiente por Szemerédi para esa densidad y encontramos la progresión vertical de filas. Finalmente tomamos $B$ múltiplo común de $B_1,B_2$ y partimos el cuadrado en rectángulos.

En los índices de la clase común de $e$ ponemos
$$
 R=R(e)=\left\lfloor \frac{n}{B P_e}\right\rfloor+1+\lceil T\rceil B.
$$
Escribimos los índices consecutivos $s=0,\ldots,N_e-1$ como $s=u+Rv$, $0\le u<R$. Como $N_e\le n/P_e+1$, se cumple $N_e\le BR$ y caben en $[0,R)\times[0,B)$. Dividimos la primera coordenada en tramos de ancho $B$, añadiendo lugares vacíos al último tramo y donde $s\ge N_e$. El conjunto sin cuadrículas permitidas tiene a lo sumo
$$
 \rho B(R+B)\le \rho(n/P_e+O_{B,T}(1))
$$
elementos, por el lema de bloques. Una cuadrícula de un bloque produce $d=aP_e$ y $g=bR P_e$ con $1\le a,b\le B$, y cumple las cotas requeridas. Sus puntos son distintos por la unicidad de la escritura de los índices.

## 3. Tipos y estados de ventana

Si una incidencia tiene una cuadrícula viva como en §2, uno de sus tipos es la cuádrupla $(a,b,i,j)$ de diferencias reducidas y coordenadas del contacto en esa cuadrícula. Incluimos en el color además el residuo de $s$ módulo $kB+1$. Hay una cantidad acotada de colores dependiendo solo de $k,B$, no de $T$.

Para cualquier subconjunto $\mathcal J$ de las incidencias iniciales que cumpla la hipótesis de robustez de incidencias §3, y cualquier elección de un color por incidencia de $\mathcal J$, partimos cada ventana en subestados según los colores de sus incidencias. Cada incidencia participa solo en su propio subestado. El número de estados sube en un factor acotado y sigue siendo $O_{k,B}(n/K)$. En cada contacto ocurre como máximo una copia de una pareja. Dos estados de la misma pareja son disjuntos como conjuntos de incidencias; la unicidad de la intersección triple para primos ajenos tampoco cambia. Las matrices $D_r$ marcan todas las copias de una ventana que lleve el primo. La probabilidad de regresar a una ventana con $r$ desde otra que no lo lleva continúa acotada por el mismo recuento en un único contacto. Por tanto toda la prueba de robustez sigue siendo válida con una constante $C$ mayor en $K=\lceil CmL^4\rceil$. Primero se eligen $\rho$ y $B$ usando la masa inicial, y solo después se fija $C$.

Así todos los usos de una pareja en la familia obtenida proceden de una ventana y un color comunes. Dos contactos distintos de esa pareja difieren en índices por un valor $s'-s$ de módulo no nulo menor que $K$ y divisible por $kB+1$. La coincidencia de dos puntos de sus cuadrículas implicaría
$$
 s'-s=a u+bR v,\qquad |u|,|v|<k .
$$
Como $P_e\le n^Z$ y $\theta+Z<1$, se tiene $R>K+kB$ para $n$ grande, lo que excluye $v\ne0$. El caso $v=0$ contradice la congruencia de color porque $|au|<kB$. Esto prueba la disjunción prometida.

## 4. Poda con testigos que pueden cambiar

En [incidencias §4](incidencias.md), la primera regla pasa a retirar una incidencia si no tiene ninguna cuadrícula viva de §2. La segunda la retira si no participa en una familia de caminos con todas las incidencias vivas y con cuadrículas vivas de colores coincidentes en cada estado. No se fija permanentemente un color al comienzo. Si una incidencia falla la primera regla se usa esta con prioridad. Cuando se retira una incidencia por la segunda regla se guarda una cuadrícula entonces viva que la contiene, con su color.

Para la primera regla, la obstrucción del primer borrado vale para cuadrículas completas y el coste sigue siendo menor que $\varepsilon W_0/4$ tomando $\rho$ suficientemente pequeño. Si el conjunto de incidencias retiradas por la segunda regla tuviese tamaño al menos $(1-\varepsilon)W_0$, le aplicaríamos §3 con los colores guardados. Las cuadrículas guardadas no tienen por qué estar contenidas en ese conjunto. Sin embargo, al retirar en orden temporal la primera incidencia de la familia así obtenida, todas las otras incidencias de la familia estaban vivas, y también todas las cuadrículas guardadas de sus incidencias. Estas últimas estaban vivas cuando se retiró su incidencia correspondiente, luego también en cualquier instante anterior. La familia era válida en ese momento, lo que contradice la segunda regla.

Se concluye como en incidencias. Para la afirmación de esquinas basta observar que el conjunto de posiciones de una pareja que no pueden ser esquina de una cuadrícula viva no contiene tal cuadrícula, pues su esquina menor sí serviría. Se aplica una única vez la cota de §2 sobre la relación final y se conserva masa lineal de incidencias. Esto prueba todas las afirmaciones.
