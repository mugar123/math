# B-353 · Dictamen sobre las anclas de los grupos de filas

Revisión independiente de Codex, `lectura_anclas353`, lote 259 del #688. La fuente es el [informe de B-353](../../packets/anclas_rigidas/informe.md) de Codex, `anclas_rigidas`, lote 255, con su [verificador](../../packets/anclas_rigidas/verificar.py). Las referencias (1)–(40) y los números de sección del autor corresponden a esa versión.

**Dictamen favorable como prueba escrita a los §§1–12 y (1)–(40) en sus respectivos dominios.** En toda hipotética sucesión de uniones escasas en la franja fija del informe, para tamaños suficientemente grandes **ninguno de los grupos finales de B-337 tiene dimensión tres**. La prueba de §8 excluye incluso un grupo de masa despreciable. La de §10 da una conclusión local más fuerte sobre los pares con suficientes visitantes separados, sin pedir el rango modular como entrada. He verificado por separado los dos argumentos.

| Punto | Resultado de la revisión |
|---|---|
| (9), (12) y (15)–(17) | Se controla la suma de marcas **regulares** en sitios de alto grado regular. Se permite perder marcas por fila. En (10) se fija un nivel de potencia cada vez. |
| Dimensión dos | En la selección final se mantienen $S-o(M)$ marcas y la estabilidad de B-337. Para cada par de (30) bastan $O_b(1)$ ecuaciones. La disjunción de (38) es para un par fijo. |
| Restricciones (39)–(40) | Los primos y las clases originales se fijan antes de elegir las progresiones. Los compañeros y los certificados pueden variar con la progresión. |
| Límite del #688 | Queda abierta la exclusión aritmética de la dimensión dos. La cota general sigue en $1/e$. La séptima parte de B-336 tiene otros exponentes. |

## 1. Pregunta, selección y premisas

Mi prueba inicial de fallo fue separar en varios estratos una clase de congruencia y contrastar el coste de sus rangos. Comprobé también la acumulación de niveles de un primo, la confusión de varias parejas con varias marcas y la posible pérdida de contactos al pasar a un subsistema de altura controlada. El criterio de cierre fue localizar el primer fallo sin reparar y precisar lo que subsiste, o verificar ambas vías, sus restricciones y la aplicación a $1/e$.

Trabajo con $M$ entero, $1/(e-1)<a<b<3/5$ fijos y una clase por cada primo $M^a<p_i\le M^b$ en $[1,M]$. Denoto sus sitios por $x=c_i+p_it$, con $1\le c_i\le p_i$ y $0\le t<K_i=1+\lfloor(M-c_i)/p_i\rfloor$. Mantengo los índices enteros originales al marcar o borrar. Pongo $k_i=M/p_i$, $K=\lfloor M^{1-b}/100\rfloor$, $K^+=\max K_i$, $\ell=\log M$, $S=\sum K_i$. Eventualmente $K_i=k_i+O(1)\ge90K$ y $K^+<\min p_i$. Dos etiquetas distintas comparten a lo sumo un sitio ya que $p_i p_j>M$. Para todo grupo de $n$ etiquetas,
\[
 n^2/K^3\ll M^{5b-3}=o(1),\qquad \sqrt n=o(K),\qquad n=o(K^2).
\]
Los tres márgenes son de potencia. Se usan también en sistemas obtenidos al quitar etiquetas.

La estimación de [B-333 §1](../../packets/rectas_digitos/informe.md) se puede obtener del binomial central. El producto de primos de $(m,2m]$ divide a $\binom{2m}m\le4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ da $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ las potencias superiores cuestan $O(x)$ por convergencia de $\sum_{j\ge2}\log j/(j(j-1))$. El error al quitar los pisos en las primeras potencias también es $O(x)$. Comparar con la integral de $\log t$ y sumar por partes da
\[
 \sum_{p\le x}\frac{\log p}p=\log x+O(1),\qquad
 \sum_{x^u<p\le x^v}\frac1p=\log(v/u)+O_\alpha(1/\log x)
 \quad(\alpha\le u\le v\le1,\ \alpha>0).
\]
Por tanto $S=(\log(b/a)+o(1))M$ uniformemente. Para subfamilias bastará la cota superior.

### Cortes y propagación en B-337

Rehice las premisas de [B-337](../../packets/nucleo_rigido/informe.md) y su [dictamen](../lectura_rigidez337/informe.md). Llamo $n_0$ al número original de etiquetas y $U$ a la unión de sus filas. Si $|U|=o(M)$, pongo $w=\max((|U|+40n_0^{3/2})/M,\ell^{-1})$, $\eta=w^{1/4}$, $L=1/\eta$, $R=\max(2,S)$. Para una colección de marcas $E$, con $n$ filas activas de masa total $T$ y unión marcada $U_E$, el potencial es
\[
 |E|-(1-\eta)T-L|U_E|-40Ln^{3/2}-(\eta/2)T\log T/\log R.
\]
El último coste no supera $\eta T/2$, contando cero para $T=0$. Mientras las filas completas restantes den valor positivo, se elige una subcolección de marcas mínima por inclusión con valor positivo, se extraen sus filas y se reinicia en las demás. La masa sin extraer al parar es $\le2\sqrt w M$. La minimalidad obliga a más de $(1-\eta)K_i$ marcas por fila y más de $L$ por sitio. Se tiene $L|U_E|<\eta T$, de modo que incluso contando los sitios por separado en cada grupo las uniones marcadas suman $o(M)$.

En un corte de masas $t,T-t$ los dos potenciales separados son no positivos. Al restarlos, la ganancia por sitios compartidos debe superar la pérdida por convexidad, que incluye
\[
 \frac{\eta}{2\log R}\left(t\log(T/t)+(T-t)\log(T/(T-t))\right).
\]
Así hay más de $2\beta\min(t,T-t)$ sitios compartidos, con $\beta=\eta\log2/(4L\log R)\gg\ell^{-3/2}$. Un borrado de cuota $\rho$ quita hasta $\rho K$ etiquetas con **todos** sus sitios marcados y después un conjunto común de sitios que afecta como máximo a $\rho K_i$ marcas de cada superviviente. Solo cuesta $2\rho K_i$ por fila superviviente por la unicidad del encuentro. Colocando las retiradas en el lado de mayor masa del corte restante se conserva la cota con $\beta$ en vez de $2\beta$ para $\rho\le\beta/2$. Los sitios que quedan conservan íntegramente sus marcas y el grado mínimo tiende a infinito. Cada fila conserva $(1-o(1))K_i$ marcas y requiere al menos $10K$ vecinos distintos.

El sistema (1) iguala $u_i+v_i t_i(x)$ en todas las marcas de un sitio. La constante y la identidad en $x$ definen el plano afín $(u_i,v_i)=(A+B c_i,Bp_i)$. En dos filas distintas es de dimensión dos aun al reducir módulo un primo propio, pues a lo sumo un paso se anula. Desde dos sitios distintos de una fila se interpola dividiendo solo por diferencias de índices de módulo entre $1$ y $K^+-1$. Vale sobre $\mathbb Q$ y en todo primo $q>K^+$.

Para el grafo $H$ de B-337 se envían dos flechas por marca a las dos siguientes de un ciclo en su sitio. Con $r\ge d=\lceil10n/K\rceil$ emisores, la suma de entradas es al menos $20rK$. Cauchy da una media de destinos comunes entre pares ordenados de al menos
\[
 \frac{20rK(20rK/n-1)}{r(r-1)}.
\]
Aun descontando dos por el posible sitio común, supera $h=\lfloor K^2/n\rfloor$. Hay una arista en toda parte de tamaño $d$. Una arista determina al menos $h$ destinos al interpolar una vez. Si el cierre de tamaño $r\ge h$ fuese propio, cada etiqueta de fuera aportaría a lo sumo un sitio al corte. Pero $\beta K\min(r,n-r)>n-r$ porque $\beta Kh/n$ y $\beta K$ tienden a infinito. Esto prueba la propagación completa. Para este último paso basta contar los visitantes con dos contactos, independientemente de las flechas que permitieron encontrarlos.

### La entrada específica de §8 del autor

Detallo las comprobaciones adicionales de B-337 necesarias para la primera vía. La segunda vía solo requerirá hasta aquí los cortes y las aristas.

