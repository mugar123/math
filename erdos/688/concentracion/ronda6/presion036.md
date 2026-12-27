# Presión de pares en 0,36 por el tercer momento truncado

Se usan el [determinante de incidencias parciales](../ronda5/pendientes.md), su [aplicación local a las filas](../ronda5/determinantelocal.md) y la idea de presión de [BandPressure](../../BandPressure.lean). La prueba es escrita. El cálculo de umbrales se verifica con [presion036.py](presion036.py), sin bibliotecas externas.

## Resultado

Tomemos una clase por primo $n^c<p\le n$, $c=9/25$. Sean $t(m)$ el grado total y $U$ el número de huecos en $[1,n]$. Para $c<X<0,4$ damos peso uno a los pares de primos distintos $p<q$ con
$$
 x=\log_n p\le X,\qquad y=\log_n q\le V_X(x)=\tfrac12+(X-x)/2.
$$
Los demás pares pesan cero. Llamamos $A_X(m)$ al número de estos pares incidentes y $P_X(m)=(A_X(m)-(t(m)-1)_+)_+$. Sean
$$
 I(X)=\int_c^X \log(V_X(x)/x)\,\frac{dx}x,\qquad
 D(X)=I(X)-(\log(1/c)-1).
$$
Para todo $\gamma<2-3X$, uniformemente en las clases y en conjuntos $|E|\le n^\gamma$,
$$
 \boxed{\sum_{m\notin E} P_X(m)\ge (D(X)+o(1))n-U.}\tag{1}
$$
La ecuación $D(X_*)=0$ da $0,84091991<2-3X_*<0,84091994$. Para todo $\gamma<2-3X_*$ y $U=o(n)$ hay más de $n^\gamma$ posiciones de presión estrictamente positiva para algún $X$ fijo. Cada una tiene al menos dos primos hasta $n^X$ y al menos tres hasta $n^{V_X(c)}$. En efecto, con una sola etiqueta baja los pares forman una estrella, de coste a lo sumo $t-1$. Con solo dos etiquetas en juego hay a lo sumo un par. **El tercer primo puede sobrepasar $\sqrt n$**. Si se exige que no lo haga basta usar $V_X=1/2$ en toda la prueba, obteniendo el umbral $0,83668304\ldots$ en vez de $0,84091991\ldots$.

Como ejemplo con pérdidas explícitas, $X=0,3864$, $\gamma=0,84079$, $U\le 0,00002n$ dejan $>0,000009n$ unidades de presión fuera de cualquier conjunto de ese tamaño para $n$ grande. Además se puede exigir simultáneamente
$$
 d_{\le 1/2}(m)<n^{0,07961},\quad
 d_{\le 0,5132}(m)<n^{0,09281},\quad t(m)<n^{0,15922},
$$
donde los subíndices indican el corte superior en exponentes. En efecto las sumas de cuadrados de esos dos primeros grados son $O(n)$ y $O(n^{1,0264})$ por CRT, y $\sum t=O(n)$. El tamaño total de las excepciones es $O(n^{0,84078})$, absorbible en (1) incluso al retirar otro conjunto de tamaño $n^{0,84079}$ usando, por ejemplo, $\gamma'=0,840795$.

## 1. Tercer momento truncado en una franja

Trabajamos primero con $S$ en una franja diádica $P<p\le2P$, $P=n^u$, con $u$ en un compacto de $(1/3,1/2)$, permitiendo cualquier subconjunto de esos primos. Fijamos
$$
 h=1-u,\qquad k=1-2u,\qquad \tau=(3u-1)/2=h/2-k=u-h/2,\qquad B_0=\lceil n^{h/2}\rceil .
$$
Sea $d$ el grado de $S$. Demostraremos para todo $\epsilon>0$
$$
 \sum_{d\le B_0}d^3\ll_\epsilon n^{1+\tau+\epsilon},\qquad
 \sum_{d>B_0}d\ll n^u.\tag{2}
