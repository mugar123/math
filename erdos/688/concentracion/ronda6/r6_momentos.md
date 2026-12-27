# Sexta ronda. Verificación del determinante compuesto y el momento de banda

Dictamen favorable para [determinantelocal §6](../ronda5/determinantelocal.md) y [momentobanda](momentobanda.md). Revisé la dependencia de los parámetros y las pérdidas logarítmicas.

## Módulos compuestos

La prueba para $Q<q\le 2Q$ de [pendientes (1)](../ronda5/pendientes.md) funciona con $4Q$ como límite derecho. En efecto la longitud máxima de una fila sigue estando acotada por $K=\lceil n/Q\rceil$, los representantes son menores que $4Q$, los levantamientos tienen altura $O(n)$ y en la criba mayor las diferencias de primeras coordenadas cuestan $\log(4Q)$. Para $P=n^x$, $Q=P^2$, se cumple $2x>1-x$ y $K<P$. Hay una única clase conjunta por par no ordenado de primos distintos $p,r$, y los módulos son diferentes por factorización única.

Los dos primos que dividen $pr$ pueden acertar en todos los puntos de la fila. Precisamente por eso es esencial usar $d-2$ en las excepciones. Todo tercer primo acierta a lo sumo en un punto por $P^3>n$, de modo que el coste por fila excepcional es $\le s$, el número de primos de la franja. Esto da coste total $O(s n^{3x/2+\epsilon})$. Con $L=\log n$, $s\asymp n^x/L$ y $B=\sqrt{sK}$, su cociente por $s^2B$ es $O(n^{x-1/2+\epsilon}L^{3/2})=o(1)$ en el rango indicado. En las filas ordinarias se aplica la cota superior para $d$ fuera de $H$. Duplicando por los dos órdenes se cuenta exactamente $d(d-1)(d-2)$ al usar $d-2$.

Para $A=\sum_H d$ y $J=|H|$, Cauchy da $A^2/s\le A+2J^2$ por unicidad de la intersección triple. Como $A\ge BJ$ y $B^2/s=K\to\infty$, se obtiene $A\ll s$ y $\sum_H d^2\le sA\ll s^2$. Esta pérdida es despreciable frente a $s^2K$, el orden del recuento de pares por CRT. Los términos de segundo momento factorial para pasar del tercero a $d^2(d-1)$ cuestan $O(s^2K)=o(s^2B)$ por $3x>1$. La desigualdad de Cauchy indicada da $W_S\gg s^2K^2/B=s^{3/2}K^{3/2}$ y el recorte adicional en $C_x B/K$ deja $\gg sK^2$ puntos.

## Uniformidad y suma

En una franja de extremo superior $P_j$ completada a todos los primos de $(P_j/2,P_j]$, las estimaciones se aplican con exponente $x_j=\log_n(P_j/2)$ en un compacto de $(1/3,1/2)$. Los márgenes $3x_j-1$ y $1-2x_j$ son uniformes para $n$ grande, incluso en la última franja recortada. La estimación de primos por franja se usa a argumentos $P_j/2\ge n^u/2$. En pendientes, el grado del determinante para $b=2x_j$ tiene exponente $(1-x_j)/2+o(1)$. Así se fija un umbral común para el paso de Bombieri–Pila a Binyamini–Cluckers–Novikov. Verifiqué en [Bloom y Lichtman, teorema 1](https://arxiv.org/pdf/2312.12890v3#page=1), teorema 1, que se permite irreducibilidad real y que los parámetros de grado fijo son independientes de los coeficientes. El teorema 1 en [Binyamini, Cluckers y Novikov, teorema 1](https://arxiv.org/pdf/2302.04209v2#page=2) tiene constantes universales. Los costes de divisores de enteros de altura polinómica son uniformes porque $x_j$ está separado de cero.

Sea $D_j$ el grado completado. Si $d_j\le B_j<D_j$ entonces $d_j^3\le B_jD_j^2$, con suma $O(B_j\pi_j^2)$. Si $D_j\le B_j$ basta $d_j^3\le D_j^3$, y los términos inferiores de $D_j^3$ cuestan $O(n)$ absorbible uniformemente por $n^{(1+3u)/2}L^{-5/2}$. La cola $h_j^2$ se controla directamente por la completada. De aquí
$$
 \|g_j\|_3\ll n^{1/6}P_j^{1/2}L^{-5/6},\qquad
 \|h_j\|_2\ll P_j/L
$$
para normas de conteo. Minkowski suma series geométricas de razones $2^{-1/2}$ y $1/2$ respectivamente, sin factor $L$. El paso a las dos desigualdades (1) es correcto por separación según $h\ge d/2$ y por Hölder, respectivamente.

Con $s\ge L^{-1}$ ahora masa recíproca, las pérdidas $n\sum p^{-2}$ y $O(P^2)$ de CRT son $o(s^2n)$. El umbral escogido en la nota tiende a infinito. El cociente entre el término de la cola cúbica y $s^2 n$ es $O(1/C)$, el término de la cola cuadrática es despreciable, y dividir la masa conservada por $T,T^2$ da exactamente los factores $s^4,s^6$ y $L^{5/2},L^5$. Para $s$ separado de cero estas conclusiones son uniformes, permitiendo recortar las otras excepciones de masa $o(n)$. El alcance al extremo de la banda queda correctamente limitado a $v$ fijo.
