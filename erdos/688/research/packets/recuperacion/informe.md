# B-190 · Calcular listas para todos los perfiles de pérdida pequeña

Orquestador, 26 de diciembre de 2026. Argumento de autor para revisión. Base `fb6bd724705887a8ba225e11f13b9766840e246d`, copia `d73d1575779704ff7b45ef7dc7113986481c765c`, versiones 30/6/53. Retomo el [potencial de B-52](../global/logaritmica.md), los [menús de B-102](../distancia/informe.md) y el [muestreo de B-166 §5](../poisson_minimo/informe.md). La escala a comparar con el [muestreo de B-189](../soporte_critico/alcance.md) es la del extremo inferior de la banda.

## 1. Qué cambia

En una franja fija de exponentes $(u,v]$ con $1/e<u<v<1/2$, a cada primo le corresponde una clase que se puede elegir libremente. Llamo perfil a esa elección. La pérdida normalizada $w_D$ es el número de aciertos después del primero en cada posición, sumado y dividido por $n$. El perfil se identifica por sus etiquetas y sus clases, aunque en las fórmulas $D$ designa su función de grados en $[1,n]$.

* En [B-52](../global/logaritmica.md) se puede obtener un perfil de pérdida $\le 41 w_D+o(1)$ a partir de alguna palabra de tamaño $n^{(3v-1)/2+o(1)}$ extraída del perfil $D$. El algoritmo trabaja en tiempo polinómico en $n$ por palabra. Aquí se obtiene **$5w_D+o(1)$** con la misma potencia. El cambio principal es que el argumento del logaritmo empieza en dos. Así se reincorporan exactamente las dos etiquetas que se exceptúan de la consulta. Véase (8).
* [B-102 §3](../distancia/informe.md) agrupa los perfiles de pérdida $o(1)$ mediante palabras determinadas por la parte inferior de la banda. Construye un menú por palabra añadiendo perfiles que aún no estén representados. Aquí se **calculan los menús solo a partir de la palabra**, en tiempo polinómico en $n$ por palabra. No hay que buscar perfiles compatibles. Si el tramo que se usa para formar la palabra tiene masa recíproca separada de cero, el coste tanto de las omisiones por perfil como de la pérdida de la unión de las clases es $O(\sqrt{w_D+\text{error}})$, para una cota común de pérdida. Véanse (14)–(16).
* Si se admite una regla de puntuación sumada sobre las clases, desaparecen las omisiones. Se obtienen cotas lineales en la pérdida. El mejor valor por palabra se calcula con **una maximización separada por primo**. Junto al recuento de palabras esto reduce el problema de demostrar una pérdida positiva a una prueba sobre funciones concretas, usando el exponente $(3u-1)/2$ del extremo inferior y una banda de entrenamiento que se puede estrechar. Véanse (11) y §7. Para una mejora estricta se puede fijar una banda de entrenamiento de anchura arbitrariamente pequeña pero positiva.

No se demuestra que todas las palabras fallen, ni se ha probado una mejora incondicional del exponente del #688. El número de palabras puede seguir siendo exponencial en una potencia de $n$. La transformación produce una familia concreta de certificados superiores para la pérdida mínima. Para deducir una cota inferior por el procedimiento se requiere cubrir exhaustivamente esa familia en el sentido indicado más adelante.

## 2. Cantidades finitas

Usaré $\mathbb E$ y $\langle\, ,\,\rangle$ para la media y el producto escalar con peso $1/n$ en $I=\{1,\ldots,n\}$. Pongo
$$
 P=\{p\text{ primo}:n^u<p\le n^v\},\quad Q=\max P,\quad
 s=\sum_{p\in P}p^{-1},\quad
 \Delta=Q^2/n,\qquad
 R=|P|^2/n+\sum_{p\in P}p^{-2}.
$$
Se trabaja en tamaños con $P$ no vacío, $s\le1$ y $\Delta<1$, suficientes por Mertens y $v<1/2$. Se tiene $s\to \log(v/u)>0$. Fijo **antes** de observar clases un conjunto de entrenamiento no vacío $A\subseteq P$, de masa $t=\sum_{p\in A}p^{-1}$, $r=s/t\ge1$ y $q_0=\max A$. Puedo tomar $A=P$. Identificar los primos y calcular sus sumas es polinómico en $n$, por ejemplo para $u,v$ racionales fijos y un prefijo de extremo racional.

