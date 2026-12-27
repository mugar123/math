# Progresiones y ciclos dentro de un mismo conjunto de posiciones en 0,36

Prueba escrita. Combinamos la [presión con proyecciones](combinado.md), la [traza de los paseos cerrados](traza.md) y una eliminación sucesiva. Aquí la hipótesis es cobertura en $c=9/25$ o pocos huecos en ese mismo corte. El argumento de ciclos que se usaba cerca de $1/e$ pedía grados crecientes y concordancia. Para tratar grados incluso acotados usamos parejas en un rectángulo de primos o en un conjunto completo.

## 1. Resultado

Sea $U$ la cantidad de huecos. Escoger una línea de las dos primeras y uno de los dos exponentes $\gamma$ según la hipótesis.

| Aciertos pequeños exigidos en cada posición | $U=0$ | $U\le n/50000$ | $Z$ | $\theta$ |
|---|---:|---:|---:|---:|
| 7 | 0,61946202 | 0,61927562 | 0,973 | 0,02 |
| 8 | 0,59751489 | 0,59741573 | 0,9995 | 0,0004 |

Fijar cualquier entero $k\ge3$ y cualquier factor $T\ge1$. Para $n$ suficientemente grande existe un conjunto $H\subset[1,n]$ con más de $n^\gamma$ posiciones en el que se cumplen simultáneamente estas condiciones.

* Cada posición tiene los aciertos exigidos en la tabla, con primos $n^{9/25}<p\le\sqrt n$.
* En cada posición hay al menos cuatro primos distintos agrupados en dos parejas disjuntas. Para cada pareja $p,q$ elegida, la posición pertenece a dos progresiones de longitud $k$ en $H$, todos sus términos acertados por $p,q$. Sus diferencias $d,g$ satisfacen
$$
 pq\mid d,\qquad pq\mid g,\qquad 0<d\le Bpq,\qquad g>Td,\qquad g>n/B
$$
para una constante $B$ que depende de la línea elegida y de $k$. El umbral para $n$ puede depender también de $T$. Si $T\ge k$, las dos progresiones solo se cortan en la posición dada. Por separado, más de $n^\gamma$ posiciones de $H$ son **primer término** de las dos progresiones para una pareja común.
* Dado $2\le m\le n^\theta$ entero, se puede escoger $H$ de modo que **cada una de sus posiciones** sea uno de los contactos de una familia de $m$ caminos simultáneos como en [ciclos §1](ciclos.md), todos de longitud $h=\lceil\log n\rceil$. Sus contactos están todos en $H$. Cada estado del camino representa una pareja de primos de producto $\le n^Z$. Los dos estados extremos son comunes a los caminos de la familia. Todas las parejas distintas tienen etiquetas disjuntas y los contactos son distintos, incluso entre caminos. Entre las etiquetas de toda la familia, en cada contacto aciertan exactamente las cuatro de sus dos parejas adyacentes. Aquí no se exige concordancia de grados.
* Los contactos de una misma pareja en esa familia están en una ventana de $K=\lceil C m(\log n)^4\rceil$ posiciones sucesivas de la progresión de paso $pq$. Cualesquiera dos caminos dan una identidad
$$
 \sum_{i=1}^{2h} a_i p_i q_i=0,\qquad 0<|a_i|<K,
$$
con los $4h$ primos distintos. Todos los contactos de la familia caben en un intervalo de longitud $O(h K n^Z)=o(n)$. El conjunto $H$ completo no está restringido a ese intervalo.

Las parejas de los ciclos y las seleccionadas para las progresiones pueden ser diferentes. El conjunto de posiciones es común. La prueba usa Szemerédi para longitud arbitraria y los resultados externos de [combinado](combinado.md). En Lean se ha probado la [versión de tres términos](../../ReturnFive.lean) con exponente $4/7$ sin la condición de ciclos.

## 2. Incidencias y margen disponible