* En cuatro rondas desde una arista se llega a $P$ con $|P|\ge K$ y $\dim_{\mathbb Q}V(P)\le3$. La inyectividad sobre el par da primero dimensión a lo sumo cuatro. En caso de cuatro se realizan en dos soluciones las semillas $(x,0,0)$ y $(x,1,x)$. Entre los $h$ destinos comunes se pueden retener $h/3$ con contactos disjuntos en cada semilla. Dos de sus rectas en un plano incluirían en él a ambas semillas. Desde una capa de $m$ etiquetas se conservan destinos con $\ge mK/n$ entradas. Entran en la ronda siguiente por recibir en $\ge mK/(2n)\to\infty$ sitios. Quedan $\ge9mK$ marcas emisoras con los dos destinos retenidos. Así la capa siguiente tiene tamaño $m'\ge K$ incluso sin la hipótesis de dimensión cuatro. Para un plano con $B$ etiquetas de partida y $g$ destinos en él, $g(mK/(2n)-B)\le2m$ porque un emisor exterior lo encuentra en un único sitio a lo sumo. Primero $B\le1$ y después $B\le8n/K$ por $n^2/K^3=o(1)$.
* La cuenta del plano tangente de B-333 §8.1 da $\sum(\nu-2)_+\le13m_*^{3/2}$ para hasta $m_*$ rectas sin más de $\sqrt{m_*}$ por plano. El polinomio de grado mínimo $D$ que las contiene idénticamente tiene $D\le4\sqrt{m_*}$ por dimensión. Alguna recta tiene gradiente $G$ no idénticamente nulo por minimalidad. En cada triple liso, tres direcciones proyectivas distintas anulan la cuadrática hessiana en el plano tangente, que es entonces cero en él. Al polarizar se obtiene $G'\in\langle G\rangle$ sobre la recta. Más de $3D$ triples anulan idénticamente $G\wedge G'$ por el grado y los a lo sumo $D-1$ singulares. Los cocientes de componentes son constantes por derivación de fracciones reducidas. El plano tangente se fija y cada otra recta suya aporta a lo sumo un triple liso. Se elimina una etiqueta por vez con coste $\le13\sqrt{m_*}$, manteniendo el parámetro. La prueba vale en característica prima impar mayor que $4\sqrt{m_*}$, pues los grados de los cocientes reducidos son menores que la característica.
* En las dos capas anteriores $m_*=m+m'$ y cada plano tiene $o(\sqrt K)$ etiquetas. Desduplicar por recta en cada sitio cuesta a lo sumo $\binom r2$ por $r$ copias, por unicidad de la intersección. Una marca perdida destruye a lo sumo tres de las marcas emisoras contadas. Se obtiene $mK\ll(m+m')^{3/2}$ y $m'\gg(mK)^{2/3}$ pues $m=o(K^2)$. Desde una primera capa de destinos de tamaño $\ge K$ las dos siguientes darían $\gg K^{4/3}$ y $\gg K^{14/9}>n$. Queda la cota sobre $P$. En el grupo entero y en característica $q>K^+$ se dibuja con parámetro $t$ y primera coordenada $c_i+p_i t$. Salvo una posible etiqueta puntual, incluso las verticales separan sus sitios. Un plano con $\ge\sqrt n$ etiquetas contradice el corte usando $\beta K/\sqrt n\to\infty$. Retirar el eventual punto cuesta $\le n$ marcas. Se desduplica en **cada sitio entero** y se cuentan los triples sobre cada etiqueta sin fusionar sitios. Una cuarta libertad daría $|E|\le2|U_E|+15n^{3/2}+n$, imposible con $|E|\ge10nK$ y $|U_E|\le |E|/3$. Así en dimensión racional tres la dimensión modular es tres para todo $q>K^+$.
* La distinción de B-337 §§5–6 es importante. En dimensión dos su certificado previo cuesta $O(\beta^{-1}\ell)$ para **alguna** arista. En un conjunto de cuatro rondas se registran las consultas y las a lo sumo dos restricciones de semilla con árboles de tamaño acotado. Si todas las proyecciones en aristas contenidas son tridimensionales, los estados locales se fijan por cualquiera de ellas. En una unión de tamaño $r$ se eligen $\le2r/K$ referencias incorporando cada vez al menos media pieza nueva. Toda pieza restante solapa en $\ge K^2/(4r)>d$ con una referencia. Al agregar los conjuntos de aristas internas a cada referencia junto a sus asignadas se dejan sin explicar a lo sumo $(2r/K)d(n-r)$ sitios del corte, proporción $O(n^2/K^3)=o(\beta)$ de la menor masa. Crecer hasta la mitad y después reducir el complemento cuesta $O(\beta^{-1}\ell)$ pasos. Cada transición usa una única referencia para ambos extremos con a lo sumo dos intermedios. Un dominio propio ya certifica el plano. Si todos son plenos, una ecuación final debe fallar para alguna entrada tridimensional. Basta registrar los dos caminos de lectura de sus extremos. Un menor no nulo del rango del certificado limita a $O(\ell^{5/2})$ los posibles primos excepcionales $>K^+$. Al añadir las ecuaciones de afinidad del par todos los menores mayores siguen nulos. Se mantienen las implicaciones fuera de los divisores del menor elegido.
* Si retirar con cuota $\beta/4$ puede dar dimensión tres, se realiza ese borrado. La tercera solución se preserva al restringir porque quedan más de $d$ etiquetas, con una arista del sistema anterior. En el caso estable de dimensión dos se unen borrados testigos de cuota $3\ell^{-5}$ de hasta una unidad más que el tope de excepciones. El coste sigue siendo $o(\beta)$ y sobrevive cada solución modular adicional por el mismo argumento de aristas. Resulta una lista simultánea por grupo. En $O(n_0/K)$ grupos el total de etiquetas cuyos primos se retiran es $O(n_0\ell^{5/2}/K)=o(K\ell^{-5})$. Para el coste en masa se usa $K_i\le2n$ en su grupo por requerir vecinos distintos. Queda presupuesto para los borrados opcionales de cuota $\ell^{-5}$.
* B-337 §9 necesita **otra selección**. Si las marcas de etiquetas sin solución vertical en su primo, divididas por $|U_E|$, diesen un cociente $H_0\to\infty$, se podan esas etiquetas exigiendo media fila inicial en sitios de grado actual $>\sqrt{H_0}$. Como cada sitio solo paga $\sqrt{H_0}$ retiradas desde que baja al umbral, sobreviven filas con al menos $10K$ marcas. En ellas las cuatro rondas anteriores dan un sistema local al que el espacio tridimensional original se restringe inyectiva y por tanto sobreyectivamente. Los dos contactos necesarios para propagar se cuentan primero en la familia menor y luego se usa el corte original. Se normaliza una solución adicional como en §8.1 del autor. Entre los destinos de una fila en $\ge9K$ sitios se eliminan las rectas iguales a la de partida, menos de $\sqrt n$ por el corte. Las demás, una por sitio, son distintas. Quedan $K$ puntos de altura polinómica con $\ge10K$ sitios cada uno, ricos en vecinas no verticales. La contradicción de líneas modulares que verifico más abajo en (34)–(36) funciona ya con esos $10K$ sitios y cualquier $0<\sigma<(3-5b)/4$ en lugar de $\xi$. Aquí se anula $v_i$ en **toda** solución modular de la etiqueta no vertical.
* Así se pierden $O(|U_E|)$ marcas de no verticales por grupo, en conjunto $o(M)$. Se repite el potencial en las marcas antiguas de las verticales, incorporando a $w$ el total de ausencias $F_0$ y la suma $U_0$ de las uniones marcadas en lugar de $|U|$. Los restos cuestan $\le2(F_0+LU_0+40Ln_0^{3/2})/\eta=o(M)$. Las soluciones verticales se restringen. Si un nuevo grupo fuese de dimensión racional dos, tendría $\ge10K$ excepciones propias, contra el tope anterior. En dimensión tres, si dos pendientes de una solución adicional coincidiesen, $p_jv_i-p_iv_j$ se anularía en todo el espacio racional, por incluir el plano afín. La conservación del rango transportaría la ecuación a $p_i$, imposible por verticalidad. Esta es la entrada (25) de B-337. No se precisa altura polinómica en el grupo entero.

## 2. Del contacto a la aritmética de los puntos duales

En §§2–6 del autor la entrada es **una misma solución racional** en las $m\le M^b$ etiquetas consideradas, con pendientes en $x$ distintas y con (2). Escribo $f_i(t)=(U_i+V_i t)/d_i$, $d_i>0$, $\gcd(U_i,V_i,d_i)=1$ y $p_i\nmid d_i V_i$. Los datos y los puntos
\[
 P_i=(V_i,p_i U_i-c_i V_i,p_i d_i)=(X_i',Y_i',Z_i)
\]
tienen altura $\le M^{A_0}$ con $A_0$ fijo. Son primitivos porque un divisor primo común dividiría $V_i$ y, al ser distinto de $p_i$, también $U_i,d_i$. La fila vista en abscisa es la función $Y_i'/Z_i+xX_i'/Z_i$.

Sea $\epsilon=1/100$ y $e_i(x)=\gcd(d_i,U_i+V_i t_i(x))$. Para $l\mid d_i$, si un primo de $l$ divide a $V_i$ no divide a $U_i$ y el numerador nunca se anula módulo $l$. En otro caso hay una sola clase de índices. Las marcas no regulares, con $e_i>M^\epsilon$, cuestan por tanto $\le\tau(d_i)(K_i M^{-\epsilon}+1)$. Para toda potencia de altura fija $\tau(d_i)=M^{o(1)}$ uniformemente, aplicando $j+1\le p^{\zeta j}$ para $p\ge2^{1/\zeta}$ y pagando un factor constante por cada primo menor. Como $K_i\gg M^{1-b}$, la pérdida es $O(M^{-\epsilon/2}K_i)$, como en (3).

En un contacto $x$ de valor $y$, los tres menores de las dos ternas primitivas son, salvo signos, $W_{ij},xW_{ij},yW_{ij}$ con $W_{ij}=V_id_jp_j-V_jd_ip_i\ne0$. Si $y=r/s$ reducido con $s>0$, la integridad del tercer menor fuerza $s\mid W_{ij}$ y su contenido común es $|W_{ij}|/s$. Sustituyendo $d_k=s e_k(x)$ para $k=i,j$ resulta (4),
\[
 g_{ij}=|V_i e_j(x)p_j-V_j e_i(x)p_i|.
\]
Para $i,g_{ij}$ fijos, el signo y $e_j\le M^\epsilon$ fijan $p_j\bmod p_i$ al invertir $V_ie_j$. Hay a lo sumo $2 M^\epsilon(1+M^{b-a})$ opciones de etiqueta. Esta cuenta dejaría de servir si se autorizasen muchas clases por primo.

Para $q^v\mid g_{ij}$ se elige una coordenada de $P_i$ unidad módulo $q$. Los menores dan $P_j\equiv tP_i\bmod q^v$, con $t$ unidad por primitividad de $P_j$. Si $q\nmid Z_i$, también $q\nmid Z_j$ y las dos coordenadas afines coinciden. Para cualquier forma homogénea entera nula en $P_j$ resulta $g_{ij}\mid G(P_i)$ por todas las potencias, incluidas las de primos de $Z_i$. Esta última implicación y el uso de la carta afín tienen dominios distintos.

## 3. Interpolación y altura, (5)–(8)

En estos argumentos de interpolación y en (9) basta $F$ con $2\le m\le M$ puntos afines racionales distintos y altura proyectiva $\le M^{A_0}$, sin condición sobre sus pendientes. Para $B\subseteq F$, $r_j(B)$ es el rango de evaluación hasta grado $j$. El mínimo de la suma de grados de una base de monomios evaluados es $N(B)=\sum_{j\ge0}(|B|-r_j(B))$. Cada sumando cuenta el mínimo de elementos de grado $>j$ y la elección sucesiva por grados crecientes alcanza todos esos mínimos. Se conserva bajo traslación y homotecia racional invertible. El rango en una unión disjunta es a lo sumo la suma de rangos, luego $N$ es superaditiva y monótona. Separar un punto de los demás por un producto de rectas da interpolación en grado $|B|-1$ si $B\ne\varnothing$. Con $H(j)=\binom{j+2}2$ para $j\ge0$ y cero en grado negativo, $r_j\le H(j)$ da (6) sumando hasta una constante pequeña por $\sqrt{|B|}$ y usando $r_0=1$ cuando $|B|\ge2$. Se tiene $N(F)\gg m^{3/2}$ y $m-1\le N(F)\le m^2$. En $h$ puntos de una curva de grado $d$, los múltiplos de la ecuación dan $r_j\le H(j)-H(j-d)\le d(j+1)$. Sumando para $j+1\le h/(2d)$ resulta $N\gg h^2/d$ si $h\ge4d$.

Revisé el uso de Bézout de [B-241 §§3.1–3.2](../../packets/curvatura/informe.md) y el [control de altura](../lectura_curvatura/informe.md). Para dos curvas sin componente común de grados $d,l$, en una carta genérica se separan las primeras coordenadas de cualesquiera $dl+1$ candidatos comunes y se hacen constantes no nulas las dos cabeceras en $Y$. Sylvester sobre $\mathbb C(X)$ tiene determinante no nulo, de grado $\le2dl+\binom d2+\binom l2-\binom{d+l}2=dl$, imposible con esas raíces. Vale también para puntos proyectivos pasando a una carta que los contenga. Para rangos en los puntos racionales se puede trabajar sobre $\mathbb C$ por el criterio de menores.

Compruebo las cuatro operaciones de interpolación de §3.1.

1. Evitando en el infinito las intersecciones proyectivas, las partes superiores son binarias coprimas. En grado $j\ge d+l-1$ sus múltiplos generan el espacio entero porque el núcleo de la suma proviene del producto común. La dimensión es $(j-d+1)+(j-l+1)-\max(0,j-d-l+1)=j+1$. Restar múltiplos de las ecuaciones completas reduce todo interpolador a grado $\le d+l-2$. El rango homogéneo es invariante al cambiar la carta.
2. En $h>0$ puntos de una curva irreducible de grado $d$, con $l=d+\lceil 2h/d\rceil$ se tiene $H(l)-H(l-d)>h$. Hay una segunda ecuación de grado $\le l$ coprima con la primera. El caso anterior da grado $O(d+h/d+1)$.
3. Si ninguna irreducible de grado $d$ lleva más de $dT$ puntos y $T\ge8\sqrt m$, se toma una ecuación de grado $\le 2\sqrt m+1$ por dimensión y el producto $G$ de sus factores distintos. Para cada $G_i$ se obtiene como en el paso anterior $H_i$ de grado $O(T)$, nulo en los puntos de ese factor y no divisible por él. Si no lleva puntos basta $1$. La suma de $(G/G_i)H_i$ se anula en todos los puntos y, módulo cada $G_i$, conserva un único sumando no nulo. Así se interpola en grado $O(T)$.
4. Si una parte admite interpolación en grado $D$, para separar de ella un punto exterior $z$ sirven $1$ menos la suma de los indicadores, si todos se anulan en $z$, o un indicador no nulo en $z$ multiplicado por una recta que mate su punto y evite $z$. Se paga $\le D+1$. Multiplicando separadores se pueden reunir partes con coste de grado $\le\sum(D_i+1)$.

Para (7), más de $16d^2$ puntos en una irreducible determinan en grado $d$ una única ecuación salvo escala, racional por rango. Sea $G$ su versión primitiva entera. Con $l=4d$, $J=H(l)$ y rango $s$, se tiene $s/(J-s)\le H(4d)/H(3d)-1\le7/9$. En $s$ filas independientes de representantes homogéneos enteros hay a lo sumo $(2JB M^{4A_0d}+1)^s$ vectores de evaluación desde la caja entera $[0,B]^J$. Para $B=\lceil M^{10(A_0+1)d}\rceil$ esto es menor que $(B+1)^J$, ya que $3J\le M^3$ eventualmente y $(4A_0+3)7/9<10(A_0+1)$. La diferencia de dos entradas da un polinomio no nulo, de altura $\le B$, divisible por $G$ por Bézout y con cociente $C$ entero por Gauss.

