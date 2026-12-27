# Once incidencias y exclusión de seis centros

**Prueba escrita.** Los dos argumentos usan pesos en el recuento de pares. La exigencia de once incidencias y la exclusión de seis centros se deducen con Mertens y el teorema chino del resto. Para cuantificar cuántas posiciones excepcionales hacen falta, se usa además el lema (1) de [RESULTADOS.md](RESULTADOS.md). Los certificados de [margenes.py](margenes.py) utilizan solo fracciones exactas.

Mantenemos la notación de ese informe. El corte es $c=0.36$, $U$ cuenta los huecos y $W=(\omega+o(1))n+U$ cuenta la redundancia. Suponemos $U\le0.000009n$.

## 1. Once incidencias para residuos arbitrarios

Sean $x,D$ como en una de las dos filas siguientes. Sean $j_m,k_m$ los grados desde $(n^c,n^x]$ y $(n^x,n^{D-c}]$, respectivamente. Escribamos $B_m$ para el número de pares incidentes en $m$ con $p$ del primer intervalo, $q$ del segundo y $pq\le n^D$. Ponemos $A_m=j_m(j_m-1)$.

| $x$ | $D$ | $b$ | $a$ | Exponente $1-D(1-\beta)$ |
|---:|---:|---:|---:|---:|
| 0,445 | 0,994 | $9/25$ | $0$ | 0,59937824 |
| 0,436 | 0,9899 | $2/5$ | $1/20$ | 0,601030704 |

Para cada fila definimos

$$H=\{m:j_m+k_m\ge11,\ j_m\ge3,\ k_m\ge3\}.$$

Afirmamos que $|H|\gg n^{1-D(1-\beta)}$. En particular hacen falta $\gg n^{0.601}$ posiciones con **once o más incidencias solo desde los primos de hasta $n^{0.6299}$**, de las que al menos tres vienen de cada lado del corte $n^{0.436}$.

Fuera de $H$ se tiene

$$b B_m-a A_m\le (j_m+k_m-1)_+\le (t_m-1)_+.$$

En efecto $B_m\le j_m k_m$ y, si alguno de los dos grados es a lo sumo dos, basta $2b\le1$. Si su suma no pasa de diez hay un número finito de casos certificados en el programa. En la primera fila también basta $j_m k_m\le\lfloor(j_m+k_m)^2/4\rfloor$.

Por el teorema chino del resto y Mertens,

$$\sum_m(b B_m-a A_m)=(F+o(1))n,\qquad
F=b\int_c^x\log\frac{D-u}{x}\,\frac{du}{u}-a\log^2(x/c).$$

En ambas filas se tiene $F-\omega>0.00003$. El término con signo negativo se evalúa usando la cota superior para las intersecciones de dos primos pequeños. Su error de redondeo acumulado es $O(\pi(n^x)^2)=o(n)$. De aquí se sigue $b\sum_{m\in H}B_m\ge (F-\omega+o(1))n-U\gg n$, lo que prueba la afirmación mediante (1).

La primera fila, con todos los pesos positivos, ya excluye cinco centros de tamaño $O(n)$ para los primos por debajo de $n^{0.634}$. Fuera de cada centro, tres primos que provengan de él tendrían producto mayor que la distancia al centro. La siguiente sección eleva el número de centros excluidos a seis.

## 2. Seis centros de tamaño lineal

Supongamos que seis enteros $b_1,\ldots,b_6$ de tamaño $O(n)$ explican los residuos de los primos de $Q$ y los de

$$R=\{q\text{ primo}:n^{0.5001}<q\le n^{0.64}\}.$$

Eso significa que para cada primo del tramo se escoge un color $i$ de entre seis, con $a_p\equiv b_i\pmod p$. No hace falta que los enteros sean distintos ni que estén dentro del intervalo. Pueden depender de $n$ y el umbral asintótico puede depender de la constante de tamaño. Los demás primos admiten residuos arbitrarios.

Ahora $j_m=d_m$, $k_m$ es el grado en $R$, $s_m$ es el número de pares **no ordenados** de $Q$ incidentes en $m$ del mismo color y $B_m$ cuenta los pares incidentes de $Q\times R$ con $pq\le n$. Fuera de los centros se verifican

$$j_m+k_m\le12,\qquad 2s_m\le j_m,\qquad s_m+k_m\le6.$$

En efecto, cada color aporta a lo sumo dos primos en total y a lo sumo uno de $R$, pues $n^{3c}$ y $n^{1.0002}$ acaban excediendo todas las distancias $|m-b_i|$. Un color que aporta un par de $Q$ no aporta ningún primo de $R$.

La siguiente desigualdad finita se verifica enumerando $0\le j\le12$ y $0\le k\le\min(6,12-j)$ con el valor máximo $s=\min(\lfloor j/2\rfloor,6-k)$,

$$3\binom j2+20jk+77s\le80(j+k-1)_+.$$

También valen los coeficientes $(1,5,20,21)$ y $(13,89,341,354)$ en el mismo orden. Sustituimos $jk$ por $B_m\le jk$. Cada centro excepcional contribuye ahora a la izquierda a lo sumo $O(|Q|^2+\#\{(p,q)\in Q\times R:pq\le n\})=o(n)$, incluso si todos los primos se alinean allí. La suma sobre todas las posiciones satisface por tanto

$$3\sum_m\binom{j_m}2 +20\sum_m B_m+77\sum_m s_m\le80 W+o(n).$$

Escribimos

$$A=\tfrac12\log^2(0.5/c),\qquad
B=\int_{0.5001}^{0.64}\log\frac{1-v}{c}\,\frac{dv}{v}.$$

Los dos primeros recuentos sin coeficientes son $(A+o(1))n$ y $(B+o(1))n$. Sea $l_i$ la suma de $1/p$ sobre los primos de $Q$ del color $i$. De nuevo por el teorema chino del resto, quitando la diagonal de primos repetidos y aplicando Cauchy,

$$\sum_m s_m=\tfrac n2\sum_i l_i^2 + o(n)\ge (A/6+o(1))n.$$

Es suficiente que el número de colores sea seis. No se presupone que los colores tengan densidades límite. Por el certificado racional,

$$\frac{3A+20B+77A/6}{80}-\omega>0.00011.$$

Esto contradice $U\le0.000009n$ para todo $n$ suficientemente grande. En realidad se obtienen **más de $0.0001n$ huecos** con los seis centros. La cota no usa las proyecciones aritméticas ni el teorema de Szemerédi.

## 3. Variante con colores arbitrarios

La estimación anterior también restringe residuos sin centros. Fijada cualquier asignación de seis colores a $Q$, definimos $j,k,s$ como en la sección 2 y tomamos $Z$ formado por los puntos en que falla al menos una de las tres desigualdades sobre $j,k,s$. Contando en $Z$ las contribuciones de todos los pares elegibles con producto a lo sumo $n$, el mismo argumento fuerza $\gg n$ incidencias de pares allí. Por (1), $|Z|\gg n^{0.59696}$. Un punto en que todos los primos pequeños se hayan asignado al mismo color puede tener $s_m>j_m/2$, por lo que este corolario requiere mantener explícita esa condición.
