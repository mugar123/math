# Control de las parejas de siete letras en cada familia de giros

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. Se combina el emparejamiento fraccionario de [giros equilibrados](../obstruccion/giros_equilibrados.md) con la cuenta de [prismas](prismas.md). Sus dos enunciados de partida se examinan en [el informe de revisión](../../../review/turns.md). El enunciado de esta nota es una extensión posterior.

## Resultado

Sea $A$ el soporte de una tabla propia $T$ de lado $n$ con a lo sumo $Cn$ colores. Todo rectángulo completo no degenerado es arcoíris. Un giro consiste en las cuatro posiciones
$$
      h=(x,y),\quad e=(x,v),\quad f=(u,y),\quad h'=(u,v)
$$
con $x\ne u$, $y\ne v$, $h,e,f\in A$ y $T(e)=T(f)$. Por la hipótesis se tiene $h'\notin A$. Usaremos también
$$
                      i=T(e)=T(f),\qquad j=T(h).
$$
Fijados $\epsilon>0$, $C\ge1$ y $k\in\mathbb N$ positivo, se pueden dar tipos arbitrarios $\chi:A\to[k]$ a las marcas.

**Proposición.** Existen $c,\gamma>0$ y un entero $K$, dependientes sólo de $\epsilon,C,k$, con las siguientes propiedades para $n$ suficientemente grande. Es posible elegir una tabla latina completa $G$ de lado $n$ y al menos $cn$ familias de giros disjuntas entre sí como conjuntos de giros. Se puede prohibir de antemano cualquier colección de hasta $\gamma n^3$ giros. Cada familia conserva las propiedades de giros equilibrados y una condición adicional.

