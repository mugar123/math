# Una obstrucción a la aproximación acotada con pocas frecuencias

Mejora de [fuga](fuga.md). Ahora la obstrucción afecta a la propia combinación casi trivaluada, sin necesidad de elevar el aproximante al cuadrado. Usamos el término lineal en signos del defecto cúbico y una estimación de variación del espectro de ese término por las diferencias en cada fila. Es una condición necesaria, sin contradicción incondicional.

## 1. Resultado

Fijemos $1/3<u<v<3/7$. Sea $S$ cualquier conjunto de primos de $(R,P]=(n^u,n^v]$ de masa recíproca $s$ separada de cero. Tomemos clases arbitrarias en $[1,n]$, indicadores $I_p$, grado $d=\sum_{p\in S}I_p$, redundancia $W=\sum_x(d(x)-1)_+$ y
$$
 w=W/n,\qquad D=\frac{P^{3/2}}{\sqrt n(\log n)^{5/2}}.
$$
Las normas físicas usan medida $1/n$ y las frecuencias son las del ciclo de tamaño $n$, con $\widehat g(k)=n^{-1}\sum_{x=1}^n g(x)e(-kx/n)$.

Hay una partición $S=A\sqcup B$ de masas $s_A,s_B=s/2+O(R^{-1/2})$ para la cual
$$
 F=\frac{s}{2}(d_A/s_A-d_B/s_B)
$$
dista en norma dos $O(\sqrt w+R^{-1/2})$ de una función $b$ de valores $0,1,-1$. Para **toda** función compleja $g$ de soporte de Fourier de cardinal $m\ge1$, aun elegida tras ver $F$, se cumple
$$
 \boxed{|\langle F,g\rangle|
 \ll \sqrt w\,\|g\|_\infty+
 \left(n^{-\tau}+\sqrt{D\frac mn\log\frac{en}m}\right)\|g\|_2,}\tag{1}
$$
con $\tau>0$ según $u,v$. Así, si $W=o(n)$ y $\|g\|_\infty\le1$, una correlación de módulo separado de cero necesita
$$
 \boxed{m\gg n^{(3-3v)/2}(\log n)^{3/2}.}\tag{2}
$$
En cambio la propia $F$ tiene energía $1-o(1)$ en proporción en $O(n^{2v+\epsilon})$ frecuencias para todo $\epsilon>0$ fijo por [fuga §4](fuga.md), y $2v<(3-3v)/2$. Para $v$ muy próximo a $1/e$ los dos exponentes son aproximadamente $0.73576$ y $0.94818$. La condición de acotación uniforme es esencial en (2).

## 2. Una familia de funciones por filas

Sea $M=1_{d\le B_0}$ con $B_0=\frac14\sqrt{n/(P\log n)}$. Para cada $p\in S$ ponemos
$$
 G_p(x)=I_p(x)\big((d(x)-1)M(x)-s\big).
$$
Afirmamos que
$$
 \frac1n\sum_p\sum_x G_p(x)^2\ll D,\qquad
 \sup_{\theta\in\mathbb R}
 \left|\sum_{i=1}^{N_p} G_p(x_p+ip)e(i\theta)\right|
 \ll P\log^2 n,\tag{3}
$$
donde $R_p\cap[1,n]$ está numerada como $x_p+ip$, $1\le i\le N_p=n/p+O(1)$.

Para la primera cota basta [momentobanda](../ronda6/momentobanda.md), con un detalle de recorte. En su prueba, para cada franja diádica de extremo superior $P_j$ se conservan grados hasta $B_j=\sqrt{\pi_j\lceil4n/P_j^2\rceil}$, donde $\pi_j$ cuenta todos los primos de la franja. Por el teorema de los números primos $B_j\ge B_0$ uniformemente para $n$ grande, incluso completando la última franja. El grado original se descompone **antes de completar**. Así $Md$ queda mayorado por la suma de las partes bajas, con $\mathbb E_x Md^3\ll D$. Se usa también $\mathbb E_x d=O(1)$, y $D\to\infty$.

Para la segunda cota fijamos $p$ y al principio omitimos $M$. En la fila, cada $q\ne p$ induce una clase de índices módulo $q$. Al centrarla por $1/q$ sus frecuencias no nulas son $k/q$ con coeficientes de módulo $1/q$. Para $Q<q\le 2Q$ hay separación circular $1/(4Q^2)$, por lo que al modular por cualquier $\theta$ las sumas geométricas cuestan en conjunto $O(N_p/Q+Q\log n)$, contando en orden de distancia a cero. La constante residual $-1/p$ cuesta $O(N_p/p)$. Sumamos las franjas y usamos $N_p/R\ll n/R^2<P$.

Los puntos retirados por $M$ cuestan $O(P)$ en la fila. En efecto, dos índices distintos comparten a lo sumo un primo $q$ de la fila ajeno a $p$, por $R^2>N_p$. Si $J$ es el número de puntos retirados y $A'$ la suma de $d-1$ en ellos, Cauchy por etiquetas da $(A')^2/P\le A'+J^2$. Pero $J\le 2A'/B_0$ y $B_0^2/P\to\infty$, luego $A'\ll P$. Esto prueba (3).

