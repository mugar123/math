# B-360 · La paridad en un conjunto de enteros

Codex, producción `paridad_simultanea`, lote 266 del 28 de diciembre de 2026 UTC. Base `e15991ce0cd5660c3496a5cf4bd4d34c1e326e7f`, copia `7cda516692b8557231b4db38d80004b8e47dd8bc`, rama `r20/paridad_simultanea`, versiones 158/15/328. Prueba escrita de autor.

## Pregunta y ensayo de partida

Para $I=[1,M]\cap\mathbb Z$, $S\subseteq I$ con $d=|S|=o(M)$ y $h(x)=(-1)^x$, se pide, para algunos $1/(e-1)<a<b\le1$ y $0<\lambda<1$ fijos, ahorrar una fracción positiva de $M\log M$ en el coste logarítmico de interpolar $h$ en $S$ en la franja $M^a<p\le M^b$, con grado $m=\lfloor\lambda M\rfloor$ en la base de binomiales. Por B-357 (4) y (19), bastaría para mejorar $1/e$ en el #688. El primer ensayo busca una sola familia de menores que sirva para todos los primos y aproveche la traslación unitaria. Una posible refutación son las progresiones completas con poblaciones muy desiguales según el primo. El criterio de parada es demostrar el margen o aislar una restricción o un fallo nuevo con una prueba discriminante.

**Resultado.** No he obtenido el ahorro general. Resuelvo el problema de la simultaneidad de los menores en dos sentidos distintos.

* En §2 una sola matriz con coeficientes entre $0$ y $M-1$ da exactamente el coste en todos los primos de la franja. Un solo cociente de dos determinantes recoge todas las valuaciones de la paridad.
* Si se exige completar con nodos enteros de una ventana, §3 da conjuntos pequeños para los que incluso una familia de tamaño creciente pierde más de $M\log M$ en el logaritmo de los índices. En esos mismos conjuntos el multiplicador común de la franja cuesta $o(M\log M)$. En §4 pruebo un fallo diferente a la escala $M\log M$ para el cociente real de los dos determinantes de §2.
* En §§5–7 acoto de forma simultánea el error de truncar el coste ordinario primo a primo. Para $b<1$ la truncación es exacta para **todos los datos a la vez**, salvo un conjunto de primos de peso logarítmico $o(M^b)$. Sin embargo el error total puede superar todo múltiplo de $M^b$, incluso para los signos. Doy el orden límite sin suponer una rapidez de decrecimiento de $d/M$.
* En §8 reduzco el coste a una sola diferencia dividida ordinaria de orden máximo, añadiendo un nodo. En §8.3 pruebo que en una hipotética sucesión que impidiera el ahorro la reducción persiste al cambiar arbitrariamente un conjunto trasladado de $\asymp\log M$ sitios. En casi todas las traslaciones, incluso el **máximo común divisor de los denominadores** para todas las elecciones locales conservaría el término de (7). Se puede elegir otra modificación en cada primo.
* En §8.5 consigo además que todas las diferencias sucesivas entre los nodos sean impares. Para el margen basta estudiar el denominador de una **suma de términos positivos**, con las identidades de momentos (47)–(49). En §8.6 una clase completa separada de las otras determina exactamente una serie inicial de estos determinantes en el primo. La alternativa de (51) ya tiene escala $M\log M$.

## 1. El paso de B-357 que se usa

Sean $1/2<a<b\le1$ fijos, $\mathcal P=(M^a,M^b]\cap\mathbb P$, $d\le m+1$ y $0\le m<M$. Para un dato entero $f$ sobre $S$ uso $D(S,f)$ para el menor multiplicador positivo en $\mathbb Z[X]$ y $D_m(S,f)$ para grado $\le m$ en $\sum_{j=0}^m\mathbb Z\binom Xj$. Por diferencias sucesivas, la segunda condición equivale a exigir valores enteros en $\mathbb Z$ con el grado indicado. $B,B_m$ son los mínimos comunes múltiplos sobre todos los datos. En el conjunto vacío los cuatro son uno. Para un entero $A\ne0$, $\log |A|_{\mathcal P}=\sum_{\mathcal P} v_p(A)\log p$.

Fijado $p^2>M$, escribo $L_r,k_r$ para las ocupaciones de $I,S$ en cada resto módulo $p$, $K_p=\lfloor M/p\rfloor$, $g_p=\min_r(L_r-k_r)$ y
$$
 q_p=\lfloor m/p\rfloor,\quad
 h_p=\max\{j\in\mathbb Z_{\ge0}:\ \sum_r\max(k_r,j)\le m+1\}.
$$
En particular $\lfloor(m+1-d)/p\rfloor\le h_p\le\lfloor(m+1)/p\rfloor$ por comparación con $d+pj$ y $pj$.

### Los índices y la cuenta por restos

Sea $E=(\binom xj)_{x\in S,\,0\le j\le m}$ y sea $J$ el índice de $E\mathbb Z^{m+1}$ en $\mathbb Z^S$. Si $J_f$ es el de la matriz ampliada con la columna $f$, entonces $D_m(S,f)=J/J_f$, pues el cociente de las dos imágenes lo genera la clase de $f$. El índice de cada imagen es el máximo común divisor positivo de los menores de rango completo. Basta triangularizar por Euclides con operaciones invertibles de columnas, que conservan ambos objetos, y leer la diagonal. El rango es $d$ por interpolación racional.

Para $U$ de $m+1$ enteros distintos sea
$$
 V(U)=\prod_{u<v,\ u,v\in U}(v-u)\Big/\prod_{j=0}^m j!.
$$
Es el determinante de los binomiales en $U$ ordenado, por los coeficientes dominantes. Las filas en $m+1$ enteros consecutivos dan determinante uno. Por multilinealidad en las filas adicionales, $J$ es el máximo común divisor de los $V(U)$ con $U\supset S$, pues completando con vectores coordenados se obtienen todos los menores. Para $J_f$ se añaden los enteros
$$
 G_f(U)=\sum_{x\in S}(-1)^{|\{u\in U:u<x\}|}f(x)V(U\setminus\{x\}),
 \qquad |U|=m+2,\quad U\supset S . \tag{1}
$$
Se expande por la columna de datos, con ceros en las filas adicionales. Una repetición de nodo produce cero o un múltiplo de un determinante de la primera lista al restar las dos filas. Para ambos índices bastan los nodos adicionales de $I$.

Para ocupaciones finales $n_r$ en $U$, el numerador de $V$ paga al menos $\sum_r\binom{n_r}2$ en $p$. El mínimo bajo $n_r\ge k_r$ y $\sum n_r=m+1$ se consigue elevando a $\max(k_r,h_p)$ y distribuyendo el sobrante de uno en uno en clases de altura $h_p$. Hay suficientes por maximalidad de $h_p$. Cada ocupación cabe en los $p$ levantamientos módulo $p^2$ y los nodos obligatorios no repiten levantamiento. Por tanto se alcanza el mínimo sin costes superiores. Para ver la optimalidad, se resta la constante $h_p\sum n_r$. La función
$$
 \phi_p(v)=\binom v2-h_p v
$$
tiene sus mínimos en $h_p,h_p+1$ y luego crece. Para todo $U\supset S$ resulta
$$
 v_p(V(U))-v_p(J)\ \ge\
 \sum_r\{\phi_p(n_r)-\phi_p(\max(k_r,h_p))\}. \tag{2}
$$
La desigualdad sigue siendo cierta si falta un nodo de $S$, aunque un sumando puede ser negativo. Al quitar $x$ de los obligatorios, el mínimo baja exactamente $(k_{x\bmod p}-1-h_p)_+$. Si $k_{x\bmod p}>h_p$, se recoloca en una clase de altura $h_p$ que aún admite pasar a $h_p+1$. En el otro caso se conserva el mínimo. Para el dato unitario en $x$, el índice ampliado es el de la proyección fuera de $x$. Por ello, como en B-357 (8), (12),
$$
 v_p B=\max_r(k_r-1)_+,\qquad v_p B_m=(v_p B-h_p)_+. \tag{3}
$$
La primera igualdad se obtiene por Lagrange. En el dato unitario se exige y basta el producto de las distancias al nodo porque el numerador es divisible por todos los demás factores lineales mónicos.

### Un dato concreto

Pongo $e_p=v_pD(S,f)$, $t_p=v_pD_m(S,f)$. Reconstruyo el anexo A del [dictamen de B-357](../../reviews/lectura_divisor357/informe.md). Para el cálculo local uso $R=\mathbb Z_{(p)}$. Despejando los denominadores primos con $p$ en la base correspondiente se conserva la valuación, de modo que el mínimo local es el global en $p$. Se obtiene
$$
 (e_p-q_p)_+\le t_p\le(e_p-h_p)_+,\qquad
 \sum_r\max\{\min(k_r,e_p),e_p-t_p\}\le m. \tag{4}
$$
En efecto, la primera necesidad se deduce multiplicando por $p^{q_p}$ para pasar de binomiales a monomios. Para la suficiencia escribo la clase como $c_r+pu$, $1\le c_r\le p$. Sea $H_r(Y)$ el interpolante de grado $<k_r$ en los índices presentes, o cero en la clase vacía. Sus coeficientes están en $R$ porque los índices son distintos módulo $p$. Al reducir una solución ordinaria para $p^{e_p}f$ por el producto mónico de los factores de esa clase, el resto es $P_r=p^{e_p}H_r((X-c_r)/p)$, de modo que $P_r\in R[X]$. Por el teorema chino se pueden imponer los restos $P_r$ módulo los productos de cada clase, ampliados por $(X-c_r)^{(h_p-k_r)_+}$. Las diferencias entre raíces de clases distintas son unidades, lo que da comaximalidad también para los productos. La reducción por el producto total da grado $\le m$. En cada entero el polinomio resultante difiere de su $P_r$ en un múltiplo de $p^{h_p}$, y $P_r$ vale un múltiplo de $p^{e_p}$ allí. Se puede dividir por $p^{\min(e_p,h_p)}$.

Para la suma de (4), si $e_p=t_p>0$ basta que alguna clase tenga $k_r\ge e_p+1$ por (3), y si $e_p=0$ es inmediata. Además $t_p\le e_p$, pues se puede reducir por el producto mónico de los $d$ nodos y $d-1\le m$. En el caso $t_p<e_p$, para una solución local $A$ con valores $p^{t_p} f$ sobre $S$, escojo $\alpha$ de modo que $P=p^\alpha A\in R[X]$ tenga reducción no nula. Entonces $0<e_p-t_p\le\alpha\le q_p<p$. En cada clase todos los valores enteros de $P$ son divisibles por $p^\alpha$ y en los nodos obligatorios por $p^{e_p}$. Si en $v\le p$ índices distintos módulo $p$ se tiene divisibilidad por $p^v$, en $P(c_r+pY)$ bastan los coeficientes de grados $<v$ módulo $p^v$. La matriz de Vandermonde es invertible en $R$, luego esos coeficientes son divisibles por $p^v$. Así $\bar P$ tiene multiplicidad al menos $v$ en $r$. Aplicando esto con $v=\alpha$ y con $v=\min(k_r,e_p)$ y sumando se obtiene la afirmación.

Para la paridad y $p$ impar, si faltan $g$ índices de una clase de largo $L$, quedan al menos $L-1-2g$ pares consecutivos. La reducción $Q=\bar H_r$ tiene grado $\le e_p$ por la integridad de $P_r$. Si hay algún par, $Q(Y+1)+Q(Y)$ tiene grado $\deg Q$ porque duplica el coeficiente principal, y se anula en los comienzos de esos pares. Por tanto $e_p\ge L-1-2g$. En particular,
$$
 (K_p-1-2g_p-q_p)_+\le t_p(h)
 \le v_p B_m\le(K_p-g_p-\lfloor(m+1-d)/p\rfloor)_+. \tag{5}