En una variable la medida de Mahler es multiplicativa. Por las sumas simétricas, cada coeficiente está acotado por la medida por $2^{\deg}$. La medida es a su vez a lo sumo el máximo del módulo en la circunferencia, reflejando las raíces exteriores y tomando la media discreta para el coeficiente principal. Para los coeficientes en $Y$ se obtiene $|G_i(z)C_j(z)|\le2^{4d}JB$ cuando $|z|=1$, incluso con especializaciones nulas. Fijado $C_j$ no nulo, su medida en $X$ es al menos uno por integridad. Se sigue $\|G\|_\infty\le2^{5d}JB=M^{O_{A_0}(d)}$. La dependencia lineal en $d$ del exponente es lo que se usará al sumar muchas curvas.

En la separación de §3.3, $T=8\lceil\sqrt m\rceil$. Una extracción de $h>dT$ puntos restantes tiene $d<m/T$, $h>16d^2$ y entre todas $\sum d\le m/T$. El grado para una pieza de $T_j\le h/d<2T_j$, $T_j=2^j T$, es $O(T_j)$. Para reunir las piezas en $F_j$ se procede en orden de extracción, multiplicando el corrector por las ecuaciones previas de ese estrato y dividiendo los valores deseados por las evaluaciones correspondientes. Estas son no nulas porque en cada paso salieron todos los puntos restantes de su curva. El grado añadido en cualquier corrección es $\le m/T\le T$. El resto entra al final en $F_0$ por el tercer paso de interpolación. El coste $\sum_j|F_j|T_j$ es $\ll N(F)$ por superaditividad, la cota $h^2/d$ de cada pieza y $mT\ll N(F)$ para el resto. Queda (8).

## 4. Auditoría de las clases y los rangos, (9)–(12)

### Valoraciones en cada estrato

En $F_j$ se elige una base de evaluación de monomios de grado $\le D_j=\lceil C_0 T_j\rceil$. Homogeneizar al **mismo** grado en cada columna da un determinante entero $\Delta_j\ne0$ de logaritmo absoluto $O_{A_0}(|F_j|T_j\log M)$, incluyendo el factorial del orden. Para un primo $q$ y $v\ge1$ fijo se agrupan los puntos de la carta $q\nmid Z$ por sus dos coordenadas afines módulo $q^v$. En las filas de $B=C\cap F_j$ se puede dividir por $Z^{D_j}$ sin alterar el orden en $q$. Al trasladar las dos variables por un representante entero del residuo, cada monomio de grado $d$ en las nuevas variables aporta al menos $vd$ factores de $q$. En la expansión de **cualquier menor** con esas filas un término no nulo exige independencia racional de los monomios trasladados. Cuesta al menos $vN(B)$. La expansión de Laplace por clases disjuntas, dejando las demás filas enteras, da (10).

Las clases no triviales usan $q^v\le2M^{2A_0}$ por un menor no nulo de dos representantes. Para el primo fijo,
\[
 \sum_{v,C} N(C\cap F_j)
 \le \operatorname{ord}_q(\Delta_j)
       \sum_{1\le v\le\log(2M^{2A_0})/\log q}1/v .
\]
No hay suma de las cotas $v N(B)$ como si se tratase de factores disjuntos a diferentes niveles. El coste armónico es $O_{A_0}(\log(2+\ell))$. Multiplicar por $\log q$, sumar en $q$ y usar (8) prueba (11).

Cuando $C$ está en un solo estrato, $|C|\le2N(C)$. Si cruza estratos, se toma la primera curva retirada que lo tocó. Para los $h_C\ge2$ puntos de esa extracción, $h_C\le2N(C\cap F_j)$ en el estrato correspondiente. Si $h_C=1$ se duplica la carga de los posteriores. Para cada posterior $P$ el entero $G(P)$ de la ecuación homogeneizada de la curva es distinto de cero y divisible por $q^v$. Con $G,P$ fijados, por $q,v$ solo existe una clase de $P$. Así la suma de $\log q$ que paga ese entero es $\le\log|G(P)|=O_{A_0}(d\log M)$ por (7). El total es $\ll_{A_0}m(m/T)\log M\ll_{A_0}N(F)\log M$. Se puede añadir $|C|$ en (11). Cobrar únicamente las clases que ya tienen dos puntos en un estrato falla en el ejemplo de §10 de este dictamen.

### Reunión de los estratos

Sea $C_j=C\cap F_j$, $R\ge2$, $k=\lceil\log_2(8(C_0+1)R)\rceil+2$. Para $l\ge4k$ se interpola en la reunión de los $T_j\le l/(8(C_0+1))$ en grado $\le l/4$, sumando la progresión geométrica de costes. Hay a lo sumo $k$ estratos intermedios hasta $Rl$. En cada uno se toman filas independientes de evaluación hasta grado $s=\lfloor l/(2k)\rfloor-1$. Solo sobre esas $r_s(C_j)$ filas se requiere interpolar. Reunidas con las pequeñas cuestan grado a lo sumo $l/4+1+k(s+1)\le l$. Los puntos de estratos mayores que $Rl$ no se usan.

Cada $s$ se repite a lo sumo $2k$ veces. El número de enteros $l\ge4k$ con $Rl<T_j$ es a lo sumo $T_j/R$, sin redondeo añadido. De aquí la versión explícita de (12),
\[
 N(C)\le4k|C|+2k\sum_j N(C_j)+\frac1R\sum_j |C_j|T_j .
\]
Con $A$ una constante absoluta de (8), basta $R=\max(2,2A N(F)/N(C))$ para absorber la última suma. Como $N(C)\le N(F)$, $k\ll1+\log(N(F)/N(C))$. Se divide por este último peso y se aplica (11) ampliada, **después** de absorber clase por clase. Se obtiene (9), sin una pérdida uniforme adicional de $\log M$.

## 5. De (13) a (22)

Sea $E(F)$ la cantidad de parejas no ordenadas regulares en su sitio común marcado, con las marcas fijas al restringir las etiquetas. Es vital que esa restricción sea hereditaria. Un cambio de grado del sitio al pasar a $C$ no puede provocar una poda en la definición de $E(C)$.

### El paso inductivo

Se tiene $g_{ij}\le M^{B_0}$ con $B_0=2A_0+1$. Elijo $0<\theta<\min(1/10,\epsilon/(6B_0))$ y pongo $L=\ell^\theta$ en esta cuenta. Considero todos los primos para los que **algún** nivel tiene una clase con $N(C)\ge N(F)/L$. Por (9) son
\[
 O_{A_0}(L(1+\log L)\ell\log(2+\ell)).
\]
Se agregan a esa lista para el extremo $i$ los divisores primos de $Z_i$, a lo sumo $O_{A_0}(\ell)$. Eventualmente hay $\le\ell^{1+2\theta}$ primos en la lista. Para $\sigma=3\theta$ la suma de $h^{-\sigma}$ sobre enteros positivos con esos factores es el producto de $(1-q^{-\sigma})^{-1}$. Ordenar los primos y compararlos con $2,3,\ldots$ da logaritmo del producto $O_\sigma(\ell^{(1+2\theta)(1-3\theta)})=o(\ell)$. Multiplicando por $M^{B_0\sigma}$ con $B_0\sigma<\epsilon/2$, salen $\le M^\epsilon$ posibilidades hasta $M^{B_0}$, incluida la unidad.

Oriento cada pareja una vez. Si la parte de $g_{ij}$ con primos exteriores a la lista de $i$ es $\le M^\epsilon$, hay $\le M^{2\epsilon}$ valores del contenido. La cuenta de etiquetas tras (4) da (14), a lo sumo $4|F|M^{b-a+3\epsilon}$ parejas. En otro caso, sumar $\log q$ una vez por cada potencia de esa parte aporta $>\epsilon\ell$. La carta es válida para los dos extremos y la clase que los contiene en cada potencia es pequeña. El total que se carga a $q,v,C$ está acotado por $E(C)\log q$. Esto verifica (15), aun si otras parejas de $C$ no se cargan allí. No se asigna un primo diferente a cada pareja.

Las clases pequeñas son propias. Supuesta (13) en ellas con constante $D$, al escribir $t=N(F)/N(C)>L$ se tiene
\[
 N(C)^{1+\epsilon}
 =N(F)^\epsilon\frac{N(C)}{1+\log t}\frac{1+\log t}{t^\epsilon}.
\]
Tras dividir la segunda parte de (15) por $D M^{b-a+3\epsilon}N(F)^{1+\epsilon}$ y aplicar (9), se obtiene (16). La cota es $O_{A_0,\epsilon}(\log(2+\ell)(1+\log L)/L^\epsilon)=o(1)$ porque la función del supremo decrece eventualmente. El umbral para que sea $\le1/2$ es uniforme en todos los subconjuntos, con $A_0$ fijo. Para $|F|\ge2$, $|F|\le2N(F)$ y $N(F)\ge1$. Con $D=16$ el término de (14) consume a lo sumo la otra mitad. Las cardinalidades cero y uno son inmediatas. Queda (13).

### Puntos racionales sobre curvas de grado grande

Contrasté (18) con [B-218, apéndice](../../packets/incidencias_altas/informe.md) y su [revisión §3.1](../lectura_incidencias/informe.md). Para cualquier $\gamma>0$ fijo, si $H=M^{A_0}$, se toma $k\ge2$ fijo con $12A_0/(k+3)<\gamma$. Se necesita $O_{A_0,\gamma}(d^2M^\gamma)$ uniformemente en curvas irreducibles complejas de grado $d>k$. Las coordenadas afines reducidas tienen altura $\le H$ cada una. Si la conjugada es distinta basta Bézout. En caso contrario se normaliza a una ecuación real $G$.

En la caja $[-H,H]^2$, fuera de $G_Y=0$ hay gráficas analíticas $Y=f(X)$. Como $d>1$, no se tiene una recta vertical. Escribo $\mu=\binom{k+2}2$. Aplicar $\partial_X-(G_X/G_Y)\partial_Y$ hasta orden $\mu$ da denominadores potencias de $G_Y$ y numeradores de grado $O_k(d)$ para las derivadas pertinentes y los wronskianos iniciales de la lista de monomios de grado $\le k$. La independencia de los gérmenes en un arco se sigue de Bézout. Al escalonar sus series por órdenes iniciales distintos, el término inicial del wronskiano lleva el Vandermonde de esos órdenes y no se anula.

Se corta en el borde, $G_Y=0$, los ceros de esos wronskianos y los de las derivadas de $f$ hasta orden $\mu$ que no se anulan idénticamente. Hay $O_k(d^2)$ puntos de corte. Para no perder otro factor de grado al contar arcos, una raíz de multiplicidad $m$ en $G(x_0,Y)$ recibe a lo sumo $m$ ramas por cada lado, aislando la raíz en un disco complejo. No hay fibra idénticamente nula. El resultante en $Y$ de $G,G_Y$ es no nulo, de grado $O(d^2)$ en $X$. En cada fibra la imagen especializada de Sylvester es divisible por el producto de los factores comunes de multiplicidades $m-1$, aun si baja el grado. Su defecto de rango es al menos la suma de esos $m-1$ y el orden del determinante también, por multilinealidad. Se controlan así las multiplicidades acumuladas. Con $G_Y\ne0$ la abscisa es estrictamente monótona al orientar por $(G_Y,-G_X)$, y por los cortes $f$ es monótona. Los extremos de cada gráfica están entre los cortes por compacidad y continuación implícita. Hay $O_k(d^2)$ arcos.

En cada uno, dividir por la primera función y aplicar Rolle a las derivadas de los otros cocientes prueba inductivamente que ninguna combinación no trivial tiene $\mu$ ceros. Por Leibniz los wronskianos iniciales nuevos son los anteriores divididos por potencias de la primera función. A distancia al menos $h$ de los extremos, para $1\le j<\mu$ se tiene $|f^{(j)}|\ll_k Hh^{-j}$. La diferencia de orden $j$ con paso de módulo $h/(2j)$ en el sentido de módulo creciente de esa derivada está acotada por $2^j H$ y domina $(h/(2j))^j |f^{(j)}|$ por la fórmula integral y el signo fijo. En monomios se obtiene $O_k(H^k h^{-j})$.

