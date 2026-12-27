# B-131 · El coste de proteger todos los primos con una esfera de cifras

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. Usamos [B-117](../subgrupos/informe.md), [B-118](../todosaltos/informe.md) y [sus precisiones](../todosaltos/alcance.md).

## 1. Resultado

Sea $P$ el conjunto de **todos** los primos en $(n/2,n]$, $m=|P|$ y $u=1_{\{n\text{ primo}\}}$. Para $H\subseteq[1,n]$ sean $F(H)$ e $I(H)$ los óptimos de cobertura fraccionario y entero de B-117, con lista de primos $P$. Se puede sustituir la constante 20 del exponente de B-118 por cualquier constante estrictamente mayor que $2\sqrt{2\log 2}$. Precisamente, dado $c>2\sqrt{2\log 2}$ fijo y
$$
 g=\lfloor n\exp(-c\sqrt{\log n})\rfloor,
$$
para todo $n$ suficientemente grande existe $H$ de tamaño $2m-g-u$ con $F(H)=|H|$ e $I(H)=2m-2g-u$.

El punto que permite usar más cifras es **aplicar la prueba de ausencia de acarreos a una diferencia que se quiere hacer cero**. Si dos expresiones valen lo mismo, basta que las cifras de su diferencia tengan módulo estrictamente menor que la base. No se necesita que cada expresión esté dentro del intervalo de cifras equilibradas.

## 2. Selección de la esfera

Retenemos $L=\log n$, $\ell=\log L$, $M=\lceil L^{2/3}\rceil$, $E=\exp(\ell^{13})$, $\Delta=n/E^4$ y los dos pasos del §2 de B-117. Hay al menos $n/(2E^2)$ bases primas $p$ del mismo residuo módulo $M$, cada una con sus cinco primos $p+c'$ para $c'\in\mathcal C=\{0,-h_1,-2h_1,-h_2,-2h_2\}$. Los cinco desplazamientos distan al menos $\Delta$ dos a dos.

Tomamos ahora $k=\lfloor\sqrt{2L/\log 2}\rfloor$ y $B$ el mayor impar con $B^k\le\Delta/(1000M)$. Escribimos $N=B^k$, $W=MN$ y $D(v)=\sum_{j=0}^{k-1}v_jB^j$. Se mantiene $W\sim\Delta/1000$, pues $\log B\sim L/k$ y $k/B=o(1)$. Elegimos una constante $0<\delta<1/4$ tan pequeña que
$$
 \sqrt{2/\log 2}\log(2/(1-\delta)) + \sqrt{2\log 2} < c .
$$
En la selección se permiten cifras de módulo a lo sumo $a_0=\lfloor(1-\delta)B/4\rfloor$. Hay
$$
 (2a_0+1)^k=N\big((1-\delta)/2\big)^k\exp(o(1))
$$
vectores posibles. Se usa $|M D(v)|\le W/3$ para $B$ grande. Agrupar $a=p-MD(v)$ por su valor da $O(n/M)$ opciones. En cada grupo cada base tiene un único vector, por la unicidad de las cifras equilibradas. Agrupar además por $s=\|v\|_2^2$ cuesta a lo sumo $1+kB^2$. Así, para algún $a$ y algún $s$ quedan al menos
$$
 \gg \frac{W ((1-\delta)/2)^k}{E^2(1+kB^2)}
$$
bases. El logaritmo de esta cota inferior es
$$
 L-\big(\sqrt{2/\log 2}\log(2/(1-\delta))+\sqrt{2\log 2}+o(1)\big)\sqrt L
$$
porque $\ell^{13}=o(\sqrt L)$ y $2\log B=2L/k+o(\sqrt L)$. Bastan para elegir las $g$ bases $p_i=a+MD(v_i)$ deseadas. La selección puede ser un subconjunto propio de la esfera.

## 3. Separación de los ciclos