$$
El coste común puede exceder al de los signos. En $M=8,S=\{1,3,4,6\},m=3$ el control recupera $v_3 B_m=1$ y $v_3D_m(S,h)=0$.

### El tamaño de la mejora que haría falta

Usaré $\vartheta(X)=\sum_{p\le X}\log p\ll X$ por los binomiales centrales y suma diádica. En $\log(\lfloor X\rfloor!)$ eliminar las potencias superiores cuesta $O(X\sum_{j\ge2}\log j/(j(j-1)))$, eliminar los pisos cuesta $O(\vartheta(X))$. La comparación integral y la suma parcial contra $1/\log x$ dan
$$
 \sum_{p\le X}\frac{\log p}p=\log X+O(1),\qquad
 \sum_{p\in\mathcal P}\frac1p=\log(b/a)+O_a(1/\log M). \tag{6}
$$
También $\pi(X)\ll X/\log X$ separando en $\sqrt X$.

Para $m=\lfloor\lambda M\rfloor$, si $S$ es una unión de una clase por cada $p\in\mathcal P$ y $d=o(M)$, entonces $g_p=0$ y (5)–(6) obligan tanto para la paridad como para el coste común a
$$
 \log (D_m(S,h))_{\mathcal P}
 =\big((1-\lambda)(b-a)+o(1)\big) M\log M. \tag{7}
$$
Por ahorro uniforme entiendo que existen $\gamma,\epsilon>0$ con $\epsilon<\lambda$ tales que el coste logarítmico de los signos es $\le((1-\lambda)(b-a)-\gamma)M\log M$ para cada $M$ grande y cada $S$ de tamaño $\le\epsilon M$. Por (7), ese ahorro implicaría que toda unión ocupa al menos $\delta M$ sitios para algún $\delta>0$ y todo $M$ grande. En sentido inverso, para $S$ arbitrario se puede completar una clase por primo con $\sum g_p$ sitios o menos, luego esa densidad implicaría $\sum g_p\ge\delta M-d$. En (5) se usa $((1-\lambda)M/p-g_p)_+\le(1-\lambda)(M/p-g_p)$ y el error $O(1+d/p)$ para obtener el ahorro. En efecto, por $\log p\ge a\log M$ la resta es de al menos $(1-\lambda)a(\delta M-d)\log M$ y el error total es $O(M^b+d\log M)$, absorbible con $\epsilon$ pequeño y $M$ grande.

Si $a>1/(e-1)$ elijo $1/e<u<v<a/(1+a)$. En el #688 con corte fijo $0<c\le1/e$ se recorren los primos en orden decreciente. Cada fila de $n^u<p\le n^v$ tiene $M=n/p+O(1)$ índices, y $M^a>p$ eventualmente por $a(1-v)>v$. Todo primo auxiliar de la franja ya visitó una clase de índices porque el paso $p$ es invertible en él. La densidad anterior cobraría $\delta M$ sitios ya alcanzados. Así $W/n\ge\delta\log(v/u)-o(1)$ contando una vez cada acierto salvo el primero por sitio. Por (6) y $\pi(n)=o(n)$ quedarían al menos $(1+\log c+\delta\log(v/u)-o(1))n$ huecos. La monotonía daría $\limsup\varepsilon_n\le \exp(-1-\delta\log(v/u))<1/e$. Es el traslado de [B-336 §1](../umbral_filas/informe.md) y [B-357 §5](../denominadores_intervalos/informe.md).

## 2. Un solo sistema de polinomios para toda la franja

Supongamos $1\le d\le m+1$. Para todo $M$ suficientemente grande existe una matriz entera $V$ de tamaño $(m+1)\times d$ con entradas en $[0,M-1]$ tal que, poniendo
$$
 C=EV,\qquad N=\det C,\qquad H=\det(C_1,\ldots,C_{d-1},h),
$$
se cumple simultáneamente
$$
 N H\ne0,\qquad
 v_p(N)=v_p(J),\quad v_p(H)=v_p(J_h),\quad
 v_p(N/H)=v_p D_m(S,h)\qquad(p\in\mathcal P). \tag{8}
$$
Las columnas de $C$ son las evaluaciones de $d$ polinomios y generan sobre $\mathbb Z_{(p)}$ la imagen completa de $E$ en **cada** $p$ de la franja. Por ello, para cualquier dato entero se puede usar el interpolante racional único en esos $d$ polinomios y el denominador mínimo de sus coeficientes en la base de binomiales tiene todas las valuaciones óptimas de la franja. Para los signos basta mirar la última coordenada de Cramer $H/N$ en ese sistema. La matriz puede depender de $S$. La conclusión vale incluso para toda la franja $\sqrt M<p\le M$.

**Prueba.** Sea $L$ una matriz cuyas columnas constituyen una base entera de la imagen de $E$, con $|\det L|=J$. Escribo $E=L A$. Las columnas de $A$ generan $\mathbb Z^d$. Para $p$ fijo, $z_p=p^{t_p(h)}L^{-1}h$ tiene coordenadas en $\mathbb Z_{(p)}$ y reducción no nula. Si $t_p(h)>0$ se sigue de la minimalidad y si es cero se usa $h(x)=\pm1$.

Tomo las entradas de $V$ uniformes e independientes en $\{0,\ldots,M-1\}$. Si una nueva columna de $AV$ debe caer módulo $p$ en un subespacio dado de codimensión $j$, su probabilidad es a lo sumo $(1/p+1/M)^j$. La preimagen por $A$ tiene esa misma codimensión. Fijadas las coordenadas libres, las $j$ restantes tienen cada una un resto exigido. Partiendo de la recta de $z_p$, la probabilidad de que las primeras $d-1$ columnas no completen una base con esa recta está acotada por $\sum_{j\ge1}(1/p+1/M)^j$. Sumada en los primos, la cota es $\log(b/a)+o(1)<1$, por (6). Aquí $\sum_{\mathcal P}1/M=o(1)$ aun con $b=1$. Fijo unas primeras columnas que sirvan para todos. Condicionada a ellas, la última completa el rango simultáneamente con probabilidad al menos $1-\log(b/a)-o(1)$ por el mismo argumento. La probabilidad del suceso conjunto es al menos $(1-\log(b/a))^2-o(1)$.

Ahora $\det(AV)$ es una unidad en cada $p$. Al sustituir la última columna por $L^{-1}h$ la valuación pasa a $-t_p(h)$, por la elección con $z_p$. Esto prueba (8). Una matriz invertible sobre el anillo local conserva el denominador mínimo de las coordenadas de todo dato en la base de la imagen. Si el interpolante así obtenido tuviese menor coste en la base de binomiales, sería un testigo local mejor que el mínimo.

## 3. Por qué completar con los mismos nodos puede costar más de $M\log M$

La fórmula (8) permite combinaciones enteras de columnas. La siguiente construcción mide lo que ocurre al intentar aproximar directamente los dos máximos comunes divisores de §1 mediante pocas ampliaciones por nodos. Incluye la posibilidad de elegir las ampliaciones después de ver $S$.

Fijo $1/(e-1)<a<\beta<b<2/3$, por ejemplo $a=7/12,\ \beta=47/80,\ b=59/100$, y cualquier $0<\lambda<1$. Sean
$$
 P=M^\beta,\qquad K=M/P,\qquad M\le Z=o(P^2),\qquad \Gamma=P^2/Z.
$$
Para todo $M$ grande se pueden elegir $S\subset I$ con $|S|\ll M\Gamma^{-1/3}$ y un conjunto de $\gg\Gamma^{1/3}$ primos de la franja, de tamaño comparable con $P$, con las siguientes propiedades.

1. Un determinante $V(U)$ de §1 con nodos en $[-Z,Z]$ tiene, para todos esos primos con a lo sumo una excepción,
$$
             v_p(V(U))\ge v_p(J)+c K^3. \tag{9}