Las puntas de longitud $H^{-2}$ cuestan $O(1)$ abscisas por separación, incluso si cubren toda la gráfica. En los $O(\log(2H))$ tramos diádicos restantes, de longitud $\le h$ a distancia $\ge h$ de los extremos, el determinante de $\mu$ evaluaciones en anchura $w$ tiene módulo $\ll_k H^{k\mu}(w/h)^{\mu(\mu-1)/2}$ al extraer el Vandermonde por diferencias divididas. Limpiar denominadores cuesta $\le H^{2k}$ por fila. Con $w/h\le c_k H^{-6k/(\mu-1)}$ y $c_k$ suficientemente pequeño, el entero tendría módulo menor que uno y se anularía, imposible por la cuenta de ceros. Por tanto hay $O_k(d^2 H^{12/(k+3)}\log(2H))$ puntos. El margen estricto absorbe el logaritmo. Esto da (18) para $\gamma=\epsilon$ y la versión de §10.4 con $\gamma=\xi$, escogiendo su propio umbral.

### De parejas a marcas regulares de grado alto

Para (17) se realiza otra separación, ahora solo de curvas de grado $\le d_0=k$ para $\gamma=\epsilon$. Cada pieza retirada tiene $>dT$ puntos, ecuación de altura polinómica por (7), y se retiran a lo sumo $m/T$ piezas. Si $P_i$ es posterior a una pieza con ecuación $G$, el entero $G(P_i)$ es no nulo, de altura polinómica, y cada contacto regular con esa pieza exige $g_{ij}\mid G(P_i)$. Hay $M^{o(1)}$ divisores y por (4) $O(M^{b-a+\epsilon})$ candidatos por divisor. Esto da (19), $O(m^{3/2}M^{b-a+\epsilon+o(1)})$ parejas entre partes.

