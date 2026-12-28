# Control de parejas en las involuciones de casi todo el tablero

28 de diciembre de 2026. Extensión de [siete letras](siete_letras.md) a la selección local de [giros completos](../obstruccion/giros_completos.md). Esta deducción depende de los dos argumentos mencionados. La cota de [prismas](prismas.md) se usa con tablas de prueba que completan los huecos.

## Enunciado

Bajo las hipótesis del teorema local de giros completos se conservan sus cuatro conclusiones y se puede imponer la condición adicional siguiente. Se elige una tabla latina completa $G$ de lado $n$ y se completa la tabla original $T$ con sus símbolos sólo en las posiciones vacías, empleando dos alfabetos disjuntos. Denotamos esta tabla propia completa por $T^*$. Para cada pareja de marcas
$$
                  e=(x,v),\quad f=(u,y),\quad T(e)=T(f)=i
$$
se ordenan primero las marcas de modo que el primer cruce $h=(x,y)$ esté ocupado si la pareja es mixta. Si ambos cruces están vacíos se elige cualquier orden fijo antes de elegir $G$. Se pone
$$
                     j=T^*(x,y),\qquad l=T^*(u,v).
$$
Así $l$ siempre es una etiqueta auxiliar y $j$ lo es sólo cuando los dos cruces son huecos. En cada familia, cada valor de cada pareja entre las siete letras $x,y,u,v,i,j,l$ se repite a lo sumo un número acotado de veces. La cota puede depender de los parámetros del teorema local. También se pueden contar simultáneamente las dos orientaciones de cada pareja, duplicando la cota, pues la otra orientación sólo permuta las siete coordenadas.

La tabla auxiliar se puede elegir en la forma $G(u,v)=\pi(u)+v$ en $\mathbb Z/n\mathbb Z$, con probabilidad tendiente a uno para $\pi$ uniforme. Basta una sola tabla para las dos orientaciones y todos los huecos de todas las familias.

## Los recuentos en los dos huecos

Antes de imponer tipos o prohibiciones consideramos todas las parejas no ordenadas cuyos dos cruces están en la región $D$ del teorema local y cuyas marcas están en $A$. Con ese orden fijo, los papeles son los de (4) en [siete letras](siete_letras.md), usando la tabla completa en las ternas $xyj,uvl$. Ni $T^*$ ni $G$ necesitan satisfacer el requisito arcoíris.

Las estimaciones de (3) de aquella nota valen para las parejas mixtas. Para las que tienen dos huecos, las multiplicidades fijando $h',j$ o fijando $h,l$ se controlan mediante prismas con tabla de prueba $G$. En efecto dos posiciones opuestas y la etiqueta del giro se relacionan por $R_i$. Se usa la cota uniforme $\sum_{h,l} P(h,l)^2=o(n^4)$ para cualquier $G$. Falta controlar los recuentos $N_{jl}$ y $N_{ijl}$ de parejas con dos huecos cuando las dos etiquetas de los huecos provienen de la misma permutación.

Para $j,l$ fijos de la paleta auxiliar sea $Z=N_{jl}$ o $Z=N_{ijl}$. En el primer caso se permiten todos los colores de las marcas y en el segundo se ha fijado uno. Sea $M$ el número de parejas que se están ensayando, antes de exigir sus letras $j,l$. Tenemos $M\le n^3$ en el primer caso y $M\le n^2$ en el segundo. Cada suceso exige
$$
                       \pi(x)=j-y,\qquad \pi(u)=l-v .
$$
Como $x\ne u$, su probabilidad es cero o $1/(n)_2$, donde $(n)_r=n(n-1)\cdots(n-r+1)$. Así $\mathbb E Z\le M/(n)_2$. En la varianza agrupamos los pares de ensayos por sus filas y acotamos sólo las contribuciones positivas.

