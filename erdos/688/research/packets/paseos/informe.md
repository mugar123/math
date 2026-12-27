# B-99 · Dos retornos desde un choque y el salto en orden inverso

Codex-paseos, 26 de diciembre de 2026. Argumento del autor para revisión. W sigue abierta.

## Resultado

Tomo $a=0.369$, $b=0.370$, $Q=n^b$, $P$ los primos en $(n^a,Q]$ y $t=\sum_{p\in P}1/p$. En $[1,n]$ las clases son arbitrarias. Escribo $S_x$ para los aciertos, $D=|S_x|$, $G=(D-1)_+$, $w=W/n=\sum G/n$. Sea $X_{pq}$ la intersección de las dos clases elegidas. Sorteo uniformemente una terna ordenada $(p,q,x)$ con $p\ne q$ y $x\in X_{pq}$. Así $x$ tiene la ley de energía $D(D-1)$. Tomo $y$ uniforme en $X_{pq}\setminus\{x\}$. Para **cada** $r\in S_x\setminus\{p,q\}$ considero $z$ uniforme en $X_{pr}\setminus\{x\}$ y pongo
$$
 u=y+z-x,\qquad V=1_{1\le u\le n}.
$$
Se anulan las funciones fuera del intervalo. Es el recorrido $y\to x\to z$ con los mismos saltos en orden inverso $y\to u\to z$. Los dos primeros retornos recorren las filas completas. Cuando $V=1$, en $u$ sigue $p$, pero se pierden $q,r$ por unicidad de la intersección triple.

Sean $L_p$ el tamaño de la clase de $p$ y $\beta=1-|y-x|/(pL_p)$. El máximo vacío de cantidades no negativas vale cero. Demuestro
$$
\begin{split}
 \mathbb E_{p,q,x,y}\max_r \Pr_z(G(u)>0)&\ll w,\\
 \mathbb E_{p,q,x,y}\max_r |\mathbb E_z G(u)-t\beta|&\ll n^{-0.020}\log n,\\
 \mathbb E_{p,q,x,y}\max_r |\mathbb E_z V-\beta|&\ll n^{-0.075}\log n. \tag{1}
\end{split}
$$
La segunda etiqueta de salto puede escogerse después de ver la primera llegada. El control es sobre las posiciones originales. En particular, si $w=o(1)$, **ninguna regla de elección de r** mantiene una proporción positiva de choques en el vértice opuesto cuando se usa todo el segundo retorno. Tampoco se puede atribuir la energía media de ese vértice a una fracción evanescente de los primeros saltos.

Hay una consecuencia para los cuatro vértices a la vez. Tras sortear $(p,q,x)$, elegir $r$ uniformemente entre los admisibles, independientemente de $y$, y sortear $y,z$ independientemente dadas las etiquetas y $x$. Si falta $r$ se descarta la muestra sin renormalizar. Para $T\ge2$,
$$
\begin{split}
 \Pr(V=1,\ \min(D(x),D(y),D(z))\ge T,\ D(u)=1)
 &=2/3+O(Tw+n^{-0.075}\log n),\\
 \mathbb E\left[G(u)1_{V=1,\ \min(D(x),D(y),D(z),D(u))\ge T}\right]
 &=2t/3+O(Tw+n^{-0.020}\log n). \tag{2}
\end{split}
$$
Si $w\to0$ se puede tomar $T\to\infty$ con $Tw\to0$. Casi todo paseo válido tiene tres vértices altos y uno simple, pero casi toda la masa ponderada por $G(u)$ tiene los cuatro altos. En particular no bastaría un mecanismo que concentrase las reposiciones del cuarto vértice en las excepciones de los dos primeros retornos.

## Recuentos de partida

Se tiene $t=\log(b/a)+O(1/\log n)$. Recordemos una justificación elemental. El producto de los primos en $(m,2m]$ divide $\binom{2m}m\le4^m$, lo que por intervalos diádicos da $\sum_{p\le X}\log p=O(X)$. Al contar las potencias primas en $\log(\lfloor X\rfloor!)=X\log X+O(X)$ por integración, las superiores cuestan $O(X\sum_{j\ge2}\log(j)/(j(j-1)))$ y los redondeos de las primeras $O(X)$. Se deduce $\sum_{p\le X}(\log p)/p=\log X+O(1)$ y se suma por partes contra $1/\log X$.

