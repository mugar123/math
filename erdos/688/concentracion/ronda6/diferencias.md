# Progresiones con factores primos distintos

Deducimos de [crucesOptimo](crucesOptimo.md) una versión sin pérdidas logarítmicas para diferencias enteras con factores primos distintos. A diferencia de [kakeya](kakeya.md), la distribución de las diferencias dentro del intervalo es libre. Los primeros términos no tienen restricción de tamaño.

## Resultado

Fijemos $C\ge1$, $0<\rho\le1$ y enteros $D\ge K\ge2$ con $\rho K\ge2$. Sean $D$ diferencias enteras positivas distintas $q_i\le K^C$ tales que se pueda asignar a cada una un factor primo $p_i\mid q_i$ sin repetir primos. Si $A\subseteq\mathbb Z$ contiene al menos $\rho K$ puntos de una progresión de largo $K$ con cada una de esas diferencias, entonces
$$
 \boxed{|A|\gg_{C,\rho} K\sqrt{DK}.}\tag{1}
$$
También se cumple $|A|\gg_{C,\rho,\epsilon} KD$ cuando $K^\epsilon\le D<K$, $\epsilon>0$ fijo. En particular basta que las propias diferencias sean primas. Para $F_K(N)$ de Green y Ruzsa con $K\le N$ y $K\ge N^\delta$, $\delta>0$ fijo, obtenemos
$$
 F_K(N)\gg_\delta K \min\left(\frac{N}{\log(2N)},\sqrt{\frac{KN}{\log(2N)}}\right)
$$
tomando los primos de $(N/2,N]$. Esto mejora el factor logarítmico cuando $K$ es una potencia fija pequeña de $N$.

## Reducciones

Trabajamos para $K$ grande. En el régimen $D\ge K$ podemos descartar todos los $p_i\le8K$, que son $O(K/\log K)=o(D)$. En el régimen $D<K$ descartamos los $p_i\le D$, que son $o(D)$. De los índices restantes retenemos $\gg_{C,\epsilon} D$ con $p_i\nmid q_j$ si $i\ne j$, sin dependencia de $\epsilon$ en el primer régimen. En efecto la relación $p_i\mid q_j$ con $i\ne j$ da un grafo orientado con grado de entrada acotado por $C$ o $C/\epsilon$, también en cada subgrafo inducido. Siempre se puede elegir un vértice de grado total a lo sumo dos veces esa cota y eliminarlo junto con sus vecinos, repitiendo el proceso.

Dos progresiones retenidas tienen a lo sumo $1+K/p_i$ puntos comunes por la congruencia en la otra progresión módulo $p_i$. Si $D<K$ la suma de las intersecciones es por tanto $O(DK)$ y basta Cauchy. En adelante $D\ge K$, el número de progresiones retenidas es $s\asymp_C D$ y cada par se corta a lo sumo una vez.

Sea $A_i$ el conjunto de aciertos requeridos en la progresión de índice $i$. Podemos suponer que los primeros términos $z_i$ son de altura $O(K^{2C+2})$. En efecto formamos el grafo que une dos índices si $A_i\cap A_j\ne\varnothing$. En cada componente los primeros términos difieren a lo sumo en $s K^{C+1}$ por un camino de longitud $\le s$. Trasladamos separadamente cada componente para que su primer término mínimo sea uno, lo que puede reducir el cardinal de la unión y conserva todas las incidencias necesarias.

## Incidencias

Sea $d$ el grado de los conjuntos $A_i$ ya trasladados. Dos puntos distintos comparten a lo sumo una etiqueta. Para $H=\{x:d(x)>2\sqrt s\}$, $T=\sum_H d$ satisface $T^2/s\le T+|H|^2\le T+T^2/(4s)$, luego $T=O(s)$. Sea $M_i$ el número de otros índices que coinciden con $i$ en algún punto fuera de $H$. Afirmamos que
$$
 \#\{i:M_i\ge L\}\ll_C K(s/L)^2,\qquad C_0\sqrt{sK}\le L\le s,\tag{2}
$$
para $C_0$ fijo grande en función de $C$ y umbrales enteros.

Detallamos las hipótesis precisas para aplicar la prueba de [crucesOptimo §§1–3](crucesOptimo.md). La escala allí llamada $n$ puede tomarse aquí $n=K^{2C+4}$, por lo que todos los primos están entre $n^{1/(2C+4)}$ y $n^{C/(2C+4)}$. Hay una columna por diferencia $q_i$ y una ventana entera de largo $K$ por columna. Se levantan todos sus puntos $(q_i,z_i+j q_i)$ para $0\le j<K$, pertenezcan o no a $A_i$. Para cada columna excepcional elegimos $L$ índices testigos $r$ y marcamos $p_r$ en el índice $t$ de su punto de coincidencia. Esta posición recibe a lo sumo $2\sqrt s\le L/4$ marcas por la exclusión de $H$. Cada primo se marca como máximo una vez por columna. En cada punto levantado $(X,Y)$ la marca implica
$$
 Y-z_r\equiv (j-t)X\pmod{p_r}.
$$
Hay menos de $2K$ pendientes distintas y $2K<p_r$. La condición de separación en potencia entre $K$ y el menor primo de crucesOptimo se emplea solo para esa distinción. El tamaño de $K$ es potencia fija de $n$, suficiente para acotar el grado de la componente mediante Binyamini–Cluckers–Novikov. Las demás condiciones usadas en la prueba son la altura polinómica, la unicidad de la ventana por abscisa aquí, y que en una componente lineal de pendiente entera coincidente con $j-t$ se pierdan a lo sumo $L/4$ marcas por punto, porque todas se refieren al mismo $t$. Ninguna usa que el paso sea producto de dos primos. Esto prueba (2).

Sumando (2) para los umbrales indicados y usando $s$ para los menores queda
$$
 \sum_{x\notin H}d(x)(d(x)-1)=\sum_i M_i\ll_C s\sqrt{sK}.
$$
El término lineal $sK$ se absorbe pues $s\gg_C K$. Por fuera de $H$ se conservan al menos $\rho sK-O(s)$ incidencias, por lo cual Cauchy demuestra (1).

La condición de factores primos distintos excluye por ejemplo familias densas de enteros con todos sus factores primos pequeños. Esta prueba no da (1) para diferencias generales. Para la aplicación local a todas las diferencias primas de $(Q,2Q]$ con $K\asymp n/Q$ y $Q=n^\alpha$, $1/2<\alpha<1$ fijo, el cardinal garantizado es $\gg_\alpha n^{3/2-\alpha}/\sqrt{\log n}$. Sigue faltando un factor de potencia para una cota lineal.
