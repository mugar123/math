# Redundancia por cruce con una franja fija

Sea $1/3<c_0\le c\le c_1<1/2$, con $c$ posiblemente variable con $n$. Elijamos una clase por primo de $(n^c,n]$ y escribamos $t$ para su grado conjunto en $[1,n]$. Con $L=\log n$ se tiene
$$
 \boxed{W=\sum_m(t(m)-1)_+\gg_{c_0,c_1} n^{(3-3c)/2}L^{-1/2}}.
$$
Basta elegir las clases de los primos de $(n^c,2n^c]$ y de $(n^{c_2},\sqrt n]$ con $c_2=(c_1+1/2)/2$. No hay hipótesis de cobertura. Para $c=9/25$ el exponente es $0,96$ y para $c=1/e$ es $0,9481808382\ldots$. Para $c$ variable se conserva el exponente exacto en función de $c$.

**Prueba.** Sean $P=n^c$, $d$ el grado de la primera franja y $D$ el de la segunda. Por el resto chino y la distribución de los primos
$$
 \sum dD\gg n/L,\qquad \sum D^2\ll n .
$$
En la primera suma la masa de cada franja es respectivamente $\asymp 1/L$ y $\asymp1$, y el redondeo cuesta $O(P\sqrt n/L^2)=o(n/L)$.

Por [determinantelocal §6](../ronda5/determinantelocal.md) y [momentobanda](momentobanda.md), escribimos $d=g+h$ con $\sum g^3\ll\sqrt n P^{3/2}L^{-5/2}$ y $\sum h^2\ll P^2/L^2$. Las constantes son uniformes en el compacto indicado, pues el exponente de $P$ está separado de $1/3$ y de $1/2$. Luego $\sum hD\ll P\sqrt n/L=o(n/L)$. En $E=\{gD>0\}$ tenemos $D\le(t-1)_+$ por presencia de al menos un primo de la primera franja. Así, por Hölder,
$$
 (n/L)^3\ll \left(\sum_E gD\right)^3
 \le\left(\sum g^3\right)\left(\sum D^2\right)\left(\sum_E D\right)
 \ll \sqrt n P^{3/2}L^{-5/2} n W.
$$
Esto prueba el resultado. El ahorro de un factor $L$ frente a la primera franja aislada procede de usar la masa constante de la segunda. El mismo argumento con cualquier subconjunto $E'$ que retenga $\gg n/L$ pares da la misma cota para la redundancia restringida a $E'$, con dependencia adicional de la constante de retención. La mejora deja abierta la obtención de $W\gg n$ para algún corte fijo inferior a $1/e$ cercano a la frontera.