$$
Para cada $G_f(U)$ de (1) ocurre lo mismo, incluso para todos sus sumandos en los mismos primos. Uso $v_p(0)=+\infty$.
2. En consecuencia, para cualquier familia de $o(\Gamma^{1/3})$ ampliaciones de la primera lista con máximo común divisor $J'$,
$$
 \log(J'/J)_{\mathcal P}\gg \Gamma^{1/3} K^3\log M. \tag{10}
$$
La misma afirmación vale con ambas listas y $J_f$ en lugar de $J$, siempre que el máximo común divisor sea positivo. El lado derecho supera todo múltiplo fijo de $M\log M$ por $\beta<2/3$. La divisibilidad persiste para combinaciones enteras de esos mismos determinantes.
3. En los conjuntos construidos se cumple $\log(B_m)_{\mathcal P}=o(M\log M)$.

**Construcción para una pareja.** Elijo una constante fija $C_0>1$ suficientemente grande. En $(P,C_0P]$ hay $\gg P/\log P$ primos por (6), tomando $\log C_0$ mayor que el error acotado en la diferencia de sumas y usando $p>P$. Esta franja cabe en $\mathcal P$ para $M$ grande. Tomo dos primos distintos $p,q$ de ella. Pongo
$$
 \alpha=(1-\lambda)/(8C_0),\qquad R=\lfloor\alpha K\rfloor,\qquad
 \delta=\alpha\lambda/(32C_0).
$$
Para un origen $s$ módulo $p$ defino
$$
 B_{pq}=\{z\in[-Z,Z]\cap\mathbb Z:\ z\equiv s+jq\pmod p,\quad 0\le j<R\},
 \qquad
 S_{pq}=\{x\in I\setminus B_{pq}:\ x\equiv z\pmod q
                    \text{ para algún } z\in B_{pq}\}. \tag{11}
$$
Se reservan $R$ clases distintas en $p$, puesto que $K=o(P)$. Las clases de $q$ que las tocan en toda la ventana son pocas. En efecto $z=s+jq+tp$ con $0\le s<p$ implica $|t|\ll Z/P$ y $z\equiv s+tp\pmod q$. Por tanto
$$
 |S_{pq}|\ll (Z/P)K=M/\Gamma,\qquad |B_{pq}\cap I|\ll K^2.
$$
En cada clase de $q$ tocada, $S_{pq}$ contiene al menos $\lfloor M/q\rfloor-R$ nodos, ya que cada clase reservada de $p$ quita a lo sumo uno por $pq>M$.

Para un $s$ uniforme y cada $x\in I$ fijo,
$$
 \Pr(x\in S_{pq})\ll 1/\Gamma . \tag{12}
$$
En efecto, si $z=x+t'q\in B_{pq}$, entonces $|t'|\le 2Z/P$ y $s\equiv x+(t'-j)q\pmod p$. La diferencia $t'-j$ solo admite $O(Z/P)$ valores.

**Muchas parejas en el mismo $S$.** Elijo $l=\lfloor c_0\Gamma^{1/3}\rfloor$ primos de la franja auxiliar con $c_0$ pequeño. Hay suficientes por $\Gamma\le P^2/M$. Para cada pareja no ordenada uso una sola orientación, por ejemplo $p<q$, y un origen independiente. Pongo $S=\bigcup S_{pq}$. Siempre $d\ll l^2M/\Gamma$. Para una pareja concreta, fijado su origen, su propio conjunto no aporta nada a $S\cap B_{pq}$. Por (12) el tamaño esperado de esa intersección es $\ll K^2 l^2/\Gamma$. La cantidad esperada de parejas en las que
$$
                    |S\cap B_{pq}|>\delta K^2 \tag{13}
$$
es $\ll_\delta l^4/\Gamma$. Tomando $c_0$ suficientemente pequeño existe una elección con a lo sumo $l/4$ de ellas. Se retira un extremo de cada pareja que cumpla (13), conservando el $S$ inicial. Quedan $\gg\Gamma^{1/3}$ primos y en todas sus parejas se tiene la cota opuesta.

**Coste para la pareja.** Tomo una de esas parejas y escribo $B_{pq}=B_0$. Para una ampliación de la primera lista pongo $U'=U$ y para la segunda $U'=U\setminus\{x\}$ con cualquiera de los $x\in S$. En ambas $|U'|=m+1$ y falta a lo sumo un nodo de $S$. En (2) solo la clase de ese posible nodo puede tener un sumando negativo, de magnitud a lo sumo $K+1$ por $\phi_p(n+1)-\phi_p(n)=n-h_p$ y $k_r\le K+1$. La misma observación vale en $q$.

* Si $|U\cap B_0|\le2\delta K^2$, se tiene $h_p\ge\lambda K/(2C_0)$ por $d=o(M)$. Sobre las $R$ clases reservadas, la suma de $(h_p-n_r)_+$ es al menos $R h_p-2\delta K^2\gg K^2$. Cuando $n_r<h_p$ necesariamente $k_r\le h_p$, pues falta a lo sumo un nodo. Entonces el sumando de (2) es al menos $(h_p-n_r)^2/2$. Por Cauchy en las $R\le K$ clases, incluso restando $O(K)$, el exceso es $\gg K^3$ en $p$.
* Si $|U\cap B_0|>2\delta K^2$, al menos $\delta K^2$ nodos de $U'$ en $B_0$ son nuevos, pues $|S\cap B_0|\le\delta K^2$ y cualquier nodo suprimido pertenece a $S$. Todos caen en clases de $q$ con
$$
 k_r-h_q\ \ge\ (1-\lambda)M/q-R-2\ \ge\ 4\alpha K
$$
eventualmente. Cada incremento a partir de $k_r$ cuesta al menos $4\alpha K$ en (2) para $q$. La falta de un nodo puede absorber un incremento y costar $O(K)$ más. Se obtiene $\gg K^3$ en $q$.

La prueba elige el mismo primo para cada sumando de (1) porque la disyuntiva usa $U$. Así dos primos de la selección final nunca pueden incumplir (9) en el mismo determinante. Esto prueba (9) y, descartando a lo sumo una excepción por ampliación, (10). Para la segunda lista se usa además $J_f\mid J$.

**El coste real para estos conjuntos.** Las diferencias de $S_{pq}$ ocupan $O(Z/P)$ restos en $q$ por la descripción $s+tp$ de (11). Como están en $[-M,M]$, resulta $|S_{pq}-S_{pq}|\ll M/\Gamma$. Para cualquier conjunto $A\subseteq I$ y cada primo $w$, una clase de tamaño máximo $k$ aporta $(k-1)_+$ diferencias distintas no nulas divisibles por $w$, restando un nodo de la clase. Al sumar en $w$ cada diferencia paga a lo sumo $\log M$. Luego por (3), si $S=\bigcup_{i=1}^{t} A_i$,
$$
 \log(B_m)_{\mathcal P}\le\log B_{\mathcal P}
 \le \sum_{i=1}^{t}|A_i-A_i|\log M+t\,\vartheta(M^b). \tag{14}
$$
Aquí el segundo término permite una unidad por pieza y primo. En (11) tenemos $t\ll\Gamma^{2/3}$, luego el primero es $O(M\Gamma^{-1/3}\log M)$ y el segundo $o(M)$ por $b+2(2\beta-1)/3<1$.

**Qué se refuta.** Si se completan **por separado** los máximos comunes divisores de §1 con una sola familia pequeña de nodos acotados, no hay una aproximación uniforme ni al nivel de $M\log M$. Un posible cociente de dos aproximaciones malas puede tener cancelaciones. Tampoco se excluyen nodos enormes. Para $J$, por ejemplo, se pueden tomar las ampliaciones óptimas distintas por primo y ensamblar cada nodo adicional por restos chinos módulo todos los $p^2$. El §2 evita esa altura de los nodos usando combinaciones enteras.

## 4. Una matriz simultánea pequeña puede producir denominadores enormes fuera de la franja

En (8), para $N/H$ reducido, se tendría la cota
$$
 \log(D_m(S,h))_{\mathcal P}
 \le \log|N/H|+\log\!\big(|H|/\gcd(N,H)\big).
$$
El segundo sumando se refiere solo a primos exteriores. Probaré que puede tener tamaño $(1/2+o(1))M\log M$ aun cuando $|\log|N/H||=O(\log^3 M)$, se cumpla (8) para **todos** los primos $\sqrt M<p\le M$ y $D_m(S,h)=1$. Incluso el único polinomio interpolante elegido por el sistema de §2 puede pagar ese tamaño de denominador en la base de binomiales. La afirmación es de existencia de sistemas malos entre los permitidos por (8).

Tomo $m=s=\lfloor M/2\rfloor$, $r=\lfloor M/4\rfloor$, $d=\lfloor\log_2 M\rfloor$ y $S=\{s,\ldots,s+d-1\}$. Sean $L$ las columnas de $E$ de órdenes $0,\ldots,d-1$ y $Y$ las de órdenes $r,\ldots,r+d-2$. Como $\det L=1$, se cumple $B_m=D_m=1$. Sea $U$ una matriz $d\times d$ de entradas uniformes independientes entre $0$ y $M-1$. Elijo
$$
              C=[Y,0]+LU. \tag{15}
$$
Las dos listas de órdenes son disjuntas y caben en el grado permitido. Así $C$ tiene la forma de §2. Tras multiplicar por $L^{-1}$ su parte aleatoria sigue siendo la matriz $U$ original y la parte fija solo traslada los residuos. La prueba probabilística de §2 con $h'=L^{-1}h$ se aplica sin cambio y da (8) con probabilidad acotada inferiormente por una constante positiva.

### 4.1. Tamaño de los menores

Sea $A=\log\binom sr=(M/2)\log 2+O(\log M)$ por el binomial central. Todo menor de orden $k$ de $F=L^{-1}Y$ es no nulo y tiene valor absoluto
$$
                       \exp(kA+O(d^2\log M)). \tag{16}
$$
En efecto, completando con columnas coordenadas y multiplicando por $L$, su valor absoluto es el de un determinante de $d$ columnas de $E$, con $k$ altas y las restantes bajas. En la columna de orden $j$ se saca $\binom sj$ como factor y queda, en la fila $0\le i<d$,
$$
               \frac{\binom{s+i}j}{\binom sj}
               =\prod_{\ell=1}^i\frac{s+\ell}{s+\ell-j}.
$$
Al multiplicar la columna por $\prod_{\ell=1}^{d-1}(s+\ell-j)$ quedan polinomios enteros de $j$ de grados $d-1-i$ con coeficientes dominantes no nulos. El determinante es un entero no nulo por Vandermonde. El producto de los denominadores introducidos es $\le M^{d^2}$ y la cota superior tras sacar los factores se obtiene por expansión. Para los órdenes altos $\log\binom sj=A+O(d\log M)$ y para los bajos es $O(d\log M)$. Esto prueba (16). Si se perturba $F$ con las primeras $d-1$ columnas de $U$, en cada menor la suma de las contribuciones que usan alguna entrada nueva está acotada en valor absoluto por $\exp((k-1)A+O(d^2\log M))$. Se ve expandiendo en menores complementarios de las dos matrices. Por tanto (16) y la no anulación siguen valiendo para la matriz perturbada, uniformemente en todas las elecciones.

Se cumple además
$$
 \log|H|=(d-1)A+O(d^2\log M),\qquad
 |N|\le\exp((d-1)A+O(d^2\log M)). \tag{17}
$$
Para $H$ sin perturbación, los signos de la expansión por $h$ coinciden porque $S$ es consecutivo y los menores de $Y$ al quitar una fila son positivos. En efecto, se saca de cada fila $\binom xr$ y quedan los polinomios $(x-r)\cdots(x-r-j+1)/((r+1)\cdots(r+j))$ de grados crecientes $j=0,\ldots,d-2$. El Vandermonde positivo y los denominadores de logaritmo total $O(d^2\log M)$ dan la cota inferior. La perturbación en estas columnas tiene entradas de tamaño $\exp(O(d\log M))$ y al usar al menos una queda como máximo $\exp((d-2)A+O(d^2\log M))$. La cota superior para ambos determinantes se obtiene por expansión.

### 4.2. Evitar la cancelación aritmética

Condiciono por las primeras $d-1$ columnas de $L^{-1}C$ y sea $w$ su vector de cofactores, de modo que $H=w\cdot h'$ y $N=w\cdot U_d$. Elijo la coordenada de $w$ de mayor valor absoluto. Es al menos $|H|/\|h'\|_1$, con $\|h'\|_1\le\exp(O(d^2\log M))$ por cofactores de $L$. Fijando las demás entradas de $U_d$, a lo sumo una elección da $|N|<\max_i|w_i|/3$. Así, salvo probabilidad $1/M$, el logaritmo del cociente real tiene valor absoluto $O(d^2\log M)$.

Uso la siguiente estimación elemental. Para un vector entero primitivo $v$, un entero $R_0\ne0$ de $\log |R_0|\ll Md$ y un vector $X$ de entradas independientes uniformes en intervalos de $M$ enteros consecutivos,
$$
                       \mathbb E\log\gcd(v\cdot X,R_0)\ll\log M. \tag{18}
$$
Para cada $p^j\mid R_0$ una entrada de $v$ es unidad módulo $p$, luego la probabilidad de divisibilidad es a lo sumo $p^{-j}+M^{-1}$. La suma ponderada es a lo sumo
$$
             \sum_{p\mid R_0}\frac{\log p}{p-1}+M^{-1}\log|R_0|.
$$
La segunda parte es $O(d)$, y en la primera se separa en $p=Md$, usando (6) por debajo y $\sum_{p\mid R_0}\log p\le\log|R_0|$ por encima. Se admite $v\cdot X=0$.

Para justificar la aplicación a $w$, pruebo por inducción que el máximo común divisor de los menores máximos de cualquier submatriz $(k+1)\times k$ de las primeras $d-1$ columnas de $L^{-1}C$, o de su traspuesta, tiene logaritmo esperado $O(k\log M)$. Para $k=0$ es uno como divisor. De las primeras $k-1$ filas se toma el vector de cofactores $w_0$. El máximo común divisor $g_0$ de sus entradas corresponde al caso anterior, con orientación opuesta. Se fija también la fila $k$, cuyo producto escalar con $w_0$ es no nulo por (16). Los menores de interés incluyen ese producto y el obtenido con la última fila en su lugar. Tras dividir ambos por $g_0$, (18) con $v=w_0/g_0$ añade a $\mathbb E\log g_0$ a lo sumo $O(\log M)$, con constante uniforme por (16). Esto cierra la inducción.

En particular $\mathbb E\log\gcd_i(w_i)\ll d\log M$. Aplicando (18) una vez más a $H,N$ tras retirar ese divisor, por (17) resulta
$$
                         \mathbb E\log\gcd(N,H)\ll d\log M .
$$
Por Markov puedo exigir $\log\gcd(N,H)=O(d\log M)$ a la vez que (8) y la cota para $|\log|N/H||$, tomando la constante suficientemente grande. De (17) y $d=\lfloor\log_2 M\rfloor$ se concluye
$$
              \log\frac{|H|}{\gcd(N,H)}
              \sim\log\frac{|N|}{\gcd(N,H)}
              \sim\tfrac12 M\log M. \tag{19}
$$

Si $T$ despeja los coeficientes binomiales del interpolante de (15), las primeras $d-1$ coordenadas de Cramer multiplicadas por $T$ son enteras, por las columnas de órdenes altos. Las bajas exigen entonces $T U_{id} H/N\in\mathbb Z$ para cada $i$. Algún $U_{id}$ es no nulo y menor que $M$, por $N\ne0$. El coste es como mínimo el de $|N|/\gcd(N,H)$ dividido por $M$, y como máximo $|N|$ tomando el menor $T$ positivo. Por (8) todo este coste proviene de fuera de la franja. Sin la restricción a ese sistema de polinomios el dato se interpola con denominador uno. Queda así aislada la dificultad de inferir una cota local a partir del tamaño real del cociente.

## 5. Error de truncar los costes ordinarios por separado

Vuelvo a $1/2<a<b<1$, $m=\lfloor\lambda M\rfloor$, $0<\lambda<1$ fijo y $0\le \rho=d/M\le\lambda/8$. Elijo $\eta>0$ con $20\eta<\min(2a-1,1-b)$. El error del dato $f$ y su máximo son
$$
 \Delta_p(f)=t_p-(e_p-q_p)_+,\qquad
 \Delta_p^*=\max_{f:S\to\mathbb Z}\Delta_p(f)
            =v_pB_m-(v_pB-q_p)_+ . \tag{20}
$$
En efecto si $h_p\ge q_p$ todos los errores son cero por (4). Si $h_p<q_p$, el mayorante $(e_p-h_p)_+-(e_p-q_p)_+$ crece débilmente en $e_p$, y el dato unitario en una clase de tamaño máximo alcanza la cota por (3) y su prueba. Para $S=\varnothing$ se usa directamente el dato vacío.

Pruebo las dos estimaciones uniformes
$$
 \begin{split}
 \sum_{p\in\mathcal P:\ \Delta_p^*>0}\log p
    &\ll M^b(\sqrt\rho+M^{-\eta}),\\
 \sum_{p\in\mathcal P}\Delta_p^*\log p
    &\ll M^b(\sqrt\rho+\rho\log\log M+M^{-\eta}).
 \end{split} \tag{21}
$$
La primera permite eliminar el término por distribución de las ocupaciones en casi todos los primos para $d=o(M)$, incluso para los datos elegidos al final. La segunda cota es $o(M^b\log\log M)$ en esas sucesiones. El anexo A de B-357 da $O(d\log M+M^b)$, que puede ser mayor por una potencia. El §7 prueba que la segunda estimación no se puede sustituir por $O(M^b)$.

Para sumar por bloques tomo $M^a/2\le P\le M^b$, $P<p\le2P$, $K=M/P$, $D=P^2/M$ y
$$
             l_p=\#\{r:k_r>\lambda M/(2p)\}.
$$
Aquí $D$ sin argumentos es una escala de cardinalidad. Usaré dos cotas que se demuestran en §6,
$$
 \sum_{P<p\le2P}\min(l_p,D M^\eta)\ll \rho PD/\log M,\qquad
 \sum_{P<p\le2P}l_p\ll \rho PD\,\log\log M/\log M. \tag{22}
$$

Si $\Delta_p^*>0$, entonces $h_p<q_p$. Para $M$ grande se tiene $h_p\ge\lambda M/(2p)$ uniformemente, por $d\le\lambda M/8$ y $K\to\infty$. La definición de $h_p$ aplicada en $q_p$ y en $h_p+1$ da
$$
 (m\bmod p)+1<\sum_r(k_r-q_p)_+\le(K+1)l_p,\qquad
 m+1<p(h_p+1)+(K+1)l_p .
$$
Por ello
$$
                \Delta_p^*\le q_p-h_p\le1+2l_p/D. \tag{23}
$$
La primera desigualdad de (23) se usa solo con $\Delta_p^*>0$.

Sea $\xi=\max(\sqrt\rho,M^{-\eta})$. Para $l_p\ge\xi D$ la primera cota de (22) da peso logarítmico $\ll\rho P/\xi$. Para los demás primos con error positivo, $0\le m-pq_p<2\xi P$ y $q_p\asymp_\lambda K$. Fijado $q_p$, el primo pertenece a un intervalo de longitud $O_\lambda(\xi D)$, que podemos ampliar a longitud $C_\lambda\xi D\ge M^\eta$. La cota elemental de §6.1 con paso uno da $O_\lambda(\xi D/\log M)$ primos en cada intervalo. Sumando en los $O(K)$ cocientes, el peso logarítmico es $\ll \xi P$. Esto prueba la primera de (21) en el bloque. La segunda sale de (23) sumando también la segunda de (22). Se termina con $P=M^b/2,M^b/4,\ldots$, recortando el último bloque. Los errores se suman geométricamente.

## 6. Dos estimaciones para los residuos muy poblados

La primera de (22) usa el principio de [B-339 §§3–6](../union_escalas/informe.md) para soportes cortos. Para justificar la uniformidad y la segunda cota doy la prueba, contando los primos de cada arco por rectas paralelas. El factor $\log\log M$ de la parte sin recorte se origina al permitir pocos índices de recta coprimos con el paso.

### 6.1. Criba en una progresión

Sea $M^\eta\le X\le M$, $1\le s\le M$, $\gcd(s,w)=1$. En un intervalo real de longitud $X$, el número de enteros $t$ con $w+st$ primo mayor que $X^{1/4}$ es
$$
                       \ll_\eta \frac{s}{\varphi(s)}\frac X{\log M}. \tag{24}
$$
Uso la criba cuadrática de Selberg con $z=X^{1/4}$ y
$$
 G_0=\sum_{\substack{d\le z\\(d,s)=1}}\frac{\mu^2(d)}{\varphi(d)},\quad
 y_d=\frac{\mu(d)}{\varphi(d)G_0}\,1_{d\le z,\ (d,s)=1},
 \qquad b_d=d\sum_{d\mid v}\mu(v/d)y_v .
$$
Aquí $\mu$ es la función de Möbius y $\varphi$ la de Euler. Agrupando por el radical se obtiene $G_0\ge\sum_{n\le z,(n,s)=1}1/n\ge(\varphi(s)/s)\log z$. Para lo último se separa de cada $n$ la parte con primos divisores de $s$, cuya serie de recíprocos suma $s/\varphi(s)$. Se tiene $b_1=1$, $b_d=0$ salvo para $d\le z$ libre de cuadrados y primo con $s$, y $|b_d|\le d/\varphi(d)\le\tau(d)$ en el resto, extrayendo el factor $1/\varphi(d)$ de la suma. Por inversión $\sum_{d:v\mid d} b_d/d=y_v$. Al sumar $(\sum_{d\mid w+st}b_d)^2$ la cuenta de cada progresión es $X/[d,e]+O(1)$ para los índices con peso no nulo, donde $[d,e]$ es su mínimo común múltiplo. El coeficiente de $X$ es $\sum_v\varphi(v)y_v^2=1/G_0$ por $\sum_{v\mid n}\varphi(v)=n$. El error es $O(z^2(1+\log z)^2)$ por suma de divisores. Cada primo pedido aporta uno. Esto prueba (24).

También $s/\varphi(s)\ll\log\log M$, separando los primos en $\log M$. Por debajo se usa $\sum_{p\le x}1/p=\log\log x+O(1)$ por suma parcial en (6), y por encima hay a lo sumo $\log M/\log\log M$ divisores primos. Usaré $\tau(v)=M^{o(1)}$ para $0<|v|\le M^{O(1)}$, pues para cualquier $\epsilon>0$ basta $j+1\le2^j\le p^{\epsilon j}$ en los primos grandes y se absorben los restantes con una constante.

### 6.2. Número de frecuencias en un arco

Parto el círculo en arcos de longitud $1/M$ y considero las frecuencias $h/p$, $1\le h<p$, del bloque. En un arco centrado en $\theta$ tomo un vector no nulo más corto
$$
       (s/P,K(s\theta-u)),\qquad (s,u)\in\mathbb Z^2
$$
de la red así parametrizada y denoto su longitud por $\ell$. Por el palomar aplicado a los múltiplos de $\theta$ hasta $\lceil\sqrt M\rceil$, $\ell\ll1/\sqrt D$. Puedo suponer $s>0$ pues $s=0$ daría longitud al menos $K$. Así $s\le P\ell\ll\sqrt M<P$ para $M$ grande y $\gcd(s,u)=1$ por minimalidad.

Para una frecuencia del arco, con representante de $h$ adecuado, $(p/P,K(p\theta-h))$ tiene longitud a lo sumo tres. Por determinante
$$
              0<|j|=|pu-sh|\le3D\ell,\qquad (j,s)=1. \tag{25}
$$
Se usan $s<p$ y que $h/p$ es reducida. Para cada $j$ las soluciones $(p,h)$ forman una recta con paso primitivo $(s,u)$ y su parámetro entero está en un intervalo de longitud a lo sumo $6/\ell$. Si hay puntos, $1/(3D)\le\ell\ll1/\sqrt D$. Así $X=6/\ell$ está en el rango de (24) eventualmente y $p>X^{1/4}$. Para cada recta se obtienen $\ll(s/\varphi(s))/(\ell\log M)$ frecuencias.

Siempre hay $O(D\ell)$ índices, así que cualquier arco contiene
$$
                       O(D\log\log M/\log M) \tag{26}
$$
frecuencias. Llamo regular al arco si $D\ell\ge M^\eta$. En ese caso hay $\ll D\ell\varphi(s)/s$ índices admisibles por inclusión y exclusión, con error $O(\tau(s))$ absorbido. La cota del arco regular baja a $O(D/\log M)$. En los otros arcos, por (25),
$$
       h\equiv -j s^{-1}\pmod p,\qquad
       1\le s\le Y=\lfloor K M^\eta\rfloor,\quad 0<|j|\le3M^\eta. \tag{27}
$$

### 6.3. De las frecuencias a las cuentas

Escribo $e(t)=\exp(2\pi i t)$, $g=1_S-\rho$ en $I$, $F(\theta)=\sum_{x\in I}g(x)e(-x\theta)$ y $g_{p,r}=k_r-\rho L_r$. En cada arco $A$,
$$
 \sup_A |F|^2\le M\int_A |F|^2+2\int_A |F'||F|.
$$
Al sumar se obtiene $O(Md)$ por Parseval, $\|F\|_2^2\le d$ y $\|F'\|_2\le2\pi M\|F\|_2$. Por (26) y ortogonalidad, con $F(0)=0$,
$$
       \sum_p p\sum_r |g_{p,r}|^2
       =\sum_{p,h\ne0}|F(h/p)|^2
       \ll P^2d\,\log\log M/\log M. \tag{28}
$$
Con solo frecuencias en arcos regulares la suma de Fourier se acota sin $\log\log M$. Cada clase contada en $l_p$ tiene $g_{p,r}\ge\lambda M/(4p)$ por la cota de $\rho$. Esto da la segunda de (22).

Para la primera retiro las frecuencias de (27) por el argumento de [B-339 §6.2](../union_escalas/informe.md). Para un $p$ dado sea $R_*$ el máximo número de pares $1\le s,t\le Y$ con $s^{-1}+t^{-1}=v\bmod p$. Para $v=0$ no hay pares porque $2Y<p$. En el otro caso, el palomar con $L=\lceil\sqrt{p/Y}\rceil$ da $1\le d_0\le L$ y $0<|r_0|\le p/L$ con $r_0\equiv d_0 v^{-1}\pmod p$. Resulta
$$
 d_0 st-r_0(s+t)=np,\qquad |n|\ll Y^{3/2}/\sqrt p,\qquad
 (d_0s-r_0)(d_0t-r_0)=r_0^2+nd_0p .
$$
El último entero no es cero módulo $p$ y tiene altura polinómica. Contar divisores para cada $n$ da $R_*\ll M^{o(1)}(1+Y^{3/2}/\sqrt p)$.

Sea $b_p$ una función sobre $\mathbb Z/p\mathbb Z$ soportada en a lo sumo $D M^\eta$ residuos. Uso normas de conteo y $\widehat b_p(h)=\sum_r b_p(r)e(-hr/p)$. Para $j$ de (27), la cuarta potencia de la norma $\ell^4$ de $\sum_s c_s e(js^{-1}r/p)$ en $r$ es a lo sumo $p R_*(\sum_s|c_s|^2)^2$ por ortogonalidad y Cauchy agrupando por $v$. Por dualidad y Hölder,
$$
 \sum_{s\le Y}|\widehat b_p(-js^{-1})|^2
 \le (p R_*)^{1/2}\|b_p\|_{4/3}^2
 \le (p R_* D M^\eta)^{1/2}\|b_p\|_2^2.
$$
Tras sumar en $j$ el factor relativo a $p\|b_p\|_2^2$ queda acotado por
$$
 M^{3\eta/2+o(1)}(1/K+M^{3\eta/2}/\sqrt D)^{1/2}\ll M^{-\eta}
$$
por la elección de $\eta$. Al escribir $\sum_{p,r} g_{p,r}\overline{b_p(r)}$ por Fourier aparecen productos $F(h/p)\overline{\widehat b_p(h)}/p$. Aplico Cauchy por separado en arcos regulares y en los demás. En los primeros uso la cota sin $\log\log M$ y Parseval para $b_p$. En los segundos (28) y el ahorro recién obtenido absorben $\log\log M$. En conjunto
$$
 \left|\sum_{p,r}g_{p,r}\overline{b_p(r)}\right|^2
 \ll \frac{P^2d}{\log M}\sum_p\frac{\|b_p\|_2^2}{p}.
$$
Tomando $b_p(r)=p g_{p,r}$ en $\min(l_p,\lfloor D M^\eta\rfloor)$ restos de los contados y cero en los demás, la suma a la derecha sin el prefactor coincide con el valor antes de elevar al cuadrado. Se divide si es positivo. Con la misma cota inferior de $g_{p,r}$ se obtiene la primera de (22), pues $\lfloor D M^\eta\rfloor\ge D M^\eta/2$.

## 7. El error puede superar la escala $M^b$ para los signos

Fijados $1/2<a<b<1$ y $0<\lambda<1$, sea $\sigma=\sigma(M)\to0$ con $\sigma\ge1/\log\log M$. Para cada $M$ suficientemente grande construiré un conjunto $S$ de densidad $(2+o(1))\sigma$ con
$$
          \sum_{\mathcal P}\Delta_p(h)\log p
             \gg \sigma^2 M^b\log\log M. \tag{29}
$$
Por ejemplo $\sigma=(\log\log M)^{-1/4}$ hace divergir el cociente por $M^b$. Dada cualquier función positiva $\omega(M)\to0$, tomar $\sigma=\max(\omega^{1/4},1/\log\log M)$ refuta un mayorante $O(\omega M^b\log\log M)$ uniforme para sucesiones de densidad tendente a cero sin otra hipótesis. No afirmo que el exponente de la densidad en (21) sea óptimo.

Elijo $C_0$ fijo como en §3, $P=M^b/C_0$, $K=M/P$, $L=\lceil K\rceil$. El producto $Q$ de los primos $\le c_1\log M$ es $\le M^{(1-b)/2}$ para $c_1>0$ suficientemente pequeño por $\vartheta(x)\ll x$. Tomo como $s$ el menor múltiplo de $Q$ que es $\ge K/\sigma$. Entonces $s\sim K/\sigma=o(P)$ y
$$
        s/\varphi(s)\ge \prod_{\ell\mid Q,\ \ell\ {\rm primo}}(1-1/\ell)^{-1}
                  \ge\sum_{j\le c_1\log M}1/j\gg\log\log M.
$$
Para algún resto unidad $u\bmod s$, los primos $P<p\le C_0 P$ con $p\equiv u\bmod s$ tienen peso logarítmico $\gg P/\varphi(s)$ por el palomar y (6). Tomo
$$
           S=\{x\in I:\ 1\le (xu^{-1}\bmod s)\le2L\}. \tag{30}
$$
Como $2L<s$ eventualmente, $|S|=2LM/s+O(L)$, de la densidad anunciada.

En cada uno de esos primos, si el primer representante $c\in[1,p]$ satisface $1\le cu^{-1}\bmod s\le L$, toda su clase pertenece a $S$. En efecto el paso $p$ añade uno en esa coordenada y el largo es $\le L$. El número $l$ de estos representantes satisface $l\ge L\lfloor p/s\rfloor\gg\sigma p$. Para los signos se tiene $K_p-1\le e_p\le K_p$ por §1 y cada una de las $l$ clases tiene $k_r\ge e_p$. La suma de (4) da
$$
                 p(e_p-t_p)+lt_p\le m .
$$
Como $e_p-m/p\gg_\lambda M/p\gg_{\lambda,C_0}K$ para $M$ grande y $l<p$, esto implica
$$
 \Delta_p(h)=t_p-e_p+\lfloor m/p\rfloor
 \ \ge\ \frac{l}{p-l}(e_p-m/p)-1\gg\sigma K .
$$
Al sumar se obtiene (29) por $s\sim K/\sigma$. La cantidad de primos que intervienen tiende a infinito. Esta construcción produce muchas clases completas en un subconjunto de primos. Elegir $u$ después del recuento evita suponer una distribución de los primos en la clase de uno con módulo creciente.

En toda la franja $p>s$ para $M$ grande. En cada clase de $p$, cada tramo de $s$ índices consecutivos visita todos los restos módulo $s$. Por eso $k_r\le 2L((M/p+1)/s+1)$. Como $2L/s\to0$ y $h_p\ge\lambda M/(2p)$, se obtiene $v_pB_m\le2L+1$. Así $\log(B_m)_{\mathcal P}=O(L M^b)=O(M)$ en este ejemplo. En particular tampoco (29) contradice un ahorro de primer orden.

### 7.1. Una separación adicional entre los signos y el coste común

Sea $0<\lambda<1/2$ y $\tau\to0$ con $\tau\log M\to\infty$. Tomo la unión de los múltiplos pares de $p$ en $I$ para $M^{b-\tau}<p\le M^b$. Tiene tamaño $O(\tau M)=o(M)$ por (6) y suma parcial uniforme. Allí $h$ es constante y $D_m(S,h)=1$. Para cada primo usado, en cambio, $v_pB_m\ge (1/2-\lambda)M/p-O(1)$ por (3). Por tanto
$$
                  \log (B_m)_{\mathcal P}
                  \ \ge\ (1/2-\lambda-o(1))\,\tau M\log M .
$$
La separación no admite un error de tamaño $O(M)$ y se da aun con $\lambda$ fijo. No decide el ahorro con franja fija de (7).

## 8. Un solo polinomio de grado mucho menor para detectar el coste

Los resultados anteriores permiten trabajar con una única suma racional. Para un dato entero $f$, $F_S(X)=\prod_{x\in S}(X-x)$ y $g\in\mathbb Z[X]$, escribo
$$
       A_g(f)=\sum_{x\in S}\frac{g(x)f(x)}{F'_S(x)},\qquad
       C_g(f)=\operatorname{den}\big(m!\,A_g(f)\big), \tag{31}
$$
donde el denominador reducido es positivo, con $\operatorname{den}(0)=1$. Mantengo las hipótesis de §5, $d>0$, y tomo $0\le\theta\le\eta/2$. Se puede elegir **un solo** $g$ de coeficientes en $\{0,\ldots,\lceil M^b\rceil-1\}$, grado $<T$, con
$$
 \begin{gathered}
 0\le\log(D_m(S,f))_{\mathcal P}-\log(C_g(f))_{\mathcal P}
 \ll dM^{-\theta}+M^b(\sqrt\rho+\rho\log\log M+M^{-\eta}), \\
 T=\lceil M^{b+\theta}\rceil \quad\text{para cualquier } f,\\
 T=\lceil M^{2b-1+\theta}\rceil
 \quad\text{para los signos si }S\text{ contiene una clase completa por primo}.
 \end{gathered} \tag{32}
$$
El polinomio puede depender del dato. En el último caso con $b=59/100$, $\theta=0$ da grado $<\lceil M^{9/50}\rceil$ y error $O(d+M^b)$. Un $\theta>0$ permitido da error $O(M^{1-\theta})$. La suma (31) mide una obstrucción a interpolar, no construye por sí sola el interpolante.

**Número de coeficientes necesario en un primo.** Sean $H_f$ el interpolante ordinario de grado $<d$ y $\bar P$ la reducción de $p^{e_p}H_f$ en $\mathbb F_p[X]$. La división mónica por $F_S$ muestra que $p^{e_p}H_f\in\mathbb Z_{(p)}[X]$. Si $e_p>0$, $\bar P\ne0$ por minimalidad y
$$
        j_p=d-1-\deg\bar P,\qquad
        0\le j_p<\sum_r(k_r-e_p)_+. \tag{33}
$$
En efecto, la prueba de multiplicidad de (4) da $\deg\bar P\ge\sum_r\min(k_r,e_p)$. Por Lagrange, $A_g(f)$ es el coeficiente de $X^{d-1}$ en el resto de $g H_f$ módulo $F_S$. Por tanto $p^{e_p}A_g(f)$ es localmente entero. Su reducción, como forma lineal en los coeficientes de $g$, vale cero en $1,X,\ldots,X^{j_p-1}$ y es no nula en $X^{j_p}$. Para este último monomio el producto con $\bar P$ ya tiene grado $d-1$ y no necesita reducción. Esto prueba también que $j_p$ es el menor grado que detecta la valuación ordinaria completa.

Para cualquier $g$ vale $v_p C_g(f)\le(e_p-q_p)_+$ porque $v_p(m!)=q_p$. En todos los primos con $e_p>q_p$ y $j_p<T$ se puede lograr a la vez la igualdad. Se sortean los $T$ coeficientes con la ley uniforme independiente indicada. Por (33), la probabilidad de anular la forma en un primo es a lo sumo $1/p+1/\lceil M^b\rceil$. La suma de esas cotas es $\le\log(b/a)+o(1)<1$ por (6). Fijo un $g$ que no la anule en ninguno.

**Coste de los primos omitidos.** En el bloque de §5, si $e_p>q_p$, el lado derecho de (33) es $\le(K+1)l_p$. Para los signos con una clase completa se tiene $K_p-1\le e_p\le K_p$, de modo que el mismo lado es $\le2l_p$. En particular $j_p\ge T$ exige, respectivamente,
$$
 l_p\gg D M^\theta (M^b/P)^\nu,\qquad
 \nu=1\ \text{en general},\qquad \nu=2\ \text{con las clases completas}.
$$
Aquí $D=P^2/M$, $K=M/P$. Por la primera de (22), el peso logarítmico de estos primos es
$$
            \ll \rho P\big(M^{-\eta}+M^{-\theta}(P/M^b)^\nu\big).
$$
Cada pérdida en el exponente truncado es $\le K$ por (3). Al sumar en los bloques se pierde $O(d(M^{-\eta}\log M+M^{-\theta}))=O(dM^{-\theta})$. Añadiendo (21) se obtiene (32).

### 8.1. Dos puntos opuestos y el límite de usar solo el primer momento

Para los signos, la suma de (31) se obtiene aplicando $g(Z\,d/dZ)$ en $Z=1$ al polinomio
$$
 R_S(Z)=\sum_{x\in S}\frac{(-1)^x Z^x}{F'_S(x)} .
$$
En $Z=-1$ tiene multiplicidad exactamente $d-1$. En efecto, la derivada de orden $i$ allí es $(-1)^i$ veces la suma de Lagrange con el factorial descendente $x(x-1)\cdots(x-i+1)$ en el numerador. Da cero para $i<d-1$ y $(-1)^{d-1}$ para $i=d-1$. En el punto opuesto, en cambio, puede anularse el término de orden cero aunque el coste sea grande.

Para verlo tomo $M$ impar, $c=(M+1)/2$ y la unión de las clases de $c-1,c+1$ para cada primo $M^{b-\tau}<p\le M^b$, con $\tau$ como en §7.1. Su tamaño es $O(\tau M)=o(M)$. La reflexión $x\mapsto 2c-x$ conserva los signos e intercambia las clases, sin punto fijo en $S$. Así $d$ es par y los sumandos de $A_1(h)$ se cancelan dos a dos, pues $F'_S(2c-x)=-F'_S(x)$. Sin embargo (5) y (6) dan
$$
             \log(D_m(S,h))_{\mathcal P}
                 \ge(1-\lambda-o(1))\tau M\log M .
$$
En el caso pequeño $M=17,\ p=5,\ S=\{3,5,8,10,13,15\}$ se obtiene $A_1(h)=0$, $A_X(h)=2/525$ y $e_5=2$. Con $m=8$ se tiene $v_5D_m=1$. Por tanto el dato constante $g=1$ puede perder la señal que recupera el término lineal.

La condición de clase completa de (32) es la que interesa en una hipotética sucesión que impidiera el ahorro. Además, $C_g$ para **cualquier** $g$ está acotado en la franja por el coste de interpolación. Por (7) y (32), para comprobar un margen de primer orden basta estudiar el denominador de (31) sobre la familia indicada de polinomios cortos y los conjuntos pequeños. En una aplicación por contradicción a (7) solo hace falta el menor de los dos exponentes de $T$.

### 8.2. Basta añadir un solo nodo sin pesos

Hay una reducción más directa para el margen de (7). Defino para $A\subseteq I$
$$
    W(A,f)=\sum_{x\in A}\frac{f(x)}{\prod_{y\in A\setminus\{x\}}(x-y)},\qquad
    C(A,f)=\operatorname{den}(m!\,W(A,f)). \tag{34}
$$
La suma vacía es cero. Solo se usa la diferencia dividida de orden máximo, sin buscar un sistema de columnas, un polinomio $g$ ni un grado para el interpolante. Con las hipótesis de §5, para $f:I\to\mathbb Z$ fijo y $u$ uniforme en $I\setminus S$ se tiene
$$
 \mathbb E_u\sum_{\mathcal P}
 \left|t_p(S,f)-v_p C(S\cup\{u\},f)\right|\log p
 \ll d\log M+M^b. \tag{35}
$$
Si $f=h$ y $S$ contiene una clase completa por primo de la franja, el lado derecho de (35) puede sustituirse por
$$
               M^b\big(\sqrt\rho+\rho\log\log M+M^{-\eta}\big) \tag{36}
$$
con una constante. En particular existe un **mismo** $u$ para toda la suma. En el caso simétrico de $M=17$ de §8.1 se puede tomar $u=9$, para el que $W(S\cup\{9\},h)=2/525$.

**Prueba local.** Para $d>0$, Newton al añadir $u$ da
$$
 W(S\cup\{u\},f)=\frac{f(u)-H_f(u)}{F_S(u)}. \tag{37}
$$
Pongo $e=e_p$, $r=u\bmod p$, $k=k_r$, $P_0=p^e H_f$, $F_r$ el producto de los factores de $S$ en la clase $r$ y $F_S=F_r B_r$. La división mónica de §1 escribe $P_0=F_r Q_r+P_r$ con $Q_r\in\mathbb Z_{(p)}[X]$ y $P_r(u)\in p^e\mathbb Z_{(p)}$. El hecho de que $p^2>M$ y $u\notin S$ da $v_pF_r(u)=k$ y $v_pB_r(u)=0$. Por tanto
$$
       v_p\operatorname{den} W(S\cup\{u\},f)\le \max(e,k). \tag{38}
$$
En particular, tras multiplicar por $m!$ el exceso respecto a $(e-q_p)_+$ está acotado por $k$.

Supongo ahora $e>q_p$ y $k<e$. En
$$
  p^e W(S\cup\{u\},f)
   =\frac{p^e f(u)-P_r(u)}{F_r(u)B_r(u)}-\frac{Q_r(u)}{B_r(u)}
$$
el primer término se anula módulo $p$. También $\bar P_r=0$ como polinomio por la fórmula de §1, pues el grado en los índices es $<k<e$. Defino
$$
   V_0=\prod_{s\bmod p}(X-s)^{\min(k_s,e)},\qquad
   A_0=\bar P_0/V_0,\qquad A_1=\bar F_S/V_0.
$$
Por (33), $A_0$ es un polinomio no nulo de grado $<\sum_s(k_s-e)_+$. Como $k<e$, $A_1(r)\ne0$. La fracción $\bar Q_r/\bar B_r=\bar P_0/\bar F_S=A_0/A_1$ se puede evaluar en $r$ por cualquiera de los dos extremos. Así $p^e W$ es unidad salvo, como máximo, en
$$
          \#\{s:k_s\ge e\}+\sum_s(k_s-e)_+ \tag{39}
$$
restos, contando también los casos $k\ge e$ que se dejaron aparte. Esto fuerza exactamente la valuación truncada en los demás. Cuando $d=0$ el dato de un solo nodo es entero y (35) es inmediata.

**Suma en los primos.** Como $|I\setminus S|\ge M/2$, la probabilidad de cada resto de $u$ es $\ll1/p$. El exceso de (38) cuesta para cada $u$ a lo sumo $\log|F_S(u)|\le d\log M$ al sumar con pesos. Para el defecto solo importan $e>q_p$. En un bloque de §5, (39) es $\ll K l_p$. La probabilidad de fallo es por tanto $\ll\min(1,l_p/D)$. El defecto por primo es a lo sumo $K$. La primera de (22) da un coste esperado en el bloque
$$
        \ll (K/D)\sum_{P<p\le2P}\min(l_p,D)\log p \ll \rho M .
$$
Al sumar en $O(\log M)$ bloques y usar (21), queda (35).

Para los signos en presencia de las clases completas, $e\ge K_p-1>q_p$ para $M$ grande. En (39) hay a lo sumo $3l_p$ restos. El error en valor absoluto respecto al truncado es $O(K)$ en ellos por (38) y cero fuera. Su esperanza ponderada en el bloque es
$$
             \ll (K/P)\sum_{P<p\le2P}l_p\log p
             \ll \rho P\log\log M
$$
por la segunda de (22). Se suma geométricamente y se añade (21), probando (36).

**Consecuencia exacta para la cuestión inicial.** Para $1/2<a<b<1$ fijo y $0<\lambda<1$ fijo son equivalentes el margen uniforme de B-357 (4D) y la existencia de $\epsilon,\gamma>0$ tales que para todo $M$ grande
$$
          \log C(A,h)_{\mathcal P}\le
          \big((1-\lambda)(b-a)-\gamma\big)M\log M
          \qquad (A\subseteq I,\ |A|\le\epsilon M). \tag{40}
$$
En una dirección $v_p C(A,h)\le(e_p(A,h)-q_p)_+\le t_p(A,h)$ por (31), tomando $g=1$. Se restringe $\epsilon<\lambda$ si hace falta. Para la otra, si no hay margen, por §1 hay una sucesión de uniones $S$ con $d=o(M)$ que cumple (7). Añadiendo el nodo de (36), $|S\cup\{u\}|\le\epsilon M$ eventualmente y el coste de (34) en esa sucesión conserva el término de (7). Contradice (40). El ejemplo de reflexión impide una comparación puntual general manteniendo siempre el mismo conjunto.

Para esta equivalencia sola basta un cálculo elemental en el caso de las clases completas. Como $l_p\ll dp/M$, la probabilidad de (39) es $O(d/M)$ por primo. El error esperado del término truncado es $O(d\log M)$ tras sumar (6). Por $h_p\ge\lfloor(m+1-d)/p\rfloor$ y (4) la corrección total por el grado es $O(d\log M+M^b)$. Ambas cotas son $o(M\log M)$ en la sucesión. Las precisiones de §§5–6 sirven para comparar a escalas menores y permitir muchas modificaciones a la vez.


### 8.3. Se pueden variar a la vez muchos nodos, incluso con elecciones distintas en cada primo

En este apartado $S$ contiene una clase completa por primo de $\mathcal P$, $d=o(M)$, $h$ es la paridad y siguen fijos $1/2<a<b<1$, $0<\lambda<1$. Fijo $\kappa,\epsilon>0$ con $\kappa+\epsilon<1-b$. Sea $B_0$ **cualquier** conjunto de enteros en $[0,M/2]$ que contenga a $0$, de tamaño $L$ con $1\le L\le\kappa\log_2 M$. Para $1\le u\le M-\max B_0$ considero todas las elecciones
$$
       A_{u,T}=\big(S\setminus (u+B_0)\big)\cup(u+T),
       \qquad 0\in T\subseteq B_0 .
$$
En cada traslación se impone el nodo $u$ y se puede borrar o introducir libremente cualquiera de los demás nodos indicados. Para todas las traslaciones salvo $o(M)$, uniformemente en la elección inicial de $B_0$, se tiene
$$
  \sum_{\mathcal P}\log p\ \max_{0\in T\subseteq B_0}
       \big| v_p C(A_{u,T},h)-t_p(S,h)\big|
       \le M^{b+\kappa+\epsilon}=o(M). \tag{41}
$$
La posición del máximo dentro de la suma importa. Por ejemplo se pueden tomar los primeros $\lfloor\kappa\log_2 M\rfloor$ enteros no negativos y elegir en cada primo una configuración distinta en un tramo de esa longitud. Se permiten también posiciones dispersas. El conjunto excepcional de traslaciones puede depender de $B_0$.

**Una identidad de modificación.** Descarto las traslaciones con $u\in S$, que son a lo sumo $d$. Para $u,T$ fijos defino $U,V\subseteq B_0$ por los nodos efectivamente retirados $u+U$ y añadidos $u+V$. Son disjuntos y $0\in V$. Divido en la variable $Y$ y escribo
$$
 \frac{\prod_{i\in U}(Y-i)}{\prod_{j\in V}(Y-j)}
       =P(Y)+\sum_{j\in V}\frac{c_j}{Y-j},\qquad
 c_j=\frac{\prod_{i\in U}(j-i)}{\prod_{i\in V\setminus\{j\}}(j-i)} .
$$
Aquí $P\in\mathbb Z[Y]$ es cero o tiene grado $\le L$. Con la notación de (31) sobre el conjunto inicial $S$,
$$
 W(A_{u,T},h)= A_{P(X-u)}(h)+\sum_{j\in V} c_j W(S\cup\{u+j\},h). \tag{42}
$$
En efecto, para cada nodo $x\in S$ el sumando con denominador $F'_S(x)$ se multiplica por la fracción en $Y=x-u$, que da cero en los nodos retirados. Cada nodo nuevo aporta además $c_j h(u+j)/F_S(u+j)$. Esto da exactamente (42) por (34).

**Por qué los polos trasladados no se pueden cancelar todos.** Descarto un primo si dos elementos de $B_0$ coinciden módulo $p$. En los restantes, todos los $c_j$ son unidades locales. Uso $e=e_p$, $A_0,A_1$ de §8.2 y $R=A_0/A_1$. Es una fracción racional no nula y propia sobre $\mathbb F_p$, pues
$$
       \deg A_0 < \deg A_1 = \sum_s(k_s-e)_+ \le 2l_p.
$$
Tiene al menos un polo, todos en $\mathbb F_p$, y a lo sumo $l_p$ polos distintos. El polinomio $p^e A_{P(X-u)}(h)$ en $u$ tiene coeficientes localmente enteros por (31)–(33) aplicados a cada coeficiente de $P(X-u)$. Si $k_{u+j\bmod p}<e$ para todo $j\in V$, la reducción de $p^e$ veces (42) es, por la prueba de (39), el valor en $u$ de una función
$$
                   Q(Y)-\sum_{j\in V}\bar c_j R(Y+j) \tag{43}
$$
con $Q$ polinomio de grado a lo sumo $L$ o cero.

Tomo el orden más alto $w$ de un polo de $R$. Sea $a_r$ el coeficiente de $(Y-r)^{-w}$ en su parte principal en $r$, cero si no hay polo de ese orden. En el anillo $\mathbb F_p[Z]/(Z^p-1)$ la lista de coeficientes de ese orden de la suma trasladada se obtiene del producto
$$
                \left(\sum_{r=0}^{p-1}a_r Z^r\right)
                \left(\sum_{j\in V}\bar c_j Z^{-j\bmod p}\right).
$$
Un polinomio no nulo con $t$ términos de exponentes distintos entre $0$ y $p-1$ tiene multiplicidad en $1$ a lo sumo $t-1$. Si fuese mayor, las primeras $t$ evaluaciones con $(Z\,d/dZ)^i$, $0\le i<t$, serían nulas en $1$, contra la invertibilidad de Vandermonde en los exponentes. El primer factor tiene a lo sumo $l_p\ll \rho p$ términos y el segundo $|V|\le L=o(p)$. Por tanto la suma de las multiplicidades es menor que $p$ y el producto no se anula módulo $Z^p-1=(Z-1)^p$. Queda algún polo de orden $w$ que el polinomio de (43) tampoco puede cancelar.

Para $U,V$ fijos, tras poner denominador común $\prod_{j\in V}A_1(Y+j)$, (43) tiene numerador no nulo de grado $\le L+2L l_p$. Además hay a lo sumo $L l_p$ restos que se apartaron por $k_{u+j\bmod p}\ge e$. En conjunto, en todas las traslaciones válidas para esos $U,V$ salvo $O(L l_p)$ restos, $p^e W(A_{u,T},h)$ es unidad y se obtiene $v_p C(A_{u,T},h)=(e-q_p)_+$. En los otros restos el error respecto a este truncado es $O(M/p)$ por las distancias en (34), ya que los nodos de $A_{u,T}$ son distintos en $I$.

**Cuántas parejas de modificaciones hay que controlar.** Para $u$ uniforme, la esperanza de $|S\cap (u+B_0)|$ es $\le 2\rho L$. Descartando a lo sumo una proporción $2\sqrt\rho$ se puede exigir $|U|\le\sqrt\rho L$ a la vez en todas las elecciones. El número de parejas $U,V$ a considerar en las traslaciones restantes está acotado por
$$
     2^L\sum_{i\le\sqrt\rho L}\binom Li \le M^{\kappa+o(1)} .
$$
Por ejemplo se mayoriza la suma por $(1+\sqrt\rho)^L(\sqrt\rho)^{-\sqrt\rho L}$ mediante el binomio. Cada resto de $u$ tiene probabilidad $O(1/p)$ y el recorte de traslaciones mantiene esta cota.

En cada bloque, sumando la probabilidad de las excepciones sobre las parejas, el error esperado con el máximo dentro de la suma y respecto al truncado es
$$
    \ll M^{\kappa+o(1)} L(K/P)\sum_{P<p\le2P}l_p\log p
    \ll M^{\kappa+o(1)}P
$$
por (22). Los primos descartados al principio son a lo sumo $\binom L2$, porque un entero no nulo de tamaño $\le M$ no admite dos divisores primos mayores que $\sqrt M$. El coste que pueden añadir es $O(L^2 M^{1-a}\log M)$. Se suma en los bloques, se añade (21) una sola vez y se usa $1-a<b$. La esperanza total es $\le M^{b+\kappa+o(1)}$ en las traslaciones consideradas. Markov prueba (41).

### 8.4. Un criterio con un máximo común divisor y sumas de binomiales

Pongo $Q_m=(M-1)!/m!$ y para $A\subseteq I$
$$
    Y(A)=\sum_{x\in I}\binom{M-1}{x-1}F_{I\setminus A}(x),\qquad
    C(A,h)=\frac{Q_m}{\gcd(Q_m,Y(A))}. \tag{44}
$$
La igualdad se debe a $(-1)^M (M-1)!\,W(A,h)=Y(A)$, pues $F'_I(x)=(-1)^{M-x}(x-1)!(M-x)!$. La paridad elimina los signos del peso binomial. En particular $Y(A)$ es múltiplo del divisor fijo de $F_{I\setminus A}$. Para $A\ne\varnothing$ también lo es de $2^{|A|-1}$, como muestra al desarrollar la traslación unitaria $1+\Delta$ la identidad
$$
      Y(A)=(2+\Delta)^{M-1}F_{I\setminus A}(1)
          =\sum_{j=0}^{M-|A|} 2^{M-1-j}\binom{M-1}{j}
                    \Delta^j F_{I\setminus A}(1).
$$
La potencia de dos por sí sola no aporta ahorro en la franja.

Fijado $B_0$ como en §8.3 para cada $M$, defino
$$
    G(S,u)=\gcd_{0\in T\subseteq B_0} C(A_{u,T},h)
          =\frac{Q_m}{\operatorname{mcm}_{0\in T\subseteq B_0}\gcd(Q_m,Y(A_{u,T}))}. \tag{45}
$$
Para el margen de B-357 (4D) es necesario y suficiente que existan $\alpha,\delta,\gamma>0$ tales que para todo $M$ grande y $S\subseteq I$ de tamaño $\le\alpha M$, al menos $\delta M$ de los valores admisibles de $u$ cumplan
$$
            \log G(S,u)_{\mathcal P}
            \le\big((1-\lambda)(b-a)-\gamma\big)M\log M . \tag{46}
$$
Por (40), si hay margen basta una sola de las configuraciones en cada traslación, tomando $\alpha$ menor que el límite de densidad allí y usando $L=o(M)$. Recíprocamente, de faltar el margen tomo la sucesión de uniones de (7). Por (41) la valuación mínima en cada primo, sumada con pesos, da todavía el valor de (7) salvo $o(M)$ respecto al coste de los signos en $S$, en todas las traslaciones salvo $o(M)$. Esto contradice (46).

El máximo común divisor de (45) admite una elección por primo, mientras (40) solo usa un conjunto. Además, por (6) se tiene $\log(Q_m)_{\mathcal P}=(1-\lambda)(b-a)M\log M+O(M)$. Por tanto en (46) basta que el **mínimo común múltiplo** del denominador de (45) capture una cantidad $\gg M\log M$ del peso de $Q_m$ en la franja. Esto permite buscar divisibilidad en distintas sumas de binomiales simultáneamente sin exigir que una misma suma sirva para todos los primos.


Las estimaciones refinadas de §§5–6 no son indispensables para (41). En (28) basta la separación de las frecuencias distintas en al menos $1/(4P^2)$, porque $h/p$ está en forma reducida. Hay $O(D)$ frecuencias por arco. Esto da $\sum l_p\ll\rho PD$ y por (23) un error total $\ll M^b(1+\rho\log M)$, suficiente para el exponente con $\epsilon$ de (41).

Hay un contraste incondicional en la franja móvil de §8.1. La prueba de (41) se aplica palabra por palabra a los primos $M^{b-\tau}<p\le M^b$ porque solo exige las clases completas en los primos que se suman y todas las cotas por bloques admiten recortes. En el conjunto simétrico de aquel apartado $C(S,h)=1$, mientras el logaritmo de (45) en la franja móvil es $(1-\lambda+o(1))\tau M\log M$ para todas las traslaciones salvo $o(M)$. La cota inferior sale de (5) y (41), la superior de (44) y (6). Este contraste supera la escala $M$ sin dar un margen en una franja fija.

### 8.5. Se puede imponer que todos los sumandos tengan el mismo signo

Llamo alternante a un conjunto ordenado $A=\{x_1<\cdots<x_n\}$ cuyas diferencias sucesivas son impares. Para estos conjuntos defino
$$
              H_1(A)=\sum_{x\in A}\frac1{|F'_A(x)|}.
$$
En **(40) basta exigir la cota para los conjuntos alternantes**, reemplazando $C(A,h)$ por $\operatorname{den}(m!H_1(A))$. En efecto, el signo de $F'_A(x_i)$ es $(-1)^{n-i}$, de modo que $|W(A,h)|=H_1(A)$.

Una dirección es inmediata por (40). Para la otra supongo que falla el margen y tomo las uniones de (7). Inserto un entero, el sucesor del extremo izquierdo, en cada hueco entre nodos consecutivos de igual paridad. Se obtiene un conjunto alternante $S'$ con $|S'|\le 2d=o(M)$ que sigue conteniendo las clases completas. Se cumple (7) para $S'$ por (5)–(6). Hay al menos $(M-|S'|-2)/2$ valores de $u$ tales que se pueden incorporar los dos sitios libres $u,u+1$ conservando la alternancia. En cada hueco interior hay un número par de sitios libres, que se agrupan de dos en dos desde un extremo. En los huecos exteriores se empieza desde el nodo de $S'$ y solo puede sobrar uno en cada extremo del intervalo. Por (41) con $B_0=T=\{0,1\}$, para alguno de esos $u$ el nuevo conjunto sigue teniendo en (40) el término de (7). Esto da la contradicción. La adición del par resuelve el posible fallo de conservar la valuación en la suma de orden máximo al imponer la alternancia.

La restricción permite usar **determinantes positivos de todos los tamaños**. Para $0\le j\le n$ sea $H_j$ el determinante de la matriz de momentos de órdenes $r+s$, $0\le r,s<j$, de la medida con masa $1/|F'_A(x)|$ en $x$. Por convención $H_0=1$. Expandiendo por Cauchy–Binet las dos matrices de Vandermonde y la diagonal de masas se obtiene
$$
       H_j=\sum_{T\subset A,\ |T|=j}
           \prod_{x\in T,\ y\in A\setminus T}\frac1{|x-y|}
           =H_{n-j}>0. \tag{47}
$$
Las diferencias internas se cancelan con el cuadrado de Vandermonde. Para $1\le j<n$, si $\beta_j=H_{j+1}H_{j-1}/H_j^2$, se tiene
$$
              0<\beta_j\le (M-1)^2/4,\qquad
              \prod_{j=1}^{n-1}\beta_j=1/H_1^2. \tag{48}
$$
El cociente $H_{j+1}/H_j$ es la mínima norma cuadrada de un polinomio mónico de grado $j$ en esa medida. Se ve restando la proyección sobre los grados menores en el determinante de Gram. Multiplicar el minimizador anterior por $X-(M+1)/2$ prueba la cota. El producto telescópico usa $H_n=1$ y $H_{n-1}=H_1$, con $n\ge1$.

En (47), con $k_r$ ahora referido a $A$, cada elección con $t_r$ sitios del resto $r$ tiene valuación $-\sum_r t_r(k_r-t_r)$ en $p^2>M$. Esto da las cotas inferiores
$$
   v_p H_j\ \ge\ -\max_{\substack{0\le t_r\le k_r,\ t_r\in\mathbb Z\\ \sum t_r=j}}
                      \sum_r t_r(k_r-t_r). \tag{49}
$$
La positividad real no excluye cancelación modular. Como en §4, controlar solo las magnitudes de (48) no controla las contribuciones de los primos exteriores. Esta vez las matrices y todos los cocientes quedan fijados por los nodos y la simetría de (47), sin el parámetro libre de (15).


### 8.6. Una clase completa separada de las demás determina muchos cocientes

Supongo $A$ alternante y $p$ impar con $p^2>M$. Hay una clase completa de largo $k$ y todas las demás tienen a lo sumo $k'<k$ nodos. Entonces
$$
 \begin{aligned}
 v_p H_j&=-j(k-j) &&(0\le 2j\le k-k'),\\
 v_p\beta_j&=2 &&(j\ge1,\ 2j+2\le k-k').
 \end{aligned} \tag{50}
$$
Para la primera igualdad, en el máximo de (49) conviene tomar los $j$ sitios en la clase completa. Si se tomó alguno fuera, trasladarlo a esa clase gana al menos $k-2j+1$ y pierde a lo sumo $k'-1$. En particular solo hay que evitar la cancelación entre las elecciones internas.

Escribo los $k$ nodos como $c+pt$, $0\le t\le k-1$. En la masa $1/|F'_A(c+pt)|$ se puede sustituir el valor absoluto por el producto de un signo común y $h(c+pt)/F'_A(c+pt)$ gracias a la alternancia. Los factores de fuera de la clase son unidades constantes módulo $p$. El producto de los internos es $p^{k-1}(-1)^{k-1-t}t!(k-1-t)!$, y $h(c+pt)=(-1)^{c+t}$. Por tanto la masa multiplicada por $p^{k-1}$ es, módulo $p$, una misma unidad multiplicada por $\binom{k-1}t$. Tras quitar $p^{j(j-1)}$ del cuadrado de Vandermonde interno, el coeficiente decisivo de $p^{j(k-j)}H_j$ es, salvo una unidad, el determinante de la matriz de momentos de tamaño $j$ de estas masas binomiales en $t$.

Para calcularlo pongo $l=k-1$ y $P_i(t)=[Z^i]\, (1+Z)^t(1-Z)^{l-t}$. Es un polinomio de grado $i$ y coeficiente principal $2^i/i!$ por el desarrollo del binomio en $(1+2Z/(1-Z))^t$. Se cumple
$$
       \sum_{t=0}^l\binom lt (1+Z)^t(1-Z)^{l-t}(1+W)^t(1-W)^{l-t}
                 =2^l(1+ZW)^l .
$$
Por comparación de coeficientes los $P_i$ son ortogonales con norma cuadrada $2^l\binom li$. El determinante buscado es $\prod_{i<j}2^l\binom li(i!/2^i)^2$. Es una unidad porque $l<p$. Se obtiene (50) y la segunda igualdad se deduce tomando la segunda diferencia.

El mismo cálculo da igualdad en (49) si el vector óptimo $(t_r)$ es único y todas las clases con $t_r>0$ están completas. En el cuadrado de Vandermonde los factores entre distintas clases, módulo $p$, forman una unidad que solo depende del vector. La suma restante factoriza en los determinantes binomiales anteriores para cada clase. Para encontrar valores de $j$ con vector único basta ordenar las ganancias $k_r-1,k_r-3,\ldots,1-k_r$ de cada clase en una misma lista decreciente y cortar tras la posición $j$ cuando no haya empate con la siguiente. La comparación con la suma de las $j$ mayores ganancias prueba la optimalidad y la unicidad.

Así, para $b<1$, si $\mathcal Q\subseteq\mathcal P$ son los primos con una clase completa y las demás de tamaño $\le (1-\delta)M/p$ para $0<\delta<1$ fijo, se tiene en cualquier sucesión alternante de tamaño $n=o(M)$
$$
     \sum_{j=1}^{n-1}\log\operatorname{den}\beta_j
        \ \ge\ \frac\delta2 M\sum_{p\in\mathcal Q}\frac{\log p}{p}
                      -o(M\log M). \tag{51}
$$
En efecto, cada primo aporta $2\log p$ al logaritmo del numerador reducido de cada uno de los primeros $\lfloor\delta M/(4p)\rfloor$ cocientes por (50), pues $M/p\to\infty$ uniformemente. Se pierden $O(M^b)$ por los pisos y a lo sumo $2n\log M$ al pasar a los denominadores por (48). En una sucesión que impidiera el margen, tras el completado alternante de §8.5, o bien una fracción positiva del peso $\log p/p$ tiene al menos dos clases de tamaño $>(1-\delta)M/p$, o bien (51) exige denominadores de coste conjunto $\gg M\log M$. Se puede tomar como división la mitad del peso en cada $M$. Esta disyunción usa la separación entre las dos clases mayores y no presume que los polos de (43) sean únicos.


## 9. Fuentes, comprobaciones y relevo

**Atribución y alcance de la lectura.** Encargo explícito B-360 de la [ficha de reserva](../../../docs/research/priority-state.json), lote 266. Leí las instrucciones de entrada, el procedimiento, el estado y el obstáculo en la copia indicada al inicio, los seis textos fijados en la ficha y los relevos y evidencias pertinentes. Los resultados de partida de B-336, B-339 y B-357 son del orquestador de Codex, lotes 227, 230 y 260. El dictamen de Codex §§4.2–4.3 y anexo A, lote 264, aporta el tratamiento por menores y (R1). Las partes de los informes de B-336 y B-339 usadas fuera de los alcances fijados son §1 con sus límites y §§1–6.2 respectivamente. En §6.3 uso en particular el argumento de la cuarta potencia con inversos de B-339. La lectura del diario, los antecedentes históricos, los programas ajenos y las demás partes de esos dos trabajos fue selectiva. Los polinomios del cálculo de (50) son los de Krawtchouk simétricos. La identidad necesaria se prueba allí. No se consultaron servicios externos ni se presupone prioridad bibliográfica.

En la copia de trabajo, sin remoto, verifiqué los SHA-256 de las seis fuentes de B-360. A continuación doy prefijos de 16 dígitos, con los valores completos en la ficha de la copia para las seis primeras.

| Texto | SHA-256 abreviado |
|---|---|
| Obstáculo | `fe03cf316caaf801` |
| Alcance B-357 | `e3fa75d267b3f9a3` |
| Informe B-357 | `c83717b55378949d` |
| Dictamen B-357 | `dc7763317ac2315d` |
| Alcance B-339 | `e5b2446dd6d41dbf` |
| Alcance B-336 | `da8092bc68112237` |
| Informe B-339 | `6c00c92c8e8e6194` |
| Informe B-336 | `acfedb44d9558369` |

En la comprobación de las 06:23 UTC la referencia local `main` estaba en `85f21a6fa4bed1b98aebab2e93242d364d8bf0cd`, versiones 159/15/332. La ficha y las fuentes de arriba, incluidos los controles de los tres paquetes y el dictamen, seguían idénticas. La copia de producción mantuvo la base y versiones del encabezamiento.

**Control de autor.** [verificar.py](verificar.py), SHA-256 `ba75ed30de1aab4527c79deb56d063bcc6a12ba1b5fee267fdd89569e29b4cc7`. Se usaron enteros y fracciones de la biblioteca estándar de Python 3.12.14. En las cuatro ejecuciones se limitó cada proceso a siete segundos y 2 000 000 000 bytes de espacio de direcciones. La mayor duración observada en esa serie fue 2,058 segundos. Sin salida de error. Las salidas normales y con optimización coincidieron byte por byte, tanto en el caso positivo de código 0 como en el negativo de código 10.

```sh
v=research/packets/paridad_simultanea/verificar.py
python3 -B "$v"
python3 -B -O "$v"
python3 -B "$v" --self-test
python3 -B -O "$v" --self-test
```

```text
CONTROL_OK [1016, 2549, 25, 10] [(0, 1), (2, 2), (3, 3), (3, 3)] [(3003, 54, 44), (3432, 108, 176)] [(17, 5, 5, 5, 2), (41, 11, 2, 2, 1)] [(128, 349, 327, 3, 325), (256, 830, 798, 1, 798), (512, 1938, 1894, 2, 1893)] 8064 (1177, 9529, 68) (1520, 104, 18) 5110 (231, 1251) [(11, [0, -7, -12, -15]), (17, [0, -14, -26, -36, -44, -50, -54, -56])]
VIOLATION: cambio de nodos, exceso en un nodo, primer momento, completar con nodos, multiplicidades, coste de los signos, denominador exterior
```

* Hasta $M=7$ se recorren los conjuntos, incluido el vacío, y los grados de $\max(d-1,0)$ a $M-1$. Se calculan índices por todos los menores con eliminación de Bareiss y el coste ordinario por Newton. Hay 1 016 ternas, 2 549 contrastes en primos sobre la raíz, 25 correcciones máximas positivas y 10 casos en que el coste común excede al de los signos. Los cuatro ejemplos con columnas simultáneas dan los pares de exponentes de los signos y del coste común en el primer primo ensayado.
* Para $M=18$, $m=9$, $p=5$, $q=11$ y $S=\{1,6,13,18\}$ se ensayan todas las ampliaciones de ambas listas en $I$. Se cuentan las listas y los valores no nulos módulo cada primo por separado. En cada ampliación hay un primo que divide todos los sumandos. Para (30), con $M=89$, se calculan por Cramer en el caso cuadrado el primo, el número de clases completas seleccionadas y $e_p,t_p,\Delta_p(h)$. Para (15) se indican $M$ y las longitudes binarias de $|N|,|H|,\gcd(N,H),|H|/\gcd(N,H)$. Las elecciones de columnas, momentos y perturbaciones usan semillas 360, 31 y 266.
* Se comprueban 8 064 incidencias en arcos con vector primitivo. Para $3\le M\le9$ se contrasta el primer momento que detecta el exponente en 1 177 casos, las 9 529 ampliaciones con primo y los 68 restos excepcionales contados en las pruebas de (39). Se comprueba también la reflexión en $M=17$. Se usan 1 520 modificaciones en (42), 104 con supresiones, y se cuentan 18 restos excepcionales por pareja. Se incluye un caso con dos posiciones iguales módulo el primo, que se descarta. Hay 5 110 contrastes de (44) con el grado, 231 conjuntos alternantes de $[1,10]$ y 1 251 menores positivos. Las listas finales dan las valuaciones de (50) por determinantes en $M=80,239$.
* El ensayo adversario altera la identidad de modificación, el denominador con nodo nuevo, el primer momento, el primo común a los sumandos, la corrección por el grado, el menor de los signos y la cancelación exterior. La sola desigualdad de multiplicidades no detecta sustituir $t_5=3$ por $2$ en las dos clases de tamaño cuatro de $M=23,m=9$, pues la suma daría exactamente nueve. Para discriminarla uso $M=7$, $S=\{1,4,7\}$, $p=m=3$, donde poner $t_3=1$ en lugar de dos fuerza cuatro grados.

**Reproducción de antecedentes.** Ejecuté `python3 -B research/comprobar.py --kit denominadores_intervalos union_escalas umbral_filas`. Los tres paquetes pasaron con salidas exactas y pruebas adversarias. También repetí las cuatro variantes de arriba en sus controles y en `research/reviews/lectura_divisor357/control.py` con los mismos códigos, límites e igualdad de salidas. Los prefijos SHA-256 de las salidas positivas fueron `7a90c9932d89c979`, `6ac669925184ec61`, `5e9399b39b74ef81` y `f59f87d3d126d27b` respectivamente. El dictamen reproduce `CONTROL_OK 2046 24302 41 55486 [2, 3] [(102, 165, 1365), (102, 121, 2889)]`.

Pasaron `git diff --check`, la comprobación de espacios en los dos ficheros nuevos, `python3 tools/verification/packet_gate.py check --packet-dir research/packets/paridad_simultanea --allow-no-receipt --strict-warnings` y `python3 tools/check_public.py`. El último indicó 3 156 archivos, 531 módulos, 330 lemas y objetivos, 218 investigaciones y 4 reservas. Estos controles comprueban cálculos y formato. La prueba escrita requiere revisión matemática independiente. No hay entrega en Lean, promoción de estado ni cambio en la cota del #688.

**Primer paso siguiente.** Estudiaría la cancelación de los productos de (48) **por intervalos de índices**. Para $J\asymp M/P$ y $(P,2P]$ con muchos primos separados como en (50), tomar $J$ suficientemente pequeño en función de $\delta$ fuerza $v_p(\prod_{J\le j<2J}\beta_j)=2J$ en todos ellos. Ese producto es un cociente de solo cuatro menores extremos, $H_{2J}H_{J-1}/(H_{2J-1}H_J)$. Su logaritmo real es a lo sumo $2J\log M$. Ensayaría acotar los denominadores reducidos de esos cocientes juntos en escalas disjuntas, usando la simetría (47). Un coste total $o(M\log M)$ descartaría la alternativa de peso positivo de primos separados, porque sus numeradores cobrarían $\gg M\log M$ por (50). Hay que contrastarlo con conjuntos alternantes de huecos impares desiguales. Si sobreviven muchas clases casi completas por primo, el primer caso pendiente en (49) son dos máximos empatados con una de las clases incompleta. Ninguna de esas dos dificultades se resuelve con la estimación del error de truncación.