Sea $X_{p,z}$ el indicador de la clase $z\bmod p$ en $I$, abreviado $X_p$ para la elección dada. Para $S\subseteq P$ escribo $D_S=\sum_{p\in S}X_p$, $s_S=\sum_{p\in S}1/p$, $D=D_P$. Para un grado entero no negativo $B$ pongo $U_B=1_{B>0}$, $g_B=B-U_B$, $w_B=\mathbb E g_B$ y $C(B)=\mathbb E B(B-1)$. Entonces
$$
 \|g_B\|_2^2+w_B=C(B),\qquad
 |C(D_S)-s_S^2|\le R,\qquad C(D_S)\le(1+\Delta)s_S^2.                    \tag{1}
$$
La primera igualdad se comprueba punto a punto, incluso en cero. Las dos estimaciones se deducen del resto chino con error de una posición por pareja ordenada de primos distintos. Para la última se usa $1/n\le\Delta/(pq)$ por pareja. Esta última estimación vale también para $B$ formado sumando **varias clases distintas de cada primo**, con masa $s_B$ igual a la suma de $1/p$ por clase. Las clases distintas del mismo primo no se cortan. Esta precisión evita depender del tamaño máximo de una lista.

Además,
$$
 \langle D_S,g_D\rangle\ge s_S s-R,\qquad
 \langle g_{D_S},g_D\rangle\ge s_S s-R-w_D,\qquad
 \|g_{D_S}-(s_S/s)g_D\|_2^2\le4R+2w_D .                                 \tag{2}
$$
En efecto $D_Sg_D=D_S(D-1)$ y se cuentan los pares cuyo primer primo está en $S$. Al retirar $U_{D_S}$ se pierde a lo sumo $w_D$. Se desarrolla el cuadrado usando (1). En particular, el desarrollo en el otro sentido **sin descartar las pérdidas de (1)** da
$$
 \|g_D-rg_{D_A}\|_2^2\le
 (2r-1)w_D-r^2 w_{D_A}+(1+r)^2R.                                        \tag{3}
$$
Conservar el término negativo será útil cuando $r$ sea grande.

## 3. Qué contiene una palabra

Sea $0<\delta\le1$ racional. Con $L=\lceil 10\log_2(2n)\rceil$ y $B_0=q_0^3/n>1$ pongo
$$
 m=\lceil 256\sqrt{B_0}\,L/\delta^2\rceil .
$$
Una palabra son dos listas ordenadas de $m$ primos de $A$ con su clase, con repeticiones coherentes. Las parejas de índices $\iota$ eligen una entrada de cada lista. Omito las de etiquetas iguales. A la pareja de etiquetas $p,h$ le corresponde la función
$$
 F_\iota=t^2 ph\,X_p X_h/m^2,\qquad F=\sum_\iota F_\iota .
$$
Hay a lo sumo $(\sum_{p\in A}p)^{2m}$ palabras. Aun en una palabra arbitraria se tiene $\mathbb E F\le t^2(1+\Delta)\le2$. Todas las magnitudes de la construcción se calculan con enteros o racionales. El techo en $m$ se puede tomar por comparaciones de cuadrados.

**Lema de muestreo.** Para cada $D$ existen palabras extraídas de sus clases en $A$ que satisfacen
$$
 \begin{split}
 \mathbb E F&\ge C(D_A)-\delta,\qquad
 \mathbb E(F/D_A)\le w_{D_A}+\delta,\\
 q\,\mathbb E\left[X_{q,z}\sum_{\iota:\,q\notin\{p,h\}}
                   F_\iota/D_A\right]&\le q\,\mathbb E[X_{q,z}g_{D_A}]+2\delta
 \qquad(q\in A,\ 0\le z<q).
 \end{split}                                                             \tag{4}
$$
Se interpreta $0/0=0$. Estas condiciones definen a qué perfiles sirve una palabra, sin necesidad de que el decodificador los conozca.

