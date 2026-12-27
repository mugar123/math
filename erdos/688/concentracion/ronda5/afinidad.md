# Incompatibilidad de candidatos por transformaciones afines

Prueba escrita, ronda 5. Se mantiene la notación de [listas](../ronda3/listas.md). En una sucesión de cortes $c_n\to1/e$ supongamos cubierto $[1,n]$ salvo $o(n)$ posiciones. Sean $P$ los primos admisibles hasta $\sqrt n$, $\sigma=\sum_{p\in P}1/p\to s=1-\log 2$ y $a_p$ los residuos elegidos. Para $T\subset P$ escribimos
$$t=\sum_{p\in T}1/p,\quad d_T(m)=\sum_{p\in T}1_{m\equiv a_p\pmod p},\quad
U_T=1_{d_T>0},\quad g_T=d_T-U_T,\quad f=g_P/\sigma.$$
Sea $S\subset P$ cualquier semilla de masa $s_S$ separada de cero. Para $p\notin S$ ponemos
$$H_p(b)=\frac p{n s_S}\sum_{m\equiv b\ (p),\ 1\le m\le n}g_S(m).$$
Por el resto chino $0\le H_p(b)\le1+o(1)$ uniformemente, y $H_p(a_p)=1+o(1)$ fuera de primos de masa $o(1)$, por listas §4.

## 1. Desplazamientos

Para $0<|h|=o(n)$, entero común elegido incluso a posteriori, existe un número $C_h\in[0,0.7594]$ tal que
$$\boxed{\sum_{p\in P\setminus S}\frac{|H_p(a_p+h)-C_h|}{p}=o(1).} \tag{1}$$
En particular, en cualquier número fijo de desplazamientos de ese tamaño, la puntuación máxima simultánea de las clases desplazadas está por debajo de $0.760$ fuera de un conjunto de masa $o(1)$. El resultado no exige que los desplazamientos sean constantes independientes de $n$. Una versión conjunta es
$$\sum_{h\in J} C_h\le \frac{\log 2}{1-\log 2}+o(1)\tag{2}$$
para cualquier número fijo de desplazamientos distintos no nulos, incluidos ambos signos cuando proceda.

**Prueba.** Las medias y normas se toman en el intervalo con peso $1/n$. Tenemos
$$\mathbb E f=o(1),\qquad \|f\|_2^2=1+o(1),\qquad
\|g_T-t f\|_2=o(1)\tag{3}$$
uniformemente para todo $T$, por listas §6. En cualquier subintervalo de longitud $o(n)$ el segundo momento de $f$ aporta $o(1)$, pues $g_P^2\le d_P(d_P-1)$ y hay solo $o(n)$ pares de primos para el redondeo del resto chino. Usamos desplazamientos cíclicos módulo $n$ y escribimos $C_h=\mathbb E f(m) f(m+h)$, que es no negativo. Hasta demostrar el límite numérico de (1) permitimos un $o(1)$ en su extremo superior.

Para $T\subset P\setminus S$ arbitrario,
$$\sum_{p\in T}\frac{H_p(a_p+h)}p
=\mathbb E f(m+h)d_T(m)+o(1)=t C_h+o(1).$$
En la primera igualdad se corta la parte que da vuelta al intervalo, despreciable por Cauchy, la cota anterior y $\|d_T\|_2=O(1)$. Se usa (3) para la semilla. En la segunda se usa (3) para $T$ y que $0\le U_T\le1$. Escoger $T$ por signo del error demuestra la aproximación en (1).

Para cualquier $h\not\equiv0$ módulo $n$ tenemos
$$\mathbb E\,U_P(m)U_P(m+h)=\sigma^2(1-C_h)+o(1).\tag{4}$$
En efecto, al expandir $d_P=U_P+\sigma f$ los productos que contienen un solo $f$ cuestan $o(1)$ por (3). Los términos con dos primos distintos dan $\sigma^2+o(1)$ por el resto chino en los dos intervalos correspondientes a sumar $h$ o $h-n$, con $1\le h<n$. Los diagonales solo proceden de primos que dividan $h$ o $h-n$, a lo sumo dos por entero.

