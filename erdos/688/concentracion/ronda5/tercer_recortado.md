# Tercer momento recortado e inverso de las ternas

Se puede reforzar el control del segundo momento de [inversos de pares](inversosPares.md) y [su mejora de la diagonal](inversosPares_resena.md). Contamos los caminos en **ambos** sentidos con peso en el origen. Las cotas son elementales y uniformes en las clases, sin hipótesis de cobertura.

## 1. Enunciado

Sean $1/3<u\le v<1/2$ fijos, $S$ cualquier conjunto de $B$ primos en $[n^u,n^v]$ y $d(x)$ su grado con una clase por primo en $[1,n]$. Para $0\le\eta<u$ fijamos
$$
a=3v-1,\qquad b=1-2u,\qquad
w=\max\left(\frac a2,\ a+\frac{b-v+\eta}4,\ \frac{2a+b-\eta}6\right).
$$
Se tiene
$$
\boxed{\sum_{x:\ d(x)\le2\sqrt B} d(x)^3\ll_{u,v} n^{1+w},\qquad
\sum_{x:\ d(x)>2\sqrt B} d(x)\le 2B.} \tag{1}
$$
En particular con $D_*=\max_x d(x)$,
$$
\sum_x d(x)^3\le C_{u,v} n^{1+w}+2B D_*^2.
$$
Para $0\le J\le n$ entero sean $H_J$ los $J$ puntos de mayor grado, desempatando arbitrariamente. Entonces
$$
\boxed{\sum_{x\notin H_J}d(x)^3\le C_{u,v}n^{1+w}+\frac{8B^3}{(J+1)^2}.} \tag{2}
$$
Si $B^3/n^{1+w}\to\infty$ y una proporción positiva de las ternas de primos de $S$ aciertan simultáneamente en algún punto, existe un punto donde acierta una proporción positiva de $S$. Más aún, todas esas ternas salvo una proporción arbitrariamente pequeña del total pueden capturarse en un número fijo de puntos, tomando $J$ grande en (2). En efecto las ternas de primos distintos se cuentan en un único punto porque $3u>1$.

Eligiendo $u,v$ próximos a $c=1/e$ desde arriba y $\eta$ próximo a $(7-19c)/5$ se tiene
$$
w\longrightarrow (13c-4)/10=0.07824327\ldots,\qquad
\frac{3v-1-w}2\longrightarrow (17c-6)/20=0.01269752\ldots .
$$
Por tanto basta retirar $\lceil n^{(3v-1-w)/2}\rceil$ puntos de mayor grado para que el tercer momento sea $O(n^{1+w})$. Por ejemplo $u=0.36788$, $v=0.36790$, $\eta=0.001972$ dan $w=0.078278$ y $J=\lceil n^{0.012711}\rceil$. Con la franja completa $B=n^{v+o(1)}$, de modo que se cumple la hipótesis del resultado inverso.

## 2. Grados intermedios

Sea $P=n^v$, $K=\lceil n^b\rceil$, $U=\lfloor n^\eta\rfloor$, $T=4n^w$. Los grados menores que $T$ aportan $O(nT)$ al tercer momento, pues $\sum d^2\ll_{u,v} n$ por el resto chino, Mertens y $P^2<n$. Sea
$$
E=\{x:T\le d(x)\le2\sqrt B\},\qquad h_x=d(x)-2\quad(x\in E),\qquad
Q=\sum_{x\in E}\binom{d(x)}2 h_x.
$$
En $E$ la suma de cubos es $O(Q)$. Para cada par no ordenado $e=\{p,q\}\subset S$ denotemos $X_e=E\cap R_p\cap R_q$ y $L_e=\sum_{x\in X_e}h_x$. Así $\sum_e L_e=Q$. Usamos $m_r(x)$ como en inversos de pares, permitiendo cualquier $y\in E$ distinto de $x$ como llegada. El peso de la llegada ya está incorporado al contar las opciones de $r$. Multiplicamos cada camino por $h_x$ en el origen. Se obtiene la identidad
$$
\sum_{x\in E}h_x\sum_{r\notin S_x}m_r(x)
=\sum_e L_e^2-\sum_{x\in E}\binom{d(x)}2 h_x^2
\ge \frac{Q^2}{P^2}-2\sqrt{B}\,Q. \tag{3}
$$
Aquí $S_x$ denota los primos de $S$ que aciertan en $x$. El primer paso se verifica fijando $e$ y $x,y\in X_e$ distintos. Hay $d(y)-2$ opciones de $r$, ninguna en $S_x$ porque tres primos no pueden acertar en ambos puntos. Dado $x,e,r$ queda fijada la llegada. Después se aplica Cauchy con a lo sumo $P^2$ pares. El caso $Q=0$ es inmediato.

Por la cota puntual en [la mejora de la diagonal](inversosPares_resena.md), para $x\in E$,
$$
\sum_{r\notin S_x} m_r(x)\ll
 P d(x)^2\left(\frac1T+\left(\frac{UK}P\right)^{1/4}
 +\frac{\sqrt{K/U}}{T^2}\right).
$$
Esta cota también vale en ambas direcciones porque $|j|\le K$ en (2) de [inversos de pares](inversosPares.md). Como $\sum_{x\in E}h_x d(x)^2\ll Q$, de (3) se sigue
$$
Q\ll P^{5/2}+P^3/T+P^{11/4}(UK)^{1/4}+P^3\sqrt{K/U}/T^2.
$$
Los exponentes son $5v/2$, $3v-w$, $3v+(\eta+b-v)/4$ y $3v+(b-\eta)/2-2w$. Los cuatro son a lo sumo $1+w$ por la definición de $w$ y $v<1/2$. Esto prueba la primera parte de (1) sin pérdida logarítmica. No hace falta variar $U$ con el grado.

## 3. Grados extremos

Para $Z=\{x:d(x)>2\sqrt B\}$ pongamos $D=\sum_{x\in Z}d(x)$. Todo par de puntos distintos de $Z$ comparte a lo sumo dos primos. Contando pares de puntos sobre cada primo se obtiene por Cauchy
$$
D^2\le B\sum_{p\in S}|R_p\cap Z|^2
\le B(D+2|Z|^2)\le BD+D^2/2.
$$
Si $B=0$ no hay nada que probar. De aquí $D\le2B$, segunda parte de (1). Un punto de $Z$ que quede fuera de $H_J$ tiene grado a lo sumo $2B/(J+1)$ porque hay al menos $J+1$ puntos de $Z$ de grado igual o mayor. Multiplicando por el cuadrado de este grado máximo la suma de grados de $Z$ se obtiene (2).

Esta estimación de las ternas es compatible con los ejemplos de clases centradas en uno o varios puntos. Separa el término que dichos ejemplos obligan a incluir y no presupone que los centros sean conocidos de antemano.
