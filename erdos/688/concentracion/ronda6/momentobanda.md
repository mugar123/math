# Tercer momento de una banda completa

Refinamiento de [determinantelocal §6](../ronda5/determinantelocal.md). Suprimimos la restricción de estrechez y la pérdida de potencia para el corte superior de una banda fija. La prueba es escrita. Las dos referencias externas de recuento en curvas son [Bloom y Duker Lichtman, arXiv:2312.12890v3, Thm. 1, p. 1](https://arxiv.org/abs/2312.12890v3) para el teorema de Bombieri–Pila y Pila y [Binyamini–Cluckers–Novikov, arXiv:2302.04209v2, Thm. 1, p. 2](https://arxiv.org/abs/2302.04209v2) para la dependencia cuadrática en el grado. El determinante de incidencias parciales de [pendientes §2](../ronda5/pendientes.md) se inspira en [Xu, arXiv:2612.26206v1, Prop. 4.1, pp. 7–8](https://arxiv.org/abs/2612.26206v1).

Fijemos $1/3<u<v<1/2$, pongamos $L=\log n$, $P=n^v$ y tomemos cualquier familia $S\subset(n^u,P]$ de primos con clases arbitrarias. Sean $s=\sum_{p\in S}1/p$ y $d$ su grado conjunto en $[1,n]$. Se tiene para todo $T>0$ y todo $E\subset[1,n]$
$$
\boxed{\sum_{d\ge T}d^2\ll_{u,v}\frac{P^2}{L^2}+
\frac{\sqrt n\,P^{3/2}}{T L^{5/2}},\qquad
\sum_{m\in E}d^2\ll_{u,v}\frac{P^2}{L^2}+
\frac{|E|^{1/3}n^{1/3}P}{L^{5/3}}.}\tag{1}
$$
Si $s$ está separada de cero, en todos los perfiles
$$
\boxed{
W_S\gg n^{(3-3v)/2}L^{5/2},\qquad
|\{m:d(m)\ge2\}|\gg n^{2-3v}L^5.}\tag{2}
$$
De hecho las cotas inferiores admiten factores $s^4$ y $s^6$, respectivamente, con constantes solo en función de $u,v$, suponiendo $s\ge L^{-1}$.

**Prueba.** Dividimos desde el extremo superior en franjas $(P_j/2,P_j]$, $P_j=P/2^j$, hasta cubrir $n^u$, recortando la última. Sea $d_j$ el grado de las clases de la franja. Escribimos $d_j=g_j+h_j$ como suma de funciones no negativas restringiendo $h_j$ a los puntos donde $d_j>B_j$, con
$$B_j=\sqrt{\pi_j\lceil 4n/P_j^2\rceil},\qquad \pi_j=\#\{p\text{ primo}:P_j/2<p\le P_j\}.$$
Por [determinantelocal §6](../ronda5/determinantelocal.md),
$$\sum h_j^2\ll P_j^2/L^2,\qquad
\sum g_j^3\ll\sqrt n\,P_j^{3/2}/L^{5/2}.$$
Para verlo aun si faltan primos, completamos las clases omitidas arbitrariamente. La cota cuadrática en la cola se conserva por dominación. Para la parte baja, los puntos que atraviesan el umbral al completar cuestan a lo sumo $B_j$ veces la cota cuadrática de la cola completa. Los términos de primer y segundo momento del grado completo cuestan $O(n)$ por el resto chino y están absorbidos por $u>1/3$. Las constantes son uniformes. En efecto el exponente de $P_j/2$ queda en un compacto de $(1/3,1/2)$. En la prueba por módulos compuestos se puede fijar una única pérdida $\epsilon>0$ menor que $(1-2v)/4$, y un grado de corte común para las componentes de [pendientes (3)](../ronda5/pendientes.md), porque los exponentes del grado del determinante se mantienen estrictamente por debajo de $1/2$ con holgura fija.

Sumando por Minkowski y series geométricas, $d=g+h$ con $g=\sum g_j$, $h=\sum h_j$ satisface
$$\sum g^3\ll\sqrt n\,P^{3/2}/L^{5/2},\qquad \sum h^2\ll P^2/L^2.$$
Para la primera cota de (1) separamos $h\ge d/2$, pagando $4\sum h^2$, y en el resto pagamos $8\sum g^3/T$. Para la segunda usamos $d^2\le2h^2+2g^2$ y Hölder en $E$.

Si $s\ge 1/L$ el resto chino da $\sum d(d-1)=(1+o(1))s^2n$ por $\sum_{p\in S}p^{-2}\ll n^{-u}$ y $P^2=o(n/L^2)$. Por la primera cota de (1) elegimos una constante suficientemente grande $C=C(u,v)$ y
$$T=C\,\frac{P^{3/2}}{\sqrt n\,s^2L^{5/2}}$$
para conservar al menos $s^2 n/2$ pares ordenados en $2\le d<T$. Dividir por $T$ da la redundancia y por $T^2$ el número de puntos de (2), con los factores $s^4,s^6$ indicados.

**Consecuencia en la frontera.** Con cobertura salvo $o(n)$ posiciones y corte tendiendo a $1/e$, para $1/e<u<v<1/2$ y familias de masa separada de cero, ambos miembros izquierdos de (1) son $o(n)$ en sus respectivos regímenes
$$T\gg n^{(3v-1)/2}L^{-5/2}w(n),\qquad |E|=o(n^{2-3v}L^5),$$
donde $w(n)\to\infty$ es arbitraria. Se pueden retirar simultáneamente tales excepciones, los puntos de grado inferior a $J_n\to\infty$ suficientemente lento y los de desacuerdo relativo con otras franjas de masa positiva, como en determinantelocal §4. Se conserva $(s^2+o(1))n$ de pares ordenados. Con $w$ en cambio constante suficientemente grande aún se conserva una proporción positiva de esos pares en $\gg n^{2-3v}L^5$ puntos. Esta cota se refiere al $v$ fijo, no al extremo $1/e$.