$$
Todas las constantes admiten uniformidad en ese compacto. Para la segunda, si hay $J$ puntos con $d>B_0$, y $N_p$ cuenta los que acierta $p$, entonces $A=\sum N_p\ge JB_0$ y $A^2/|S|\le A+2J^2$ porque dos puntos comparten a lo sumo dos primos. Como $B_0^2/|S|\to\infty$, esto implica $A\ll |S|$; el caso vacío es inmediato.

Para $p\ne q$ en $S$ escribimos
$$
 I_{pq}=\sum_{m\in R_p\cap R_q,\ d(m)\le B_0}(d(m)-2),
$$
con $R_p$ la clase de $p$. Vale $I_{pq}\le|S|$ por unicidad de la intersección triple. La ganancia en (2) proviene de ajustar el grado del determinante al tamaño de $I_{pq}$. Para todo $0<\delta<\min \tau/10$ y $3\delta\le\eta\le\tau$ afirmamos que, para cada $p$,
$$
 \#\{q\ne p:I_{pq}>3\lceil n^{h/2+\eta}\rceil\}\le n^{u-\eta+2\delta}.\tag{3}
$$
En la fila de $p$ de longitud $\le n^h+1$ cada $r\ne p$ induce una clase de índices $b_r\bmod r$. Definimos $K=\lceil n^k\rceil+2$, $B=\lceil n^{h/2+\eta}\rceil$. Si falla (3), tomamos los puntos distintos $(q,z_q+jq)$ con $z_q\in[0,q)$ representante de $b_q$ y $0\le j<K$ para todos los $q$ excepcionales. Hay más de $n^{h-\eta+2\delta}$ y su altura es $O(n^h)$. Para cada $q$ elegimos exactamente $2B$ primos diferentes $r$ contribuyentes a $I_{pq}$, con índice correspondiente $z_q+t_rq$, $0\le t_r\le K$. En cada punto de esa columna todas estas marcas dan $Y-b_r\equiv(j-t_r)X\pmod r$, con a lo sumo $3K$ pendientes por primo.

Sea $R=\lfloor n^{h/2-\eta+\delta}\rfloor$ y $N=(R+1)(R+2)/2$. Hay más de $N$ puntos. En toda muestra de $N$ la suma de las proporciones de marcas es $2B$. El término positivo de (2) de [pendientes](../ronda5/pendientes.md) es por Cauchy $\gg B^2\log n/(Kn^u)\gg n^{2\eta}\log n$, y la sustracción es $O((B/R)\log n)=O(n^{2\eta-\delta}\log n)$. Es imposible un determinante no nulo. Se obtiene una curva de grado $\le R$ que contiene todos los puntos. La estimación (3) de aquella nota acota las componentes no lineales por $n^{h-\eta+\delta+o(1)}$, usando $h/2-\eta+\delta\le h/2-2\delta$. La uniformidad se sigue eligiendo allí el corte de grados $j_0$ con $2\max h/j_0<\delta$. Alguna recta contiene $M\gg n^{h/2+\delta}$ puntos y no es vertical pues $k<h/2$.

En esa recta, escrita $eY=c'+aX$, se retiran los primos divisores de $e$ y los compatibles $c'\equiv eb_r\pmod r$. Para una marca compatible $r$ divide $a-e(j-t_r)$ porque $q\ne r$. Los enteros no nulos de esta forma tienen conjuntamente $O(K)$ divisores primos posibles de la franja, ya que los coeficientes de la recta tienen altura polinómica por dos de sus puntos. Si el entero se anula, la incidencia está en el índice fijo $c'/e$ con grado $\le B_0$ por el recorte. Así quedan entre $B/2$ y $2B$ marcas por punto. Para cada primo restante las primeras coordenadas marcadas ocupan a lo sumo $3K$ residuos. La criba mayor por pares ordenados de primeras coordenadas, con proporciones $\beta_r$ de marcas, exige
$$
 \sum_r(\beta_r^2/(3K)-\beta_r/M)\log r\ll\log n.
$$
El positivo vuelve a ser $\gg n^{2\eta}\log n$ y el negativo cuesta $O(n^{\eta-\delta}\log n)$. Esto prueba (3).

