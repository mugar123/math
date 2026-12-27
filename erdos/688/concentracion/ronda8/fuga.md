# Casi booleanidad y energía del cuadrado en frecuencias nuevas

En una franja $n^u<p\le n^v$, con $1/3<u<v<1/2$ fijos, sea $S$ cualquier conjunto de primos de masa $s=\sum_{p\in S}1/p$ separada de cero, con clases arbitrarias $R_p$ en $[1,n]$. Ponemos $d=\sum_{p\in S}1_{R_p}$ y $W=\sum_x(d(x)-1)_+$. No suponemos nada en los demás primos.

## 1. Resultado

Hay signos $\epsilon_p=\pm1$ de masa equilibrada $\sum_{p\in S}\epsilon_p/p=o(1)$ para los que, con $f=\sum_p\epsilon_p1_{R_p}$, $Q=f^2-d$ y $b(x)=f(x)1_{d(x)=1}$,
$$
 \boxed{
 \|f-b\|_2^2\ll W/n,\quad \|Q\|_1\ll W/n,\quad
 \|Q\|_2^2\gg1,\quad \sum_{k=0}^{n-1}|\widehat Q(k/n)|^4\ll 1/n.}\tag{1}
$$
Las normas físicas usan medida $1/n$ y $\widehat g(\theta)=n^{-1}\sum_{x=1}^n g(x)e(-\theta x)$. Las constantes pueden depender de los extremos de franja y de la cota inferior de $s$.

Sea $\Omega$ el conjunto de índices $k$ a distancia circular $\le n^{-1+\eta}$ en frecuencia $k/n$ de algún racional $a/p$, $p\in S$, incluso cero, con $0<\eta<1-2v$. Tanto $f$ como $d$ tienen energía $o(1)$ fuera de $\Omega$, donde $|\Omega|=o(n)$. Para toda familia $\Lambda$ de $o(n)$ índices, incluso elegida después de ver $f$, tenemos
$$
 \sum_{k\in\Lambda}|\widehat Q(k/n)|^2\ll\sqrt{|\Lambda|/n}=o(1).
$$
Así el cuadrado $f^2$ tiene energía $\gg1$ fuera de cualquier conjunto de $o(n)$ frecuencias. Esto sigue siendo cierto para los signos encontrados bajo la hipótesis $W=o(n)$, en cuyo caso $f$ se aproxima en norma dos a $b\in\{-1,0,1\}$ y $Q$ tiende a cero en norma uno. Incluso $\|f^2-b^2\|_1\ll W/n$ por el soporte de la diferencia y (1).

La conclusión **no** es un ejemplo de perfiles con $W=o(n)$, cuya existencia es la cuestión abierta. Es un criterio necesario sobre lo que tendría que ocurrir en tales perfiles. En particular, si se logra probar que un polinomio de la forma indicada próximo a trivaluado en norma dos tiene cuadrado concentrado en $o(n)$ frecuencias en norma dos, se deduciría $W\gg n$. No es lícito inferir directamente esa estabilidad de la sola proximidad sin aprovechar más estructura.

## 2. Identidad exacta en el intervalo

Escojamos signos independientes uniformes. Escribamos $I_e=1_{R_p\cap R_q}$ para $e=\{p,q\}$ no ordenado. Tenemos
$$
 Q=2\sum_{e=\{p,q\}}\epsilon_p\epsilon_q I_e,
 \qquad v_k=\mathbb E|\widehat Q(k/n)|^2
 =4\sum_e |\widehat I_e(k/n)|^2.
$$
Para $0\le h<n$ definimos $C_h=\sum_k v_k e(kh/n)$. Solo en esta transformada identificamos $[1,n]$ con el ciclo y obtenemos
$$
 C_h=\frac4n\sum_e\sum_{x=1}^n I_e(x)I_e(x+h\bmod n).
$$
Así
$$
 C_0=2s^2+O(n^{-u}+n^{2v-1}),\qquad
 0\le C_h\ll n^{-2u}\quad(1\le h<n).
