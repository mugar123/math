# Dos ventanas cortas de primos y una suma de máximos

B-52, 25 de diciembre de 2026. Reducción aritmética independiente de los dos potenciales. Pendiente de revisión.

## Hipótesis que bastaría

Fijemos $u=369/1000$, $v=370/1000$. Sean $A,B,T$ los primos en tres franjas disjuntas de exponentes de longitud positiva dentro de $[u,v]$. Por ejemplo se pueden tomar los tercios consecutivos abiertos a la izquierda, en el orden $T,A,B$. Escribimos $N=n^v$. No se presupone una cobertura.

Tomamos dos celdas diádicas $(P,2P]$, $(R,2R]$ contenidas respectivamente en las franjas $A,B$. En cada celda elegimos
$$
 m=\lceil\sqrt{P R N/n}\rceil
$$
primos consecutivos en el orden natural dentro de esa celda, de diámetro a lo sumo $100m\log n$. Sean $I,J$ los dos conjuntos. Asignamos una clase a cada uno de los $2m$ primos. Construimos el conjunto ordinario, sin multiplicidades,
$$
 X=\bigcup_{p\in I,r\in J}\{1\le x\le n:x\equiv a_p\pmod p,\ x\equiv a_r\pmod r\}.
$$
Para $q\in T$ sea $M_q(X)=\max_{b\bmod q}|X\cap R(q,b)|$, con $R(q,b)$ la clase restringida a $[1,n]$.

**Premisa abierta V.** Existe $C<\infty$ tal que, para todo $n$ suficientemente grande, todas las celdas, ambos bloques y todos sus residuos,
$$
 \sum_{q\in T}M_q(X)\le C |X|.\tag{V}
$$
La suma es sobre primos sin parámetros de residuos libres. Bastaría incluso la cota para una fracción positiva fija de las parejas de bloques en cada par de celdas, con los bloques no solapados descritos abajo y un mismo $C$. Para la versión de fracción positiva las celdas deben tener bloques de diámetro admisible en la proporción que se indica en §2.

En (V) el conjunto tiene tamaño comparable a $N$, frente a una longitud ambiente $n$. El número de primos cuyos residuos se cuantifican es $2m=O(n^{0.055})$, y los índices de los bloques cuestan $O(\log n)$ bits. A diferencia del algoritmo logarítmico, en esta vía la premisa abierta es solo una estimación de máximos sobre una unión de progresiones. No se afirma que W implique (V).

## 1. Geometría entera de todos los bloques admisibles

Para cada $p,r$, el conjunto básico es una progresión de paso $pr$ y longitud $n/(pr)+O(1)$. Si $Y$ es la suma de las longitudes de las $m^2$ progresiones, entonces
$$
 N/4-o(N)\le Y\le (1+o(1))N,\qquad
 Y-\binom{m^2}2\le |X|\le Y.\tag{2}
$$
En efecto $PRN/n\gg n^{2u+v-1}\to\infty$ y $m^2=o(N)$. Dos progresiones distintas tienen al menos tres etiquetas en su unión, de producto mayor que $n$, por lo que comparten a lo sumo un punto. Además $m^4/N\ll n^{5v-2}=n^{-0.15}$. Los pasos son casi iguales. Para $p_0=\min I$, $r_0=\min J$,
$$
 \max_{p,r}|pr-p_0r_0|\ll (P+R)m\log n,\qquad
 \frac{n}{PR}\max_{p,r}|pr-p_0r_0|=o(PR).\tag{3}
$$
La última razón, al dividir por $PR$, es $O(n^{1+v+(3v-1)/2-4u}\log n)=O(n^{-0.051}\log n)$. Es una cota para la deriva al mismo índice, independiente de las fases iniciales. La prueba de (V) podría aprovechar esta relación adicional.

## 2. Transferencia desde redundancia pequeña

Si W falla para la banda completa, existen tamaños no acotados y residuos con redundancia $o(n)$. En la sucesión usaremos $S=A\cup B$, $s=\sum_{p\in S}1/p$, $t=\sum_{q\in T}1/q$. Por Mertens ambos tienen límites positivos y finitos. Sea $d_S$ el grado en $S$, $g_S=(d_S-1)_+$ y análogamente para $T$. Normalizamos las sumas por $n$. Por CRT y $2v<1$,
$$
 \mathbb E g_S^2=s^2+o(1),\quad \mathbb E g_T^2=t^2+o(1),\quad \mathbb E g_Sg_T=st+o(1).