1. Tiene al menos $|A|-\epsilon n^2$ giros. Ninguna posición se repite en un mismo papel $h,e,f,h'$ y cada giro verifica $\chi(e)=\chi(f)$.
2. Con la **misma** tabla $G$ en todas las familias, se pone $l=G(h')$. Al fijar dos de las siete letras
$$
                         x,\ y,\ u,\ v,\ i,\ j,\ l
$$
en dos valores cualesquiera, hay a lo sumo $K$ giros en esa familia con los dos valores prescritos.

En particular el segundo punto para las seis primeras letras no requiere añadir etiquetas al tablero. El uso de $G$ en la afirmación con siete letras es existencial. La prueba permite elegirla en la forma $G(u,v)=\pi(u)+v$ en $\mathbb Z/n\mathbb Z$, con probabilidad tendiente a uno para una permutación uniforme $\pi$. Las dos partes del tablero se identifican previamente con ese grupo como conjuntos.

## Recuentos para añadir la séptima letra

En los recuentos de esta sección se consideran todos los giros, sin imponer los tipos ni prohibiciones. Para un color $i$ de $T$ sea $p_i$ su biyección parcial de filas en columnas y $R_i(x,y)=(p_i^{-1}y,p_ix)$ cuando está definida. Entonces $h'=R_i h$ y $h=R_i h'$.

Sea $B_j$ la matriz cuyo coeficiente en $h'$ cuenta los giros con valores dados de $h',j$. La cuenta de prismas para $T$ consigo misma da
$$
                \sum_j\|B_j\|_F^2=o(n^4).                       \tag{1}
$$
También $\sum_{h'}B_j(h')\le n^2$, pues hay a lo sumo $n$ posibilidades de $h$ de color $j$ y para cada una a lo sumo $n$ de $i$.

Escojamos $G$ como en el enunciado. Para cada $l$, su clase $W_l$ es una matriz de permutación uniforme. Para cualquier matriz real $B$ e $n\ge2$,
$$
  \mathbb E\langle B,W_l\rangle=\frac1n\sum_{u,v}B(u,v),\qquad
  \operatorname{Var}\langle B,W_l\rangle
       =\frac{\|B_0\|_F^2}{n-1}\le\frac{\|B\|_F^2}{n-1},           \tag{2}
$$
donde $B_0$ se obtiene restando las medias de filas y de columnas y sumando la media global. La parte restada tiene suma constante sobre una permutación. Al expandir el cuadrado para $B_0$, los términos de una celda aportan $\|B_0\|_F^2/n$. Para una celda fija, la suma sobre las de fila y columna ambas distintas es el coeficiente de la propia celda por las sumas nulas. Las parejas distintas aportan por tanto $\|B_0\|_F^2/(n(n-1))$, como se quería.

Escribamos $N_{jl}$ para el número de giros con esas dos letras. Por (1) y (2) se tiene
$$
             \mathbb E N_{jl}\le n,\qquad
             \sum_{j,l}\operatorname{Var}(N_{jl})=o(n^4).
$$
No se requiere independencia entre las $W_l$. Cuando $N_{jl}>2n$ se tiene $N_{jl}\le 2(N_{jl}-\mathbb E N_{jl})^2/n$. El número esperado de giros en dichas parejas es por tanto $o(n^3)$.

Sea $N_{ijl}$ el número con las tres letras prescritas. Para $i,j$ fijos las posiciones $h'$ son distintas, pues $R_i$ es inyectiva y la posición $h$ junto con $i$ determina el giro. Hay a lo sumo $n$ por el color $j$ de $h$. Aplicando (2) a este indicador se obtiene $\mathbb E N_{ijl}^2\le3$. Luego $\mathbb E\sum_{i,j,l}N_{ijl}^2=O_C(n^3)$.

Por último, sea $Q(h,l)$ el número de giros con $h,l$ fijos. Para $h$ fijo las posibilidades de $h'$ son distintas, pues las primeras marcas $e$ tienen la misma fila y colores distintos, luego columnas distintas. Hay a lo sumo $n$ posibilidades. De nuevo $\mathbb E\sum_{h,l} Q(h,l)^2=O(n^3)$.

Así podemos retirar $o(n^3)$ giros de modo que, en los restantes,
$$
  N_{jl}\le2n,\qquad
  \max_{i,j,l}N_{ijl}=o(n),\qquad
  \max_{h,l}Q(h,l)=o(n),\qquad
  \max_{h',j}B_j(h')=o(n).                                       \tag{3}
$$
En efecto en las dos sumas de segundos momentos de orden $O_C(n^3)$ basta borrar los giros con multiplicidad mayor que $\sqrt n$. Para (1) se usa un umbral $\eta_n n$, con $\eta_n\to0$ suficientemente lento. Por ejemplo se puede tomar $\eta_n=n^{-1/2}+(n^{-4}\sum_j\|B_j\|_F^2)^{1/2}$. La suma esperada de los borrados es $o(n^3)$, de modo que por Markov se puede fijar una cota $o(n^3)$ válida con probabilidad tendiente a uno.

## Papeles y grados

Partimos de los cuatro papeles de giros equilibrados, representados por $xy,xv,uy,uv$. Añadimos nueve papeles más. El listado completo es
$$
         xy,\ xv,\ uy,\ uv,\ xu,\ vy,\ uj,\ vj,\ ij,\ xl,\ yl,\ il,\ jl.       \tag{4}
$$
Las letras consecutivas en (4) denotan parejas ordenadas. Cada papel da una parte separada de un hipergrafo en el que cada giro representa una arista.

En las cuatro ternas
$$
                      xyj,\quad xvi,\quad uyi,\quad uvl                \tag{5}
$$
cualesquiera dos letras determinan la tercera. Por tanto los cuatro primeros papeles y los nueve adicionales controlan las 21 parejas de las siete letras.

Cada vértice de un papel adicional interviene en a lo sumo $2n$ giros. Para $jl$ es (3). Para cada uno de los demás papeles basta elegir una sola fila o columna libre, según la tabla, y emplear (5).

| Papel | Elección adicional que determina el giro |
| --- | --- |
| $xu$ | $y$ |
| $vy$ | $x$ |
| $uj$ | $y$ |
| $vj$ | $x$ |
| $ij$ | $x$ |
| $xl$ | $v$ |
| $yl$ | $u$ |
| $il$ | $u$ |

Dos vértices en papeles diferentes determinan un giro como máximo, salvo las siguientes posibilidades. Para ver que la lista es exhaustiva se parte de las letras especificadas por los dos papeles y se completa cada terna de (5) con dos letras ya conocidas hasta detenerse. Los únicos cierres incompletos posibles son

| Letras conocidas al término | Multiplicidad acotada por |
| --- | --- |
| $x,y,j,l$ | $Q((x,y),l)$ |
| $u,v,j,l$ | $B_j((u,v))$ |
| $i,j,l$ | $N_{ijl}$ |

Por (3) todos los codegrados son $o(n)$.

## Muestreo y redondeo

Se puede suponer $0<\epsilon<1$ y $|A|>\epsilon n^2$, pues en el otro caso sirven familias vacías indexadas. Aplicamos el paso **fraccionario** y el muestreo de los §§3 y 4 de [giros equilibrados](../obstruccion/giros_equilibrados.md) a los cuatro papeles iniciales y con los tipos pedidos. Tomamos $\nu<\epsilon/100$ como allí y sea $D=D(\nu,C,k)$ la constante de la cota $D/n$ para los pesos de aristas. Con $\gamma=\nu/(2D)$, para $n$ suficientemente grande los giros prohibidos por el usuario del lema y los borrados de (3) suman a lo sumo $\nu n^3/D$. Se obtiene una selección de al menos
$$
                 q(|A|-12\nu n^2),\qquad q=n/D,
$$
aristas, con grado a lo sumo $\Delta=\lceil q+q^{2/3}\rceil$ en los cuatro papeles iniciales.

Ponemos de nuevo los nueve papeles adicionales de (4). Para cada vértice adicional repartimos sus incidencias de la selección entre $K=\lceil2D\rceil$ copias del vértice, tan equitativamente como se pueda. De este modo su grado no excede $\lceil 2n/K\rceil\le\Delta$. La división no incrementa los codegrados. Resulta un hipergrafo de uniformidad trece con grado máximo a lo sumo $\Delta$ y codegrados $o(\Delta)$.

Para regularizar se usa el mismo procedimiento que en giros equilibrados con trece verticales. Se elige un primo $p>13\Delta+13$ y se toman $13p$ copias etiquetadas por $(a,z)$, $0\le a<13$ y $z\in\mathbb F_p$. Para cada vértice original de déficit $b$ se toman $b$ pendientes diferentes. Por cada una de ellas $s$ y cada $t\in\mathbb F_p$ se añade la arista de sus trece copias en $(a,sa+t)$. Cada copia se completa a grado $\Delta$ y los codegrados nuevos no pasan de uno, por interpolación de una recta en dos puntos. El [teorema de Pippenger y Spencer](https://doi.org/10.1016/0097-3165(89)90074-5) da una coloración de las aristas con $(1+o(1))q$ colores. Al quedarse con una sola copia y sólo las aristas seleccionadas, se obtienen familias de giros disjuntas. En cada una se preserva el límite uno en los cuatro papeles iniciales y el límite $K$ en los restantes.

Si menos de $q/2$ familias tuvieran tamaño al menos $|A|-\epsilon n^2$, el total sería a lo sumo
$$
          (1+o(1))q(|A|-\epsilon n^2)+(q/2)\epsilon n^2
                      <q(|A|-12\nu n^2)
$$
para $n$ suficientemente grande. Esto prueba la afirmación con $c=1/(3D)$.

## Alcance

Al elegir un giro uniforme en una familia de tamaño $\Omega(n^2)$, las siete letras tienen todas las entropías conjuntas de dos letras al menos $2\log_2 n-O(1)$. Si se elige uniformemente entre los giros de una cantidad lineal de tales familias y se anota su índice, éste junto con cualquier par de las siete letras tiene entropía al menos $3\log_2 n-O(1)$. Son cotas de entropía por la multiplicidad máxima de cada valor. No se afirma una cota de este tipo para todas las ternas sin el índice. En particular (1) aún permite que la multiplicidad de $u,v,j$ crezca. Tampoco se evitan las coincidencias de un mismo hueco al pasar a otra familia.

## Comprobaciones finitas

El [verificador](verifica_siete.py) enumera los cierres de los 78 pares de papeles y comprueba la cobertura de las 21 parejas de letras. Verifica (2) sobre todas las permutaciones de 60 matrices de órdenes dos a siete. En 150 tablas derivadas del ejemplo cíclico de orden siete comprueba los grados y las multiplicidades de los cierres. Trabaja con enteros. La [salida](verifica_siete.out) se obtiene con `python3 -B verifica_siete.py` desde la carpeta de la nota. La prueba asintótica de redondeo utiliza el teorema externo mencionado arriba.
