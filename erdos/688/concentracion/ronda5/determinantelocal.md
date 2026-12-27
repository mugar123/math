# Dispersión de pares mediante un determinante dentro de cada fila

Intervalos, ronda 5. Prueba escrita. Usamos el determinante de incidencias parciales de [pendientes, §2](pendientes.md), con las dos referencias allí indicadas. Aquí los primos que generan las clases dentro de una fila pueden exceder la raíz cuadrada de su longitud. Por eso no aplicamos el enunciado (1) de pendientes, sino su método con tamaños diferentes y control del número exacto de marcas por punto.

## 1. Resultado

Fijemos $1/3<u<v<1/2$ y $\eta>0$. Escribimos
$$h=1-u,\qquad k=1-2u,\qquad \Delta=v-u,\qquad
\omega=2v-\frac{1+u}2+\eta.$$
Suponemos
$$\Delta<\eta/4,\qquad
\eta<(3u-1)/2.$$
Sea $S$ cualquier subconjunto de los primos de $(n^u,n^v]$ con clases arbitrarias, y $d(m)$ el grado en $[1,n]$. Para todo $\tau>\omega$ existe $\sigma>0$ con
$$
\boxed{\sum_{d(m)\ge n^\tau} d(m)^2\ll n^{1-\sigma}.}\tag{1}
$$
La estimación es uniforme en $S$ y las clases. Equivale para esos grados a la misma cota para pares ordenados de aciertos distintos. En particular para cada $\gamma<1-2\omega$ y cada conjunto $|E|\le n^\gamma$,
$$\sum_{m\in E}d(m)^2\ll n^{1-\sigma'}\tag{2}$$
con algún $\sigma'>0$, separando en $n^\tau$ con $\omega<\tau<(1-\gamma)/2$. No se presupone cobertura ni la elección de las clases por una fórmula común.

En el límite $u,v\to c=1/e$ y $\eta\to0$, el umbral abierto para el grado es $(3c-1)/2=0.05181916\ldots$ y para el soporte es
$$\boxed{2-3/e=0.89636167\ldots.}$$
Los extremos no se incluyen. Por ejemplo $u=0.367880$, $v=0.367881$, $\eta=0.000008$ dan $\omega=0.051830$ y $1-2\omega=0.896340$.

## 2. Cota por fila, con excepciones uniformes

Sea $R_p$ la clase de $p\in S$ en $[1,n]$ y
$$
B=\lceil n^{h/2+\eta}\rceil,\quad K=\lceil n^k\rceil+2,\quad
I_{p,q}=\sum_{\substack{m\in R_p\cap R_q\\d(m)\le B}}(d(m)-2)\qquad(p\ne q).
$$
Afirmamos que **para cada $p$**,
$$\#\{q\in S\setminus\{p\}:I_{p,q}>3B\}\le n^{u-\eta/4}\tag{3}$$
para $n$ suficientemente grande en función de $u,v,\eta$ solamente.

Fijamos $p$ y numeramos su fila como $m=m_0+pi$, $1\le i\le L$, con $L\le n^{h}+1$. Para cada otro primo $r$, los índices que aciertan en $r$ forman una clase $i\equiv b_r\pmod r$ por invertibilidad de $p$. Escribimos $z_q\in[0,q)$ para el representante de $b_q$. Los índices comunes con $q$ tienen la forma $z_q+tq$, $0\le t\le K$. Para dos primos distintos $q,r\ne p$ hay a lo sumo un índice común, pues $qr>L$ por $3u>1$. Así cada una de las $I_{p,q}$ incidencias se refiere a un primo $r$ diferente de todos los demás de esa suma.

Supongamos que más de $n^{u-\eta/4}$ primos $q$ son excepcionales en (3). Para cada uno elegimos exactamente $2B$ de los distintos primos $r$ que contribuyen a $I_{p,q}$, con índice correspondiente $z_q+t_rq$ (el $t_r$ puede depender también de $q$). Formamos los puntos
$$(X,Y)=(q,z_q+jq),\qquad 0\le j<K.$$
Hay más de $n^{h-\eta/4}$ puntos distintos. La cota de altura que necesitamos es $O(n^{h+\Delta})$ y no necesariamente $O(n^h)$, ya que el levantamiento se hace con $K$ fijo incluso para $q$ grandes. Para conservar la altura $O(n^h)$ se podría ajustar la longitud del levantamiento, pero usaremos la cota con $\Delta$ explícita. Marcamos cada punto con sus $2B$ primos elegidos, que satisfacen
$$Y-b_r\equiv(j-t_r)X\pmod r.$$
Las pendientes están en $[-K,K]$ y son distintas módulo $r$ pues $k<u$. Usamos $2K+1\le3K$ pendientes por primo, con intercepto común $b_r$.

### Determinante

Tomamos $R=\lfloor n^{h/2-\eta/2}\rfloor$, $N=(R+1)(R+2)/2$. La cantidad de puntos supera $N$. En cualquier muestra de $N$ puntos sean $\alpha_r$ sus proporciones de marcas. Como $\sum_r\alpha_r=2B$, el primer término de (2) de pendientes es por Cauchy al menos
$$
\frac{(2B)^2}{3Kn^v}u\log n\gg n^{2\eta-\Delta}\log n.
$$
El término que se resta es $O((B/R)\log n)=O(n^{3\eta/2}\log n)$, menor en orden por $\Delta<\eta/4$. Así falla la desigualdad necesaria para un determinante no nulo, cuyo miembro derecho es $O(\log n)$. Todos los puntos están en una curva de grado $\le R$.

Según (3) de pendientes con altura de exponente $h+\Delta$, las componentes no lineales contienen en total a lo sumo
$$n^{h-\eta/2+\Delta/2+o(1)}=o(n^{h-\eta/4})$$
puntos. En efecto $h/2-\eta/2<(h+\Delta)/2$, que es la hipótesis para aquella estimación. Alguna recta contiene
$$M\gg n^{h/2+\eta/4}$$
puntos. No es vertical pues a cada primera coordenada le corresponden $K$ puntos y $k<h/2$.

### Recta rica

Escribimos la recta como $Y=(c+aX)/e$, $e>0$, con enteros de tamaño polinómico en $n$ obtenidos a partir de dos puntos distintos. Las primeras coordenadas de los $M$ puntos son distintas. Quitamos los $O_u(1)$ primos que dividen $e$ y llamamos compatibles a los que satisfacen $c\equiv eb_r\pmod r$. Si hay una marca compatible, entonces
$$a-e(j-t_r)\equiv0\pmod r$$
por $X=q\ne r$. Para los enteros $l\in[-K,K]$ con $a-el\ne0$ esto da en conjunto $O_u(K)=o(B)$ posibles primos, contando divisores de esos enteros. Si $a=el$ y $l=j-t_r$, el índice del acierto es $Y-lX=c/e$. Si existe una sola de esas marcas, ese índice es entero, pertenece a la fila y corresponde a un punto de grado $\le B$ por el recorte de $I_{p,q}$. Todos los primos de este último tipo aciertan allí, por lo que hay a lo sumo $B$ de ellos. En suma cada punto de la recta conserva al menos $B/2$ marcas incompatibles y a lo sumo $2B$.

Sea $\beta_r$ la proporción de las $M$ primeras coordenadas marcadas en cada primo incompatible. Ocupan a lo sumo $3K$ residuos módulo $r$, ya que para cada pendiente $l$ la congruencia
$$(el-a)X\equiv c-eb_r\pmod r$$
tiene a lo sumo una solución por ser el miembro derecho no nulo. Por pares ordenados de primeras coordenadas distintas, como en la criba mayor de Gallagher,
$$\sum_{r\ \mathrm{incompatible}}\left(\frac{\beta_r^2}{3K}-\frac{\beta_r}{M}\right)\log r\le v\log n.$$
El término positivo es $\gg n^{2\eta-\Delta}\log n$ por Cauchy. El sustraído es $O((B/M)\log n)=O(n^{3\eta/4}\log n)$ por la cota superior de $2B$ marcas por punto. Se requiere que sea menor que el positivo, no que sea $o(1)$. Esta contradicción prueba (3).

## 3. Suma de las excepciones y de los grados

Primero retiramos globalmente $d>B$. Hay $O(n^v/B)$ puntos de ese grado y
$$\sum_{d>B}d^2\ll n^{2v}.$$
En efecto dos posiciones comparten a lo sumo dos primos, y para todo $D\ge B$ la cota de pares de posiciones de pendientes §1 da $|\{d>D\}|\ll n^v/D$, ya que $B^2/n^v\to\infty$ por $1-u>v$. En cada nivel $D<d\le2D$ la suma de cuadrados cuesta $O(n^v D)$, que se suma geométricamente hasta $D\le n^v$.

En el tramo $n^\tau\le d\le B$ contamos **pares ordenados de primos distintos**, no solo posiciones. Para cada uno de los a lo sumo $n^v$ primos de referencia $p$ hay por (3) a lo sumo $n^{u-\eta/4}$ excepciones $q$. Cada par excepcional acierta simultáneamente en a lo sumo $K+1$ posiciones en todo el intervalo. Su contribución conjunta al número de pares marcados por una posición de ese tramo es a lo sumo
$$n^v n^{u-\eta/4}(K+1)\ll n^{1+\Delta-\eta/4}=o(n)$$
con ahorro de potencia. No multiplicamos esta cuenta por el grado de las posiciones, pues cada ordenación de dos etiquetas se cuenta por su propia referencia $p$.

Para los demás pares cada posición de ese tramo que pertenece a ambas clases aporta al menos $n^\tau-2$ a $I_{p,q}$, que es a lo sumo $3B$. Por tanto esos pares aportan en total
$$\le \frac{3Bn^{2v}}{n^\tau-2}\ll n^{1+\omega-\tau}=o(n)$$
de nuevo con ahorro de potencia. Así se acota $\sum d(d-1)$ en el tramo indicado. Allí $d^2\le2d(d-1)$, lo que junto al primer recorte demuestra (1). Por ejemplo se puede tomar cualquier
$$0<\sigma<\min(1-2v,\eta/4-\Delta,\tau-\omega).$$

## 4. Consecuencia bajo saturación

Sea $c_n\to1/e$ y supongamos cubierto $[1,n]$ salvo $o(n)$ puntos por clases de los primos entre $n^{c_n}$ y $n$. El exceso $W$ es $o(n)$ por capacidad. Para cada $\gamma<2-3/e$ elegimos $u,v,\eta$ como arriba con $u>1/e$ y después $\tau>\omega$ con $1-2\tau>\gamma$. Si $S$ es una familia de la franja indicada de masa $s=\sum_{p\in S}1/p$ separada de cero (sirve la franja completa), entonces
$$
\sum_{J_n\le d(m)<n^\tau}d(m)(d(m)-1)=(s^2+o(1))n
$$
para todo $J_n\to\infty$ tan lento que $J_n W=o(n)$. En efecto el resto chino da ese total sin recortes, los grados bajos cuestan $\le J_n W$ y los altos se acotan con (1). Por [listas §6](../ronda3/listas.md) se puede además imponer la concordancia relativa $d_T(m)=(t/s+o(1))d(m)$ para cualquier número fijo de otras familias de primos admisibles hasta $\sqrt n$ de masas $t$ separadas de cero, descartando solo $o(n)$ pares con posición. Basta aplicar la discrepancia cuadrática allí probada sobre $d\ge J_n$ con umbral relativo decreciendo lentamente.

Son conclusiones distintas:

* Los **pares ordenados con posición** conservados tienen masa $(s^2+o(1))n$, aun al excluir $O(n^\gamma)$ posiciones arbitrarias por (2).
* Los **puntos distintos** conservados son $\gg n^{1-2\tau}$, en particular más de $n^\gamma$ para $n$ grande, al dividir por el máximo $n^{2\tau}$ de pares por punto.
* Las **incidencias simples** conservadas son $\gg n^{1-\tau}$ al dividir por $n^\tau$, pero no se obtiene una proporción positiva de $n$. Cada una de esas incidencias está en una posición de grado creciente y de hecho su total es $o(n)$ bajo la hipótesis.

Esto no excluye la saturación. El resultado limita la concentración que podría sostenerla.

## 5. Redundancia incondicional

Como observa Proyecciones en su revisión, la ganancia en el grado máximo efectivo es también una cota para las pérdidas, sin hipótesis alguna de cobertura. Para $S$ de masa $s$ separada de cero, en todo perfil de residuos se tiene
$$
\boxed{W_S=\sum_m(d(m)-1)_+\ge (s^2+o(1)) n^{1-\tau}.}
$$
En efecto, por el resto chino y (1) se conserva $(s^2+o(1))n$ en la suma de $d(d-1)$ sobre $d<n^\tau$. Allí $d(d-1)\le n^\tau(d-1)_+$. La redundancia de cualquier familia de primos que contenga a $S$ es al menos la misma. Por tanto para cada corte $c\in(1/3,1/2)$ y cada $\epsilon>0$, todas las asignaciones de clases a los primos en $(n^c,n]$ satisfacen
$$
W\ge n^{(3-3c)/2-\epsilon}
$$
para $n$ suficientemente grande, tomando $u,v$ apenas superiores a $c$ y $\eta$ suficientemente pequeño. Vale igualmente para cortes que convergen a $c$. En $c=9/25$ da $W\ge n^{0.96-\epsilon}$ y en $c=1/e$ da $W\ge n^{0.9481808-\epsilon}$. Sigue siendo una cota sublineal.

## 6. Vía directa por módulos compuestos y ganancia logarítmica

La forma para módulos enteros de [pendientes (1)](pendientes.md) permite evitar el paso por una fila. Para esta sección $P=n^x$, $1/3<x<1/2$ fijo, $S$ son **todos** los primos en $(P,2P]$, $s=|S|\asymp P/\log n$ denota ahora el cardinal, $K=\lceil n/P^2\rceil$, $B=\sqrt{sK}$ y $d$ su grado conjunto. Se permiten clases arbitrarias. Escribamos $H=\{m:d(m)>B\}$. Se obtiene
$$
\boxed{\sum_{m\notin H}d(m)(d(m)-1)(d(m)-2)\ll_x s^2 B,\qquad
\sum_{m\in H}d(m)^2\ll s^2.}\tag{4}
$$
La segunda desigualdad es la cota de pares de posiciones de §3 porque $B^2/s=K\to\infty$.

Para la primera, ponemos $b=2x$ en pendientes. Se cumplen $1-x<b<1$ y $Q=P^2$. En lugar de $(Q,2Q]$ se admite $(Q,4Q]$ con el mismo $K=\lceil n/Q\rceil$ y el mismo $H$. En la prueba solo cambia la cota $O(n)$ de altura por otra con constante absoluta y la cota derecha de Gallagher pasa a $\log(4Q)$. A cada par no ordenado de primos distintos $p,r\in S$ le asociamos el módulo compuesto $q=pr$ y su clase de intersección por el resto chino. Los módulos son todos distintos. Salvo por $O(n^{3x/2+\epsilon})$ pares, la suma de $d$ en la intersección fuera de $H$ es $O_x(B)$. Cada par excepcional aporta a la suma de $d-2$ a lo sumo $s$: cada tercer primo acierta en a lo sumo una posición de esa intersección por $P^3>n$. Duplicando por los dos órdenes, la suma de $d-2$ sobre estas intersecciones es exactamente el primer miembro de (4). Así queda acotada por
$$
O_x(s^2 B)+O_{x,\epsilon}(s n^{3x/2+\epsilon})=O_x(s^2 B),
$$
tomando $\epsilon<(1-2x)/2$. En efecto el primer exponente es $(1+3x)/2$ salvo logaritmos y el segundo $5x/2+\epsilon$. No se multiplica el coste de las excepciones por $K$.

Por el resto chino $\sum d(d-1)\asymp s^2 K$. El recorte de $H$ cuesta $O(s^2)$, así que para $m\notin H$ se sigue teniendo la misma comparación. Como $B/K=\sqrt{s/K}\to\infty$, (4) implica también $\sum_{m\notin H}d^2(d-1)\ll_x s^2 B$. Cauchy da
$$
(s^2K)^2\ll_x
\left(\sum_{m\notin H} d(m)(d(m)-1)\right)^2
\le W_S\sum_{m\notin H} d(m)^2(d(m)-1).
$$
Por tanto se obtiene sin pérdida de exponente
$$\boxed{W_S\gg_x s^{3/2}K^{3/2}\asymp_x
\frac{n^{(3-3x)/2}}{(\log n)^{3/2}}.}\tag{5}$$
También se deduce que para una constante $C_x$ suficientemente grande se conserva $\gg_x s^2 K$ de pares ordenados sobre los puntos con $2\le d\le C_x B/K$, dividiendo la cota de $\sum d^2(d-1)$ por $C_x B/K$ en la cola fuera de $H$. Esto exige $\gg_x s K^2\asymp_x n^{2-3x}/\log n$ posiciones distintas. En particular para el corte $x=9/25$ se obtienen $\gg n^{0.92}/\log n$ posiciones de al menos dos impactos y $\gg n^{0.96}/(\log n)^{3/2}$ incidencias redundantes, usando solo la primera franja diádica.

Estas dos últimas cuentas por sí solas no fuerzan grado creciente en una franja diádica, cuyo peso tiende a cero. La versión de §4 para franjas de masa fija sí fuerza el crecimiento en presencia de saturación.