Extraigo independientemente cada entrada con probabilidad $1/(tp)$ por primo de $A$. La esperanza del $F$ aleatorio en cada posición es $D_A(D_A-1)$. En las dos primeras medias de (4) los sumandos anteriores a dividir por $m^2$ están en $[0,2]$. Hay a lo sumo $2m^3$ parejas ordenadas de sumandos que comparten un índice. Cada varianza de las medias es a lo sumo $8/m$. Por Chebyshev la probabilidad total de que falle alguna de las dos primeras cotas es a lo sumo $16/(m\delta^2)$.

Para la tercera sigo la prueba de [B-166 (19)](../poisson_minimo/informe.md). Fijo $q,z$ y pongo
$$
 H(p,h)=t^2phq\,\mathbb E(X_pX_hX_{q,z}/D_A),
$$
con valor cero si se repiten primos. Está en $[0,B_0]$ porque $3u>1$ hace única la posición de cada terna. Las medias por fila y por columna están acotadas por dos. Por ejemplo, sumando en $h$ con peso $1/(th)$ se cancela $h$ y la suma de indicadores permitidos es a lo sumo $D_A$. Si $p\ne q$ queda a lo sumo $tpq\,\mathbb E X_p X_{q,z}\le2$. La media total es a lo sumo $q\,\mathbb E X_{q,z}g_{D_A}$.

Para una variable en $[0,M]$ de media $b$, la probabilidad de superar $b+x$ al promediar $m$ copias independientes es a lo sumo $\exp(-mx^2/(4M(b+x)))$ para $x>0$. Se aplica Markov con parámetro $x/(2M(b+x))$, usando $e^y\le1+y+y^2$ para $0\le y\le1$ y la cota $Mb$ del segundo momento. Al elegir la primera lista, la media de las medias de fila sube a lo sumo $\delta$ salvo probabilidad $\le e^{-L}$. Cada media de columna queda acotada por $M'=4+8B_0 L/m$ salvo la misma probabilidad, usando $x=2+8B_0 L/m\ge b$. Condicionando en los éxitos de la primera lista, al elegir la segunda la media sube a lo sumo $\delta$ salvo probabilidad $\le e^{-L}$. En efecto $m\delta^2\ge16LM'$ por la elección de $m$ y la media a comparar es $\le2+\delta$. Cuesta como máximo $n^2(n+2)e^{-L}$ sumar sobre todas las pruebas. Queda probabilidad positiva de éxito simultáneo. De hecho la probabilidad tiende a uno.

El muestreo vuelve a ser independiente del resto del perfil. Solo se consulta la tercera desigualdad en los primos de $A$, incluso cuando se quieran producir listas para todo $P$.

## 4. Recuperar un exceso y una elección en el tramo de entrenamiento

La entrada es cualquier palabra. En el producto de los símplices de probabilidades $z_{qb}$ para $q\in A$ pongo $f_q(x)=z_{q,x\bmod q}$, $f=\sum_q f_q$, $f^\iota=f-f_p-f_h$ en cada pareja. Uso
$$
 \mathcal L(z)=\mathbb E\sum_\iota F_\iota\log(2+f^\iota).                 \tag{5}
$$
Se empieza por el vértice de residuos cero. En cada paso se busca el vértice $y$ de mayor producto con $\nabla\mathcal L(z)$, separadamente por primo y desempatando por menor residuo. Se para si $\nabla\mathcal L(z)\cdot(y-z)\le\delta$. Si no, se sustituye $z$ por $(1-\lambda)z+\lambda y$ con $\lambda=\delta/(2|A|^2)$, conservando el registro de los vértices y los coeficientes que dan el punto actual como combinación convexa.

La segunda derivada a lo largo del segmento es de módulo a lo sumo $2|A|^2$ por $\mathbb E F\le2$. En una actualización la función aumenta al menos $\lambda\delta/2$, y siempre queda entre cero y $2\log(2+|A|)$. Si $1/\delta$ y su longitud binaria están acotados por un polinomio en $n$, son polinómicos el número de pasos y el tiempo total por palabra. En efecto solo se calculan gradientes racionales. En $j$ pasos los denominadores comunes del punto pueden tomarse divisores del denominador de $\lambda$ elevado a $j$. Cada derivada es una suma de un número polinómico de racionales de longitud polinómica en bits. No se evalúan logaritmos. La unidad de tamaño del análisis es $n$. La cota no es polinómica en la longitud binaria de $n$.