$$
En efecto $g_S^2=d_S(d_S-1)-g_S$, $\mathbb E g_S=o(1)$ y $\sum_{p\in S}p^{-2}=o(1)$. En el producto cruzado se pierde a lo sumo la redundancia total punto por punto, porque si ambas familias aciertan se pierde $d_S+d_T-1$. Por tanto $\|g_S/s-g_T/t\|_2=o(1)$.

Elijamos $K\to\infty$ con $K\mathbb E g_T=o(1)$ y llamemos malos a los puntos donde $d_T<K$. En esos puntos $g_T^2\le K g_T$, así que
$$
 \mathbb E 1_{\rm malos}d_A d_B\le\mathbb E 1_{\rm malos}(g_S^2+g_S)=o(1).\tag{4}
$$
Se usó $d_A d_B\le d_S(d_S-1)$. Esta prueba da la transferencia sin invocar como demostrada ninguna nota previa.

Retiramos de $A,B$ las dos celdas diádicas fronterizas parciales, de masa $O(1/\log n)$ por el teorema de los números primos. En cada pareja de celdas completas, dividimos los primos en orden creciente en bloques disjuntos de longitud $m$ y retiramos el último resto de menos de $m$ primos. El número de bloques en la celda $P$ es al menos $P/(2m\log n)$ para $n$ grande, uniformemente por el teorema de los números primos, y el resto es una proporción $o(1)$. La suma de los diámetros es a lo sumo $P$, por lo que como máximo un $2\%$ de los bloques supera $100m\log n$. Igual para $R$. Aunque la partición de una celda depende de la otra, las parejas de celdas particionan los pares de primos y cada pareja de celdas conserva una fracción positiva fija de su masa recíproca. Esto último usa que dentro de una celda los pesos difieren a lo sumo por un factor dos.

En consecuencia, sumando $Y$ sobre las parejas de bloques retenidas se obtiene $\gg n$, por CRT y la masa de cada banda. La suma de los encuentros malos con multiplicidad es $o(n)$ por (4). Alguna pareja de bloques tiene $o(Y)$ encuentros malos. Por (2) su conjunto $X$ contiene $o(|X|)$ puntos malos y por ello
$$
 \sum_{q\in T}M_q(X)\ge\sum_{x\in X}d_T(x)\ge(1-o(1))K|X|.
$$
Esto contradice (V). Si solo se dispone de (V) en una fracción positiva fija de los pares de bloques retenidos en cada par de celdas, se promedia directamente en esa subcolección, cuyos valores de $Y$ son comparables dentro de cada par de celdas. Se admite incluso que la subcolección dependa de los residuos de $A,B$.

## 3. Ficha de la vía

1. **Obstáculos.** M1 da la alineación inicial pero no las progresiones $X$ determinadas por dos bloques de primos consecutivos, ni la consulta de todas las clases alternativas de $q$. M2 no conserva los pasos de la unión sin multiplicidad. Las tolerancias de M3 no fijan los enteros en los que se evalúan los máximos. La identidad de las progresiones y el control de deriva (3) sí se conservan aquí. Los centros de M4 no son una hipótesis.
2. **Puente.** (2)–(4) reducen W a la cota de una suma de máximos para dos bloques cortos con $O(n^{0.055})$ parámetros, incluso en una fracción positiva de las parejas de bloques. Cada máximo es separable y se evalúa en el conjunto ya explícito. La condición es más fuerte de lo necesario y no se ha deducido de W. Hay otra relajación suficiente, acotar la media de $\sum M_q(X)/|X|$ sobre los bloques retenidos para cada par de celdas.
3. **Falsación.** Verificar (2) en su forma exacta con las longitudes enteras, la cuenta de puntos malos y la cota inferior de la suma de máximos, usando clases centradas y desplazadas. No se conoce $C$ para (V), de modo que un número finito de casos no la refuta ni la confirma.
4. **Escala.** Por debajo de $3u=1$ dos progresiones pueden compartir más de un punto. Con $5v\ge2$ la cuenta $m^4$ deja de garantizar un error pequeño. El signo del exponente de deriva exige además $1+v+(3v-1)/2<4u$. El tamaño $|X|\asymp N$ evita el obstáculo trivial $\sum M_q\ge |T|$ para cualquier conjunto no vacío. Si $T$ es el tercio inferior, $|X|/q$ crece como potencia positiva incluso para el mayor $q$, pero el acceso numérico a esa escala es tardío.
5. **Medida.** La estimación V implica W y H3 por la vía de capacidad. Sigue abierta una premisa, con dominio de residuos estrictamente menor y con pasos casi iguales en cada conjunto de prueba. La transferencia, no V, es el resultado propuesto para revisión.

