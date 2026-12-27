# Dispersión tras recorte y pasos variables

Revisión de [dispersión](dispersion.md) y extensión escrita. El argumento de esa nota es válido tanto para las clases de la cobertura como para las candidatas. En particular, su recuento de clases $O(n^b)$ usa la masa $v=O(1)$ y el hecho de que cada clase pesa al menos $n^{-b}$. Para grados $d,D$ de familias disjuntas, $dD-(d-1)_+(D-1)_+$ vale cero si uno se anula y $d+D-1$ en el resto. Al pasar a candidatas adicionales se utiliza solo la puntuación y la positividad, sin pasar por esta última identidad.

En lo que sigue $c=1/e$, $c_n\to c$, $W=o(n)$, $1/2<b<1-c$, $c<x<1-b$. Sea $S$ cualquier subfamilia de los primos admisibles hasta $n^x$ de masa $s$ separada de cero, $d$ su grado y $g=(d-1)_+$. Sean $X$ las filas de una colección de clases de primos $\sqrt n<q\le n^b$ sin duplicados de masa $v=O(1)$, y $D$ su grado. Una fila de módulo $q$ se indexa en orden creciente por $[1,M]$ con $M=n/q+O(1)$. Un par fila-punto se cuenta con la fila marcada. Hay $vn+o(n)$ pares.

## 1. Recorte más amplio

Todas las afirmaciones de [dispersión](dispersion.md) valen sustituyendo la restricción del recorte $|H|\le n^\gamma$ por
$$
\gamma<\max\{6(1-b-x),\ 2(1-b-w)\},\qquad
w=\max\{x/3,\ x-(1-b)/2\}. \tag{1}
$$
También se puede usar el $w_\alpha(x,b)$ de [fibras](fibras.md), §4, en lugar de $w$. El término nuevo de (1) con $w$ solo requiere Roth y [espejo](espejo.md). Con $b=0.515$, $x=0.36795$ se gana de $0.7023$ a $0.7191$ como límite abierto. Cuando $x\to c$, $b\to1-c$ queda un exponente límite $c$.

Basta probar $\sum_H dD=o(n)$ y $\sum_H D=o(n)$ sin hipótesis de puntuación. La segunda se deduce de $\sum D^2\ll n^{2b}$. Para la primera el término antiguo usa Hölder como en la nota original. Para el nuevo, supongamos por el contrario que la suma excede $\delta n$ con $\delta>0$ fijo. Cada fila contiene $sM+O(|S|)=O(M)$ incidencias, por invertibilidad de $q$ módulo cada $p\in S$. Por promedio hay filas de longitud total $\gg_\delta n$ que contienen cada una $\gg_\delta M$ incidencias en $H$.

En cada una de estas filas hay una banda diádica $P<p\le2P$ con $P\le n^x$ que aporta $\gg_\delta M/\log n$ incidencias en $H$ y una proporción $\gg_\delta1$ de las incidencias de la propia banda. En efecto se pueden descartar las bandas de proporción inferior a una constante suficientemente pequeña antes de promediar. Por ello la banda tiene $s'\gg_\delta P/\log n$ primos, pues cada uno aporta $O(M/P)$ incidencias. Se cumple $P^2>M$ para $n$ grande y $K=M/P\to\infty$. Por la versión robusta de espejo aplicada dentro de la fila,
$$
|H\cap X_{q,a}|\gg_\delta \min(K(s')^{2/3},K^{3/2}\sqrt{s'})
\gg_\delta M n^{-w}/\log n.
$$
Al sumar se obtiene $\sum_H D\gg_\delta n^{1-w}/\log n$, incompatible con $\sum_H D\ll n^{b+\gamma/2}$. La variante por fibras se aplica en cada fila sin subdividir $S$. En ambos casos se permiten varias clases distintas del mismo primo de fila. Esto concluye el recorte y el resto de la prueba de dispersión se conserva.

## 2. Puntos comunes de grado creciente

Supongamos que todas las filas son clases de la cobertura o que todas son candidatas con $q\sum_{m\in X_{q,a}}g(m)/n\ge s-o(1)$ uniformemente. En ambos casos $\sum_{d>0} D=o(n)$. Para las clases reales se acota por $W$. Para candidatas se resta el total de puntuaciones de $\sum dD=svn+o(n)$.