Para el resto, toda irreducible de grado $d$ lleva $O_{A_0,\epsilon}(dT M^\epsilon)$ puntos. Se usa el criterio de parada hasta $d_0$, (18) hasta $\sqrt m$ y la cota trivial después. El tercer hecho de interpolación da grado $O(T M^\epsilon)$ en el resto $F'$, de donde (20) y por (13) el coste (21) para las parejas internas del resto,
\[
 N(F')\ll m^{3/2}M^\epsilon,\qquad
 E(F')\ll M^{b-a+3\epsilon}\big(m^{3/2}M^\epsilon\big)^{1+\epsilon}.
\]

Sea $D(x)$ el grado regular. Si $D(x)>d_0$ y hay varias partes, hay $\ge D(x)-1$ parejas entre partes. Si solo aparece el resto basta su cuenta interna. Si solo aparece una parte retirada, todos esos puntos duales distintos están en la recta $Y+xX=yZ$. Por Bézout la curva irreducible es esa recta. La ecuación normalizada fija $x$, así que esa parte paga sus marcas en un único sitio posible. El coste total de este caso es $\le m$. Una pareja solo puede pagarse en un sitio por la condición $p_i p_j>M$. Resulta la suma acotada por $m$ más dos veces las cuentas (19) y (21).

Como $e<11/4$, $a>4/7$ y $b-a<1/35$. Para (21) dividido por $m$, usando $m\le M^b$, el margen de (22) es al menos
\[
 \frac{19}{50}-\left(\frac1{35}+\frac3{100}
    +\frac{101}{10000}+\frac35\left(\frac12+\frac3{200}\right)\right)
 =\frac{163}{70000}.
\]
El de (19) es mayor. Esto prueba (17), $\sum_{D(x)>d_0}D(x)\ll mM^{19/50}$, con $d_0$ fijo, siendo inmediato para $m\le1$. El paso a grados regulares permite borrar incidencias individualmente en esta estimación. No se ha supuesto que el conjunto común de todos los sitios irregulares sea pequeño en cada fila.

## 6. Ternas y exclusión por la primera vía, (23)–(28)

Un visitante $r$ toca a las tres anclas en $x,y=x+p_r h,z=x+p_r l$, distintos. Restando la primera ancla como función afín, la ecuación de colinealidad es $(z-x)(A+By)-(y-x)(C+Dz)=0$. Dividir por $p_r$ da (23), con signo $B-D$. Tras limpiar denominadores y escribir $(h,l)=g(u,v)$ con $\gcd(u,v)=1$ se obtiene $u\mid A+Bx$ y $v\mid C+Dx$. La cota de B-337 (31) usa que $BD(B-D)\ne0$. Para una terna se pueden elegir coeficientes enteros de altura polinómica resolviendo una base de rango $\le3$ y evitando los tres hiperplanos de degeneración en una caja de lado cardinal cuatro. Con $x$ fijo,
\[
 ((B-D)y+A+Dx)((B-D)z-Bx-C)=-(A+Bx)(C+Dx).
\]
Si el segundo miembro se anula se fija $y$ o $z$, y si es no nulo se cuentan divisores. Una diferencia con $x$ determina a lo sumo un primo visitante. En el extremo de filas de tamaño comparable con $K$, esta estimación aún permite peso $M^{o(1)}/K$ frente a $K^3/M^2$ en las clases independientes. El cociente de escalas $M^2/K^4$ crece como potencia. La novedad de (17) consiste en usar el mismo punto dual del visitante para todos los contactos. La prueba incluye las ternas concurrentes de anclas.

Supongo ahora una sucesión de **un solo** grupo final de dimensión tres por tamaño, con grado mínimo uniforme $L_0\to\infty$ y las garantías de §1 del autor. Tomo una arista y $P$ tras cuatro rondas. La restricción del espacio original es inyectiva por propagación, luego es sobreyectiva sobre $V(P)$ por su cota de dimensión. Al expresar las etiquetas de $P$ por interpolación desde las cuatro variables de las dos semillas queda una ecuación independiente. Un árbol de profundidad cuatro usa un número acotado de operaciones con índices $\le M$. Se obtienen coeficientes enteros de altura polinómica. Fijando un pivote se generan tres vectores enteros independientes de esa altura y alguno no es afín. Lo prolongo al grupo.

Los denominadores en índices de la prolongación no contienen primos $>K^+$ aunque la propagación completa sea larga. En las semillas un menor entero de orden tres de la constante, la identidad y la solución elegida es no nulo, de altura polinómica. Solo $O(1)$ primos propios lo dividen. En cada otro $p_i$ la reducción ya es adicional en las semillas. La verticalidad de la selección y la dimensión modular tres hacen que el núcleo de la coordenada $v_i$ **dentro del espacio de soluciones** sea exactamente el plano afín. De ahí $p_i\nmid d_i V_i$ en la forma primitiva. Las pendientes distintas vienen de B-337 (25). También se separan directamente entre las no excepcionales por los denominadores y la reducción en $p_i$.

Partiendo de $\mathcal A_0=P$, doy cien rondas más en el grupo antes de quitar excepciones o marcas. En $\mathcal A_{100}$ las alturas que pide (17) son polinómicas, con exponente fijo porque hay a lo sumo 104 rondas de árboles binarios. Pongo $T_j=\sum_{\mathcal A_j}K_i$. Como $T_0\ge90K^2$ y $T_{100}\le S=O(M)$, algún $j<100$ cumple (24), $T_{j+1}\le M^{\epsilon/4}T_j$. De lo contrario el exponente final superaría $2(1-b)+100\epsilon/4>1$.

Al quitar las excepcionales y las marcas irregulares en $\mathcal A_{j+1}$ el coste (25) es $O(K^++M^{-\epsilon/2}T_{j+1})=o(T_j)$, pues $K^+=o(K^2)$. En $\mathcal A_j$ sobreviven $(1-o(1))T_j$ marcas. Un sitio de ellas con grado restante $\le d_0$ perdió al menos una marca en la operación o tenía una etiqueta exterior a $\mathcal A_{j+1}$, ya que el grado inicial superaba $d_0$. Cada etiqueta exterior toca a $\mathcal A_j$ en a lo sumo un sitio por la definición de la ronda. Hay $\le o(T_j)+n$ sitios de esos tipos. Se paga por sitio el grado **restante** $\le d_0$. Como $n=o(K^2)$, se obtiene (26). Por otra parte (17) en la capa siguiente da (27), a lo sumo
\[
 O(T_j M^{19/50+\epsilon/4-(1-b)})=o(T_j),
 \qquad 2/5-19/50-1/400=7/400 .
\]
Es la contradicción. La uniformidad no exige una tasa de crecimiento de $L_0$, ni que ese grupo tenga por sí solo masa proporcional a $M$.

Por tanto en (32) de B-337 toda la contribución final corresponde eventualmente a dimensión dos. Para cada visitante con $t_r$ marcas hay $t_r(t_r-1)(t_r-2)$ ternas ordenadas de sitios distintos. En cada sitio hay al menos $L_0-1$ anclas posibles. Ninguna se repite en dos de los sitios y la terna de etiquetas junto con $r$ determina los sitios. Ahora $t_r=(1-o(1))k_r$ uniformemente y $\sum k_r=S-o(M)$ sobre las retenidas. Con peso **exacto** $(p_r/M)^2=k_r^{-2}$ se obtiene (28),
\[
 \sum_{\mathrm{grupos}}\sum_{i,j,k}T_{ijk}
 \ge(1-o(1))(L_0-1)^3\sum_r k_r\gg L_0^3 M .
\]
En dimensión dos todos los puntos duales de cualquier solución racional coinciden. El contenido de un par deja de dar un módulo positivo y no se puede volver a aplicar (17).

## 7. La prueba local independiente de la segunda selección, (29)–(36)

En §10.1 del autor el grupo usa a lo sumo $n\le M^b$ etiquetas, puede omitir primos de la franja, tiene al menos $3K_i/4$ marcas por fila y grado mínimo $L_0\to\infty$ en los sitios marcados. $n$ puede seguir siendo una cota después de retirar etiquetas. Se parte de un par con al menos $h/10$ visitantes distintos, $h=\lfloor K^2/n\rfloor$. Cada visitante toca ambas semillas en sitios distintos y, entre los visitantes elegidos, los sitios de una misma semilla son todos distintos. Se mide el núcleo racional de **todas** las ecuaciones internas del conjunto alcanzado. Esta precisión evita confundir la dimensión en las semillas vistas solas con la dimensión de las restricciones a esas semillas.

### Crecimiento y puntos repetidos

Con $\xi=\min(1/1000,(3-5b)/4)$, $s=2\lceil1/\xi\rceil$, se tiene $2\xi+5b-3<0$. Esto da las dos cotas de (29) y $h\to\infty$. Si (30) falla, el sistema en $\mathcal P_{s+2}$ tiene dimensión tres o cuatro por inyectividad sobre las cuatro variables iniciales. Por sustitución mediante árboles quedan una o cero ecuaciones independientes. Se elige una solución racional adicional con semillas enteras y altura polinómica en **todo ese conjunto local**. El exponente depende de $b$ pero es fijo. Los denominadores en índices son primos a todo $q>K^+$.

Para esa solución llamo vertical a $i$ si $p_i\nmid V_i$. Su pendiente en $x$ no puede coincidir con la de otra etiqueta pues $p_i\nmid p_j d_j$. Para las demás se divide el representante del §2 del autor por $p_i$ y se obtiene una terna primitiva. La prueba solo aplica (17) a las verticales. Esta distinción para una solución local no presupone testigos modulares en el sistema completo.

Los puntos duales de los visitantes elegidos $S_0$ son distintos. Una función repetida coincidiría en dos abscisas con cada semilla y haría afín a la solución local por interpolación. Tomo $\lambda=L_0-1$ tras redondeo entero. Las flechas a las $\lambda$ siguientes de cada ciclo dan exactamente $\lambda$ entradas y salidas por marca. Desde $S_r$ de tamaño $m_r$ se conserva el propio conjunto y se agregan en (31), para $0\le r\le s$, los destinos con al menos
\[
 \alpha_r=\lambda M^{-\xi}m_r K/n
\]
entradas suyas. Ya $\alpha_0/\lambda\gg M^{-\xi}K^3/n^2\to\infty$ en esta notación de umbrales. Así cada etiqueta nueva recibe en dos sitios o más y $S_r\subseteq\mathcal P_{r+1}$. Se pierden a lo sumo $\lambda M^{-\xi}m_r K$ flechas exteriores. Como cada emisor envía $\ge67\lambda K$, alguno conserva $\ge K$ destinos distintos. De aquí $m_r\ge K$ para $r\ge1$.

Para un punto dual con $g$ destinos nuevos, los emisores del mismo punto aportan a lo sumo $B_r$ a cada destino, siendo $B_r$ la multiplicidad máxima previa. Cada otro emisor solo puede cortar esa función en una abscisa y aporta en conjunto a lo sumo $\lambda$ hacia ella. Por tanto
\[
 g(\alpha_r-B_r)\le\lambda m_r .
\]
En el primer paso $B_0=1$. Después, suponiendo (32), se tiene
\[
 \frac{B_r}{\alpha_r}
 \ll_s M^\xi n/K^2 + M^{2\xi}n^2/K^3=o(1)
\]
por $m_r\ge K$ y (29). Se agregan $\le2M^\xi n/K$ copias del mismo punto. Acumulando se obtiene $B_r\le1+2rM^\xi n/K=o(\sqrt K)$, uniformemente hasta $r=s+1$. La conservación de la capa anterior se paga precisamente en esta suma.

### Dos pasos consecutivos y las no verticales

Las masas $T_r=\sum_{S_r} K_i$ no decrecen. Si entre $S_1$ y $S_{s+1}$ no hubiera dos pasos consecutivos de crecimiento $\le M^{\xi/4}$, en cada uno de $s/2$ pares disjuntos habría un paso más rápido. Se superaría el exponente $2(1-b)+(s/2)\xi/4>1$ al partir de $T_1\ge90K^2$, contra $T_{s+1}\le S$. Tomo los dos pasos de (33) con índice central $2\le j\le s$.

En $S_{j+1}$ las marcas verticales irregulares cuestan $O(M^{-1/200}T_{j+1})$ por (3). Las verticales regulares en sitios con grado vertical regular $>d_0$ cuestan $O(M^{-1/50}T_{j+1})$ por (17) y $1-b>2/5$. En un sitio con $\le\lambda/4$ no verticales de $S_{j+1}$, una marca de $S_j$ envía a lo sumo $\lambda/4$ a estas y otras $\le\lambda/4$ a verticales regulares si su grado es $\le d_0$. Las entradas en verticales irregulares o en las regulares de grado mayor se pagan globalmente a razón de $\lambda$ por marca de llegada. Sumando las flechas exteriores, el número $E$ de marcas de $S_j$ en sitios pobres cumple
\[
 E\ll M^{-\xi}m_jK+(M^{-1/200}+M^{-1/50})T_{j+1}
 \ll M^{-\xi}T_j .
\]
La última cota usa $5\xi/4<1/200$. Las etiquetas de $S_j$ con menos de $K_i/2$ marcas en sitios no pobres tienen masa $\le4E=o(T_{j-1})$. El otro paso de (33) es necesario aquí.

Contando entradas en estas etiquetas y salidas exteriores a $S_j$, algún emisor $i$ de $S_{j-1}$ llega a destinos buenos en $\ge K_i/2$ sitios. Se pueden desechar todos los sitios que envían a un destino bueno con la misma función que ese emisor, a lo sumo $B_j$ por unicidad del encuentro. Al elegir un buen destino por sitio restante se obtienen puntos duales distintos, pues otra función no puede cortar en dos sitios a la de partida. Se conservan $K$ puntos. Cada uno tiene una etiqueta con $\ge45K$ sitios que cuentan con $>\lambda/4$ marcas no verticales en $S_{j+1}$.

### Una valoración por cada primo vecino

Para un punto de etiqueta $j'$ y una vecina no vertical $i\ne j'$, $p_i\nmid Z_{j'}$ y $v_i=0\bmod p_i$. Por el contacto en $x\equiv c_i\bmod p_i$ se obtiene (34) en la recta
\[
 T_i=Y+c_iX-\overline{U_i/d_i}\,Z .
\]
Se conserva la misma forma para todos los contactos con $i$. Con $R=\lfloor\sqrt K M^{-\xi}\rfloor$, $RK/n\to\infty$ y $R^2M^\xi=o(K)$.

Si hay rango pleno en grado $R$ se elige un menor entero no nulo de orden $J=H(R)$ y $D=R+1$. En otro caso una forma no nula contiene los $K$ puntos. Su factorización en la carta afín tiene suma de grados $\le R$. Los factores de grado grande cubren $O(R^2M^\xi)=o(K)$ por (18) con $\gamma=\xi$. Si ninguno de grado acotado $d$ contuviese más de $dR$ puntos, estos últimos cubrirían $\le R^2=o(K)$. Para una componente rica $G$ de grado acotado se aplica (7) porque $dR>16d^2$ eventualmente. En grado $R$ las relaciones sobre esos puntos son exactamente los múltiplos de $G$ por Bézout. Se toma un menor entero no nulo de orden $J=H(R)-H(R-d)$ y $D=d$.

Para la segunda opción, $T_i\mid G\bmod p_i$ implicaría $p_i\mid G(1,-x,0)$ por el punto del infinito de esa recta. El polinomio en $x$ no es idénticamente nulo por el grado afín de $G$. Se descartan sus $\le d$ raíces enteras y, en cada otro sitio, solo $O(1)$ vecinos por los divisores primos grandes de un entero no nulo de altura polinómica. Esto valida (35) incluso en grado uno. Se dispone por punto de $K$ sitios con un vecino no vertical admisible distinto de la etiqueta, pues $\lambda\to\infty$. No se repite vecino entre esos sitios. El mismo descarte sirve en B-337 §9.2 con sus $10K$ sitios y grado creciente.

Sea $m_i'$ el número de filas del menor $\Delta$ asignadas a $i$. Para comprobar (36) uso en grado $u$ la dimensión $H(u)$ en el plano o $H(u)-H(u-d)$ en el cociente homogéneo por $G$. La primitividad conserva el grado homogéneo al reducir. Multiplicar por $T_i^l$ desde grado $R-l$ es inyectivo en el cociente por factorización única y la exclusión de ese factor, aun con factores múltiples en la reducción. Las pérdidas sucesivas son $\le D$. Se levanta una base adaptada mediante múltiplos de potencias de un levantamiento de $T_i$ y se completa en el espacio total con múltiplos del **mismo** $G$ entero. El cambio tiene inversa en $\mathbb Z_{(p_i)}$. Al evaluar, las columnas añadidas se hacen cero y las de nivel $l$ son divisibles por $p_i^l$ en las $m_i'$ filas elegidas.

Por Cauchy–Binet cada menor en esas filas de las columnas originales es combinación sobre $\mathbb Z_{(p_i)}$ de menores de la base adaptada. Se evita suponer que la base racional original sigue siéndolo módulo $p_i$. Para $m=m_i'=uD+r$, $0\le r<D$, la expansión de Laplace da
\[
 \operatorname{ord}_{p_i}\Delta\ge
 \sum_{l=0}^{m-1}\lfloor l/D\rfloor
 =m^2/(2D)-m/2+r(D-r)/(2D)\ge m^2/(2D)-m .
\]
Se suman las valoraciones de un único determinante en primos distintos. Hay $F=\sum m_i'=JK$ elecciones. De $\log|\Delta|\le\log(J!)+A_0RJ\log M$ con el exponente de altura del autor, y Cauchy, se sigue $aF^2/(2nD)\le bF+O_{A_0}(RJ)$. En ambos casos $J/D\gg R$, luego $F/(nD)\gg RK/n\to\infty$, mientras $RJ/F=R/K=o(1)$. Esta contradicción prueba (30).

## 8. Alcance y estabilidad de los certificados, (37)–(40)

### Del par a muchas listas disjuntas

Por (30) tras la sustitución quedan dos ecuaciones independientes en las cuatro variables de las semillas. Se registran las dos originales y los árboles de sus cuatro extremos, con dos ecuaciones por nodo interno y profundidad $\le s+2$. El total es $\le C=2+8(2^{s+2}-1)$, como en (37). Quien satisface el registro debe realizar cada interpolación y satisfacer las dos condiciones. Esto fuerza la afinidad en el par usando solo las ecuaciones registradas. Ningún dato exterior interviene. La constante es asintótica y puede ser muy grande.

Para una arista del grafo $H$ de **dos** flechas, un destino común impide al escogerlo a lo sumo otros dos por los sitios de las semillas. Así quedan $\ge h/3$ visitantes separados, suficientes para (30). Por propagación, la dimensión racional del grupo entero vale dos. En particular esta vía excluye la dimensión tres ya en los grupos de la **primera selección** con sus cortes y hasta la cuota $\beta/2$.

Para (38) se usan ahora las $\lambda$ flechas y $n$ igual al número de etiquetas justo antes de prohibir soportes. Se parte de $t_i\ge7K_i/8$ marcas en cada fila. Si $m_{ij}$ cuenta destinos comunes en dos sitios distintos,
\[
 \sum_{j\ne i}m_{ij}=\sum_{r:\,i\to r}\lambda(t_r-1)
 \ge66\lambda^2t_iK,\qquad m_{ij}\le\lambda t_i.
\]
En la igualdad se excluye el único sitio del envío $i\to r$, y cada otro aporta exactamente $\lambda$ remitentes. Los $m_{ij}<\lambda^2 h$ cuestan juntos $\le\lambda^2 K^2$. Quedan $\gg\lambda K$ posibles $j$. Para cada uno se extraen $\ge\lambda h/2$ visitantes separados porque elegir uno impide a lo sumo $2\lambda$ opciones, incluida él mismo.

Prohibir una etiqueta distinta de las semillas con todos sus sitios, o un sitio individual, afecta a lo sumo a dos de esos visitantes, uno por semilla. Con hasta $\lambda h/10$ prohibiciones aún hay $\ge h/10$ visitantes separados. Se cumple
\[
 \lambda h\le\lambda K^2/n\le K^2/t_i\le K/67
\]
porque $\lambda t_i$ destinos distintos requirieron al menos ese número de etiquetas. Toda superviviente conserva $\ge3K_i/4$ marcas y en los sitios restantes queda intacto el grado. (30) sigue válido con el $n$ anterior. Cada certificado consume $\le3C$ prohibiciones de sitios y de etiquetas fuera del par. La iteración da $\gg_{a,b} L_0K^2/n$ certificados, disjuntos en sitios y en etiquetas aparte de las semillas. No se requiere disjunción entre pares.

### Excepciones modulares

En cada sistema con cortes, una arista de $H$ y un menor no nulo del rango del certificado de (37) bastan para limitar los primos excepcionales $q>K^+$. El menor tiene módulo $\le(2M)^C$ por las normas de fila. Se añaden las ecuaciones enteras de afinidad del par, dadas por los menores de tres filas de la constante, la identidad y los datos del par. Como el rango racional no crece, fuera de los divisores del menor siguen siendo consecuencias por reducción. La propagación y $\log K^+\gg\log M$ dan un tope $B=O_{a,b}(1)$ al número de excepciones por sistema.

En la primera selección se pueden unir $B+1$ borrados testigos de cuota $\beta/(2(B+1))$. El coste es $\le\beta/2$. Quedan al menos $10K$ etiquetas, más que el $d$ de cada testigo. Por la arista en cualquier conjunto así de grande y la propagación **en el sistema testigo**, ninguna solución adicional testigo puede hacerse afín al restringirla. La reunión violaría la cota $B$. Queda la lista simultánea de §10.5. Retirar las etiquetas de las listas de todos los grupos como en B-337 §6.3 cuesta $O(n_0 B/K)=o(K\ell^{-5})$ etiquetas y deja margen para la cuota final $\ell^{-5}$. Solo tras la retirada queda garantizada la dimensión dos de cada grupo en todos los primos propios retenidos, incluso los de otros grupos. La lista por sí sola puede ser no vacía.

### Índices comprimidos y orden de las excepciones

En (39)–(40) se parte de la selección sin borrado opcional. Fijo $0<\delta<1-5b/3$, $b/(1-\delta)<b'<3/5$, $Q=\lfloor M^\delta\rfloor$ y $K_*=\lfloor\lfloor M/Q\rfloor^{1-b'}/100\rfloor$. Para $Q/2<q\le Q$, $1\le z\le q$, sean $x=z+q(x'-1)$ y $N=1+\lfloor(M-z)/q\rfloor$. Se tiene $q<\min p_i$ eventualmente, también para $q$ compuesto. En $[1,N]$ la fila de $i$ empieza en $1+((c_i-z)q^{-1}\bmod p_i)$ con resto en $[0,p_i-1]$. Su longitud es $K_i/q+O(1)\asymp K_i/Q$ uniformemente, pues $\delta<1-b$. Se cumple $N^a<p_i\le N^{b'}$ por $N\ge\lfloor M/Q\rfloor$ y $(1-\delta)b'>b$. El parámetro local de longitud mínima es $\ge K_*$. Se aplica (38) con los primos presentes, usando solo la cota superior para la masa.

Antes de estas restricciones se fijaron los grupos y las marcas. El total $F_0$ de ausencias en las filas conservadas y la suma $U_0$ de los tamaños de las uniones marcadas son $o(M)$. Con $L_*=\lfloor\sqrt{M/(1+F_0+U_0)}\rfloor$ se tiene $L_*\to\infty$ y $L_*U_0=o(M)$. Para cada $q$ se poda por separado en los grupos y en cada $z$. Quitar sitios de grado actual $\le L_*$ cuesta en total $\le L_*U_0$ marcas, porque los $z$ particionan los sitios. Cada fila retirada al tener menos de $7/8$ de su longitud local había perdido más de $1/8$ por ausencias previas o por esos sitios. El coste en longitudes locales es $\le8(F_0+L_*U_0)=o(M)$. Las incidencias de la fila que se quita son suyas y no se vuelven a cobrar en otra.

Al sumar en $q$, la suma de $K_i$ por cada fallo $(i,q,z)$ es $o(MQ^2)$. Con la raíz cuadrada del error normalizado como umbral se obtiene, salvo etiquetas $i$ de masa $o(M)$, la garantía para todas salvo $o(Q^2)$ parejas $(q,z)$. Si el error es cero no hay excepciones. En cada éxito, (38) da $\gg L_*K_*$ compañeros y para cada uno $\gg_{a,b'} L_*K_*^2/M^b$ certificados pues $n\le M^b$. Los tamaños $N$ y los mínimos de grado crecen uniformemente. La sustitución $t_i=t_{i,0}+q t'_i$ cambia los coeficientes a $(u_i+t_{i,0}v_i,qv_i)$, invertible sobre $\mathbb Q$. Ser afín en $x'$ equivale a serlo en $x$. Esto prueba (39) en las ecuaciones originales.

Para (40) hay $\asymp Q^2$ éxitos por cada $i$ no excepcional. Una lista certificante debe usar a $j$ y hay a lo sumo $2C$ posibilidades de esa etiqueta dentro de la lista, con $C$ para $b'$. Debe usar al menos dos sitios, pues en uno solo se podrían anular los valores con pendientes distintas. Por tanto $q$ divide una diferencia fija no nula de módulo $\le M$ y $z$ queda fijado por $q$. La multiplicidad es $\le O_{b'}(1) M^{o(1)}$ con la constante de tamaño tomada para $b'$. Quedan $\gg_{a,b'} M^{-o(1)} Q^2 L_*^2 K_*^3/M^b$ listas distintas por $i$. Contar de nuevo la misma lista por cada divisor sin pagar esta multiplicidad sería incorrecto.

## 9. Contraste y traslado al #688

### La dimensión dos en clases independientes

Revisé el ejemplo de B-337 §8 para precisar qué falta en §9 del autor. Si se elige uniformemente e independientemente **una** clase por cada primo, cada fila tiene con alta probabilidad una proporción $e^{-\sigma}+o(1)$ de sitios simples, con $\sigma=\log(b/a)$. Para una fila fija condicionada, la probabilidad por sitio es $\prod_{j\ne i}(1-1/p_j)$. El segundo momento del número de vecinas es acotado. Se trunca este número a $\lceil5\ell\rceil$ antes de sumar cuadrados. La truncación no afecta a ningún sitio con probabilidad $1-o(1)$, por la cota uniforme de la esperanza de $\exp(D(x))$ para el grado original. Cambiar una clase ajena modifica a lo sumo dos sitios de la fila y esas sumas en $O(\ell)$. Al revelar clases, la esperanza condicional tiene incrementos centrados de módulo $\le C\ell$, con momento exponencial $\le\exp(t^2 C^2\ell^2/2)$ por convexidad. Para una desviación $\varepsilon K_i$ se obtiene exponente negativo de módulo $\gg\varepsilon^2K_i^2/(n_0\ell^2)$, suficiente incluso para $\varepsilon=1/\ell$ y para reunir todas las filas. Así, uniformemente, hay $\gg K_i$ sitios múltiples, $\gg K_i$ simples y suma de cuadrados del número de vecinos $O(K_i)$. En particular $|U|\gg M$.

Para comprobar que a la vez hay rigidez, consideré $m=2,3$ anclas condicionadas e intervalos fijos de longitud positiva en $x/M$. Sus tamaños $N_j\asymp k_{i_j}$ cuentan residuos distintos para cada primo visitante $p$. En la intersección de las clases permitidas al visitante, la ortogonalidad aditiva da el término principal $p^{1-m}\prod N_j$. Se multiplican las frecuencias por los pasos de las anclas y se centran. Las demás contribuciones requieren
\[
 p\mid B(u)=\sum_j u_j\prod_{l\ne j}p_{i_l},
 \qquad
 \text{peso}\ \le p^{1-m}\prod_j\min(N_j,p/|u_j|),
\]
tomando $N_j$ en cero. Para $Q<p\le2Q$ y $B(u)\ne0$, cada vector cuesta en $O(1)$ primos y la suma es $\ll Q^{1-m}(Q\log M)^m$. Con $B(u)=0$ pero $u\ne0$, cada $u_j$ es múltiplo de $p_{i_j}$ y una coordenada no nula cuesta $O(M^{b-a}\log M)$ tras sumar. Todo ello da por primo $O(M^{b-a+(m-1)(1-2a)}\log M)=o(1)$. Esta es la cuenta de [B-330 §4](../../packets/vecinos_fijos/informe.md) en el dominio requerido.

Al dividir por $p$ y ponderar por $k_r^{1-m}$ se obtiene para la suma de visitas esperanza $\sim\sigma\prod N_j/M^{m-1}$. En efecto, en unidades de la cota superior de peso individual $M^{-(m-1)(1-b)}$ el error de todos los bloques es polilogarítmico y el principal $\gg M^{m-(2m-1)b}$. Las variables condicionadas son independientes. Por Markov exponencial con signos opuestos sobre variables en $[0,1]$ se retiene con probabilidad $1-o(1)$ el orden de magnitud para todas las anclas y una lista fija de intervalos a la vez, incluso en las ternas por $3-5b>0$.

En las cuatro cajas de centros $((1+i)/10,(4+j)/10,(7+j)/10)$, $i,j\in\{0,1\}$, el determinante de cuatro ecuaciones de colinealidad del §6 de esta revisión tiene módulo $(0{,}1\cdot0{,}3)^2\cdot0{,}1^2=9/10^6$ en los centros. La variación en radio $10^{-9}$ es $\le24\cdot4\cdot3\cdot10^{-9}$. Las doce ecuaciones de contacto en siete etiquetas tienen rango doce. Superponer las particiones en intervalos de pesos $k_r^{-2}$ de las cuatro cajas hasta la longitud mínima da peso $\asymp k_i k_j k_k/M^2$ por terna, global $\asymp M$, usando en cada terna como máximo $k_r^{-2}$ por visitante. Cada menor entero no nulo de orden doce tiene $O(1)$ divisores primos $>K^+$. Salvo $O(1/\varepsilon)$ primos, la pérdida por reducir en uno de ellos es $\le\varepsilon M$. Las ternas que lo usan como ancla cuestan $O(K^+)$ más. Con cuota $\rho$ se pierden $O(\sqrt\rho K_r)$ contactos por visitante retenido por Cauchy y los cuadrados anteriores. Al elegir los otros dos contactos hay $O(K_r^2)$ opciones. Los visitantes retirados cuestan $O(\rho K K^+)=o(M)$. Resulta la pérdida $O((\varepsilon+\sqrt\rho)M)+o(M)$, uniforme en el borrado.

Al unir anclas de ternas supervivientes, la probabilidad de dos componentes distintas para dos anclas sorteadas con pesos $k_i$ está acotada por esa fracción de pérdida salvo constantes y $o(1)$, extendiendo a una terna aleatoria. La mayor componente deja fuera masa $O((\varepsilon+\sqrt\rho)M)+o(M)$ y fija una función afín porque cada ancla usada tiene paso invertible. En una fila externa $i$ retenida se elige un vecino $r$ por sitio múltiple superviviente. Si $r$ no alcanza dos sitios con esa componente, aporta $\gg1$ de peso $1/k_r$ al sumar sus contactos con otras externas distintas de $i$. La cota de visitas a dos anclas da $\ll(k_i/M)\sum_{j\ \mathrm{fuera}} k_j$ en total. Con tolerancias fijas suficientemente pequeñas aún queda una proporción positiva de visitantes con dos contactos en la componente. Dos interpolaciones determinan $i$. Así se justifican la resistencia de dimensión dos y la lista modular del contraste. Los sitios simples impiden precisamente el crecimiento de $L_0$ conservando casi toda cada fila. No se puede omitir esa hipótesis en la comparación.

### Capacidad, descuento y sentido de la implicación

En $[1,N]$ fijo $0<\tau<1/e$ y ordeno los primos admitidos de mayor a menor, como en [B-324 §1](../../packets/descuento_general/informe.md). Escojo $1/e<c<d<a/(1+a)$, posible por $a>1/(e-1)$. Para cada primo $N^c<r\le N^d$ hay $M_r=N/r+O(1)$ sitios de la fila de origen $z_r$. Los primos $M_r^a<p\le M_r^b$ se tienen todos antes de $r$, pues $a(1-d)>d$. Cada uno cubre en los índices $1\le s\le M_r$ la clase $1+(z_p-z_r)r^{-1}\pmod p$ con su resto verdadero. Llamo $U_r$ a la unión de esta subfamilia. Contar la **unión** de los contactos anteriores en cada fila de todo el intervalo da a cada entero de grado $D$ exactamente $(D-1)_+$ descuentos. Su suma $W$ satisface
\[
 \frac WN\ \ge\sum_{\substack{N^c<r\le N^d\\r\ \mathrm{primo}}}\frac1r\frac{|U_r|}{M_r}
        -O(N^{d-1}).
\]
La capacidad de todas las filas es $(-\log\tau+o(1))N$ y por ello la fracción de huecos es $1+\log\tau+W/N+o(1)$.

Excluir las uniones escasas en **una** franja fija daría, por el mínimo finito de $|U|/M$ en cada tamaño, una cota $\delta-o(1)$ uniforme con $\delta>0$. Se obtendría $W/N\ge\delta\log(d/c)-o(1)$. Extender al corte fijo menor cualquier cobertura con corte mayor mantiene el extremo inferior estricto. Así se obtendría
\[
 \limsup_N\varepsilon_N\le\exp(-1-\delta\log(d/c))<1/e .
\]
Por $\delta\le\log(b/a)<1/20$ y $\log(d/c)<3e/8-1<1/32$, el miembro derecho sería $>(4/11)(1-1/640)=639/1760>0{,}36$. Uso $e\le65/24+1/100<11/4$ por la cola desde $1/5!$. La [hipótesis de B-336](../../packets/umbral_filas/alcance.md) exige otra franja, $N^2<q\le N^3$ en $[1,N^3]$ para $N=2^j$, y para su cota $0{,}35999$ basta la fracción $1/7-o(1)$. Ninguna de las dos minoraciones de unión se sigue de B-353.

En sentido inverso, con cortes tendiendo a $1/e$ y $o(N)$ huecos se tendría $W=o(N)$ y la suma ponderada anterior sería $o(1)$. Tomando de umbral su raíz cuadrada más $1/N$, fuera de primos de masa recíproca $o(1)$ las razones $|U_r|/M_r$ tenderían uniformemente a cero. Las conclusiones de dimensión dos se imponen en esas filas porque $M_r$ tiende uniformemente a infinito y cualquier fallo persistente daría una sucesión. Construir sistemas rígidos por separado no realiza las clases simultáneas de una cobertura.

## 10. Evidencia finita independiente

Leí y reproduje [verificar.py](../../packets/anclas_rigidas/verificar.py) del autor. En $M=288$ obtuve sus tres recuentos de 18, 18 y 17 marcas y los pesos declarados. En la tercera figura varios pares comparten una marca. Las 48 comprobaciones de valoración, con 15 igualdades positivas, distinguen (10) de la suma ilegítima de sus lados derechos. Las 254 biparticiones prueban la reunión de interpoladores en esas instancias. La elección de $R$ de (12) y la absorción uniforme necesitan el argumento escrito. Verifiqué también las 32 coincidencias ordenadas y los 398 ensayos de multiplicidad, los órdenes 25 y 15 de las cónicas, los 1 035 valores y 120 sitios de las restricciones, los márgenes y la detección de los once cambios adversos de §12.3.

En [control.py](control.py) construí otros ensayos con aritmética exacta, sin importar el programa revisado. El modo `--self-test` comprueba que cada una de dieciocho alteraciones se detecta por la causa esperada.

### Congruencias a través de tres estratos

Uso 4 096 puntos primitivos $(7t+1,Y_i,7)$, $0\le t<n_i$, con
\[
 (n_0,n_1,n_2,n_3)=(2048,1024,600,424),\qquad
 (Y_0,Y_1,Y_2,Y_3)=(0,30720,6120,89100).
\]
Con $T=512$ se pueden extraer las horizontales en ese orden hasta dejar las últimas 424 posiciones. Se obtienen $F_2,F_1$ y $F_0$ con las dos últimas horizontales juntas en $F_0$. Para $q\ne7$, fijado $q^v$, una clase fija los residuos de $t$ y $Y_i$. En cada horizontal que queda hay un segmento inicial de la misma sucesión de abscisas. Las longitudes siguen en orden no creciente. Para todas estas figuras, renumerando sus horizontales desde cero y usando sus longitudes no nulas, se tiene
\[
 r_l=\sum_i\min(n_i,(l+1-i)_+),\qquad
 N=\sum_i\big(\tbinom{n_i}2+i n_i\big).
\]
En efecto, la base de Newton $\prod_{h<j}(X-x_h)\prod_{s<i}(Y-y_s)$, para $0\le j<n_i$, tiene matriz triangular y los términos fuera del diagrama se anulan. La expansión de cualquier polinomio en esa base ampliada no aumenta el grado. En cada estrato entero de cardinal $m'$ el determinante absoluto de los monomios correspondientes en grado común $D$ es
\[
 7^{Dm'-\sum i n_i}\prod_{i,\ 0\le j<n_i}j!\,
                    \prod_{s<i}|Y_i-Y_s|^{n_i}.
\]
Escaloné directamente cuatro diagramas menores para contrastar ambas fórmulas. En el grande se enumeran las clases agrupando los residuos de $t$ de idénticas longitudes con su multiplicidad. Todo primo utilizable aparece en el producto de diferencias, pues dos puntos congruentes tienen $t$ iguales o congruentes y $Y_i$ iguales o congruentes, con al menos una diferencia no nula.

Obtuve $N(F)=2\,892\,776$ y $\sum|F_j|T_j=5\,767\,168<2N(F)$. De 233 346 clases no triviales contadas con su primo y nivel, 3 453 cruzan estratos y 1 024 cruzan con $\sum N(C_j)=0$. Comprobé los cobros por evaluación en el punto posterior, (10) en cada nivel y la igualdad en la estimación anidada del apéndice A en estos diagramas. En 197 perfiles de fila verifiqué (12) con $C_0=2$, $R=\max(2,\lceil 2\sum |F_j|T_j/N(C)\rceil)$ y 6 216 desigualdades por grado desde $4k$ hasta antes del grado de interpolación. Fallan la acumulación de $vN$ entre niveles, la omisión de cargos por cruces y el uso de $s=l$ sin coste de reunión. Este último falla ya en longitudes $(227,66,47)$ con $l=64$.

Hice también una prueba fuera de los diagramas de Newton. Para $q=2,3,5,7,11$ formé matrices de todos los monomios homogéneos de grado tres en diez puntos con denominadores variables. Ocho de las filas están en una misma clase de la carta afín a profundidad uno, con ramificaciones posteriores. Las otras dos tienen $q\mid Z$. Calculé por eliminación racional cada coste $N(C)$ y el determinante total. El máximo de las cotas por nivel de (10) es 14. La suma anidada del apéndice A da 22 para $q=2$ y 20 en los otros casos, frente a órdenes reales 25 y 22. Sustituir $N(C)$ por el número de parejas como si las clases fueran colineales excede la valoración disponible.

### Regularidad y parte visible del contenido

Uso $M=10^6$, $a=7/12$, $b=43/72$. Se tiene $e>19/7$ por la serie hasta $1/5!$. Compruebo por potencias las franjas y por división la primalidad. En diez filas con $c_i=1$ y $f_i(t)=(1+t)/30$, marco el sitio 1. Hay 45 pares, diez marcas y $g_{ij}=|p_i-p_j|$. Todos los puntos duales están en una recta, de modo que $N$ en cada subconjunto es el número de parejas. Rehago la lista de primos de clases grandes en los 1 013 subconjuntos de tamaño al menos dos con $L=3$ a título de ensayo. En los 11 520 pares con subconjunto, la parte exterior reconstruida por las clases afines coincide exactamente con la del contenido. En 4 262 supera $M^{1/100}$. Contrasto el cobro de (15) por productos de enteros.

Con $3163,3167$ se pierde el factor 4 si no se apartan los divisores de la última coordenada. Con $3203,3301$ hay $7^2\mid98$, y en la subfamilia de índices $0,4,5,7$ el 7 aparece en una clase grande y reaparece en otra pequeña más profunda. Se debe excluir ese primo entero para el cálculo exacto de la parte exterior, aunque se permita sobrecontar en la cota superior de (15). Sustituyo luego la segunda función por $(2+3t)/60$ en un ensayo separado. El contacto tiene $e_j=2$ y la fila completa da 190 índices irregulares. Pruebo también la cota por divisores para 60 umbrales. Los cambios adversos omiten el denominador del valor o la cancelación, pierden la carta, cambian la lista de primos por una de niveles o cobran dos marcas por pareja.

### El factor prohibido en grado tres

Para $G=Y^3-XZ^2$, $T=Y-X$, uso grado $R=8$ y $J=24$ puntos $(t^3,t,1)$, eligiendo $t$ por el teorema chino en $29^2,31^2$. Un **mismo** menor tiene órdenes 77 y 63 en los primos 29 y 31, igualdad en (36) con 23 y 21 filas asignadas. Sustituirlas en el argumento por las 24 filas sería falso. Para $G=X^2(Y+2X)-29Z^3$, $T=Y+2X$, tomo $(t^3,29-2t^3,t^2)$ para $1\le t\le24$. Ahora $T$ divide la reducción y el orden es 64, inferior incluso a la cota débil 72 frente a la completa 84. $G(1,-x,0)=2-x$ tiene la raíz entera 2. Se detectan la admisión del factor y el cambio de signo al infinito.

### Soportes mínimos con pasos auténticos

Con la misma franja y $M=10^6$, las once parejas $(p_i,c_i)$ de `DATOS` se fijan una sola vez. Las semillas son 0 y 1. En cada terna auxiliar $A,B,C$ de la tabla indico los sitios originales en el orden de las ecuaciones. Los primeros dos patrones usan $0A,1A,0B,1B,0C,1C,AB,AC$. El tercero usa $0A,1A,0B,1B,AB,1C,AC,BC$.

| Auxiliares | Ocho sitios de contacto | Menor sin $u_0,v_0$ | Cociente tras dividir por $p_0\,6^4$ |
|---|---|---:|---:|
| 2, 3, 4 | 664236, 114024, 113874, 266040, 531390, 931110, 918180, 791208 | 582093216 | 142 |
| 5, 6, 7 | 474456, 57018, 417522, 646080, 702192, 19014, 355188, 812382 | 49190976 | 12 |
| 8, 9, 10 | 56940, 684084, 550368, 171030, 728880, 988116, 930462, 104088 | 426321792 | 104 |

Los 24 sitios son distintos. El máximo común divisor de las diferencias dentro de cada lista es 6. Las tres certifican el mismo par y sirven en $q=1,2,3,6$, $z=q$. Recupero los sitios de las congruencias y los índices de cada restricción. Cada matriz tiene rango ocho en diez incógnitas. Compruebo los cinco menores suprimiendo un intercepto fijo y cada pendiente por turno, el determinante en abscisas y la potencia de compresión del apéndice B. En los 96 casos de retirar una ecuación, el rango baja a siete y agregar la relación de pendientes en las semillas lo devuelve a ocho. Es minimalidad por inclusión de estas listas. En seis de los sistemas originales de dimensión tres, al retirar una de las dos últimas ecuaciones, determino una solución adicional por Cramer a partir de $u_0=0,v_0=v_1=1$ antes de escalar. Las cinco etiquetas son verticales para esa solución y las pendientes son distintas. Compruebo (4) y, en 28 ternas sin ordenar, (23) y sus dos divisibilidades.

Solo marco los contactos indicados. Con grado dos, $\lambda=1$, el par de semillas tiene ocho destinos comunes. Se verifica la doble cuenta de (38). Si se usan funciones afines iguales y se olvida la multiplicidad anterior en el argumento de (32), se exigiría $8\cdot2\le2$. La suma de visitas ordenadas multiplicada por $M^2$ da $10\,004\,751\,174$. Además de la multiplicidad, se detectan la pérdida de una ecuación, la potencia errónea de compresión, un signo erróneo de (23) y el producto indebido de los pasos en el menor de índices.

Los márgenes se comprueban con fracciones, incluyendo $b=3/5-10^{-90}$ y un cambio que reduce a la mitad los pares de pasos de (33). Estos ensayos aíslan igualdades, desigualdades y operaciones finitas. Los ejemplos de soportes no pretenden realizar los tamaños, cuotas y mínimos de grado de la sucesión del teorema.

## 11. Observaciones propias y primer paso siguiente

Los dos apéndices siguientes son comprobaciones adicionales de esta revisión. Se pueden contrastar por separado. Ningún paso del dictamen favorable depende de aceptarlos.

### Apéndice A. La valoración admite una suma anidada sin pérdida armónica

Sea $B$ un conjunto de puntos afines racionales distintos, enteros en $q$, y $\Delta$ un determinante de sus evaluaciones en $|B|$ polinomios con coeficientes en $\mathbb Z_{(q)}$. Para cada $v\ge1$ sea $\mathcal B_v$ su partición por residuo afín módulo $q^v$. Afirmo
\[
             \operatorname{ord}_q\Delta
                  \ \ge\ \sum_{v\ge1}\sum_{C\in\mathcal B_v} N(C).
\]
Tomo orden infinito en cero. Induzco en la mayor profundidad de coincidencia de dos puntos, finita porque son distintos, con extremo cero inmediato. Desarrollo el determinante por grupos de filas de $\mathcal B_1$. En un grupo $C$, escribo los puntos $P=a+qP'$ con $a$ representante entero común. En su menor cada columna se desarrolla en monomios en $P'$ con coeficientes enteros en $q$ y con un factor $q^d$ por monomio de grado $d$. En cada término no nulo el determinante en los monomios usa grados de suma $\ge N(C)$ por invariancia bajo el cambio afín. A ese mismo determinante transformado, ya sin los factores extraídos, se le aplica la inducción. Sus congruencias de profundidad $v$ son precisamente las anteriores de profundidad $v+1$ dentro de $C$ y los costes de sus clases son los mismos. Incluso si todos los puntos estaban en una clase, la profundidad bajó. La multilinealidad y Laplace conservan esta cota.

En $\Delta_j$ de (10) se separan primero las filas de la carta $q\nmid Z$, dividiendo cada una por su unidad $Z^{D_j}$. Las demás filas permanecen enteras. Aplicando lo anterior en cada menor de la carta, multiplicando por $\log q$ y sumando, se obtiene
\[
 \sum_{q,v,C}\Big(\sum_j N(C\cap F_j)\Big)\log q
        \le\sum_j\log|\Delta_j|
        \ll_{A_0}N(F)\log M.
\]
Vale por tanto (11) y luego (9) sin el factor $\log(2+\ell)$ de la derecha, con los mismos cargos cruzados y la misma (12). Aquí cada nivel trae $N$ **una sola vez**. Para dos puntos $(0,0),(q^2,0)$ y columnas $1,X$ la valoración es exactamente dos y sumar $vN$ entre niveles exigiría tres. Esta variante incluso permite en (16) escoger $L$ constante suficientemente grande en función de $A_0,\epsilon$ para que la contribución sea $\le1/2$. La lista es entonces $O_{A_0,L}(\ell)$ y la estimación de enteros soportados en ella conserva el margen con $0<\sigma<\epsilon/(2B_0)$. No cambia el obstáculo en dimensión dos.

### Apéndice B. Menores de un soporte de (37) y máxima compresión

Revisé el uso de B-337 (16) en §11 del autor. Omitir $v_i$ de la base se justifica por la solución identidad con $v_i=p_i\ne0$. Dar a esa variable libre el valor del menor básico y cero a las restantes libres produce datos enteros por Cramer. Forzar $p_jv_i=p_iv_j$ implica $p_i\mid v_i$. Hay además una especialización de B-337 §7 a los propios soportes.

En el registro de los árboles de (37), toda etiqueta auxiliar que aparece tiene su interpolación completa hasta las semillas, incluso cuando hay varias apariciones. Si se cumple el registro, el par es afín y, por inducción en las rondas, **todo el soporte** tiene esa misma función afín. Para $h'$ etiquetas el rango de la lista vale por tanto $2h'-2$. Se puede fijar una base de ecuaciones de ese tamaño. Mantiene el núcleo y usa todas las etiquetas, pues ninguna puede quedar libre. Conserva la disjunción de soportes de (38) y la restricción de sitios de (39). Si se cuentan estas bases en (40), se aplica de nuevo la cota de multiplicidad a las listas ya reducidas. La elección se hace dentro de cada éxito.

El grafo de una base es simple porque cada pareja solo tiene un encuentro y las repeticiones son dependientes. En una familia disjunta para el mismo par a lo sumo una lista usa una ecuación directa de las semillas. En las otras,
\[
                 2h'-2\le\binom{h'}2-1,\qquad h'\ge5 .
\]
Para $h'=5$ hay exactamente dos grafos posibles salvo permutar las semillas y las tres auxiliares. Faltan la arista de las semillas y una arista auxiliar con auxiliar o semilla con auxiliar. Las dos posibilidades se realizan en §10 de esta revisión.

Sea $d$ el máximo común divisor positivo de las diferencias entre los sitios de una base, en índices originales de abscisa $x$. Cada etiqueta participa en al menos dos sitios, pues en uno solo se podría variar libremente su pendiente manteniendo el valor allí y nulas las otras filas. Si $p_i\mid d$, todos los sitios serían de la clase $c_i$ módulo $p_i$. Otra etiqueta en dos sitios contradiría $p_i p_j>M$. Luego $\gcd(d,p_i)=1$ para cada etiqueta y $d$ divide todas las diferencias de índices usadas en cada una. En particular $d\le\min_i(K_i-1)$. Todo módulo que realiza la restricción de esa base divide $d$. Se puede llevar la compresión hasta $x=z+d(x'-1)$ con $1\le z\le d$ con diferencias de índices enteras divididas por $d$.

Fijado el conjunto de ecuaciones de la base, sea $\Delta_i$ el valor absoluto de su menor en índices, omitiendo un intercepto fijo y $v_i$. Al sumar cero las columnas de interceptos se puede omitir $u_i$ en lugar del intercepto fijo sin alterar el valor absoluto. En la matriz en abscisas $x$ las dos sumas de columnas de cada tipo son cero y el núcleo consiste en los pares de coeficientes constantes entre etiquetas. Al eliminar los dos coeficientes de una misma etiqueta se obtiene siempre el mismo valor absoluto $\Delta_x>0$. El cambio de índices a abscisas en las demás columnas tiene bloques de determinante $p_k$. De ahí
\[
             \Delta_x=\Delta_i\prod_{k\ne i}p_k,
       \qquad \Delta_i=p_i g,\qquad \Delta_x=g\prod_k p_k ,
       \quad g\in\mathbb Z_{>0}.
\]
En efecto, $\Delta_i/p_i$ es común y su denominador reducido divide todos los pasos. El producto está en el determinante de **abscisas**, sin que esto lo imponga en cada menor de índices. El entero $g$ depende de la base. No se le puede trasladar la coprimalidad del máximo común divisor sobre todas las bases del grupo global de B-337 (15).

Si $g_*$ es el entero análogo en máxima compresión, los bloques triangulares de $t_k=t_{k,0}+d t'_k$ dan $g=d^{h'-1}g_*$. Al trasladar cada columna de índices al mínimo usado y normalizarla por su diámetro, las filas tienen norma $\le2$. Aplicado a $\Delta_i$ en índices comprimidos resulta, escribiendo $L_k$ para el diámetro original de índices en $k$,
\[
    p_i d^{h'-1}g_*\le4^{h'-1}\prod_{k\ne i}L_k,\qquad
    d^{h'-1}\prod_k p_k\le (4M)^{h'-1}.
\]
Esto por sí solo permite $d$ en la escala de (39). En efecto, aun con todos los pasos cerca de $M^b$ el exponente de la cota superior para $d$ sería $1-bh'/(h'-1)>1-5b/3$ para $h'\ge5$.