Sea $d=6$ o $7$ según la fila. Para evitar confusión, en el resto de la nota $d$ denotará solo ese umbral. Tomamos en [combinado §4](combinado.md) las parejas ordenadas de la expresión $M_x=d F(x)$. En una posición $x$ cuentan las dos orientaciones entre pequeños si uno está en la parte baja, y una orientación desde el pequeño en los cruces admitidos por la región de esa prueba. Sea $t_x$ el grado total. Para una constante $\xi>0$ independiente de $n$,
$$
 \sum_x M_x -d\sum_x (t_x-1)_+\ge \xi n,\qquad
 |S|\le n^\gamma\Longrightarrow\sum_{x\in S}M_x=o(n). \tag{1}
$$
La primera desigualdad procede del margen certificado. La segunda es [combinado (3)](combinado.md).

Todos los productos de parejas que cuentan son $\le n^{Z_0}$ con $Z_0<Z$. En la notación de combinado se puede tomar $Z_0=1/2+X$, pues $D\le2X$, $z\le1/2+X$ y la segunda recta de $Y(x)$ alcanza la altura $1/2$ en $D/2$. El producto máximo en esa recta se da allí porque $2(1-\beta)<1$. Las cotas más grandes en las dos filas para $Z_0$ son respectivamente $0.972326$ y $0.999445$, redondeadas hacia arriba.

Sea $H_0=\{x:M_x>d(t_x-1)_+\}$. Todos sus puntos tienen al menos $d+1$ aciertos pequeños. En efecto cada primer primo de una pareja es pequeño y tiene a lo sumo $t_x-1$ compañeros.

## 3. Ciclos en cualquier subconjunto de masa positiva

Probaremos que para cada $\eta>0$ fijo, cualquier $S\subset H_0$ con $\sum_{x\in S}M_x\ge\eta n$ admite una familia de caminos con las propiedades de §1 y todos los contactos en $S$. La constante $C$ de las ventanas puede depender de $\eta$.

**Reducción a un rectángulo o un grafo completo.** Redondeamos los exponentes de los primos hacia arriba en una malla fija de paso menor que $(Z-Z_0)/3$. En cada punto admitimos todas las parejas no ordenadas cuyos exponentes redondeados suman $\le Z$, obteniendo al menos $M_x/2>3(t_x-1)$ aristas. Los primos redondeados hasta $Z/2$ forman un grafo completo, los demás un conjunto independiente. Los cruces son monótonos al ordenar ambas partes por tamaño.

Si el grafo completo tiene al menos cuatro vértices, conservamos su contribución. Si tiene menos, perdemos a lo sumo tres aristas. Entre los cruces retiramos los incidentes con el primer vértice de cada parte, perdiendo a lo sumo $t_x-1$ más. Como $t_x\ge7$, queda en total al menos la mitad de las aristas. Cada cruce conservado de exponentes redondeados $u,v$ pertenece al rectángulo formado por todos los primos de la primera parte hasta $u$ y todos los de la segunda hasta $v$. En el punto considerado hay al menos dos aciertos en cada lado del rectángulo. Hay un número fijo de rectángulos y un único grafo completo posible. Por tanto, en una de las siguientes situaciones la suma de $N_x$ sobre los puntos respectivos de $S$ es $\gg_\eta n$.

1. Un conjunto fijo de primos tiene $j_x\ge4$ aciertos y $N_x=\binom{j_x}2$.
2. Dos conjuntos fijos disjuntos tienen respectivamente $j_x,l_x\ge2$ aciertos y $N_x=j_x l_x$.

En ambos casos se toman todas las parejas del tipo indicado en ese punto. Los productos son $\le n^Z$. Separamos $j_x$ y, en su caso, $l_x$ en intervalos diádicos y retenemos una elección con $\sum N_x\gg_\eta n/(\log n)^2$. Escribiremos $J_i$ para el extremo inferior del intervalo de la familia $i$, una o dos según el caso.