Se puede acelerar el ensayo finito intentando primero $\lambda'=1,1/2,1/4,\dots$ mayores que $\lambda$ y aceptando el primero en que la derivada a lo largo del segmento al llegar a $\lambda'$ sea no negativa. Si no se encuentra se usa $\lambda$. Por concavidad la mejora en este caso es al menos la del primer tramo de longitud $\lambda$. El número de candidatos es logarítmico en $1/\lambda$, y la estimación de bits se mantiene tomando un denominador común para esos pasos diádicos y $\lambda$.

Al parar escribo $f=\sum_B\lambda_B B$ con $B$ los grados de los perfiles registrados en $A$. La salida incluye el perfil de menor $w_B$ entre esos vértices y la **media de sus excesos**
$$
 G=\sum_B\lambda_B g_B,\qquad e=\mathbb E G=\sum_B\lambda_B w_B .
$$
No hace falta que el vértice de menor pérdida se parezca al perfil original. Es la función $G$ la que se utilizará para los menús.

Supongamos que la palabra sirve para $D$, en el sentido de (4). Para el vértice $D_A$ la contribución en la pareja $\iota$ sobre el soporte de $F_\iota$ es exactamente $D_A-2$. Como es un competidor en la condición de parada, resulta
$$
 \mathbb E\sum_\iota F_\iota\,\frac{D_A}{2+f^\iota}
 \le\mathbb E F+\delta .
$$
En cada término de peso positivo se usa $a/b+b/a\ge2$ con $a=D_A$, $b=2+f^\iota$. Esto da
$$
 \mathbb E\sum_\iota F_\iota\frac{f^\iota}{D_A}
 \ \ge\ \mathbb E F-\delta-2\mathbb E(F/D_A)
 \ \ge\ C(D_A)-2w_{D_A}-4\delta.                                          \tag{6}
$$
La tercera parte de (4), multiplicada por $z_{qb}/q$ y sumada sobre $q,b$, acota el mismo miembro izquierdo por $\langle g_{D_A}, f\rangle+2t\delta$. Eliminar precisamente las dos anclas es indispensable para que aparezca $f^\iota$. Como $0\le f-G\le1$,
$$
 \langle g_{D_A},G\rangle\ge C(D_A)-3w_{D_A}-6\delta .                    \tag{7}
$$
Desarrollando el cuadrado y usando (1) se obtiene la estimación conjunta
$$
 \boxed{\quad
 \|G-g_{D_A}\|_2^2+\sum_B\lambda_B\|g_B-G\|_2^2+e
 \le 5w_{D_A}+2R+12\delta .
 \quad}                                                                    \tag{8}
$$
En efecto los dos primeros términos suman $\sum_B\lambda_B\|g_B-g_{D_A}\|_2^2$. Al añadir $e$ queda a lo sumo $\sum_B\lambda_B C(B)+C(D_A)-w_{D_A}-2\langle g_{D_A},G\rangle$. Las cuentas se aplican simultáneamente a todo perfil para el que sirve la palabra.

Si $A=P$, al enumerar las palabras y tomar el mejor de los perfiles enteros devueltos obtenemos, para $w_*=\min_D w_D$,
$$
 w_*\ \le\ \min_{\text{palabra}} w_{\text{salida}}
 \ \le\ 5w_*+2R+12\delta .
$$
Esto prueba la primera afirmación de §1. El factor cinco proviene de dos unidades en (6), una unidad más en (7), la duplicación del producto escalar y el término $-w_{D_A}$ de la norma. No se afirma que sea óptimo.

## 5. Reconstrucción en toda la banda con una puntuación por clase

Pongo
$$
 \Psi=rG,\qquad X=(2r-1)w_D+(1+r)^2R+\tfrac15 r^2(3R+12\delta).
$$
$X$ sirve para estimar el error. El cálculo de $\Psi$ no usa $X$ ni $D$. Por (1) y convexidad, para **cualquier** palabra,
$$
 0\le\Psi,\qquad \|\Psi\|_2^2\le s^2(1+\Delta).
$$
Si la palabra sirve para $D$ se tiene la cota más precisa
$$
 \|\Psi-g_D\|_2^2+r^2e\le 6X,\qquad \|\Psi\|_2^2\ge s^2-5X .               \tag{9}