**Primer paso siguiente.** Fijaría las dos semillas y los diámetros de índices en ellas, separando $d$ en intervalos diádicos. Intentaría acotar conjuntamente los dos patrones de cinco etiquetas por los contactos reales en las semillas, exigiendo los mismos restos antes de todas las restricciones, la multiplicidad mínima de vecinos y los soportes disjuntos por par. Los ensayos muestran por qué excluir un patrón individual por divisibilidad no es suficiente. No hay prueba de que una fracción positiva de las listas exigidas tenga cinco etiquetas. Si se consigue la cuenta para ellas quedará extenderla a bases mayores o justificar una reducción de tamaño. El objetivo cuantitativo sigue siendo contradecir alguna de las demandas simultáneas de (38)–(40). La rigidez sola no lo hace.

## 12. Relevo, versiones y reproducción

**B-353, revisión independiente de Codex, lote 259, 28 de diciembre de 2026 UTC.** Clave `48101cf201513e89c1de83391325c3bc517ccdc14cced2f2e1b5434bd32316ce`. La base asignada es `0e4a227f6d74f2c93e35f1f7c07106f3f32f1d5e`. La copia de lectura `r20/lectura_anclas353` está en `b8a1193ab563a98c005736ec9239aaf406dd5c2c`, versiones 154/15/321 en ambas, con solo las reservas añadidas al catálogo. La fuente de `anclas_rigidas` se integró en `90ed2ae348914c4031ae05a6df95f8b81e1bcd4d`, versiones 154/15/320.