**Matriz ponderada.** Partimos la clase común de cada pareja en ventanas disjuntas de $K$ posiciones, salvo una última de a lo sumo $K$. Su número total es $O(n/K)$ por CRT y Mertens, ya que cada longitud es $\ge\lfloor n^{1-Z}\rfloor\ge K$ para $n$ grande, por $\theta+Z<1$. Cada punto retenido $x$ da $N_x$ ventanas. Entre dos de ellas ponemos peso simétrico $1/N_x$ si sus parejas son disjuntas. De cada ventana sale en ese contacto peso entre $1/6$ y $1$. En el caso completo la fracción es $(j_x-2)(j_x-3)/(j_x(j_x-1))$, y en el rectangular $(1-1/j_x)(1-1/l_x)$. Dos ventanas distintas comparten a lo sumo un punto, por unicidad de la intersección triple o por disjunción si corresponden a una misma pareja.

Podamos sucesivamente ventanas de grado ponderado menor que $b^{-1}=c_0K/(\log n)^2$, con $c_0>0$ suficientemente pequeño. Cada eliminación cuesta menos del doble de ese umbral en peso dirigido, luego queda peso positivo. Normalizamos cada fila por su grado ponderado superviviente. Se obtiene una transición reversible $P$ y su parte $B_x$ para el contacto $x$. El peso inicial $1/N_x$ no se modifica al podar, solo se retiran términos.

**Colisiones.** Se aplican las estimaciones de [traza §§2–4](traza.md), que detallamos donde cambian. Para un primo $r$ de la familia $i$ sean $D_r$ el proyector diagonal sobre ventanas que lo llevan y $F_r$ la parte de los pasos en que $r$ acierta en el contacto y ninguna ventana incidente lo lleva. Con $\mathbf1$ el vector constante, entrada a entrada se tiene
$$
 \sum_x B_x^2\mathbf1\le b\mathbf1,\qquad
 \sum_{r\text{ de }i} F_r^2\mathbf1\le 2J_i b\mathbf1,\qquad
 \sum_{r\text{ de }i} D_r P^2 D_r\mathbf1\ll (b/J_i)\mathbf1 .
$$
En efecto $B_x\mathbf1\le b\mathbf1$. Cualquier primo ajeno a la pareja de una ventana solo puede acertar en un contacto de ella. Esto da $F_r\mathbf1\le b\mathbf1$. Las familias son fijas, por lo que toda etiqueta de la familia $i$ que acierte en el contacto se cuenta entre sus menos de $2J_i$ aciertos. Para la última desigualdad, al partir de una pareja con $r$ se pasa a una sin él. Hay como máximo un contacto de regreso y la fracción de parejas originales del contacto que llevan $r$ es $2/j_x$ en el caso completo y $1/j_x$ o $1/l_x$ en el rectangular. Las ventanas borradas solo pueden reducir el numerador original. Se normaliza al final con el factor acotado por $b$.

La prueba de traza para las incidencias adicionales se aplica por separado a cada familia. Cauchy cancela $J_i$ con $1/J_i$. Hay a lo sumo dos familias. Por tanto la fracción de peso de paseos cerrados defectuosos de longitud $2h$ es
$$
 O\left(h^2 b\,\frac{\operatorname{tr}P^{2h-2}}{\operatorname{tr}P^{2h}}\right)=O_\eta((\log n)^4/K).
$$
El cociente es acotado por Hölder, pues la traza par es al menos uno y hay $O(n)$ ventanas. Condicionando en los dos extremos y muestreando $2m$ caminos independientes como en [traza §4](traza.md), el número esperado de pares malos es menor que $m$ para $C$ suficientemente grande. Se elimina a lo sumo un camino por cada par malo. Esto prueba la afirmación para $S$.

## 4. Conservar los dos tipos de estructura

Trabajamos sobre los puntos de $H_0$ con las incidencias originales $(x,e)$ de $M_x$ en §2, conservando su orientación. Para una pareja $e=(p,q)$ ponemos $P_e=pq$. Fijamos una densidad $\rho>0$ pequeña según $\xi$ y elegimos $B$ tal que todo subconjunto de densidad al menos $\rho$ en $[1,B]$ contenga una progresión no constante de longitud $k$. Se usa aquí el teorema de Szemerédi. Tomamos las dos escalas de índices
$$
 R_1(e)=1,\qquad R_2(e)=\lfloor n/(B P_e)\rfloor+1+\lceil T\rceil B .