Probamos (2) incluso para $J$ arbitrario de tamaño acotado en el ciclo sin el cero. Para toda probabilidad $\nu$ en el ciclo con soporte de tamaño acotado, por la varianza no negativa de $\sum_b\nu(b)U_P(m+b)$ y (4),
$$\sum_{h\ne0} C_h\sum_b\nu(b)\nu(b+h)
\le (1/\sigma-1)\sum_b\nu(b)^2+o(1). \tag{5}$$
Sea $B_j=\{\sum_{h\in J}i_h h: |i_h|\le j\}$. Algún $0\le j<R$ cumple $|B_{j+1}|\le (2R+1)^{|J|/R}|B_j|$ por producto telescópico. Para $\nu$ uniforme sobre $B_j$ cada cociente
$$\frac{\sum_b\nu(b)\nu(b+h)}{\sum_b\nu(b)^2}
=\frac{|B_j\cap(B_j+h)|}{|B_j|}\ge 2-(2R+1)^{|J|/R}.$$
Usamos (5), la no negatividad de $C_h$ y el tamaño acotado de $B_j$. Tomando primero límite superior en $n$, luego $R\to\infty$, resulta (2).

La no negatividad de $f$ da un argumento adicional. Si $\lambda=\cos(2\pi/5)$, para toda sucesión finita $a_i\ge0$ se cumple
$$\sum_i a_i a_{i+1}\le\lambda\sum_i a_i^2+
\frac{1-\lambda}{5}\left(\sum_i a_i\right)^2.$$
Por homogeneidad normalizamos la suma a uno y maximizamos la diferencia de los dos primeros términos en el simplex. No puede haber una racha de longitud $l\ge5$ de coordenadas positivas en un máximo. La perturbación por $\pm\epsilon\sin(2\pi j/(l+1))$ en sus índices $1\le j\le l$ conserva la suma y, en promedio sobre los signos, mejora estrictamente el objetivo. En efecto el vector seno tiene cociente de Rayleigh $\cos(2\pi/(l+1))>\lambda$ para la forma $\sum_i a_i a_{i+1}$ en la racha. Cada racha restante se completa con ceros hasta longitud cinco. Su suma de productos adyacentes es la cíclica y el operador de promedio de los dos vecinos en el ciclo de cinco tiene autovalores no constantes $\le\lambda$. Separar las constantes da la desigualdad por racha, y la suma de cuadrados de masas de rachas no supera el cuadrado de la masa total.

Aplicamos la desigualdad con $a_j=f(m+jh)$ en el ciclo, $1\le j\le R$ para $R$ fijo, y promediamos en $m$. Si $0<|h|=o(n)$ los desplazamientos $\pm h,\ldots,\pm(R-1)h$ son distintos y no nulos para $n$ suficientemente grande. Por (2),
$$\mathbb E\left(\sum_{j=1}^R f(m+jh)\right)^2\le R/s+o(1).$$
Resulta, haciendo tender primero $n$ y luego $R$ a infinito,
$$\limsup C_h\le \lambda+\frac{1-\lambda}{5s}=0.75938470\ldots<0.7594.$$
Esto concluye (1).

## 2. Dilataciones racionales y mapas afines

Fijemos enteros coprimos $A\ne0$, $B>0$, y permitamos $D=D_n$ entero. Escribamos $T(x)=(Ax+D)/B$. Suponemos que $T^0,T^1,T^2,T^3$ son distintos, y que en algún intervalo real $I\subset[1,n]$ de longitud $\ge\theta n$, con $\theta>0$ fija, las cuatro imágenes están en $[1,n]$. Esto incluye, por ejemplo, $T(x)=2x$, $T(x)=x/2$ y $T(x)=3x/2$ tomando $\theta$ suficientemente pequeña. Por reducción módulo $p$ definimos $b_p=T(a_p)$. Entonces
$$\boxed{\sum_{p\in P\setminus S:\ H_p(b_p)\ge 1-\theta/(9B^3)}\frac1p=o(1).} \tag{6}$$
En particular una lista finita de tales imágenes afines tampoco puede producir clases de puntuación casi máxima en masa positiva. La hipótesis de cuatro iteraciones excluye la reflexión, para la que el argumento no da esta conclusión.

