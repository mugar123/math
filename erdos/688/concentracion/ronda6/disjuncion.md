# Separación de las franjas en el borde de la presión

Dictamen favorable de [crucesOptimo](crucesOptimo.md), [altaSinPerdida](altaSinPerdida.md) y [r6_extremo](r6_extremo.md), incluyendo las dieciséis raíces con las cotas racionales de su programa. Los puntos con abscisa repetida en la criba final se distinguen por la segunda coordenada, las traslaciones de una curva no vertical son distintas y la condición $6K+1<Q$ basta en el borde de la raíz. El recorte de colas cuesta $O(n^z/L)$ aun sumando todas las franjas bajas. La derivada y el término de Mertens admiten constantes uniformes en el compacto requerido.

## Mejora del exponente logarítmico

En las dieciséis entradas de r6_extremo se puede sustituir la conclusión por
$$
 \boxed{\gg n^{\gamma_*}/(\log n)^{3/2}}.
$$
Para las filas de cuádruplas de [altaSinPerdida, §3](altaSinPerdida.md) a margen fijo con $z<1$ se puede asimismo subir $L^{7/2}$ a $L^{9/2}$ donde $L=\log n$.

Tomamos la situación de altaSinPerdida (4), con $z$ separado de $1$ por abajo y uniformidad en el mismo compacto. Para el número $A(m)$ de pares de aciertos con $p>n^a$, $q>n^b$, $pq\le n^z$, definimos
$$
 B=|E|^{1/6} n^{5/12+z/2} L^{-3/4}.
$$
Probaremos la desigualdad uniforme
$$
 \boxed{\sum_{m\in E} A(m)\ll n^z/L+B+\sqrt{Bn/L}.}\tag{1}
$$

Dividimos los primos en franjas $(P,2P]$, $(Y,2Y]$ con $P=2^i n^a$, $Y=2^j n^b$ para índices no negativos. Ampliamos cada par permitido a su producto de franjas si $PY\le n^z$. Escribimos $g_i$ y $G_j$ para las partes de grado recortadas de los bajos y altos por separado, de modo que
$$
 \sum g_i^3\ll\sqrt n P^{3/2}L^{-5/2},\qquad
 \sum G_j^2\ll n/L+Y\sqrt n L^{-3/2}.
$$
Las partes retiradas tienen masas $O(P/L)$ y $O(Y/L)$ respectivamente. Estas son las estimaciones de altaSinPerdida §§1–2. Las contribuciones con alguna cola valen $O(PY/L^2)$ por franja doble, luego $O(n^z/L)$ en total por series geométricas en $j$ y $O(L)$ opciones de $i$.

Los altos con $Y\le\sqrt{nL}$ pueden sumarse todos juntos. La norma dos de su suma es $O((1+\log L)\sqrt{n/L})=O(\sqrt n)$ por Minkowski. Sumando las normas tres en $i$ geométricamente, Hölder da para esta parte
$$
 \ll |E|^{1/6}n^{2/3+(z-b)/2} L^{-5/6}\ll B
$$
por $b\ge 1/2$. En adelante $Y>\sqrt{nL}$.

Fijamos $t=\lfloor (z-a-b)\log_2 n\rfloor-i-j\ge0$. Escribimos $j(i)$ para el índice alto correspondiente e $H_i=G_{j(i)}$, $F_i=g_i H_i$. Partimos los índices bajos admisibles en un número acotado de bloques de diámetro a lo sumo $(1-z)\log_2 n/2$. En cada bloque todos los pares cruzados de primos de sus franjas tienen producto $\le n$ para $n$ grande, incluso tomando el máximo bajo y el máximo alto. Para cualesquiera $i,k$ del bloque se cumple por el resto chino y la estimación de Chebyshev
$$
 \sum_{m\le n}g_i H_k\ll n/L^2. \tag{2}
$$
También para $D\subseteq E$, por Hölder y $P_i Y_{j(k)}\le n^z2^{-t+i-k}$,
$$
 \sum_D g_i H_k\ll |D|^{1/6}n^{5/12+z/2} L^{-19/12}2^{(-t+i-k)/2}. \tag{3}
$$

En un bloque asignamos cada $m\in E$ al índice $i$ que maximiza $F_i(m)$, desempatando por el mínimo, y llamamos $E_i$ a las partes resultantes. Sumar (3) con $D=E_i$ y $k=i$ cuesta $\ll B2^{-t/2}$ puesto que $\sum_i |E_i|^{1/6}\ll L^{5/6}|E|^{1/6}$. Fijamos ahora un desplazamiento entero $h\ne0$, conservando solo los $i$ con $i+h$ en el bloque. Pongamos $u=\min(i,i+h)$ y $v=\max(i,i+h)$. En $E_i$ se cumple
$$
 F_{i+h}\le\sqrt{F_i F_{i+h}}=\sqrt{(g_u H_v)(g_v H_u)} .
$$
Por Cauchy sobre los pares $(i,m)$ con $m\in E_i$, usamos (3) sobre la primera suma y (2) sobre la segunda. Así
$$
 \sum_i\sum_{E_i} F_{i+h}
 \ll \left(B2^{(-t-|h|)/2}\right)^{1/2}(n/L)^{1/2}.
$$
Aquí es importante asignar antes de estimar los cruces, pues se conserva el factor ahorrado por disjunción en (3). Sumamos sobre $h$, los bloques y $t$ por convergencia geométrica, lo que prueba (1).

En r6_extremo se usa $z=1/2+X_*+D/L$ y $|E|\le\rho n^{2-3X_*}L^{-3/2}$. Así $B\le e^{D/2}\rho^{1/6}n/L$. Se fija primero $D$ para conseguir el margen $n/L$ y luego $\rho$ para que (1) sea menor que la mitad de ese margen. El coste bajo-bajo de r6_extremo §4 es $o(n/L)$ por el factor $L^{-5/6}$ en lugar de $L^{-3/4}$. Esto justifica todas las filas. Con margen fijo y $|E|\le \rho n^{7/2-3z} L^{9/2}$ basta $B\le\rho^{1/6} n$, lo que prueba la otra afirmación.
