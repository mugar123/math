# Presión de pares con control del segundo momento del lado alto

Intervalos, ronda 6. Prueba escrita y [verificador racional](presionalta.py). Refinamos [presion036](presion036.md) aplicando el determinante de incidencias parciales de [pendientes §2](../ronda5/pendientes.md) a los propios primos grandes. El progreso está en la parte por encima de la raíz. El factor de pérdida en potencia del segundo momento pasa de $n^{2v-1}$ a $n^{v-1/2}$ para el corte alto $n^v$.

## 1. Segundo momento recortado en el lado alto

Sea $Q\in[\sqrt n,n^{0.9}]$ y $S$ cualquier conjunto de primos de $(Q,2Q]$. Para las clases arbitrarias $a_q$ de esos primos escribimos $d$ para su grado en $[1,n]$. Con $L=\log n$ y una constante absoluta $C$,
$$
\boxed{\sum_{d>\sqrt n}d\ll Q/L,\qquad
\sum_{d\le\sqrt n} d^2\ll Q\sqrt n\, L^C.}\tag{1}
$$
La primera cota es inmediata por pares de posiciones. Si hay $m$ puntos de grado superior a $\sqrt n$ y $A$ es su suma de grados, $A^2/|S|\le A+m^2$ por Cauchy, ya que cada par de puntos distintos comparte a lo sumo un primo de $S$. Como $m^2\le A^2/n$, obtenemos $A\ll|S|$, siendo trivial el caso $S$ vacío.

Si $Q\le\sqrt n L^2$ basta la cota del resto chino $\sum d^2\ll n+Q^2$. Supongamos $Q>\sqrt n L^2$ y pongamos $K=\lceil n/Q\rceil+2$. Para cada $q$ sea $M_q$ el número de otros primos $r$ que tienen algún acierto común con $q$ en un punto de grado $\le\sqrt n$. Como $qr>n$, este punto es único por pareja y
$$\sum_q M_q=\sum_{d\le\sqrt n}d(d-1).$$
Para todo entero $B$ con $2\sqrt n\le B\le |S|$ probaremos
$$
\#\{q:M_q\ge 2B\}\ll \frac{Q\sqrt n}{B} L^{C_0}.\tag{2}
$$

Tomamos los primos de la izquierda y para cada uno elegimos exactamente $2B$ de los otros primos indicados. Escribamos $z_q$ para el representante de la clase en $[0,q)$ y $z_q+t_rq$ para el punto correspondiente al primo elegido $r$, con $0\le t_r\le K$. Formamos los puntos distintos
$$(X,Y)=(q,z_q+jq),\qquad 0\le j<K.$$
Cada punto hereda $2B$ marcas en primos $r$ con $Y-a_r\equiv(j-t_r)X\pmod r$. Hay a lo sumo $3K$ pendientes por primo, tomadas en $[-K,K]$ (la cardinalidad $2K+1$ es menor que $Q$). Las coordenadas tienen módulo $O(n)$.

Usamos grado $R=\lceil n/(B\sqrt L)\rceil$ y $N=(R+1)(R+2)/2$. Se cumplen $R\le\sqrt n$ y $R/K\gg\sqrt L$ para $n$ grande, por $B\le |S|\ll Q/L$. Si hay al menos $N$ puntos, en cada muestra de $N$ las proporciones de marcas $\alpha_r$ suman $2B$. El primer término del determinante de [pendientes (2)](../ronda5/pendientes.md) es por Cauchy
$$
\gg \frac{B^2 L}{K |S|}\gg \frac{B^2 L^2}n.
$$
El término negativo es $O((B/R)L)=O(B^2L^{3/2}/n)$. La diferencia excede la cota superior $O(L)$, de modo que todos los puntos yacen en una curva de grado $\le R$. Si había menos de $N$ puntos, su cardinal ya es $O(R\sqrt n)$.