Descomponiendo $I_{pq}$ en potencias de dos por encima de $3\lceil n^{h/2+3\delta}\rceil$ y aplicando (3) en cada nivel, resulta
$$
 \sum_{p\ne q} I_{pq}\ll n^{2u+h/2+3\delta}+n^{2u+h/2+2\delta}\log n.
$$
Las potencias de dos se pueden tomar como umbrales $3\lceil 2^j n^{h/2+3\delta}\rceil$ hasta superar $|S|\le2n^u$. El lado izquierdo cuenta exactamente $\sum_{d\le B_0}d(d-1)(d-2)$. Los momentos inferiores son $O(n)$ por CRT y Mertens. Como $2u+h/2=1+\tau$, esto da (2) al escoger $3\delta<\epsilon$.

## 2. Integración de los pares con un primo bajo

Dividimos los primos entre $n^c$ y $n^X$ en $O(\log n)$ franjas diádicas empezando en $n^c$, recortando la última. Para la franja que empieza en $P=n^u$, escribamos $d$ para su grado y $D$ para el de todos los primos admisibles hasta $n^v$, con $v=V_X(u)$. Cada par elegible cuyo menor primo es de esta franja se cuenta en $dD$. Tenemos
$$
 \sum D^2\ll n+n^{2v}\ll n^{2v}
$$
por CRT con un error de una unidad por par y por Mertens. Para $|E|\le n^\gamma$ la parte con $d>B_0$ aporta $O(n^{u+v})$ por la segunda cota de (2), pues $D\le n^v$. En la parte restante, por Hölder,
$$
 \sum_{E\cap\{d\le B_0\}} dD
 \ll_\epsilon n^{(1+\tau+\epsilon)/3+v+\gamma/6}.
$$
El exponente sin $\epsilon$ es menor que uno exactamente cuando $\gamma<2-3u-6(v-1/2)=2-3X$. Hay por tanto margen uniforme para escoger $\epsilon$ y sumar las franjas, resultando $\sum_E A_X=o(n)$.

Por CRT y Mertens se tiene $\sum A_X=(I(X)+o(1))n$ uniformemente, dado que $X+V_X(c)<1$ y que la región bajo la gráfica tiene frontera de medida nula para $dx\,dy/(xy)$. Además $\sum(t-1)_+=(\log(1/c)-1+o(1))n+U$. Al restar se obtiene (1).

## 3. Optimalidad en el modelo de recorte por pares

Especificamos el sentido del óptimo. Solo se usa como región segura de pares en conjuntos de tamaño $n^\gamma$ la que garantiza la estimación anterior, esto es
$$ x<y,\qquad x\ge c,\qquad 3x+6(y-1/2)_+<2-\gamma. $$
En el rango de interés esta región tiene $x<X=(2-\gamma)/3$ y $y<V_X(x)$. Para pesos de pares soportados en ella y coste puntual $(t-1)_+$, si se quiere que la presión positiva exija al menos tres aciertos, cada peso debe ser $\le1$, como muestra el perfil de dos únicos aciertos. Por ello, incluso permitiendo signos, el máximo de la integral es el obtenido poniendo peso uno en toda la región. Esta elección fuerza además dos aciertos bajos. La frontera se alcanza como límite de regiones interiores. El argumento **no demuestra** que la región sea la mayor posible para sistemas reales de clases, ni optimiza certificados no lineales o que aprovechen información aritmética adicional.

Para la comprobación racional, con $A=(1+X)/2$ y $l=\log(X/c)$ se tiene
$$
 I(X)=l\log(A/X)+l^2/2+
 \operatorname{Li}_2(c/(1+X))-\operatorname{Li}_2(X/(1+X)).
$$
Para el corte fijo $1/2$ basta sustituir $A=1/2$ y omitir los dilogaritmos. La función es estrictamente creciente en ambos casos porque el integrando es positivo y la región se amplía. El verificador acota las series $\sum_{j\ge1}t^j/j^k$ para $k=1,2$ por los primeros 110 términos y un resto a lo sumo $t^{111}/(1-t)$. Ejecutar `python3 presion036.py` sin opciones de optimización. Se obtiene
$$
 0,38636002<X_*<0,38636003,\quad D(0,3864)>29\cdot10^{-6}.