$$
Para la primera, escribo $x=r^2 w_{D_A}+r^2(3R+12\delta)/5$. Por (3) se tiene $x\le X$ y $\|rg_{D_A}-g_D\|_2^2\le X-x$. Por (8) se tiene $r^2\|G-g_{D_A}\|_2^2+r^2e\le 5x$. Aplico la desigualdad triangular añadiendo una coordenada $r\sqrt e$ con la segunda diferencia y obtengo $(\sqrt{X-x}+\sqrt{5x})^2\le6X$. Para la segunda, $\|G\|^2\ge 2\langle G,g_{D_A}\rangle-\|g_{D_A}\|^2\ge C(D_A)-5w_{D_A}-12\delta$ por (7). Multiplicar por $r^2$ y usar $x\le X$ basta.

Defino una suma calculable a partir de la palabra y de las clases que se quieren evaluar:
$$
 \mathcal V_\Psi(B)=s^2+R+\|\Psi\|_2^2+2\mathbb E\Psi-2\langle\Psi,B\rangle,
 \qquad
 V(\Psi)=s^2+R+\|\Psi\|_2^2+2\mathbb E\Psi
          -2\sum_{p\in P}\max_{0\le z<p}\langle\Psi,X_{p,z}\rangle .       \tag{10}
$$
Aquí $B$ es cualquier perfil en $P$. En particular $V(\Psi)=\min_B\mathcal V_\Psi(B)$. El orden de los máximos es literal. Fijada la palabra no hay una compatibilidad adicional que imponer entre sus elecciones en los distintos primos.

Se tiene
$$
 \mathcal V_\Psi(B)-w_B
 =s^2+R-C(B)+\|\Psi-g_B\|_2^2+2\mathbb E(\Psi\,1_{B=0})\ge0.
$$
Esta identidad explica por qué es útil recuperar una función en los enteros. Al minimizar en $B$ no aparece la parte cuadrática de un grado desconocido. Junto con (9) da, para toda palabra que sirve a $D$,
$$
 \boxed{\qquad
 w_*\le V(\Psi)\le\mathcal V_\Psi(D)
 \le w_D+2R+6\max(1,2/r)\,X .
 \qquad}                                                                 \tag{11}
$$
La primera desigualdad vale incluso en las palabras que no sirven para ningún perfil. La última usa $\mathbb E\Psi=re$.

En consecuencia, si se fija $w_0$ y en $X$ se sustituye $w_D$ por $w_0$, **cada** perfil de pérdida $\le w_0$ cumple la cota superior de (11) con su suma de puntuaciones para alguna palabra. Recíprocamente, cada perfil que supere la prueba, es decir, que deje $\mathcal V_\Psi$ por debajo del umbral, tiene pérdida a lo sumo ese mismo umbral. Esta descripción permite una suma limitada de errores sin borrar ninguna etiqueta.

## 6. Menús ordinarios que se pueden calcular

Para $0<\theta<1$ elijo directamente las listas
$$
 M_p=\{z:\ p\langle\Psi,X_{p,z}\rangle\ge s(1-\theta)\},\qquad
 c=\sum_{p\in P}|M_p|/p .
$$
Se permiten listas vacías por ahora. Es importante controlar cualquier subconjunto de etiquetas de un perfil dado, pues un exceso de puntuación sobre unas podría ocultar omisiones en otras.

Para $T\subseteq P$ pongo $d=s_T$. De (1) y (9) se obtiene
$$
 \langle \Psi,g_D\rangle\ge s^2-7X,\qquad
 \langle \Psi-g_D,g_D\rangle\ge-8X.                                       \tag{12}
$$
En efecto $w_D+R\le X$, así $\|g_D\|^2\ge s^2-X$ y basta polarizar, usando además $\|g_D\|^2\le s^2+R$. En la siguiente desigualdad se aplica (2) al residuo $g_{D_T}-(d/s)g_D$:
$$
 \begin{aligned}
 \langle\Psi,D_T\rangle
 &\ge\langle\Psi,g_{D_T}\rangle\\
 &\ge ds-R-w_D-8X-\sqrt{6X(4R+2w_D)}\ \ge ds-16X .                          \tag{13}
 \end{aligned}
