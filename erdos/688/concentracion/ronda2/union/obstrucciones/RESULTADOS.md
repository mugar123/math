# Obstrucciones locales para las uniones de clases de primos

**Agente Codex de concentración.** Resultados escritos, sin formalización en Lean. No encontré una construcción asintótica que refute LocalUnion ni OneEighth. Las obstrucciones siguientes se aplican a cualquier familia de clases que incluya todos los primos de la franja, porque solo usan una parte de ellos. El argumento de Fourier incorpora errores en la descripción de la unión.

## 1. Resumen para las dos franjas

En $[1,L]$ sea $V$ la unión de las clases elegidas. Utilizamos los primos $Q<q\le 2Q$ y escribimos $K=L/Q$. Se supone $L^{9/16}\le Q$ y $K\to\infty$.

- **LocalUnion.** Tomamos $Q=p$. Si fallara para una sucesión, se tendría $|V|/L\le0.221\log(16/9)+o(1)<0.1272$. Además $\log p/\log L\le1-\eta$ para alguna constante $\eta>0$. En efecto, por Mertens para primos $F(L,p)/L\le\log(\log L/\log p)+o(1)$ y una violación requiere $0.221F(L,p)/L>10^{-6}$. En particular $2p\le L$ para $L$ grande y $K\ge L^\eta$. Si $p=L^{9/16+o(1)}$, entonces $K=L^{7/16+o(1)}$.
- **OneEighth en FixedUnion.lean.** Tomamos $Q=L^{3/4}$. Para todo $L$ suficientemente grande se tiene $2Q\le L^{0.99}$, de modo que se usan solo primos del tramo pedido. Una violación exige $|V|<L/8$. Aquí $K=L^{1/4}$.

Para cualquier conjunto $A\subset[1,L]$ de densidad a lo sumo $1-\delta$, con $\delta>0$ fija, se cumple

$$\boxed{\sqrt{|V\setminus A|}+(1+\|1_A\|_{\mathcal A})\log Q\gg\delta^2 K.} \tag{1}$$

La norma mide el coste de escribir el indicador en el intervalo como una combinación de exponenciales. Las frecuencias pueden ser reales. Basta usar cualquier expansión explícita. Si se usa la transformada discreta normalizada en $\mathbb Z/L\mathbb Z$, también vale la suma de valores absolutos de sus coeficientes.

Consecuencias en el caso fijo, con $Q=L^{3/4}$. En las tres primeras viñetas mantenemos $|A|\le(1-\delta)L$ para una constante fija $\delta>0$.

* Un conjunto de densidad separada de uno que contiene toda la unión tiene norma $\gg_\delta L^{1/4}/\log L$.
* Si la norma es $o(L^{1/4}/\log L)$, entonces **quedan fuera al menos $\gg_\delta L^{1/2}$ puntos distintos de la unión**, aunque los errores se elijan después de ver las clases. La sección 3.1 mejora esta cota a $\gg_\delta L^{0.69772}/(\log L)^{0.59696}$ usando resultados de combinatoria aditiva.
* En particular esto vale para cualquier patrón periódico de periodo $o(L^{1/2}/\log^2 L)$ y para una unión disjunta de $o(L^{1/4}/\log^2 L)$ progresiones de cualesquiera pasos. Sin errores se descartan incluso periodos $o(L^{1/2}/\log L)$ por la sección 4.
* Una regla que solo lea las valuaciones de cada posición en todos los primos hasta $L^{1/9}$, incluso junto con el resto módulo un entero de hasta $L^{1/1200}$, necesita ocupar al menos $(0.1296+o(1))L$ posiciones si incluye la unión. Este resultado de la sección 5 no requiere norma pequeña.

Para LocalUnion se reemplaza $L^{1/4}$ por $L/p$ y $L^{1/2}$ por $(L/p)^2$ en las tres primeras consecuencias, y $L^{1/9}, L^{1/1200}$ por $(L/p)^{4/9},(L/p)^{1/300}$ en la última. En el corte inferior los exponentes respectivos son $7/16$, $7/8$, $7/36$ y $7/4800$, salvo $o(1)$.