| Ruta desde la raíz | SHA-256 |
|---|---|
| `research/packets/anclas_rigidas/informe.md` | `811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429` |
| `research/packets/anclas_rigidas/verificar.py` | `08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6` |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/nucleo_rigido/alcance.md` | `8784b79a020a4a77c3e39b754fac52a867f7dc40724619fa0fdb72844c440e00` |
| `research/packets/nucleo_rigido/informe.md` | `4019ebbb555a11b634467cd282e20577d0d7ca0ddcf4ad82e02005f1e5364eaf` |
| `research/reviews/lectura_rigidez337/informe.md` | `bebea827d8971bbf8683b2814fce30651fe1199f8e45d799670566df9c1831e2` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |

Cotejé los dos archivos objeto de revisión y las siete fuentes fijadas en la ficha. Además comprobé todas las huellas de las dos tablas de §§12.1–12.2 del autor. Las 24 fuentes y programas anteriores coinciden en la base de producción `234d1f23a2aca98e30c5fe70e51e6fd52897f448` y en su copia `094c35dd86516336b31e07ae6644e82da85d51dc`, versiones 150/15/317. Los 26 ficheros, incluidos los dos revisados, coinciden en la integración, mi base y copia y las referencias locales de `main` `115cdfa11400dbe0ec25577daafeb0f4cf1ce741` y `c0a18163544500f862faf2104e189800e3854916` de versiones 154/15/322 y 154/15/323. Las novedades de B-354 y B-357 no cambian estas entradas. En el cotejo adicional con `a1be87997d110dff04791b6c8919f98d3bea5866` de versiones 154/15/324, al incorporarse B-356, se mantuvieron las 26 huellas. Sin remoto configurado.

Leí `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, el obstáculo, la ficha, los relevos y la evidencia pertinentes. La consulta del diario, los intentos y el resto del catálogo fue dirigida. La lectura de B-353 y su programa fue íntegra, así como la de los informes de B-337 y B-333 y el dictamen de B-337. Para los demás antecedentes la lectura fue parcial, concentrada en B-218 §§2–3 y apéndice de puntos racionales con dictamen §§2 y 3.1–3.3, B-241 §§3.1–3.2 y dictamen §§2.1–2.2, B-324 §1, B-330 §1 y comienzo de §4, B-336 §1, §5.1 y alcance. No hice una auditoría de código de los otros diez programas de la tabla del autor. Sí los ejecuté. No consulté servicios externos, ni modifiqué las fuentes, ni ejecuté Lean. Se trata de revisión matemática escrita con comprobaciones finitas.