## 3. Espectro casi plano de la varianza

Para signos independientes uniformes $\epsilon_p$ escribimos
$$
 f=\sum_p\epsilon_p I_p,\quad
 T=\sum_p\epsilon_p G_p=f((d-1)M-s),\quad
 v_k=\mathbb E_\epsilon|\widehat T(k)|^2=\sum_p|\widehat G_p(k)|^2.
$$
El nombre de defecto cúbico procede de que el término lineal en signos de $f^3-f$ es $3f(d-1)$, por desarrollo directo. Usamos solo esa parte, con el recorte anterior y centrando en cada fila.

Los coeficientes $C_h=\sum_k v_k e(kh/n)$ tienen $C_0\ll D$ y
$$
 \sum_{h=1}^{n-1}|C_h|^2\ll (P^2/n)D\log^4 n\ll n^{-\tau_0}\tag{4}
$$
para algún $\tau_0>0$, pues el exponente es $(7v-3)/2$. Para verlo, extendemos por cero fuera de la fila la sucesión $g_p(i)=G_p(x_p+ip)$ y ponemos $A_p(j)=\sum_i g_p(i)g_p(i+j)$. En $C_h$, para $1\le h<n$, solo contribuyen diferencias ordinarias $h$ y $h-n$. Cada una tiene a lo sumo dos divisores primos de $S$ y para cada uno el desplazamiento de índices está fijado. Se obtiene
$$
 \sum_{h\ne0}|C_h|^2\le\frac4{n^2}\sum_p\sum_{j\ne0}|A_p(j)|^2.
$$
Por Parseval continuo y (3), la suma sobre $j$ es a lo sumo $O(P^2\log^4 n)\sum_i g_p(i)^2$. Esto da (4). En particular
$$
 \sum_k|v_k-C_0/n|^2\ll n^{-1-\tau_0}.\tag{5}
$$
El paso a diferencias de índices se ha hecho en el intervalo ordinario, sin reemplazar una clase módulo $p$ por un subgrupo del ciclo de tamaño $n$.

## 4. Elección de los signos y dualidad

Por Hoeffding en las partes real e imaginaria, para $Z_k=|\widehat T(k)|^2/v_k$ (cero si $v_k=0$) existe una constante absoluta $a>0$ tal que $\mathbb E_\epsilon e^{aZ_k}=O(1)$. Por otro lado, con $b=f1_{d=1}$,
$$
 \mathbb E_\epsilon\|f-b\|_2^2\le 2w,\qquad
 \mathbb E_\epsilon |s_A-s_B|^2\le 1/R,
$$
la segunda desigualdad para $n$ grande por $\sum_{p>R}p^{-2}=o(1/R)$. Aquí $A,B$ son las clases de signo positivo y negativo. Fijamos una elección que cumpla por Markov $\sum_k e^{aZ_k}\ll n$, $\|f-b\|_2^2\ll w$ y $|s_A-s_B|\ll R^{-1/2}$. La diferencia entre $F$ y $f$ vale $O(R^{-1/2})$ en norma dos por $\|d\|_2=O(1)$.

En cualquier conjunto $\Lambda$ de $m$ frecuencias se tiene $\sum_\Lambda Z_k\ll m\log(en/m)$ por Jensen y $\sum_k Z_k^2\ll n$. Por (5) y Cauchy,
$$
 \sum_\Lambda|\widehat T(k)|^2
 \ll D\frac mn\log\frac{en}m+n^{-\tau_0/2}.\tag{6}
$$
En cambio
$$
 \|T+sf\|_1=\|f(d-1)M\|_1\le\|f-b\|_2\|(d-1)_+\|_2\ll\sqrt w.
$$
Así, al probar contra $g$, la parte $T$ se estima por (6) y Parseval, y el resto por la norma suprema de $g$. Puesto que $s$ está separado de cero, esto prueba (1) y (2).

## 5. Frecuencias no necesariamente finitas

Más generalmente, para cualquier $g$ y cualquier conjunto de índices $\Lambda$ de tamaño $m\ge1$, el lado derecho de (1) con el mismo $m$ admite el término adicional
$$
 C\sqrt D\left(\sum_{k\notin\Lambda}|\widehat g(k)|^2\right)^{1/2}.
$$
En efecto $\|T\|_2^2\ll D$ por (6) con $m=n$. En particular, si $w=o(1)$, la función trivaluada $b$ está correlacionada con $F$ en cantidad $s+o(1)$, y para todo $m=o(n^{(3-3v)/2}(\log n)^{3/2})$ la energía de $b$ fuera de cualquier elección de $m$ frecuencias es $\gg 1/D$. El argumento no obliga aún a que esa cantidad sea constante. El contraste con la pequeñez de $\|F-b\|_2$ es compatible con los límites de [redundancia](../ronda6/redundancia.md) y no mejora su exponente.