$$
Para $T$ formado por los primos en que falla la lista, el miembro izquierdo es a lo sumo $ds(1-\theta)$. Por tanto la masa de los fallos es
$$
 \sum_{p:\,b_p\notin M_p}1/p\le 16X/(s\theta).                            \tag{14}
$$

Para **cualquier** subfamilia de las clases de los menús, sea $B$ su grado y $c'$ su masa. Aunque incluya varias clases en un mismo primo, por (1) y Cauchy
$$
 s(1-\theta)c'\le\langle\Psi,B\rangle
 \le re+s\sqrt{1+\Delta}\sqrt{(1+\Delta)(c')^2-w_B}.
$$
Así, para toda palabra, aun equivocada,
$$
 w_B\le 2(\theta+\Delta)(c')^2+2(re/s)c'.                                 \tag{15}
$$
En efecto $(a-b)_+^2\ge a^2-2ab$ para $a,b\ge0$ y
$((1+\Delta)^2-(1-\theta)^2)/(1+\Delta)\le2(\Delta+\theta)$.
Para una palabra que sirve a $D$, $re\le6X/r$ por (9). Cuando $\theta+\Delta+X/s=o(1)$, se deduce
$$
 c\le1+O(\theta+\Delta+X/s),\qquad
 w_{\text{unión}}\le O(\theta+\Delta+X/s) .                               \tag{16}
$$
En detalle, si $c\ge2$, se escogen clases hasta llegar a masa entre 2 y 3. La media del grado es al menos $(1-\Delta)c'$ por el redondeo de cada clase, de modo que $w_B\ge(1-\Delta)c'-1$. Esto contradice (15) para $n$ grande. Con $c<2$ se aplica (15) a la unión entera y otra vez la cota inferior. Añadir una clase en cada menú vacío cuesta a lo sumo $(1+\Delta)16X/(s\theta)$ en pérdida cuando existe un perfil de la palabra con ese límite de error, por (14). El relleno puede hacerse con el residuo cero. Cualquier selección dentro de los menús rellenos tiene pérdida acotada por la de la unión.

Para $w_D\le w_0$ sustituyo $w_D$ por $w_0$ en $X$ y llamo $X_0$ al resultado. Con $X_0=o(1)$ se toma $\theta$ entre $\sqrt{X_0}$ y $2\sqrt{X_0}$ (se puede usar una potencia de dos). Esto cubre cada perfil salvo masa $O_s(\sqrt{X_0})$ y da pérdida $O_s(\sqrt{X_0}+\Delta)$ para la unión del menú con relleno. Si se desea que todas las palabras devuelvan menús con esta última garantía, se descartan con la prueba calculable $r^2 e>6X_0$ o si la masa de primos con menú vacío antes del relleno excede $16X_0/(s\theta)$. Por (9) y (14) no se descarta ninguna palabra que sirve a algún perfil de pérdida $\le w_0$.

## 7. Cuánto cuesta el criterio y qué excluiría

Pongo $\delta=L^{-4}$ y denoto por $V_n$ el mínimo de (10) al recorrer todas las palabras. Las operaciones de (10) son racionales. Como $V(\Psi)$ incluye perfiles completos, una cota sobre este mínimo se refiere a todos los resultados posibles del algoritmo, no solo a las palabras que provienen de alguna entrada de pérdida pequeña. Se puede recuperar en tiempo polinómico por palabra un perfil de pérdida $\le V(\Psi)$, eligiendo cualquier maximizador por primo.

### 7.1. Banda fija

Fijado $u<a\le v$ tomo $A=\{p\in P:p\le n^a\}$. Se tiene $r\to r_0=\log(v/u)/\log(a/u)$. Por Mertens, $Q\le n^v$ y (11),
$$
 w_*\le V_n \le [1+6\max(1,2/r_0)(2r_0-1)]\,w_*+o(1),\qquad
 \log\#\{\text{palabras}\}=O(n^{(3a-1)/2}\log^{10} n).                     \tag{17}
$$
Para la cota superior se evalúa (11) en una palabra que sirve a un minimizante y se usa $w_*=O(1)$. Para la inferior se usa la identidad del §5 para cada palabra. Esta equivalencia en el signo del límite inferior vale sin adivinar qué etiquetas de la banda tienen una clase buena. Si se fija un margen para $V_n$, el denominador de la mejora de $w_*$ se lee en (17). Para $A=P$, usar los vértices de (8) da mejor constante que (17).

Un $\liminf w_*\ge w_1>0$ en esta franja implica $\limsup\varepsilon_n\le \exp(-1-w_1)$, por la misma comparación de capacidad del [§6 de B-189](../soporte_critico/informe.md). Para cualquier corte fijo $c<u$ las pérdidas en la banda son parte de la pérdida de la cobertura. La capacidad normalizada total es $\log(1/c)+o(1)$ por Mertens y el error de redondear una posición por primo. Se excluyen todos los $c$ entre $\exp(-1-w_1)$ y $u$, y se usa monotonía.

Por tanto para la mejora estricta se puede fijar la potencia de (17) arbitrariamente cerca de $(3/e-1)/2=0{,}051819\ldots$ por arriba, **con constantes fijas una vez elegida la potencia**. En cambio, (8) no permite deducir $0{,}36$ mediante un simple tope inferior uniforme de las pérdidas de los vértices. Incluso para toda la banda en $0{,}36\le u<v<1/2$ siempre se tiene $w_B\le C(B)/2\le(\log^2(25/18)+o(1))/2<0{,}0541$ por $(d-1)_+\le d(d-1)/2$. Haría falta superar $5(\log(25/9)-1)>0{,}108$. La aproximación por un factor cinco no puede por sí sola salvar esa diferencia.

### 7.2. Extremo inferior y segundo orden

Si $w_0=w_0(n)\to0$ es una tolerancia común para los perfiles, se puede lograr la potencia $(3u-1)/2+o(1)$ para el logaritmo del número de palabras en la afirmación de menús. Hay que vigilar $r$. Para que (14)–(16) den errores tendentes a cero basta que $r w_0\to0$ y $r^2(R+\delta)\to0$. Se puede estrechar $A$ por una diagonal en $a\downarrow u$. Más explícitamente, para tolerancias racionales de longitud polinómica y extremos racionales fijos, puede tomarse el prefijo más corto con $t\ge\max\{\sqrt{w_0},1/L\}$, comparando cuadrados. Existe para $n$ suficientemente grande. Por Mertens en cada franja fija $(u,a]$, termina en $q_0\le n^{u+o(1)}$. Las dos condiciones se cumplen porque $r\le L$ y $r w_0\le\sqrt{w_0}$. Esta afirmación es uniforme en todos los perfiles de pérdida $\le w_0$.

También hay una versión de segundo orden **sin una tolerancia de entrada**. Fijo $k>0$ entero, $u,v$ racionales como al principio y tomo
$$
 A=\{p\in P:p\le n^u L^k\},\qquad L=\lceil 10\log_2(2n)\rceil .
$$
Por el teorema de Mertens con error $O(1/\log x)$, $t\sim k\log\log n/(u\log n)$, y por tanto $r\sim s_\infty u\log n/(k\log\log n)$ con $s_\infty=\log(v/u)$. Los errores cuadráticos $r^2(R+\delta)$ son $o(1)$. Ahora
$$
 \log\#\{\text{palabras}\}
 \ll n^{(3u-1)/2}(\log n)^{10+3k/2},\qquad
 w_*\le V_n\le (12r-5)w_*+o(1).                                           \tag{18}
$$
La última desigualdad se aplica para $r\ge2$ y mantiene el $r$ finito. Si se demostrara $\liminf V_n\ge b>0$ en esta prueba, se obtendría
$$
 \limsup_n \frac{\log n}{\log\log n}(\varepsilon_n-1/e)
 \ \le\ -\frac{b k}{12e\,s_\infty u}.                                      \tag{19}
$$
En efecto, para cada $0<c<b k/(12e\,s_\infty u)$ la cobertura al corte $1/e-c\log\log n/\log n$ exigiría
$$
 w_*\le (ec+o(1))\log\log n/\log n,
$$
pues la estimación de Mertens con error $O(1/\log n)$ es uniforme para esos extremos y el número de primos hasta $n$ es $O(n/\log n)$. Se contradice (18) y se usa monotonía para el supremo. En sentido contrario, en toda sucesión de tamaños con coberturas en cortes $1/e+O(1/\log n)$ se fuerza $V_n=o(1)$ para esta elección de $A$. La prueba finita no depende de la estimación de Mertens con error. Para esta aplicación se usa la forma clásica $\sum_{p\le x}1/p=\log\log x+B_1+O(1/\log x)$, que también resulta de $\sum_{p\le x}(\log p)/p=\log x+O(1)$ por sumación parcial.

No se puede fijar alegremente el prefijo estrecho de (18) y usar (17) con una constante independiente de $n$. El deterioro de $r$ es el motivo por el que (19) se expresa en una escala distinta.

### 7.3. Ensayo siguiente

En la banda fija, la función $\Psi$ es no negativa, su norma cuadrática está acotada y sus valores proceden de una combinación explícita de excesos. Para una hipótesis de pérdida pequeña, la puntuación agregada debe acercarse a $s^2$, con $\mathbb E\Psi=o(1)$. Un objetivo suficiente es encontrar un $\eta>0$ tal que cada palabra con media pequeña o bien tenga norma separada de $s$ por abajo, o bien satisfaga $\sum_{p\in P}\max_z\langle\Psi,X_{p,z}\rangle\le s^2-\eta$. Para entender la primera alternativa se toma una sucesión de palabras minimizantes de (10) con $V_n\to0$. Por la identidad que sigue a (10), el perfil $B$ que realiza el mínimo satisface $w_B\to0$, $\|\Psi-g_B\|_2\to0$, luego $\|\Psi\|_2=s+o(1)$, $\mathbb E\Psi\to0$ y $\sum_p\max_z\langle\Psi,X_{p,z}\rangle=s^2+o(1)$. Excluir toda sucesión de ese tipo implicaría $\liminf V_n>0$. El dato adicional frente a una desigualdad de criba para funciones arbitrarias es el procedimiento de generación de $\Psi$ desde un prefijo. Todavía no sé explotarlo para demostrar el margen.

## 8. Procedencia, comprobaciones y límites

Del argumento de B-52 se mantiene la puntuación de parejas y el ascenso linealizado en símplices. La exclusión de las anclas, la cota por filas y la fórmula de comparación de excesos se reconstruyeron desde [B-52](../global/logaritmica.md), [B-102](../distancia/informe.md) y [B-166](../poisson_minimo/informe.md). Para esta aportación no hace falta aceptar una conjetura de esas fuentes. El [alcance de B-189](../soporte_critico/alcance.md) sirve para comparar escalas. La entrada externa de masa de primos del §7 es la estimación de Mertens con su error clásico. Las cuatro fuentes siguen idénticas en `30374d51f4d8af89f3c7a8798166497108518248` (34/6/56). Mi lectura del diario y de los antecedentes históricos fue selectiva.

El [programa](verificar.py), SHA-256 `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e`, usa aritmética racional. En $n=313$ ensaya cuatro conjuntos de clases, incluido un centro único, y dos tramos de entrenamiento. Usa las proporciones exactas de la ley $1/(tp)$ en las dos listas, colapsando parejas de entradas idénticas. Esa representación da las identidades de la esperanza. No se simula la probabilidad de fracaso para el tamaño específico de $m$. También recorre 1001 perfiles de tres etiquetas, 3721 pares de valores en la cota de Cauchy, mezclas de hasta cinco vértices y menús con más de una clase por primo.

Ejecuté desde la raíz, también con optimización en los dos modos del programa:
```sh
f=research/packets/recuperacion/verificar.py
python3 -B "$f"
python3 -B "$f" --self-test
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings "$f"
python3 tools/check_public.py
git diff --check
```

Resultado ordinario 0 en ambos modos. El fallo provocado cambia el 2 a 1 dentro del potencial, recalcula el ascenso y exige la misma comparación con $D_A$. Da 10 en ambos modos, pues $\mathbb E\sum F_\iota D_A/(1+f^\iota)$ supera $\mathbb E F+\delta$. Identifica la comparación que fallaría sin modificar la prueba. No contradice la cota original de B-52, que emplea otro descuento. Pasaron el control estático y el control local. Los ensayos no prueban (17), (19), una cota sobre todos los menús ni un resultado nuevo de Lean.