$$

## 4. Refuerzo de la cola de pares

Se puede mejorar (3) a
$$
 \#\{q\ne p:I_{pq}>3\lceil n^{h/2+\eta}\rceil\}\le n^{u-2\eta+4\delta},\qquad 3\delta\le\eta\le\tau.\tag{4}
$$
Esto controla el segundo momento de las sumas por par. No permite deducir automáticamente un cuarto momento de los grados de las posiciones.

En caso de fallo repetimos el argumento con el mismo $R$, ahora con más de $n^{h-2\eta+4\delta}$ puntos, todavía más de $N$. El determinante se anula igual. Para los factores reales irreducibles de grado $j\ge j_0$ con $2\max h/j_0<\delta$ usamos directamente Binyamini–Cluckers–Novikov, teorema 1 en [Binyamini, Cluckers y Novikov, teorema 1](https://arxiv.org/pdf/2302.04209v2#page=2), con altura $O(n^h)$. Su contribución conjunta es $O(R^2 n^\delta(\log n)^{O(1)})$ por $\sum j^2\le R^2$. Así algún factor de grado fijo $j<j_0$ contiene
$$ M\gg n^{h/2-\eta+3\delta} $$
puntos. Como $h/2-\eta\ge k$, si es una recta no puede ser vertical. Se aplica la prueba precedente con coste negativo $O((B/M)\log n)=O(n^{2\eta-3\delta}\log n)$.

Para $j\ge2$ el factor es absolutamente irreducible, pues en otro caso dos factores conjugados se anularían en los puntos reales, contradiciendo Bézout. Lo podemos representar por un polinomio entero $F$ de altura $n^{O_{j_0}(1)}$. En efecto, el núcleo del sistema de evaluación de grado $\le j$ sobre esos $M>j^2$ puntos es unidimensional por Bézout, y los menores enteros de orden acotado dan un generador.

Para cada pendiente entera $l\in[-K,K]$, escribamos
$$ F(X,lX+T)=\sum_i g_i(T)X^i.$$
Los $g_i$ enteros tienen grados acotados y altura polinómica. Carecen de raíz compleja común porque tal raíz daría una componente lineal. Por la identidad de Bézout univariante existe una combinación con coeficientes polinómicos enteros que da un entero no nulo de altura polinómica. En detalle, el algoritmo de Euclides sucesivo sobre los $\le j+1$ polinomios produce multiplicadores racionales de grado $O(j^2)$ cuya combinación vale uno. Resolver el sistema lineal correspondiente por menores y quitar denominadores da la cota de altura, pues el tamaño depende solo de $j_0$. Descartamos los primos de la franja divisores de esos enteros al variar $l$, a lo sumo $O_{j_0}(K)=o(B)$ en total.

Para cualquier primo restante $r$ y cualquier pendiente permitida $l$, la ecuación $F(X,lX+b_r)=0\pmod r$ tiene a lo sumo $j$ soluciones por el descarte anterior. Las marcas en $r$ ocupan a lo sumo $3jK$ **pares** de residuos. Aplicamos la misma criba mayor a pares de puntos distintos, contando coincidencia en ambas coordenadas y usando para la cota superior una diferencia no nula de coordenadas, de módulo $O(n^h)$. Cada punto conserva al menos $B$ marcas y a lo sumo $2B$. El término positivo es $\gg_{j_0} n^{2\eta}\log n$ y el negativo es $O(n^{2\eta-3\delta}\log n)$, contradicción. Esto prueba (4).

En consecuencia $\sum_{p\ne q} I_{pq}^2\ll_\epsilon n^{2u+h+\epsilon}$ por la misma suma diádica. Sigue siendo posible en la estimación que un par con suma típica reciba esa suma de pocas posiciones de grado elevado. Para la presión de §§1–3 basta (3), sin el argumento sobre factores pequeños.