Por coprimalidad $|X_{pq}|=n/(pq)+O(1)$, de donde $A=\sum_x D(D-1)=nt^2+O(n^{1-a}+Q^2)\asymp n$. Tres primos tienen producto mayor que $n$, por lo que aciertan juntos a lo sumo una vez. Así
$$
 \sum D G^2=\sum D(D-1)(D-2)+A\le Q^3+A,\qquad
 A^2\le 2W\sum D G^2.
$$
La última cota usa Cauchy y $D1_{G>0}\le2G$. En particular $w\gg n^{1-3b}$. El intercambio de $x,y$ conserva exactamente la ley de $(p,q,x,y)$. Cada extremo tiene probabilidad $\le TW/A$ de grado menor que $T$.

## Una desigualdad para cualquier función en una fila

Fijar $p$ e indexar su fila consecutivamente desde cero hasta $L-1$, con $L=L_p$. En esta sección $i,j,k$ son los índices de $x,y,z$. Para $r\ne p$ sea $B_r$ el conjunto de índices de $X_{pr}$, una clase módulo $r$ recortada a la fila. Para $f$ real en ella poner
$$
 M_r(c)=\max_{I}\left|r\sum_{v\in I,\ v\equiv c\ (r)} f(v)-\sum_{v\in I} f(v)\right|,
$$
con todos los intervalos de índices. Sea $d=1+\lceil\log_2 L\rceil$. Si $L\ge2Q$ y $L<n^{2a}$, ambas ciertas para $n$ grande, se tiene
$$
\frac1L\sum_{q\ne p}\sum_{i\in B_q}
 \frac1{|B_q|-1}\sum_{j\in B_q\setminus\{i\}}
 \sum_{r\ne p,q:\ i\in B_r}
 \frac{M_r(j\bmod r)^2}{L^2}
 \le \frac{18d^2 Q(Q^2+13L)}{L^3}\sum_v f(v)^2 . \tag{3}
$$

**Inyección de los saltos.** Fijado $r$, el entero $h=j-i\ne0$ recupera $q$, pues $q\mid h$ y $|h|<L<n^{2a}$. Con $q,r$ se recupera $i$ por unicidad triple, y luego $j$. Para cada clase de $j$ módulo $r$, como $i$ tiene clase fija, hay a lo sumo $3L/r$ valores de $h$. Además $|B_q|-1\ge L/(3q)$ por $L/q\ge2$. Por tanto la izquierda de (3) es a lo sumo
$$
 \frac{9Q}{L^3}\sum_{r\ne p}\frac1r\sum_{c\bmod r} M_r(c)^2.
$$

**Criba con intervalos.** Para un intervalo fijo $I$, sin máximo, la suma con pesos $1/r$ del cuadrado de las discrepancias es por ortogonalidad
$\sum_{r\ne p}\sum_{m=1}^{r-1}|F_I(m/r)|^2$, donde $F_I(s)=\sum_{v\in I} f(v)e^{2\pi i v s}$. Los puntos están separados en el círculo por $1/Q^2$. Integrando en arcos disjuntos de esa longitud alrededor de cada punto se mayoran los valores cuadrados sumados por
$$
 Q^2\int|F_I|^2+2\int|F_I F'_I|\le (Q^2+13L)\sum_{v\in I} f(v)^2.
$$
En efecto, en cada arco el valor central es a lo sumo la media más la variación de $|F_I|^2$, y se aplica Cauchy y ortogonalidad con $4\pi<13$. Completar con ceros hasta la siguiente potencia de dos. Cada intervalo es unión disjunta de a lo sumo dos bloques diádicos por nivel, tomando los bloques maximales contenidos. Por Cauchy el cuadrado del máximo cuesta a lo sumo $2d$ veces la suma de cuadrados sobre todos los bloques. En cada uno de los $d$ niveles cada índice figura una vez. Esto prueba (3).

## Paso a las clases elegidas

En la fila sea $J_h=[0,L-1]\cap[h,L-1+h]$ en índices enteros. Para $k\in B_r$ el índice de $u$ es $k+h$, que al recorrer los valores válidos describe la clase de $j$ módulo $r$ en $J_h$. Al quitar $k=i$ se suprime $j$. Con $m=|B_r|-1\ge L/(3r)$, $|m-L/r|\le2$, resulta
$$
 \left|\mathbb E_z[V f(k+h)]-\frac1L\sum_{v\in J_h} f(v)\right|
 \le 3M_r(j\bmod r)/L+6r\sum|f|/L^2+3r|f(j)|/L. \tag{4}
$$
Aquí $f$ vale cero fuera. La primera contribución usa $1/(rm)\le3/L$, la segunda el cambio de denominador.