$$
En la escala $i$ buscamos diferencias $a R_i(e) P_e$ con $1\le a\le B$. Para cualquier elección de las dos diferencias se cumplen las desigualdades de §1.

Partimos los índices de la clase común de cada $e$ en progresiones de paso $R_i(e)$ y luego en bloques de $B$ términos consecutivos de esas progresiones, con a lo sumo un resto por residuo. Un conjunto de índices sin progresión de la forma solicitada tiene como máximo
$$
 \rho\big(n/P_e+1+B R_i(e)\big)
$$
elementos, pues se puede rellenar el último bloque con lugares vacíos antes de aplicar Szemerédi. La suma sobre las parejas es $O(\rho n)+o(n)$ en cada escala con constante absoluta. En efecto $\sum_e1/P_e=O(1)$, $\#\{e\}=O(n^{Z_0}\log n)$, y $B R_i(e)\le n/P_e+O_{B,T}(1)$. Fijamos $\rho$ para que el total de las dos escalas sea menor que $\xi n/8$ para $n$ grande.

Partimos de las incidencias originales en $H_0$ y aplicamos las siguientes eliminaciones, de una en una hasta que no se pueda continuar.

1. Si una posición tiene a lo sumo $d(t_x-1)_+$ incidencias supervivientes, retirar la posición y sus incidencias.
2. Si una incidencia no pertenece a ninguna progresión requerida en alguna escala, usando solo incidencias supervivientes de esa pareja, retirar esa incidencia y asignarle una de las escalas fallidas.
3. Si una posición no participa como contacto en ninguna familia de caminos de §3 que use solo posiciones actualmente presentes, retirarla con todas sus incidencias.

La primera operación cuesta en total a lo sumo $d\sum(t_x-1)_+$. En la segunda, para cada pareja y escala, el conjunto de incidencias retiradas por esa causa está libre de progresiones de esa escala. Si hubiera una, al eliminar su primer miembro en el tiempo aún existiría completa. Por tanto el coste total de la segunda operación es menor que $\xi n/8$.

Para la tercera tomamos la constante $C$ de §3 con $\eta=\xi/8$. El conjunto de posiciones así eliminadas tiene masa original $\sum M_x<\eta n$. De lo contrario contendría una familia completa, y al retirar su primer contacto aún existiría. Aquí la pertenencia a una familia depende solo de los puntos presentes y de las clases, sin exigir que sus parejas sigan incluidas como incidencias de la segunda operación.

Al terminar queda un conjunto $H$ de posiciones con al menos $3\xi n/4$ incidencias por (1). Se usó que las posiciones fuera de $H_0$ ya cuestan a lo sumo su parte del presupuesto de la primera operación. De nuevo por (1), $|H|>n^\gamma$. En cada punto quedan más de $d(t_x-1)$ parejas dirigidas. Tomada cualquiera, las que usan al menos una de sus etiquetas son a lo sumo $4(t_x-1)$. Por tanto se pueden elegir dos disjuntas. Ambas admiten las dos progresiones solicitadas en $H$ y cada posición participa en una familia de caminos.

Para el enunciado sobre primeros términos, descontamos una sola vez, directamente sobre las incidencias supervivientes, aquellas que no pueden empezar una progresión en alguna de las escalas. En cada pareja y escala ese conjunto de fallos no contiene una progresión permitida, ya que el menor término sí podría empezarla. El coste vuelve a ser menor que $\xi n/8$. Por (1) las posiciones de los restantes comienzos superan $n^\gamma$. En este último paso se permite que los términos posteriores pertenezcan a $H$ sin ser ellos mismos primeros términos.

## 5. Qué queda pendiente

El conjunto $H$ es simultáneo para las exigencias finitas fijadas al principio. La prueba no da un conjunto universal para todas las longitudes y todos los cocientes. Tampoco excluye que los ciclos aritméticos existan. La [variante rectangular](rectangulos.md) da una conclusión diferente en la que se controlan por separado tres primos bajos y tres altos en cada contacto.