$$
La primera fórmula es CRT. En la segunda, si un término no se anula, $pq$ divide uno de los enteros $h,h-n$, ambos no nulos, y cada uno tiene a lo sumo dos divisores primos distintos de $S$. Por tanto hay a lo sumo dos parejas posibles y cada una tiene $O(n^{1-2u})$ aciertos. De hecho se gana en la media usando
$$
 \sum_h C_h=\frac4n\sum_e|R_p\cap R_q|^2
 \ll n\left(\sum_{p\in S}p^{-2}\right)^2\ll n^{1-2u}.
$$
Parseval da
$$
 \boxed{\sum_k|v_k-C_0/n|^2=\frac1n\sum_{h\ne0}C_h^2\ll n^{-4u}=o(1/n).}\tag{2}
$$
Esta identidad explica que casi toda frecuencia del ciclo, en promedio sobre los signos, reciba energía $(2s^2+o(1))/n$ del término cuadrático. No se ha supuesto que $pq$ divida $n$.

## 3. Selección de signos

Para un polinomio multilineal real $U$ de grado $\le d$ en signos independientes se tiene $\|U\|_4^2\le3^d\|U\|_2^2$ en probabilidad. En efecto al descomponer $U=A+\epsilon B$ en el último signo, la media de la cuarta potencia condicionada en los demás es $A^4+6A^2B^2+B^4\le(A^2+3B^2)^2$. Basta aplicar la desigualdad triangular en norma dos y la inducción en el número de signos con grados $d,d-1$. Para polinomios complejos se separan las partes real e imaginaria y se aplica la desigualdad triangular a sus cuadrados. En particular
$$
 \mathbb E\sum_k|\widehat Q(k/n)|^4\le81\sum_k v_k^2\ll1/n.
$$
La variable $Y=\|Q\|_2^2$ tiene esperanza $C_0\gg1$ y segundo momento $O(1)$ por Cauchy en las $n$ frecuencias. Luego $Y\ge C_0/2$ con probabilidad separada de cero por Cauchy sobre ese suceso. Por otro lado
$$
 \mathbb E\|f-b\|_2^2=\frac1n\sum_{d\ge2}d\le 2W/n,\qquad
 \mathbb E\|Q\|_1\le\frac2n\sum_{d\ge2}d\le4W/n.
$$
También $\mathbb E|\sum_p\epsilon_p/p|^2\ll n^{-u}$. Aplicando Markov con constantes grandes a estas tres estimaciones y a la cuarta potencia de los coeficientes queda una elección que satisface todo (1), con desequilibrio $O(n^{-u/2})$.

## 4. Localización lineal y frecuencias reales

Para $d$ y cualquier elección de signos basta usar la expansión exacta de cada clase con frecuencias $a/p$ y coeficientes de módulo $1/p$. Para evitar pérdidas al muestrear en la malla de paso $1/n$, multiplicamos en $[1,n]$ por un corte suave $w(x/n)$ entre cero y uno, apoyado en $(0,1)$, igual a uno a distancia $\ge 2n^{-\eta/2}$ de los extremos y con derivadas de orden $j$ acotadas por $O_j(n^{j\eta/2})$. Por CRT en los bordes,
$$
 \|(1-w)d\|_2^2\ll n^{-\eta/2}+P^2/n=o(1),\qquad P=n^v.
$$
El mismo error controla a $f$. Por diferencias finitas de orden $j$, cada onda cortada contribuye en una frecuencia a distancia $\ge n^{-1+\eta}$ a lo sumo $O_j(n^{-j\eta/2})$ antes de su coeficiente. La suma absoluta de los coeficientes es a lo sumo $P$. Al escoger $j$ suficientemente grande se obtiene la concentración en $\Omega$ y por Cauchy la conclusión sobre $f^2=d+Q$.

La cota de cuarta potencia se puede exigir simultáneamente en frecuencia continua,
$$
 \int_{\mathbb R/\mathbb Z}|\widehat Q(\theta)|^4\,d\theta\ll n^{-2}.\tag{3}