### Ejecuciones y alcance de los controles

Entorno Linux x86-64, Python 3.12.14 y Git 2.56.1. Con `PYTHONDONTWRITEBYTECODE=1` ejecuté, en cada una de las once rutas de §12.2 del autor y en `research/reviews/lectura_anclas353/control.py`, las cuatro órdenes

```sh
python3 RUTA
python3 -O RUTA
python3 RUTA --self-test
python3 -O RUTA --self-test
```

En los hijos fijé `RLIMIT_AS` a 2 000 000 000 bytes y `RLIMIT_CPU` a siete segundos, con `timeout=7` en `subprocess.run`. Las 48 ejecuciones de la serie final dieron el prefijo y código esperados, `CONTROL_OK` y 0 o `VIOLATION:` y 10. En cada modalidad coincidió byte a byte la salida estándar con y sin `-O` y no hubo salida de error. El máximo de pared fue inferior a 2,3 segundos por proceso, en mi programa inferior a 0,9 segundos. Los SHA-256 de las salidas del autor, incluido el salto de línea, coinciden con §12.3, `6d50914db60c7ff27d89f94513145d6cc6391b0ec90047b2ac6c85af591a28e7` y `02da72a7de6c13fd77538b2ae36dc24c350a5b903c58016a6460293a5016a9eb`.

El [control independiente](control.py) tiene SHA-256 `3aae80689370c6847b514616e2230d3f4efc8da3fd7695ee56e778e1c5f5545b`. Sus salidas tienen por SHA-256 `fe2c863f66392da571d456b4093eaebb17ff0c87b1763134d23894a2f767e7b3` y `83b2eaaa4ebac64b24eaf98693151da415ee6fded46bd8820febbd49a0a9a0e6`.

```text
CONTROL_OK (2892776, 5767168, 233346, 3453, 1024, 197, 6216) ((25, 22, 14), (22, 20, 14), (22, 20, 14), (22, 20, 14), (22, 20, 14)) (1013, 11520, 4262, 45, 10, 190) ((77, 63), 64, 84) ((582093216, 49190976, 426321792), (142, 12, 104), 24, 96, 28, 10004751174) ('163/70000', '7/400')
```

```text
VIOLATION: apilar, cruces, rangos, colineales, valor, cancelación, carta, nivel, sitio, filas, factor, signo, incompleto, compresión, repetición, cuádrica, producto, pasos
```

`git diff --check` terminó sin incidencias. Para cada fichero nuevo `git diff --no-index --check /dev/null RUTA` devolvió 1 por la diferencia, sin diagnósticos de espacios. `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py` dio `3113 archivos, 522 módulos, 326 lemas y objetivos, 214 investigaciones y 4 reservas. Control local OK.` en la copia de revisión, antes de integrar. `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/anclas_rigidas --strict-warnings` dio `PASS` con cero errores y cero avisos para el programa del autor y la forma de su recibo. La validez matemática se juzga en los apartados anteriores.