**Recuento en la curva.** Queremos $O(R\sqrt n\,L^{C_0})$ puntos. Para los factores reales irreducibles de grados dos y tres vale por Bombieri–Pila y Pila, en [Bloom y Duker Lichtman, arXiv:2312.12890v3, Theorem 1 p. 1](https://arxiv.org/abs/2312.12890v3). Para cada factor de grado $j\ge4$ usamos [Binyamini–Cluckers–Novikov, arXiv:2302.04209v2, Theorem 1 p. 2](https://arxiv.org/abs/2302.04209v2), que da $O(j^2 n^{2/j}L^\kappa)$ con $\kappa$ absoluto. Para $4\le j\le L$ se suma con $j^2\le Lj$, $n^{2/j}\le\sqrt n$. Para $j>L$ usamos $n^{2/j}\le e^2$ y $\sum j^2\le R^2$. Así obtenemos lo requerido para los factores no lineales sin necesitar una separación en potencia entre $R$ y $\sqrt n$.

Ninguna recta contiene $M\ge R$ puntos del conjunto. En efecto sería no vertical porque $R>K$. Su ecuación $eY=c+aX$ tiene coeficientes enteros de altura polinómica con $e>0$ por dos puntos distintos. Hay $O(1)$ primos de la franja que dividen $e$. Para una marca compatible $c\equiv ea_r\pmod r$, se tiene $r\mid a-e(j-t_r)$ porque $X=q\ne r$. Los enteros no nulos $a-el$, $|l|\le K$, tienen juntos $O(K)$ divisores primos posibles. Si $a=e(j-t_r)$ exactamente, el punto de acierto es $Y-(j-t_r)X=c/e$, y por la elección de las marcas hay a lo sumo $\sqrt n$ primos así. Por tanto cada punto conserva al menos $B$ y a lo sumo $2B$ marcas incompatibles para $n$ grande. En cada primo incompatible $r$ las primeras coordenadas marcadas ocupan a lo sumo $3K$ residuos por $(el-a)X\equiv c-ea_r\not\equiv0\pmod r$. Con sus proporciones $\beta_r$ sobre los $M$ puntos, la criba mayor por pares de primeras coordenadas da
$$
\sum_r\left(\frac{\beta_r^2}{3K}-\frac{\beta_r}M\right)\log r\le\log(2Q).
$$
El término positivo es $\gg B^2L^2/n$ y el negativo es $O(B^2L^{3/2}/n)$ como antes, absurdo.

Por tanto el total de puntos es $O(R\sqrt n\,L^{C_0})$. Dividir por $K$ da (2). Al sumar en niveles diádicos de $B$ y acotar directamente los $M_q\le 6\sqrt n$ se obtiene $\sum M_q\ll Q\sqrt n L^{C_0+1}$. El término lineal $\sum d=O(n)$ se absorbe también. Esto prueba (1).

## 2. Integración de los pares

Tomemos $c=9/25$ y $c<X<0.4$. Para cualquier perfil de las clases de primos admisibles, sean $t$ el grado total y $U$ los huecos. Usamos los pares $p<q$ con
$$x=\log_n p\le X,\qquad \log_n q\le V_X(x)=\tfrac12+X-x.$$
Sean $A_X$ la cuenta puntual de tales pares de aciertos y $P_X=(A_X-(t-1)_+)_+$. Ponemos
$$
I(X)=\int_c^X\log\frac{V_X(x)}x\,\frac{dx}x,\qquad
D(X)=I(X)-(\log(1/c)-1).
$$
Entonces para $|E|\le n^\gamma$ con $\gamma<2-3X$,
$$
\boxed{\sum_{m\notin E}P_X(m)\ge (D(X)+o(1))n-U.}\tag{3}
$$

Para verificarlo, tomamos una franja diádica del primo menor con extremo inicial $n^u$ y $v=V_X(u)$. Se recorta al final en $n^X$. Sea $d$ su grado y $D$ el grado hasta $n^v$. La contribución a $A_X$ queda mayorada por $dD$. Escribimos $d=g+h$ con $g,h\ge0$, $\sum g^3\ll n^{(1+3u)/2}$ y $\sum h\ll n^u$ por [determinantelocal §6](../ronda5/determinantelocal.md) y el argumento de dos divisores por diferencia en la cola, o directamente por [presion036 (2)](presion036.md) con pérdida arbitrariamente pequeña. Análogamente $D=G+H$, donde
$$\sum G^2\ll n^{v+1/2}L^{O(1)},\qquad \sum H\ll n^v.$$
En efecto hasta $\sqrt n$ basta el resto chino y sobre los tramos diádicos superiores se usa (1), sumando normas cuadráticas por Minkowski. Las franjas pueden estar recortadas. El coste de los productos con alguna cola es $O(n^{u+v})$ por la cota trivial de los grados completos. Como $u+v=1/2+X<1$, es despreciable. Para el resto,
$$
\sum_{E}gG\ll n^{(1+3u)/6+(v+1/2)/2+\gamma/6} L^{O(1)}
=n^{(4+3X+\gamma)/6} L^{O(1)}=o(n)
$$
con ahorro de potencia uniforme que permite sumar las franjas. Por el resto chino y Mertens $\sum A_X=(I(X)+o(1))n$ (basta $X+V_X(c)<1$ para el redondeo). Como $\sum(t-1)_+=(\log(1/c)-1+o(1))n+U$, queda (3).

## 3. Cálculo y revisión de presion036

Para la familia de límites $V_X(x)=1/2+\lambda(X-x)$ con $\lambda\in\{0,1/2,1\}$, ponemos $A=1/2+\lambda X$, $l=\log(X/c)$. Entonces
$$I(X)=l\log(A/X)+l^2/2+\operatorname{Li}_2(\lambda c/A)-\operatorname{Li}_2(\lambda X/A).$$
Se obtiene separando $\log(A/x)$ y $\log(1-\lambda x/A)$. El [verificador](presionalta.py) usa 140 términos de las series de $-\log(1-z)$ y $\operatorname{Li}_2(z)$ con resto superior $z^{141}/(141^k(1-z))$ para la potencia $k=1,2$ del denominador. La integral crece estrictamente. Para la nueva pendiente $\lambda=1$ la raíz $D(X_*)=0$ cumple
$$
0.385222426546<X_*<0.385222426547,\qquad
0.844332720359<2-3X_*<0.844332720362.
$$
Por tanto bajo $U=o(n)$ hay más de $n^\gamma$ puntos de presión positiva para todo $\gamma<2-3X_*$, escogiendo $X>X_*$ con holgura adecuada. Cada uno tiene al menos dos impactos hasta $n^X$ y al menos tres hasta $n^{V_X(c)}$, pues una sola etiqueta inferior solo daría una estrella de coste ya absorbido por $(t-1)_+$. Para $X=0.3853$, $\gamma<0.8441$ y $U\le 0.00002 n$ se conservan más de $0.00004275 n$ unidades de presión fuera de cualquier conjunto de hasta $n^\gamma$ puntos, pues $D(X)>0.00006275$.

**Revisión independiente de [presion036](presion036.md).** Ejecuté [el código original](presion036.py) y contrasté con el cálculo racional anterior. Para pendiente $1/2$ el exponente está entre $0.840919926089$ y $0.840919926092$, y para pendiente cero entre $0.836683052567$ y $0.836683052570$. Confirmé $D(0.3864)>29\cdot10^{-6}$ para la pendiente $1/2$. Los redondeos y el uso de Hölder de §§1–3 son correctos. En §4 el descarte de curvas de grado grande y la criba en las de grado fijo funcionan. En este último caso el grado acotado garantiza altura polinómica de los menores y de las identidades de Bézout. El gasto de $O(K)$ primos descartados por las pendientes sigue siendo despreciable. No veo errores relevantes en el texto ni en el código. La nueva cota (1) reduce la pérdida del lado alto, sin anularla para $v>1/2$.