Dado $H$ como en (1), tomamos $A$ formado por los puntos fuera de $H$ con $d\ge J_n$, donde $J_n\to\infty$ suficientemente despacio. Para clases reales exigimos además $D\ge J_n$. Entonces
$$
\sum_{m\notin A} d(m)D(m)=o(n),\qquad \sum_{m\in A}D(m)=o(n). \tag{2}
$$
En efecto, la pérdida por $d<J_n$ es a lo sumo $J_n\sum_{d>0}D$ y por $D<J_n$ entre las clases reales es a lo sumo $J_n\sum_{D>0} d\le J_n W$. Para candidatas adicionales no se hace el segundo recorte. Estas conclusiones no estiman el producto de grados por $W$.

## 3. Progresiones cortas en bloques con paso propio

Sean $K=\lfloor n^\beta\rfloor$, $T=\lfloor n^h\rfloor$ con $0<\beta<c$, $0\le h<c$, $\beta+h+b<1$. Partimos cada fila en bloques disjuntos de índices consecutivos de longitud al menos $2KT$. La partición puede depender de todos los datos. En cada bloque $B$ elegimos arbitrariamente un paso $1\le t_B\le T$. Para cada origen $m$ en él tomamos cualquier signo $\sigma$ tal que $m+\sigma jt_B q$ siga en el mismo bloque para $1\le j\le K$. Siempre hay tal signo. Escribamos $d_A=1_A d$. Si
$$
\Gamma=\min\{2\beta-b-h,\ 4\beta-3x,\ 1+3\beta-4x-b-h\}>0,
$$
entonces, uniformemente en todas las particiones, signos y pasos,
$$
\sum_{q,a}\sum_B\sum_{m\in B}
\left| K^{-1}\sum_{j=1}^K d_A(m+\sigma jt_Bq)-s\right|=o(n). \tag{3}
$$
Los bloques denotan aquí conjuntos de puntos físicos, con sus índices en la fila entendidos. Si se prefiere promediar cada bloque sobre **todos** los pasos $t\le T$ en lugar de escoger uno, basta $\Gamma+h>0$. En ambos casos el número de términos no nulos en la media interior es $o(K)$ salvo una fracción de masa $o(1)$ respecto de la normalización por $n$ y del promedio en el paso cuando proceda.

Para verlo, aplicamos (1) de [cuarto momento](cuarto.md) con $R=\lfloor n^{b+h}\rfloor$, $P=\lfloor n^x\rfloor$, fases nulas y pasos $r=qt$. El primo $q$ es único dado $r$ pues $t<\sqrt n<q$ y $r<n$. Dado $q$, el origen determina su clase. Ningún $p\in S$ divide $r$ para $n$ grande. El signo negativo se trata reflejando el intervalo y todas las clases. Por consiguiente para $d$ sin recortar la suma de las cuartas potencias de las discrepancias, incluso sumando sobre todos los pasos y ambos signos, es $O_\epsilon(n^{1-\Gamma+\epsilon})$. Hölder sobre $O(n)$ orígenes, o sobre $O(nT)$ en la versión promediada y dividiendo por $T$, da la conclusión correspondiente.

Al sustituir $d$ por $d_A$ un punto borrado de una fila interviene en a lo sumo $2K$ ventanas de su bloque, pues para cada signo e índice $j$ el origen es único. Este recuento vale para cualquier paso elegido por bloque y también después de promediar todos los pasos. La pérdida total es a lo sumo $2\sum_{m\notin A}dD=o(n)$. La segunda parte de (2) da del mismo modo la escasez de términos no nulos. El recuento de $2K$ no se extiende directamente a un paso adaptado a **cada origen**. Para $d$ sin recortar el cuarto momento sí permite esa adaptación.

Por ejemplo, con $b=0.515$, $x=0.36795$ y $\beta=0.3678$ se admite $h=0.116$ con $\Gamma=0.0006$. Para ventanas más cortas, con $\beta=0.34$ y los mismos $b,x$ se puede elegir $h=0.03$ adaptativamente por bloque ($\Gamma=0.0032$), o promediar hasta $h=0.14$ ($\Gamma+h=0.0332$). En este último ejemplo las $K$ posiciones muestreadas son menos que el menor periodo aunque la extensión del bloque es mucho mayor.

## 4. Distribución módulo todos los pasos