$$
En efecto, la fórmula de §2 se repite en cualquier malla $(k+t)/n$, $0\le t<1$, modulando $I_e(x)$ por $e(-tx/n)$. El coeficiente cero sigue siendo $C_0$ y el módulo de cada coeficiente desplazado está mayorado por $C_h$, sin dependencia en $t$. Integrar la estimación de esperanza de §3 y añadir una condición a Markov prueba (3). También se puede elegir la malla del ciclo de tamaño $2n$ por las dos traslaciones $0,1/2$. Entonces la suma de cuadrados de las autocorrelaciones no cíclicas de $Q$ normalizadas por $1/n$ es $O(1)$ por Parseval sin vuelta en las diferencias.

## 5. Qué faltaría para FKN

Si $W=o(n)$, los subconjuntos $A,B$ de signos positivo y negativo tienen masas $s_A,s_B=s/2+o(1)$. La combinación $d_A/s_A-d_B/s_B$ difiere de $2f/s$ en norma dos por $o(1)$, usando $\|d\|_2=O(1)$. No se afirma que sus cuadrados difieran en norma dos. Precisamente ese paso requiere control de las colas. En (1), $Q$ está soportado donde $d\ge2$, un conjunto de tamaño $\le W$, y tiene media absoluta pequeña, pese a la energía fija de su espectro. La mera proyección de su espectro a las inmediaciones de las frecuencias originales pierde casi toda la energía. El obstáculo para pasar de una identidad en norma uno a otra en norma dos queda cuantificado sin asumir que las coordenadas de residuos sean independientes.

## 6. Normalización exacta mediante signos por parejas

Se puede asegurar que el propio cuadrado de la función normalizada
$$
 F=\frac{s}{2}\left(\frac{d_A}{s_A}-\frac{d_B}{s_B}\right)
$$
tenga energía $\gg1$ fuera de cualquier conjunto de $o(n)$ frecuencias. Para ello modificamos la ley de signos. Emparejamos primos consecutivos en el orden creciente de $S$, dejando el último solo si hace falta. En cada pareja elegimos un signo independiente para el primero y ponemos el opuesto en el segundo. El último solitario recibe un signo independiente. Determinísticamente
$$
 |s_A-s_B|\le n^{-u}
$$
por suma alternada de los recíprocos decrecientes. En esta versión el término que cumple la cota de cuarta potencia es
$$
 Q'=f^2-d+2\sum_{e\text{ emparejada}} I_e.
$$
La corrección tiene norma dos $o(1)$ porque la suma de las masas de los $I_e$ emparejados es $O(n^{-u}+n^{v-1})$ y dos parejas diferentes se cortan en a lo sumo un punto, con coste acumulado $O(n^{2v-1})$.

En $Q'$ el coeficiente de cada producto de signos de dos grupos distintos es una suma con signos de hasta cuatro términos $2I_e$. Por Cauchy, en cada frecuencia la esperanza del cuadrado del módulo del coeficiente de Fourier está acotada por $4v_k$ de §2. Por otra parte $\mathbb E\|Q'\|_2^2=C_0+o(1)$, pues los productos cruzados de dos términos distintos del mismo coeficiente requieren tres o cuatro primos en un punto y cuestan en conjunto $O(n^{2v-1})$. Así la selección de §3 sigue funcionando para $Q'$. Las cotas superiores de §3 para $\|f-b\|_2^2$ y $\|Q\|_1$ siguen válidas por $\mathbb E f(x)^2\le d(x)$. En la selección exigimos además
$$
 \|fd\|_2^2\ll n^{3v-1}
$$
por Markov, dado que la esperanza es a lo sumo $\mathbb E_x d^3\ll n^{3v-1}$ por unicidad de la intersección de tres primos y las cotas CRT para órdenes menores.

Ahora $F=f+O(n^{-u}d)$ punto a punto y
$$
 \|F^2-f^2\|_2
 \ll n^{-u+(3v-1)/2}+n^{-2u+(4v-1)/2}=o(1),
$$
usando $d\le n^v$ para acotar $\|d^2\|_2$. Ambos exponentes son negativos para $u>1/3,v<1/2$. Por consiguiente $F^2=d+Q'+o_{L^2}(1)$, con $Q'$ de energía separada de cero y proyección $o(1)$ en cualquier conjunto de $o(n)$ frecuencias. Esta construcción sí permite transferir la conclusión al cuadrado con normalización exacta. Para $W=o(n)$ se mantiene además $\|F-b\|_2=o(1)$.