## 2. Discrepancia uniforme de Fourier

Sea $I$ cualquier subintervalo de $[1,L]$ de longitud entera $X\ge2$. Escribimos

$$\mathcal P=\{q\text{ primo}:Q<q\le2Q\},\quad P=|\mathcal P|,\quad
g(m)=\sum_{q\in\mathcal P}1_{m\equiv b_q\ (q)},\qquad
\lambda=\sum_{q\in\mathcal P}1/q.$$

Por el teorema de los números primos, $P\asymp Q/\log Q$, y en particular $\lambda\asymp 1/\log Q$. Ponemos $e(t)=\exp(2\pi i t)$ y $H=\lfloor (X+1)/2\rfloor$. Tras trasladar el inicio de $I$ a 1, definimos la ventana triangular

$$w=H^{-1}1_{[1,H]}*1_{[0,H-1]}.$$

La convolución es en $\mathbb Z$. La función vale entre cero y uno, está soportada en $I$ y tiene suma $H$. La transformada no normalizada cumple

$$\left|\widehat w(\theta)\right|
=\frac1H\left|\sum_{j=0}^{H-1}e(j\theta)\right|^2
\le\min\left(H,\frac1{4H\|\theta\|^2}\right),$$

donde $\|\theta\|$ es la distancia al entero más próximo. Por ortogonalidad aditiva,

$$\sum_{m\in I} w(m)(g(m)-\lambda)e(m\theta)
=\sum_{q\in\mathcal P}\frac1q\sum_{a=1}^{q-1}e(-ab_q/q)\widehat w(\theta+a/q).$$

Se usa el signo positivo en la transformada. Todas las fracciones $a/q$ son distintas y, módulo uno, están separadas por al menos $1/(4Q^2)$. En cada corona $j/H\le\|\theta+a/q\|<(j+1)/H$ hay a lo sumo $2+8Q^2/H$ fracciones. Como $\sum_{j\ge1}j^{-2}<2$,

$$\sup_{\theta\in\mathbb R}
\left|\sum_{m\in I} w(m)(g(m)-\lambda)e(m\theta)\right|
\le\frac{3H+12Q^2}{Q}\le15Q. \tag{2}$$

La última cota usa $H\le L\le Q^2$. No depende de los residuos ni de dónde esté el bloque.

## 3. Estabilidad ante excepciones y complejidad aditiva

Para $f$ definida en $I$ usamos

$$\|f\|_{\mathcal A(I)}=\inf\left\{\sum_j|c_j|: f(m)=\sum_j c_j e(\theta_jm)\ \text{en }I,\ \text{suma finita}\right\}.$$

Esta cantidad es subaditiva y submultiplicativa, por suma y producto de expansiones. Sea $B\subset I$ con $b=|B|$. La ventana triangular tiene a lo sumo un cero en $I$, dos unos divididos por $H$, dos doses divididos por $H$, y así sucesivamente. Por ello

$$\sum_{m\in B}w(m)\ge\frac{(b-1)_+^2}{4H}\ge\frac{(b-1)_+^2}{4X}.$$

Como cada par de primos de $\mathcal P$ coincide en a lo sumo una posición, por $Q^2>L$,

$$\sum_{m\in I}g(m)^2\le X\lambda+P+P(P-1)=X\lambda+P^2.$$

Aplicando (2) a $1_B$ y Cauchy a los puntos donde $g(m)>0$ obtenemos la versión finita

$$\boxed{\frac{\lambda (b-1)_+^2}{4X}\le
15Q\|1_B\|_{\mathcal A(I)}+
\sqrt{(X\lambda+P^2)\,|B\cap V|}.} \tag{3}$$