* Con cuatro filas distintas la covarianza es a lo sumo $1/(n)_4-1/(n)_2^2=O(n^{-5})$.
* Con tres filas distintas fijemos el primer ensayo y qué lugar ocupa la fila común en ambos ensayos. La consistencia de las prescripciones determina la columna de la segunda pareja en el cruce de esa fila. Conocer un cruce y el color de las marcas determina toda la pareja. Quedan a lo sumo $n$ posibilidades de color, por la propiedad de tabla propia en la fila de ese cruce, y sólo una si se ha fijado $i$. La probabilidad conjunta es a lo sumo $1/(n)_3$.
* Con las mismas dos filas, fijado su orden en el segundo ensayo, las prescripciones determinan sus dos columnas. Los cruces determinan las dos marcas, por lo que queda a lo sumo un ensayo para cada orden. La probabilidad conjunta es a lo sumo $1/(n)_2$.

Para $N_{jl}$ se obtiene $O(n^6/n^5+n^4/n^3+n^3/n^2)=O(n)$ para la varianza. Para $N_{ijl}$ se obtiene $O(n^4/n^5+n^2/n^3+n^2/n^2)=O(1)$. Por consiguiente
$$
              \sum_{j,l}\operatorname{Var}N_{jl}=O(n^3),
               \qquad \mathbb E\sum_{i,j,l}N_{ijl}^2=O_C(n^3).
$$
Los alfabetos separados de $j$ distinguen los dos casos de parejas. Como $\mathbb E N_{jl}\le n^3/(n)_2\le 3n/2$ para $n\ge3$, podemos retirar los giros con $N_{jl}>3n$ con coste esperado $o(n^3)$ entre los dos casos. Lo mismo vale para los que tienen $N_{ijl}>\sqrt n$. Como en siete letras las otras dos multiplicidades excepcionales se acotan por $o(n)$ retirando $o(n^3)$ parejas. Estas estimaciones dan las retiradas anunciadas con probabilidad tendiente a uno.

## Incorporación al redondeo

Se impone la prohibición de las parejas retiradas reduciendo a la mitad la constante de prohibiciones admitidas por giros completos. El muestreo y la selección de plazas se aplican sin otros cambios. En el hipergrafo muestreado se añaden los nueve papeles
$$
                          xu,vy,uj,vj,ij,xl,yl,il,jl .
$$
Cada vértice añadido tiene grado a lo sumo $3n$ por los recuentos y (5) de siete letras. La misma tabla de cierres muestra que los codegrados son $o(n)$. En el hipergrafo inicial de giros completos un vértice de cruce puede realizar el papel $h$ o el papel $h'$ en aristas distintas. Asimismo una plaza de una marca puede corresponder a $e$ o $f$. Para el codegrado con un vértice añadido se suman las dos cotas según el papel. El sorteo de plazas usa sólo una arista por pareja, por lo que no se introduce otra multiplicidad.

Con $B$ la constante del lema de pesos de giros completos, repartimos las incidencias de cada vértice añadido entre $\lceil 3B\rceil$ copias, con diferencias de grado a lo sumo uno. El grado no excede $\Delta=\lceil n/B+(n/B)^{2/3}\rceil$. Se regulariza y colorea con uniformidad trece como en siete letras. El número de clases sigue siendo $(1+o(1))n/B$. La cuenta de los vértices obligatorios de giros completos se efectúa únicamente en los cuatro papeles originales y no cambia. Esto demuestra el resultado.

Las multiplicidades obtenidas se refieren a una sola familia. En particular no se controla con una constante el número de emparejamientos distintos que recibe un hueco al juntar todas las familias.

## Comprobación adicional

El [verificador](verifica_siete_completas.py) contrasta los primeros y segundos momentos de los recuentos en dos huecos por enumeración de todas las permutaciones de órdenes cuatro a siete y por agrupación según las filas compartidas. Se usan sólo enteros. La [salida](verifica_siete_completas.out) se obtiene con `python3 -B verifica_siete_completas.py`.
