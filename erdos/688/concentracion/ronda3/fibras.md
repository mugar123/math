# Proyecciones dentro de clases de residuos

Codex, unión local. Demostración escrita y [certificado racional](fibras.py). Este argumento supera la pérdida $u/3$ de las ternas cuando la longitud local excede $n^{4u/3}$. Las versiones con distintas proyecciones se distinguen en la tabla de la sección 5.

## 1. Lema local para una fila

Sea $A\subset[1,M]$ de tamaño $N$. Para cada primo $p$ de una familia $S$ de cardinal $s$ elegimos una clase $b_p\bmod p$ en el intervalo. Supondremos que el producto de cualesquiera dos primos distintos de $S$ excede $M$, que $\min S\to\infty$ y que $\sum_{p\in S}1/p=O(1)$. Todas las clases tienen longitud al menos $K\to\infty$. Sea $d(z)$ el grado en las clases de $S$. Si $\sum_{z\in A}d(z)\ge\delta M$ para $\delta>0$ fijo, entonces, para $N\le\delta M/8$,

$$\boxed{\frac{K M^2}{N}\ll_{\delta,\alpha}
(sN)^{2-\alpha}(N^2+sN)^{\alpha-1}.} \tag{1}$$

Valen $\alpha=11/6$, $7/4$ y $1.675131$ con los insumos de abajo. La constante también puede depender de la cota elegida para la suma de inversos. Si $N>\delta M/8$ el tamaño lineal ya basta en las aplicaciones.

## 2. Patrones con un origen marcado

Quitamos de $A$ los puntos de grado inferior a $\delta M/(2N)$. Restan al menos $\delta M/2$ incidencias en $A'$, y en sus puntos hay grado al menos 4. La suma de longitudes de las clases es $O(M)$, por la hipótesis recíproca y porque $s=O(M)$ para $K\ge2$. Por tanto hay clases donde la densidad de $A'$ es $\gg_\delta1$ y cuyas longitudes suman $\gg_\delta M$.

En cada una de esas clases, de longitud $J$, conseguimos $\gg_\delta J^2$ patrones distintos de la forma

$$z\in A',\qquad z+t_i d\in A'\quad(1\le i\le k),\quad d=jp>0.$$

Aquí $z$ está en la clase de $p$, los $t_i$ son enteros **positivos** acotados solo en función de la densidad y el exponente, y el conjunto de índices es una traslación y dilatación del patrón de proyección escogido. Para verlo tomamos ventanas de $C$ términos dentro de los índices de la clase, de pasos enteros $1\le j\le \gamma J/(8C)$, con $\gamma$ una cota inferior de densidad. Salvo los $2Cj$ índices de los extremos, todos los índices pertenecen a $C$ ventanas de ese paso. Por promedio hay $\gg_\gamma J$ ventanas con densidad al menos $\gamma/2$ por cada paso. En cada ventana tomamos como origen $z$ su primer punto de $A'$ y buscamos el patrón en los puntos posteriores. Si $C$ es suficientemente grande queda densidad al menos $\gamma/4$. Cada pareja $(z,j)$ determina a lo sumo $C$ ventanas. Esto prueba el recuento.

Los patrones y sus desigualdades son los siguientes. Para cada patrón fijo, si las posiciones proyectadas pertenecen a un conjunto $U$ y los pasos son distintos, el número de pasos es $\ll |U|^\alpha$.