Aplicar (3) a cada fila. La ley de la primera rama en (1) se obtiene ponderando el lado izquierdo por $L_p/A$ y sumando en $p$, con $\sum_p L_p/A=O(1)$. Se puede pasar de la suma de cuadrados sobre $r$ al máximo al cuadrado. Como $L\gg n^{1-b}$ y $L\ll n^{1-a}\ll Q^2$, el coeficiente de la media cuadrática de $f$ en (3) es $O(n^{5b-2}\log^2 n)$. Para $f=1$, $G$ o $1_{G>0}$, esas medias ponderadas son respectivamente $O(1)$, $O(n^{3b-1})$ y $O(w)$ por los recuentos de partida. Así el coste medio del primer término de (4) es respectivamente
$$
 O(n^{-0.075}\log n),\quad O(n^{-0.020}\log n),\quad O(\sqrt{w}\,n^{-0.075}\log n).
$$
El último es $O(w)$ por la cota inferior elemental. En cada fila $G$ cuenta las demás etiquetas, luego $\sum |f|\ll L$ y $\mathbb E G(y)=\sum D G^2/A\ll n^{3b-1}$. Los dos términos restantes cuestan juntos $O(n^{5b-2})$ para las tres funciones. Para $1_{G>0}$ la media de la suma recortada dividida por $L$ es $O(w)$, ya que el número de elecciones $(q,i)$ en la fila es $\sum_{q\ne p}|B_q|\ll L$ y $\sum D1_{G>0}\le2W$. Para $G$ la suma recortada dividida por $L$ es $t\beta+O(n^{-a}+Q/L)$ al contar cada clase distinta de $p$ en $J_h$. Para $1$ es $\beta$ exactamente. Queda (1).

## Dos orientaciones y alcance

En $X_{pq}$ de tamaño $m$ la distancia media en índices de la fila entre dos términos distintos es $q(m+1)/3$, sumando $2\sum_{l=1}^{m-1}l(m-l)/(m(m-1))$. Así $\mathbb E\beta=2/3+O(n^{2b-1})$. La falta de $r$ cuesta $O(w)$ porque exige $D(x)=2$. Elegir $r$ uniformemente hace simétrica la ley en $(q,y)$ y $(r,z)$, pues dado $p,x$ se escoge una pareja ordenada uniforme de etiquetas distintas entre las restantes. De ahí que también $z$ bajo la ley sin renormalizar tenga masa $O(Tw)$ de grado bajo. La tercera y primera líneas de (1) dan ahora la primera de (2).

Por la segunda línea de (1) la masa total de $G(u)$ es $2t/3+O(w+n^{-0.020}\log n)$. En cualquier suceso de la primera rama, incluso con $r$ observado, la masa ponderada es a lo sumo $t$ veces su probabilidad más el mismo error de discrepancia. Esto elimina los casos de $x,y$ bajos, y por simetría también de $z$ bajo. Para $D(u)<T$ basta $G(u)\le T1_{G(u)>0}$ y la primera de (1). Esto demuestra (2).

El coste $O(w)$ excluye la estabilidad aditiva de los choques en estas dos direcciones, aun buscando la dirección más favorable desde cada raíz después del primer salto. El argumento usa la unicidad del primer salto para todas las raíces juntas. No impide reponer las etiquetas en cada retorno genuino sin reponerlas al invertir el orden. En particular, la masa de la segunda línea de (2) puede quedar sobre muy pocos cuartos vértices con grado creciente. No deduzco de estas estimaciones una mejora de la cota inferior general para W.

## Control finito

En este directorio, con Python 3, `python3 -B verificar.py` dio código 0 y `CONTROL_OK casos 1084 válidos 18306 choques 1650 masa 1662`. Se recorren todos los residuos de 7, 11 y 13 para $n=339$, 81 perfiles en cuatro primos para 1000 y dos en nueve para 6000. Se prueban la inyección, la criba maximal, (3), (4), los índices y las etiquetas de las dos orientaciones. Los conteos impresos son brutos, sin los pesos del sorteo. El máximo cociente de (3) fue $103517/7022661120$, aproximadamente $0.00001474$. El control `python3 -B -O verificar.py --self-test` exige falsamente otro choque en cada cuarto vértice válido y da código 10 con `VIOLATION: cuarto choque obligatorio 339 7 11 13 1 78 92 169`. El recibo local de `packet_gate.py run` pasó con diez segundos y 2 GB. Son comprobaciones finitas. Sin auditoría global, Lean, lean_gate ni revisión entre familias. Las dos cuestiones originales permanecen abiertas.