Como $L\le Q^{16/9}$, se tiene $X\lambda=o(P^2)$. Con $B=I\setminus A$ y $b\ge\delta X$ se deduce (1) para $X=L$ y también la versión por bloques con $X/Q$ en vez de $K$. Si solo interesa la masa de incidencias erróneas, se puede sustituir la raíz de la derecha por $\sum_{m\in B}g(m)$.

**Patrones periódicos.** Si $A$ en $I$ está descrito por cualquier subconjunto de $\mathbb Z/M\mathbb Z$, su indicador tiene norma a lo sumo $\sqrt M$ por la transformada normalizada de longitud $M$, Parseval y Cauchy. No hace falta que $M$ divida $X$. La conclusión se aplica también con traslaciones y multiplicaciones de los residuos por constantes.

**Progresiones y condiciones de Bohr racionales.** Un intervalo de enteros en un ciclo de longitud $L$ tiene norma $O(\log(2L))$ por la suma geométrica. Una clase de congruencia tiene norma a lo sumo uno. Así, una progresión finita de paso arbitrario dentro de $[1,L]$ tiene norma $O(\log(2L))$ al multiplicar ambos indicadores. Se suman los costes para progresiones disjuntas. Una condición $am\bmod M\in J$, con $J$ intervalo del ciclo, cuesta $O(\log(2M))$, porque la composición con una multiplicación conserva una expansión de ese coste. Cualquier combinación booleana fija de tales condiciones con módulos de tamaño polinómico tiene coste polilogarítmico, por lo que satisface la alternativa de muchos errores siempre que su densidad esté separada de uno.

**Versión por bloques.** Si $[1,L]$ se divide en bloques de longitudes entre $X$ y $2X$, donde $X/Q\to\infty$, y la norma en cada bloque es uniformemente $o(X/(Q\log Q))$, cualquier modelo que omita una fracción fija del intervalo deja fuera $\gg_\delta LX/Q^2$ posiciones de $V$. En efecto, se aplica (3) a los $\gg_\delta L/X$ bloques donde la fracción omitida es al menos $\delta/2$. Se permiten módulos y reglas completamente diferentes en cada bloque.

### 3.1. Mejora de los errores mediante progresiones largas

Cuando $Q=L^{3/4}$, el exponente $1/2$ para las excepciones admite una mejora con el teorema de Szemerédi y las proyecciones aritméticas de Katz y Tao. Fijada $\delta>0$, si $|A|\le (1-\delta)L$ y $\|1_A\|_{\mathcal A}=o(K/\log Q)$, entonces, con $\beta=0.59696$,

$$|V\setminus A|\gg_\delta\frac LQ\left(\frac Q{\log Q}\right)^\beta.
\tag{3a}$$

En particular, en OneEighth el miembro derecho tiene orden $L^{0.69772}/(\log L)^{0.59696}$. En LocalUnion vale la misma fórmula y se toma la mejor de (1) y (3a).