**Prueba.** La condición $T^3(x)\in\mathbb Z$ sobre $x\in I\cap\mathbb Z$ impone una clase módulo $B^3$ y asegura también la integralidad de $T(x)$ y $T^2(x)$ por coprimalidad. Enumeramos los $M$ valores de $x$ en orden creciente y llamamos $x_i=T^i(x)$ para $0\le i\le3$. Cada $x_i$ describe una progresión de paso en módulo $|A|^iB^{3-i}$, de longitud $M\ge(\theta/B^3)n-O(1)$. Todas las medias en lo que sigue se toman en el parámetro de estas progresiones. En ellas sigue valiendo (3), pues el primer momento de $f$ y todos los errores cuadráticos se pueden multiplicar por $n/M=O(1)$, y la norma cuadrática de $f$ se calcula por el resto chino y la identidad $g_P^2=d_P(d_P-1)-g_P$. Se tiene también $\mathbb E U_P(x_i)=\sigma+o(1)$.

Para $i\ne j$ se cumple
$$\mathbb E\,U_P(x_i)U_P(x_j)=\sigma^2(1-C_{ij})+o(1),\qquad C_{ij}=\mathbb E f(x_i)f(x_j). \tag{7}$$
La prueba es como en (4) salvo en el control de diagonales. Si un mismo primo acierta en $x_i,x_j$ se tiene $T^{|i-j|}(a_p)=a_p$ módulo $p$. Es una ecuación lineal $F(a_p)=0$ módulo $p$, no idéntica en $\mathbb Z$, con coeficientes $O(n)$ y término lineal acotado, porque $D=O(n)$. Fuera de una posible raíz entera, $|F(m)|=O(n)$ para $m\in[1,n]$, y admite a lo sumo dos divisores primos de $P$. Por ello la familia de primos con $F(a_p)=0$ módulo $p$ tiene masa $o(1)$. En efecto, el número total de pares ordenados de aciertos de esa familia es a lo sumo $2W+|P|^2=o(n)$, con $W$ la redundancia global, y por el resto chino vale $n$ veces el cuadrado de su masa salvo $o(n)$. Esto trata también el caso de $F$ constante no nulo.

Sea $Q$ el conjunto de (6), de masa $t$. Supongamos por contradicción que $t$ está separado de cero en una subsucesión. Escribamos $\delta=\theta/(9B^3)$. En toda la clase $b_p$ la suma de $U_S=d_S-g_S$ es a lo sumo $(\delta s_S+o(1))n/p$ por la puntuación y el resto chino, uniformemente en $p\in Q$. En la progresión de $x_{i+1}$ el acierto en $b_p$ equivale exactamente al de $x_i$ en $a_p$. Así, para $i=0,1,2$,
$$\mathbb E\,U_S(x_{i+1})d_Q(x_i)\le(\delta s_S+o(1))(n/M)t.$$
Pero $\mathbb E d_S(x_{i+1})d_Q(x_i)=s_S t+o(1)$ por el resto chino ya que $S,Q$ son disjuntos. Al restar, aplicar (3) y usar la media despreciable de $f$ obtenemos
$$s_S t C_{i,i+1}\ge (1-\delta n/M)s_S t+o(1),\qquad C_{i,i+1}\ge 1-1/9+o(1).$$
Por la desigualdad triangular entre los vectores $f(x_i)$ resulta $1-C_{ij}\le(j-i)^2/9+o(1)$. Sumando (7) y usando que para $r$ entero no negativo se tiene $\binom r2\ge r-1$, obtenemos
$$4s-1\le \liminf_n\mathbb E\sum_{0\le i<j\le3} U_P(x_i)U_P(x_j)
\le (20/9)s^2.$$
Es imposible pues $4s-1>0.227$ y $(20/9)s^2<0.210$. Esto demuestra (6).

**Alcance.** Estos criterios no exigen que los residuos elegidos procedan de una familia de centros. Excluyen alternativas relacionadas con dichos residuos, pero todavía admiten que la única clase de puntuación casi máxima en cada primo sea la elegida. No dan por sí mismos una mejora de $1/e$.