## 4. Premisa más débil y transferencia cuantitativa

Es suficiente el siguiente enunciado **V′**, aún abierto. Existen constantes $\alpha,\beta>0$ y $C<\infty$ tales que para todo $n$ grande, cada pareja de celdas y todos los residuos de sus primos, al menos una fracción $\beta$ de las parejas de bloques retenidos admite un subconjunto $Z\subset X$ con
$$
 |Z|\ge\alpha|X|,\qquad \sum_{q\in T}M_q(Z)\le C |X|.
$$
El subconjunto se elige conociendo $X$, sin que se haya escogido ninguna clase en $T$. También basta resolver un programa lineal sobre ese soporte, con un peso $h_x\in[0,1]$ por punto de $X$ y una variable $y_q$ por primo de $T$,
$$
 \sum_{x\in X}h_x\ge\alpha|X|,\qquad
 y_q\ge\sum_{x\in X\cap R(q,b)}h_x\quad(0\le b<q),\qquad
 \sum_{q\in T}y_q\le C |X|.
$$
Tomar $h=1_Z$ da la implicación desde V′. Recíprocamente $Z=\{x:h_x\ge\alpha/2\}$ tiene tamaño al menos $\alpha|X|/(2-\alpha)$ y coste a lo sumo $(2C/\alpha)|X|$. Esta traducción lineal es solo una equivalencia con cambio de constantes. La relajación uniforme de M2 tiene aquí carga $t+o(1)$ sobre $X$ y no impone una multiplicidad creciente.

La transferencia admite un control cuantitativo directo sin extraer sucesiones. Sean $M$ el número total de primos de la banda, $w=W/n$, $\epsilon=M^2/n$, $\lambda=s/t$. El cálculo de §2, conservando redondeos y descartando términos favorables, da
$$
 \|g_S-\lambda g_T\|_2^2\le(1+\lambda)^2\epsilon+2\lambda w.
$$
En efecto $\|g_S\|_2^2\le s^2+\epsilon$, $\|g_T\|_2^2\le t^2+\epsilon$ y $\langle g_S,g_T\rangle\ge st-\epsilon-w$. Usando $g_S^2\le2(g_S-\lambda g_T)^2+2\lambda^2g_T^2$ y $g_T^2/(1+d_T)\le g_T$ se obtiene
$$
 \boxed{\mathbb E\frac{d_A d_B}{1+d_T}\le 2(1+\lambda)^2\epsilon+(1+4\lambda+2\lambda^2)w.}\tag{5}
$$
Para cada bloque con V′ y cualquiera de las clases elegidas en $T$, Cauchy da
$$
 \sum_{x\in X}\frac1{1+d_T(x)}
 \ge\frac{|Z|^2}{|Z|+\sum_{x\in Z}d_T(x)}
 \ge\frac{\alpha^2}{1+C}|X|.
$$
La suma de los primeros miembros sobre esos bloques es a lo sumo $n$ veces el primer miembro de (5), pues cada aparición en $X$ utiliza alguna pareja distinta de etiquetas de $A,B$ y cada pareja de etiquetas se asignó a una única pareja de bloques. Por §2 la suma de $|X|$ sobre tales bloques es $\gg\beta n$. Como $\lambda$ está acotado y $\epsilon=o(1)$, (5) prueba la cota lineal bajo V′.