Si $D(d)=0$ con $|d_j|<B$ en todas las coordenadas, reducir módulo $B$ y dividir por $B$ sucesivamente obliga a $d=0$. En la prueba del §4 de B-117, el único cambio aritmético es que $D(2v_b-v_i)=D(v_j)$ se trata con $d=2v_b-v_i-v_j$. Se tiene $|d_l|\le4a_0<B$. Por tanto la igualdad de vectores sigue siendo necesaria. Las normas iguales vuelven a obligar a que coincidan los tres índices.

El ancho de cada grupo respecto de su centro pasa de $W/10$ a $W/3$. Las cinco ventanas de radio $M(N-1)/2$ siguen conteniendo las cinco familias de colores. No se mezclan porque $W\le\Delta/1000$. En los ciclos la diferencia de dos puntos del mismo tipo queda a distancia a lo sumo $W$ del centro que le corresponde. Los márgenes fijos en unidades de $n$ se mantienen porque $W=o(n)$.

## 4. Grupos auxiliares

En el §5 de B-118 sustituimos el umbral $\lfloor B/8\rfloor$ por
$$
 b_0=\left\lfloor(1-\delta/2)B/4\right\rfloor.
$$
Para los vectores que tengan una cifra de módulo mayor que $b_0$ elegimos la primera desde las unidades y agrupamos por índice $j$, signo y valor de $\lfloor32|v_j|/(\delta B)\rfloor$. El número de grupos es $O_\delta(k)$. Usamos la primera regla de B-118. Si $v,w$ son del mismo grupo y $D(2v-w)=D(v_i)$, para $l<j$ se tiene
$$
 |2v_l-w_l-(v_i)_l|\le 3b_0+a_0<B.
$$
Reduciendo módulo $B$ sucesivamente, todas esas diferencias son cero. En la coordenada $j$,
$$
 |(2v_j-w_j)-v_j|<\delta B/32,\qquad
 |v_j|>(1-\delta/2)B/4 .
$$
Luego $|2v_j-w_j|>(1-\delta)B/4\ge a_0$ y $|2v_j-w_j|\le B/2+\delta B/32$. La diferencia con $(v_i)_j$ es distinta de cero y de módulo menor que $B$. Esto impide la igualdad módulo $B$ en esa coordenada.

En el resto de los grupos todas las cifras de $v,w$ tienen módulo a lo sumo $b_0$. Para la primera regla de B-118 usamos $3b_0+a_0<B$ en cada cifra de $2v-w-v_i$. Se sigue que $D(2v-w)=D(v_i)$ implicaría $2v-w=v_i$. Si $\|v\|^2,\|w\|^2$ superan $s$ y sus excesos están en un mismo intervalo $[2^j,2^{j+1})$, la norma al cuadrado de $2v-w$ es estrictamente mayor que $s$, por
$$
 \|2v-w\|^2=2\|v\|^2-\|w\|^2+2\|v-w\|^2.
$$
Si las dos normas al cuadrado son $s$, se obtiene el mismo impedimento salvo cuando $v=w$. En ese caso el primo auxiliar no pertenece a los colores elegidos. Para la segunda regla, cuando ambas normas al cuadrado son menores que $s$, se usa $2b_0+2a_0<B$ en cada cifra de $v+w-2v_i$. La igualdad de vectores queda excluida por convexidad, como en B-118. Se conserva la separación por paridad de $D(v)$.

## 5. Conclusión

El número de grupos es $O_\delta(k+\log B+\log k)=O_\delta(\sqrt L)=o(M)$. Se mantienen la reserva de etiquetas, la inyectividad dentro de cada grupo y la elección de las parejas del extremo superior del intervalo. El recuento final de B-118 no cambia porque $g=o(n/\log n)$. Esto da las dos igualdades afirmadas.

En la escala con base dos el coeficiente límite es $2\sqrt2$. Es el de la esfera clásica en la construcción de conjuntos sin progresiones de longitud tres. No se afirma que sea óptimo. La [comparación bibliográfica](../../prior_work/listas-y-primos.md) distingue los avances sobre conjuntos sin progresiones del requisito adicional de proteger todos los primos. Tampoco se sabe si estos $H$ pueden producirse como huecos de los demás primos de Erdős 688.