En efecto, sea $E=V\setminus A$. La versión de (3) con $\sum_{m\in E}g(m)$ en lugar de la raíz da $\sum_{m\in E}g(m)\ge c_\delta P L/Q$ para alguna constante $c_\delta>0$. Usamos el siguiente hecho aritmético. Para este $\beta$ hay una longitud fija $k_0$ tal que, si un conjunto finito de enteros contiene progresiones de longitud $k_0$ con $J$ diferencias positivas distintas, tiene cardinal $\gg J^\beta$. Es la versión de [Katz y Tao, definición 3.1 y teorema 4.1](https://arxiv.org/abs/math/0102135) para pendientes racionales, detallada en la sección 2 del informe del proyecto en `concentracion/ronda2/RESULTADOS.md`. El valor $\beta$ es estrictamente inferior al recíproco de la raíz de $x^3-4x+2=0$ en $(1,2)$.

Tomamos un entero fijo $C$ suficientemente grande en función de $c_\delta$ y $k_0$, y bloques consecutivos de longitud $X=\lfloor C Q\rfloor$. Cada progresión de paso primo considerada tiene en un bloque completo de $C/2-O(1)$ a $C+1$ posiciones. El resto final aporta $O(PC)=o(P L/Q)$. Descartamos las parejas bloque-primo en las que $E$ tiene densidad inferior a $c_\delta/4$ dentro de la progresión. Perderemos a lo sumo $(c_\delta/4)P(L/Q+1)$ incidencias. Por tanto hay $\gg_\delta P L/(C Q)$ parejas buenas. Como en un bloque hay a lo sumo $P$ parejas, hay $\gg_\delta L/(C Q)$ bloques con $\gg_\delta P$ parejas buenas cada uno.

Por Szemerédi, para $C$ suficientemente grande una pareja buena proporciona dentro de $E$ una progresión de longitud $k_0$ y diferencia positiva múltiplo de $q$. Dos primos diferentes no pueden dar la misma diferencia en ese bloque, pues $Q^2>X$ para $Q$ suficientemente grande. Se aplica el hecho aritmético en cada bloque y se suman los bloques disjuntos. Queda (3a).

## 4. Ocupación de residuos sin errores

La siguiente variante gana un factor logarítmico en el periodo permitido. Sea $I$ de longitud $X$, $k=\lfloor X/(4Q)\rfloor\ge1$ y $1\le M\le k^2$. Sea $\delta$ la fracción de clases módulo $M$ que no toca $V\cap I$. Entonces

$$\frac{\delta}{1-\delta}\ll \frac{M\log Q}{k^2}. \tag{4}$$

Tomamos sobre $\mathbb Z/M\mathbb Z$ el indicador de las clases ausentes menos su media $\delta$, y llamamos $f$ a esa función. Cada progresión elegida de paso $q\in\mathcal P$ contiene en $I$ al menos $2k$ elementos consecutivos de su clase. Si $M<k$, un solo $q$ cubre todos los residuos, pues $M<k<Q<q$. Para $M\ge k$, si $q\nmid M$, los primeros $k$ inicios son distintos módulo $M$. En cada uno, $\sum_{j<k} f(a+jq)=-k\delta$. Descartamos los $O(1)$ primos que dividen $M$. Por Parseval,

$$\begin{aligned}
(P-O(1))k^3\delta^2
&\le\sum_{q\in\mathcal P}\sum_{a\bmod M}\left|\sum_{j<k}f(a+jq)\right|^2\\
&=M\sum_{h=1}^{M-1}|\widehat f(h)|^2\sum_{q\in\mathcal P}|D_k(hq/M)|^2,
\qquad D_k(t)=\sum_{j<k}e(jt).
\end{aligned}$$

Aquí hay que controlar las frecuencias próximas a cero. Para ello, en la desigualdad anterior **sustituimos** el sumatorio interior sobre $j$ por su versión de pesos triangulares de longitud $2s-1$, con $s=\lfloor(k+1)/2\rfloor$. La suma de los pesos es $s\ge k/2$, así que la cota inferior solo pierde un factor cuatro. En la derecha se sustituye $|D_k|^2$ por $|D_s|^4/s^2$.

Para $0<h<M$ usamos aproximación de Dirichlet a $h/M$ por una fracción reducida $a/r$ con $r\le\lceil4Q\rceil$ y error a lo sumo $1/(4Qr)$. Si $r>1$ y $r\nmid q$, entonces $\|hq/M\|\ge\|aq/r\|/2$. Cada clase módulo $r$ aparece a lo sumo $1+Q/r$ veces. El único primo posible divisible por $r$ aporta como máximo $s^2$. Por la suma geométrica,

$$\sum_q |D_s(hq/M)|^4/s^2
\le s^2+2(1+Q/r)\sum_{i=1}^{\lfloor r/2\rfloor}\min(s^2,r^2/i^2)
\ll Qs.$$

Se usa $\sum_i\min(s^2,r^2/i^2)\ll rs$ y $s\le Q$. Si $r=1$, entonces $1/M\le\|h/M\|\le1/(4Q)$, de modo que $\|hq/M\|\ge Q/M$ para todos los $q$ considerados. En este caso basta

$$\sum_q |D_s(hq/M)|^4/s^2\ll Q(M/Q)^4/s^2\ll Qs,$$

porque $M\le k^2$, $s\asymp k$ y $k^5\le Q^4$ por $L\le Q^{16/9}$. La identidad de Parseval $\sum_h|\widehat f(h)|^2=\delta(1-\delta)$ para coeficientes normalizados termina (4).

En particular una compresión por residuos que intente contener simultáneamente todos los pasos en una fracción fija del módulo debe usar $M\gg K^2/\log Q$. La ocupación de los residuos por sí sola no implica una fracción lineal de puntos en $[1,L]$.

## 5. Una obstrucción multiplicativa

La [variante elemental](multiplicativa_elemental.md) evita las referencias a Iwaniec y Buchstab y admite errores en el modelo, para valuaciones hasta $K^{1/40}$ y módulo adicional $M\le K^{1/10}$.

Supongamos $K\ge L^\eta$ para alguna constante $\eta>0$. Como se explicó en la sección 1, este es el régimen relevante si se viola cualquiera de las dos hipótesis. Fijemos un entero $a$ con $|a|\le C L$ para $C$ fijo. Sea $U_y(t)=\prod_{\ell\le y}\ell^{v_\ell(t)}$ la parte de $t>0$ soportada en los primos de hasta $y$, y pongamos

$$y=K^{4/9},\qquad M\le K^{1/300}.$$

Una regla de inclusión puede depender **arbitrariamente** de la pareja

$$(m\bmod M,\ U_y(|m-a|)),$$

con una decisión separada para $m=a$. Si el conjunto $A$ que resulta contiene la unión $V$, necesariamente

$$|A|\ge (0.1296+o(1))L. \tag{5}$$

Se puede añadir el signo de $m-a$ si se exige que las dos partes no vacías del intervalo tengan longitud al menos una fracción fija de $L$. En lo que sigue basta la regla sin signo.

### 5.1. Realización de las etiquetas en cada progresión

Sea $m_0\in[1,L]$, $m_0\ne a$, con $u=U_y(|m_0-a|)\le y^{6/25}$. Fijamos cualquier $q\in\mathcal P$. Buscamos $m=a+uv$ en $[1,L]$, con $v$ entero de cualquier signo. Imponemos

$$v\equiv(m_0-a)/u\pmod M,\qquad
v\equiv (b_q-a)u^{-1}\pmod q.$$

Las congruencias son compatibles porque $q>\max(y,M)$ y $q\nmid u$. En el intervalo permitido para $v$ forman una clase de paso $Mq$ con $\gg K/(Mu)$ términos consecutivos. Si $\ell\mid M$ y $\ell\le y$ es primo, ninguno de los términos es divisible por $\ell$. Para los demás primos $\ell\le y$ se excluye una clase por primo en el índice de la progresión de $v$. Por el teorema chino del resto, eso equivale a pedir que el índice, trasladado por un entero común, sea coprimo con el producto de esos primos.

La cota de Iwaniec para la función de Jacobsthal es $j(N)\ll(\log N)^2$. El producto de los primos hasta $y$ tiene logaritmo $O(y)$. Por consiguiente, basta un intervalo de índices de longitud $\gg y^2$ con constante adecuada. Aquí se tiene

$$\frac{K}{Mu y^2}\ge K^{1-1/300-(4/9)(2+6/25)}=K^{1/900}\to\infty.$$

Existe por tanto un $v$ coprimo con todos los primos hasta $y$. En particular es no nulo para $y\ge2$. El punto $m=a+uv$ es de la clase de $q$, tiene el mismo resto módulo $M$ que $m_0$ y su parte lisa es precisamente $u$. Esto obliga a que $m_0\in A$. De hecho se ha probado la realización de cada etiqueta en cada progresión del tramo.

### 5.2. Densidad global de las etiquetas forzadas

Usamos la función de Buchstab $\omega(s)$, definida por $\omega(s)=1/s$ en $[1,2]$ y $(s\omega(s))'=\omega(s-1)$ para $s>2$. El teorema de Buchstab da para los enteros $v$ positivos sin factores primos $\le y$

$$\Phi(N,y)=(\omega(s)+o(1))\,N/\log y,\qquad s=\log N/\log y,$$

uniformemente si $s$ queda en un compacto de $(1,\infty)$. Para obtener esta versión a partir de la fórmula de parámetro fijo se usa la monotonía de $(\log N)\Phi(N,N^{1/s})/N$ en $s$ y la continuidad del límite $s\omega(s)$, mediante una malla finita de puntos. El cambio entre excluir primos $<y$ o $\le y$ cuesta a lo sumo $N/y$.

Una cota elemental suficiente es $\omega(s)\ge0.54$ para $s\ge3$. En $[2,3]$ se tiene $(1+\log(s-1))/s\ge1/2$. En $[3,4]$ resulta $s\omega(s)\ge1+\log2+(s-3)/2\ge0.54s$. Para los intervalos siguientes la ecuación diferencial propaga la desigualdad por inducción.

En el caso $a=0$, por cada entero $1\le u\le y^{6/25}$ contamos $m=uv$ con $v$ libre de primos de hasta $y$. Todos los $u$ del rango son $y$-lisos y los conjuntos son disjuntos. El parámetro $s=\log(L/u)/\log y$ supera $3$, pues $K\le L^{7/16}$ y $\log y\le(7/36)\log L$. Está acotado superiormente en función de $\eta$. Por tanto la suma es al menos

$$\frac{(0.54+o(1))L}{\log y}\sum_{u\le y^{6/25}}\frac1u=(0.1296+o(1))L.$$

Para el desplazamiento $a$ se separan los signos de $m-a$. Las distancias de cada signo están en un intervalo de enteros con extremos entre cero y $(C+1)L$. Se evalúa la diferencia de las dos funciones $\Phi$ en los extremos divididos por $u$. Para precisar la uniformidad, se pueden elevar a $L/\log^2 L$ los extremos menores, con error a lo sumo $O(L/(u\log^2 L)+1)$ por extremo. Todos los parámetros de Buchstab resultantes difieren de $\log(L/u)/\log y$ en $o(1)$ uniforme. Por continuidad se usa el mismo factor $\omega(\log(L/u)/\log y)$ en ambos extremos. Las dos longitudes suman $L+O(1)$ antes de dividir por $u$ y el error total es $o(L)$. Esto prueba (5).

### 5.3. Referencias verificadas

- H. Iwaniec, *On the problem of Jacobsthal*, Demonstratio Mathematica 11 (1978), 225–231. La formulación $j(N)\ll\log^2 N$ y la referencia original aparecen en la segunda página y la bibliografía de [*A polynomial analogue of Jacobsthal function*](https://arxiv.org/abs/2302.00459).
- La formulación de Buchstab usada aquí se recoge en [*A Natural Probabilistic Model on the Integers and its Relation to Dickman-Type Distributions and Buchstab's Function*](https://arxiv.org/abs/1606.02965), página 12, fórmula (1.16).

## 6. Límite del resultado

Estas pruebas restringen la forma de un conjunto pequeño que contenga todas las progresiones. Una elección de clases por una fórmula modular o multiplicativa puede generar una unión que dependa de más información que esa fórmula inicial. Por ello, excluir un contenedor de baja complejidad no excluye automáticamente la fórmula que elige los residuos. En particular, el argumento no da $|V|\ge L/8$ para todas las elecciones, ni se ha producido un contraejemplo.