Si además $\min_B|B|/(KT)\to\infty$, para cada $B,t$ sea $L_{B,t,u}$ el tamaño de la clase $u\bmod t$ entre los índices del bloque y $C_{B,t,u}$ la suma de $d_A$ en dicha clase. Bajo $\Gamma>0$ se tiene
$$
\sum_{q,a}\sum_B\max_{t\le T}\sum_{u\bmod t}
|C_{B,t,u}-sL_{B,t,u}|=o(n). \tag{4}
$$
En efecto, sea $t_B$ un maximizador. Usamos en (3) signo positivo para todos los orígenes salvo los últimos $Kt_B$ índices, que se omiten. En cada clase, la suma de sus medias está acotada superiormente por $C_{B,t_B,u}$ por multiplicidad a lo sumo $K$. Sumando las partes negativas de $C-sL$ se obtiene por (3) una cota $o(n)+s\sum_B Kt_B=o(n)$ contando todos los bloques de todas las filas. El total firmado es $o(n)$ por (2) y el resto chino, de donde (4). Para $\Gamma+h>0$ el mismo argumento da (4) con el máximo sustituido por la media de los $T$ pasos.

Así, en casi todos los bloques medidos por longitud, los puntos comunes de grados crecientes sobreviven al recorte y ocupan casi todas las clases de todos los módulos contemplados. Su medida ponderada por $d$ satisface (4). Esto es compatible, por sí solo, con un soporte de densidad tendente a cero y no mejora el límite $1/e$.

## 5. Ventanas centradas en las propias colisiones

Se puede dar a cada par fila-origen el peso $d(m)$, incluso cuando ese peso se concentra en una fracción evanescente de los pares. En las condiciones de §3 pongamos
$$
\Delta=3x+2b-2.
$$
Si $\Gamma>\Delta$ se obtiene
$$
\sum_{q,a}\sum_B\sum_{m\in B}d(m)
\left|K^{-1}\sum_{j=1}^K d_A(m+\sigma jt_B q)-s\right|=o(n). \tag{5}
$$
También aquí se admite la versión promediada si $\Gamma+h>\Delta$. Para comprobarlo, obsérvese que
$$
\sum_m d^{4/3}D=\sum_m (d^3 D^2 dD)^{1/3}
\le\left(\sum_m d^3\sum_m D^2\sum_m dD\right)^{1/3}\ll n^{1+\Delta/3}
$$
por los tres recuentos de dispersión. Hölder contra la cuarta potencia da (5) para $d$ sin recortar, con cota $O_\epsilon(n^{1+(\Delta-\Gamma)/4+\epsilon})$. Es lícito tomar ambos signos y prolongar las clases fuera del intervalo para esta estimación, pues el cuarto momento solo limita los orígenes, no los puntos desplazados. El promedio en $t$ da el factor adicional $T^{-1/4}$.

Para pasar a $d_A$, invertir cada desplazamiento. Un punto borrado $y$ en el bloque $B$ recibe por la pérdida, contando todos los orígenes con sus pesos, a lo sumo
$$
d(y)\sum_{\tau=\pm1}K^{-1}\sum_{j=1}^K d(y+\tau jt_B q).
$$
Se puede ampliar la suma a ambos signos y a los puntos fuera de $B$ por positividad. Por la cota sin recortar y (2), la pérdida conjunta es a lo sumo $2s\sum_{y\notin A}dD+o(n)=o(n)$. El paso ha de ser constante en cada bloque para esta inversión. Es igualmente válida si se promedia sobre los pasos.

Como consecuencia, si en cada bloque se fija cualquiera de los signos admisibles para cada origen, se tiene
$$
\sum_{q,a}\sum_B\sum_{m\in B}\sum_{j=1}^K
d_A(m)d_A(m+\sigma jt_Bq)=(s^2v+o(1))nK.
$$
En particular son pares de puntos distintos de $A$. Ningún primo de $S$ puede acertar en ambos, ya que el desplazamiento tiene factores $j,t_B<\min S$ y $q\notin S$. Los primos de fila son únicos para el par de puntos porque dos de ellos tendrían producto mayor que $n$. El mismo argumento con $d$ en los orígenes y $1_A$ como función de llegada muestra que la suma de las marcas de llegada con esos pesos es $o(nK)$, aplicando la inversión a $y\in A$ sin el factor $d(y)$ y usando (3) sin recorte y (2).

Por ejemplo, con $b=0.505$, $x=0.36795$, $\beta=0.3678$ y $h=0.01$ resulta $\Delta=0.11385$ y $\Gamma=0.1166$. Si se promedia en el paso, puede tomarse $h=0.12$. En el límite $\beta\to c$, $x\to c$, el margen para el paso elegido por bloque tiende a $3-4c-3b$, positivo si $b<1-4/(3e)=0.50949\ldots$. No hay en este argumento una suposición de acotación uniforme de la multiplicidad en las colisiones.