* Para $11/6$ tomamos tres índices en progresión aritmética. Basta Roth y la desigualdad de tres proyecciones. Al pasar al paso efectivo se multiplica $d$ por la diferencia fija de índices.
* Para $7/4$ se pueden usar los índices $0,2,3,4$ de KatzFive tras trasladar y dilatar un patrón de longitud 5 obtenido por Szemerédi. También bastan dos usos de Roth y SixPattern. En ese caso se obtienen los índices $t_0+\{0,h,2h,k,2k,\ell\}$ con $t_0>0$, $0<h<k$, $h+\ell=2k$. Véanse los argumentos de [Roth dos veces](patron-roth.md). Se fija la forma completa, incluido el desplazamiento $t_0$.
* Para $1.675131$ usamos el teorema de proyecciones racionales de [Katz y Tao, §§3–4](https://arxiv.org/abs/math/0102135), como en [la prueba de abanicos](abanicos.md), y Szemerédi. Se trasladan y escalan las pendientes racionales finitas a índices enteros de una progresión de longitud fija. Esas transformaciones preservan la inyectividad de la segunda coordenada y la cota de proyecciones.

## 3. Fibras e inyectividad de los pasos

Para cada patrón anterior y cada primo $r\ne p$ que acierta en $z$ formamos una incidencia. Hay $\gg_\delta M/N$ opciones para $r$ porque el origen se tomó en $A'$. La cantidad total de incidencias es

$$\gg_\delta \frac M N \sum_{\text{clases densas}} J^2\gg_\delta\frac{K M^2}{N}.$$

Fijamos $r$, los índices $t_i$ y el resto $a=d\bmod r$. Consideramos las fibras

$$U_{r,b}=\{y\in A:y\equiv b_r+b\pmod r\},\qquad F_{r,b}=|U_{r,b}|.$$

Todos los puntos proyectados caen en $U=\bigcup_i U_{r,t_i a}$. El origen marcado queda fuera de las proyecciones utilizadas.

**Recuperación exacta.** Si dos incidencias de este grupo tienen el mismo paso $d$, los dos candidatos a $p$ dividen $0<d<M$. No pueden ser distintos porque su producto excede $M$. Conocido $p$ queda fijado $j=d/p$. El origen está en las clases elegidas de $p$ y $r$, con $pr>M$, y por tanto es único. Si se trabaja en la fila original de un primo $q$ y el paso físico es $qjp$, se argumenta de la misma manera con productos de tres primos admisibles mayores que $n$. El paso positivo es menor que $M$ en la fila renumerada, o menor que $n$ en la original, porque al menos uno de los índices es positivo.

Así el número de incidencias del grupo es $\ll(\sum_i F_{r,t_i a})^\alpha\ll\sum_i F_{r,t_i a}^\alpha$. Para $n$ grande, cada $t_i$ es menor que $r$ y no nulo, de modo que $a\mapsto t_i a$ permuta las clases módulo $r$. Al sumar sobre $a,r$ y sobre las finitísimas formas se obtiene la cota superior $\ll\sum_{r,b}F_{r,b}^\alpha$. Por recuento de pares,

$$\sum_{r,b} F_{r,b}=sN,\qquad
\sum_{r,b} F_{r,b}^2\le sN+N(N-1),$$

ya que una diferencia no nula menor que $M$ es divisible por a lo sumo un primo de $S$. Hölder entre los momentos de órdenes uno y dos demuestra (1). En particular, no se presupone que las fibras de gran tamaño sean escasas en el sentido de una cota puntual.

## 4. Exponentes y transferencia a filas globales

Si $p\le n^u$ para $p\in S$ y $M\gg n^{1-v}$ con $u+v<1$, podemos tomar $K=M/(2n^u)$. Para $N\ge s$, (1) implica $N^{1+\alpha}\gg M^3 n^{-(3-\alpha)u}$. Para $N<s$ implica $N^2\gg M^3 n^{-2u}$. En ambos casos $N\gg M n^{-w_\alpha(u,v)}$ con

$$w_\alpha(u,v)=\max\left(0,\frac{(3-\alpha)u-(2-\alpha)(1-v)}{1+\alpha},\ u-\frac{1-v}2\right).$$

En particular si $u=v=x$, la primera fracción es $((5-2\alpha)x-(2-\alpha))/(1+\alpha)$. Para $x<3/7$ y $x>0.36$ cercano a $0.42$, la pérdida es estrictamente inferior a $x/3$.

El argumento de la sección 1 de [soporte.md](soporte.md) se aplica literalmente con $w_\alpha$. Para cada primo de fila $q\le n^v$ se borran sus propias incidencias del conjunto $S$ y se numeran sus posiciones. Los primos restantes son invertibles módulo $q$, y dos de ellos no pueden dividir una diferencia de índices no nula porque sus productos por $q$ exceden $n$. El recuento de incidencias en $H$ de los pares con roles en $S$ y en las filas elegidas es $o(n)$ tan pronto como

$$w_\alpha(u,v)+\max(v,1/2)+b/2<1,\qquad |H|\le n^b.$$

Como corolario adicional para OneEighth, si se usara solo (1), el caso $N<s$ reproduce la potencia $3/4$ y el caso $N\ge s$ tampoco la supera a exponente fijo. La ganancia del argumento por fibras ocurre en otros rangos.

## 5. Soporte de cinco aciertos pequeños

Usamos la misma notación de [soporte.md](soporte.md), incluidos $j,k,Z,H$ y el coste $j(j-1)/6+2 j k/3+Z/4$ fuera de $H$. Las siguientes filas fuerzan $|H|>n^b$ si hay a lo sumo $0.000004n$ huecos. En las tres primeras no se necesitan pares que crucen $\sqrt n$ y se toma $Z=0$.

| $\alpha$ | $x$ | $b$ | Uso de $Z$ |
|---:|---:|---:|---|
| $11/6$ | 0.419 | 0.7232 | No |
| $7/4$ | 0.419 | 0.7247 | No |
| 1.675131 | 0.419 | 0.7260 | No |
| $11/6$ | 0.416762 | 0.7254 | Sí |
| $7/4$ | 0.416824 | 0.7271 | Sí |
| 1.675131 | 0.416884 | 0.7287 | Sí |

En cada fila se aplica el lema con $u=v=x$, y luego Cauchy para los pares cruzados de primos pequeños. En las tres últimas se añaden franjas $(u_{i-1},u_i]$ para el exponente del primer primo y $(1/2,v_i]$ para el del segundo. Se toma $u_i=0.36+0.03i/100$ para $0\le i\le100$, $w=(1-b)/2$ y, para $1\le i\le100$,

$$v_i=10^{-6}\left\lfloor 10^6\min\left(\frac{1+w-u_i}{1.5},
\frac{(1+\alpha)(0.5+w)-(3-\alpha)u_i+2-\alpha}{3}\right)-0.1\right\rfloor.$$

Se omiten los índices con $v_i\le1/2$. El [certificado](fibras.py) comprueba las condiciones de exponentes, la desigualdad puntual y la cota del coste total por series racionales. El margen mínimo de las seis filas supera $0.000004$. Así se obtiene el resultado anunciado con el mismo argumento de contradicción por capacidad.
