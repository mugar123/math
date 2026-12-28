# Dos lecturas en el extremo de grafos simétricos

28-XII-2026. Programa de trabajo para la brecha estricta por debajo de un cuarto. No se ha obtenido la brecha. Las identidades no presuponen una forma de los colores, salvo la reducción habitual a coloración propia.

Supongamos una sucesión de grafos propios con $n$ vértices, a lo sumo $n$ colores y $|E|/n^2\to1/4$. Se puede pasar a esta situación desde una sucesión general que alcance el extremo por [eliminación](../orquestador/graphon.md). Sea $A$ la matriz de adyacencia simétrica, $H=2A-J$ y $M_z$ el emparejamiento del color $z$ con involución parcial $p_z$ de dominio $X_z$. Se completa la paleta con colores vacíos hasta $n$. Escribo $b_{uz}=1_{X_z}(u)$ y $D_z=M_z^2=\operatorname{diag}(b_{uz})$. La [cota local](../../../paper/rainbow.tex) da cuasialeatoriedad de $A$ con densidad $1/2$ como en [transporte](transporte_sin_bloques.md).

## La acción parcial sobre un par

Cuando $x,u\in X_z$, se tiene
$$
 A(x,u)+A(p_z x,p_z u)\le1
$$
salvo cuando $u=p_z x$, caso en el que ambos valen uno. Se incluyen $x=u$, con dos ceros. El número total de casos con dos ceros es $o(n^3)$ porque $A$ tiene $|X_z|^2/2+o(n^2)$ unos en $X_z^2$ uniformemente. Así cada pareja de aristas del mismo color tiene a lo sumo dos cruces activos en el grafo, y salvo $o(n^3)$ excepciones tiene dos cruces con un extremo común. En el grafo de pares no ordenados de vértices distintos, el movimiento $\{x,u\}\mapsto\{p_z x,p_z u\}$ tiene un lazo por cada arista de $z$ y no tiene otros lazos. Dos colores no pueden llevar un par al mismo par, pues por propiedad en línea tendrían que hacerlo intercambiando los destinos, con lo que aparecería un ciclo de cuatro aristas con dos colores. Esta observación por sí sola permite un grafo de pares casi bipartito.

## El cambio de una sola coordenada

Definamos $L$ sobre matrices reales por
$$
 L F=n^{-1}\sum_z M_z F D_z,\qquad L' F=(L(F^t))^t.
$$
Son autoadjuntos en Frobenius y tienen norma a lo sumo uno. La acción parcial anterior, aplicada a $p_zx,u$, da
$$
 \|LH+L'H\|_F=o(n).
$$
En efecto en cada entrada se promedian signos cuya suma es cero salvo los fallos anteriores y $O(n^2)$ diagonales. Como $H$ es simétrica, $LH$ es aproximadamente antisimétrica. Por tanto
$$
 n^{-2}\|LH\|_F^2=-n^{-2}\langle H,L' L H\rangle_F+o(1).
$$
El producto $L'L$ tiene entradas $\le n^{-2}$, por tanto su norma de Hilbert-Schmidt como operador en dimensión $n^2$ es a lo sumo uno, incluso sin hipótesis de densidad. Escribiendo $c(x,v)$ para el color y considerando nulo el sumando cuando falta el color, la última correlación sin el signo menos es
$$
 \mathbb E_{x,u,v,y} H(x,u) H(v,y)
 A(u,y) A(x,v) b_{x,c(u,y)} b_{y,c(x,v)}.
$$
Esto se sigue de $L' L F(x,u)=n^{-2}\sum_{y,v}A(u,y)b_{x,c(u,y)}A(x,v)b_{y,c(x,v)}F(v,y)$.

La vía que quedaba activa al solicitar la pausa es investigar si esta correlación es necesariamente $o(1)$ por el signo, la propiedad latina, los [octaedros](../../../notes/octahedra.md) y la cuasialeatoriedad. Por sí sola la cota de Hilbert-Schmidt no lo prueba. De ser así se deduciría que para casi toda pareja de vértices, entre los colores que cubren a ambos los sentidos del torneo de los dos emparejamientos están equilibrados con error $o(n)$ en número. En efecto $n(LH)(x,u)$ es la suma de $H(p_zx,u)$ sobre dichos colores. El paso siguiente sería intentar la misma estimación para productos de varias comparaciones, manteniendo el signo o una elección de coordenada adecuada, para forzar alta entropía de las orientaciones **condicionada** en los vértices. La información disponible en el color es a lo sumo $\log n$, así que habría que controlar también el coste de aumentar el número de vértices comparados. Todavía no hay una contradicción en esa escala.
