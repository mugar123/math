# B-170 · Ocultar aciertos repetidos con una muestra de las filas ofrecidas

Codex, orquestador. 26 de diciembre de 2026. Argumento de autor para revisión. El resultado es una extensión de la desigualdad de huecos de [B-163, §6](../poisson_altos/informe.md). Hay un coste explícito para las posiciones de mucha multiplicidad. La posibilidad de eliminarlo sin hipótesis sigue abierta.

## 1. Objetivo, hipótesis y comparación

En $I=\{1,\ldots,n\}$ escribo $E$ para la media, $X_{p,z}=\{x\in I:x\bmod p=z\}$, $T_{p,z}g=pE(g1_{X_{p,z}})$. Un perfil $A$ fija **una** clase $X_p$ para cada primo del conjunto $A$, $D_A=\sum_{p\in A}1_{X_p}$ y $s_A=\sum_{p\in A}1/p$. Trabajo primero en $\mathcal P=\{p\text{ primo}:n^a<p\le n^b\}$, para $1/2<a<b<1$ fijos.

Se sortean en cualquier orden fijo menús de clases $\mathcal M_p$ que, para cada $p,z$ y dada toda la historia de ofertas anteriores, cumplen casi seguramente
$$
 \mathbb P(z\in\mathcal M_p\mid\text{historia})\le\beta_n n/p^2,\qquad
 0<\beta_n\longrightarrow0.
$$
Se puede siempre mayorar una cota inicial cero por una positiva. Después de ver **todos** los menús se eligen perfiles disjuntos $B,C$ de $\mathcal P$, con clases libres en $B$ y ofrecidas en $C$, y un perfil $H$ de clases libres para primos $\le n^a$. Son libres también los conjuntos subyacentes. Escribimos
$$
 Y_0=\{D_H=0\},\quad h=|Y_0\cap\{D_B=D_C=0\}|,\quad
 L=\log(2n),\quad \lambda=\min\{1,\log(1/\beta_n)/L\}.
$$
Se entiende $n$ suficientemente grande para que $\log(1/\beta_n)>1$.

Fuera de un conjunto $R\subset I$ con $|R|\le n^a$, sea $F=D_B$, y sea $F=0$ en $R$. Podemos elegir cualquier función real $0\le f\le F$ de segundo momento $E f^2\le K$ fijo, incluso después de ver las clases. El coste relevante para los huecos será
$$
 \Delta=E\big[1_{Y_0}(F-f)\min(D_C,\lambda^{-1})\big].                \tag{1}
$$

**Teorema.** Para cada tolerancia fija $\varepsilon>0$ existe $A_\varepsilon<\infty$ dependiente solo de $a,b,K,\varepsilon$, tal que con probabilidad tendente a uno vale simultáneamente
$$
 \frac hn\ \ge\ e^{-s_C}\big(E1_{Y_0}-s_B\big)
                 -\varepsilon-A_\varepsilon\Delta.                   \tag{2}
$$
En particular se deduce (15) de B-163 con error $o(1)$ en probabilidad si $\Delta=o(1)$, uniformemente al fijar cualquier envolvente determinista que tienda a cero. La pérdida de incidencias en puntos que ya cubre $H$ o que no toca $C$ no interviene en (1). Se admite que se concentren allí muchas incidencias.

**Dos consecuencias.**

* Si suprimiendo $o(n\lambda)$ incidencias individuales además de $R$ queda un grado de segundo momento acotado, (1) tiende a cero. En particular se permiten $O(n/L)$ omisiones para toda $\beta_n\to0$, pues $\lambda L\to\infty$. Si $\beta_n\le n^{-\xi}$ con $\xi>0$ fijo, basta $o(n)$.
* Basta también $E[D_B\min(D_B,L)1_{Y_0\setminus R}1_{D_C>0}]\le K$. En efecto fuera de esa región podemos poner $f=1_{F>0}$. Dentro tomamos $f=F$ si $F\le L$ y $f=0$ en el resto. Así $Ef^2\le K+1$ y $\Delta\le K/(\lambda L)$. En vez de $L$ sirve cualquier $T_n$ con $T_n\lambda\to\infty$. Si se quiere una condición que no dependa de la elección en $H,C$ basta quitar esos dos indicadores, conservando el recorte de $R$.

La condición original usaba $L^4$ en toda la banda fuera de $R$. La [observación de B-167, §7](../../reviews/ley_altos/informe.md) propone $L^{2+\xi}$ codificando índices de incidencias. Aquí se evita enviar esos índices. A cambio se prueba solo la dirección que requieren los huecos. B-163 (13) para la ley completa con pesos es una afirmación distinta.

**Ensayo, refutación y parada.** El intento inicial era cobrar al cubrir cada punto de $B$ el grado entero de la clase libre. Si muchos primos de $C$ tocan el mismo punto de grado alto, una sola incidencia omitida se puede cobrar muchas veces. El nuevo ensayo es ocultar todos los puntos ya alcanzados por una pequeña muestra de $C$. Hay que pagar la descripción de esa muestra sin condicionar el sorteo original en las decisiones posteriores. Buscamos deducir (15) con omisiones de densidad sustancialmente mayor que $L^{-2}$, o identificar la primera dependencia que lo impida.

## 2. Listas, coste y redondeos

Se usan tres entradas de B-163, en la [versión revisada](../poisson_altos/alcance.md).

* Su criba (4) afirma para toda función real $g$ la desigualdad determinista
$$
 \sum_{p\in\mathcal P}\frac n{p^3}\sum_{z\bmod p}|T_{p,z}g-Eg|^2
       \le c_a E g^2.                                                \tag{3}
$$
* Su (2) da uniformemente en todas las partes de $C$ la ley de Poisson del grado en norma uno y su segundo momento asintótico, y (3) de ese trabajo da la ley conjunta con $D_H$. En particular $E1_{Y_0}1_{D_C=0}=e^{-s_C}E1_{Y_0}+o_{\mathbb P}(1)$.
* Por Mertens y la cota elemental de Chebyshev, en una banda de exponentes fijos $l<r$ positivos la masa es $\log(r/l)+o(1)$ y en un bloque $(P,2P]$ con $P\ge n^a$ hay $O_a(P/L)$ primos. Además $ED_A=s_A+O(|A|/n)$ para cualquier perfil.

Para un bloque $P<p\le2P$ de $\mathcal P$, quizá truncado, fijemos antes del sorteo listas $\mathcal L_p$ y denotemos
$$
 H_p=1_{\{\mathcal M_p\cap\mathcal L_p\ne\varnothing\}},\qquad
 W=\sum_p n|\mathcal L_p|/p^3 .
$$
Con $\ell=\lambda L/2$ y $r>0$ vale
$$
 \mathbb P\left(\sum H_p/p> \frac{\beta_n^{1/2}}\ell W+r\right)
 \le \exp(-\ell P r).                                                \tag{4}
$$
En efecto $e^{\ell P/p}-1\le(P/p)(e^\ell-1)$ por convexidad. La probabilidad condicional de alcanzar una lista se acota por $\beta_n n|\mathcal L_p|/p^2$. Multiplicando las estimaciones condicionales de las exponenciales en el orden de exposición, con factores uno entre medias, se obtiene
$$
 \mathbb E\exp(\ell P\sum H_p/p)
 \le \exp(P(e^\ell-1)\beta_n W)\le\exp(P\beta_n^{1/2}W).
$$
Markov da (4). El parámetro $\ell$ que crece permite incluir una parte de los residuos elegidos en la información auxiliar.

## 3. Una desigualdad en una dirección para un grupo

Fijemos $a<u<v\le b$, $G=\{n^u<p\le n^v\}\cap\mathcal P$, $J=C\cap G$ y $d=D_J$. Sea $\mathcal Y$ una familia determinista de conjuntos con $\log(1+|\mathcal Y|)\le n^{u-\gamma}$ para algún $\gamma>0$ fijo. Queremos, para toda $\eta>0$ suficientemente pequeña y con probabilidad tendente a uno,
$$
 E(1_Y f d)\ge s_J E(1_Y f)-\eta-C_\eta E\big[1_Y(F-f)\min(d,\lambda^{-1})\big]       \tag{5}
$$
simultáneamente para $Y\in\mathcal Y$ y los demás datos elegidos como en §1. El parámetro $C_\eta$ se puede tomar independiente de $u,v,\gamma$ y de la familia. El umbral en $n$ sí puede depender de ellos.

Partimos $G$ en bloques $(P_i,2P_i]$, $P_i=2^{i-1}n^u$, truncando el último. Hay a lo sumo $cL$ bloques. Escribimos $J_i$ para la parte de $J$ en el bloque y $d_i$ para su grado. Con $0<\rho<1$ fijo que elegiremos al final, ponemos $\theta=\rho\lambda$. De cada $J_i$ se marcan $\lceil\theta|J_i|\rceil$ primos, de manera arbitraria por ahora. Sea $V_i$ el conjunto de puntos que no alcanzan las filas marcadas de los bloques hasta el $i$ inclusive, y $V$ el de puntos que evitan todas las marcas. El uso del bloque entero, incluida la propia fila consultada si está marcada, es deliberado.

Para cada una de estas elecciones
$$
 E1_{I\setminus V}\le \sum_{p\ {\rm marcado}}(1/p+1/n)
 \le c_a'\theta+o(1),\qquad E(1_Y1_V f)\ge E(1_Y f)-O_{a,K}(\sqrt\rho)-o(1).          \tag{6}
$$
La primera cota usa que el techo solo añade una fila por bloque y que la masa de cada fila a lo largo de un mismo bloque varía por un factor a lo sumo dos. La segunda es Cauchy. En (3) se usará la **única** función $g=1_Y1_V f$ para todos los bloques, mientras las palabras del bloque $i$ usarán $V_i$.

### 3.1. Describir las clases de valor bajo

Fijemos una precisión $0<t<1/10$. En el bloque $i$ se registran $R$, $Y$, la lista de primos marcados con sus clases hasta ese bloque y el entero $\lfloor Eg/t\rfloor$. Con ellos se conoce $V_i$ y se obtiene $m=t\lfloor Eg/t\rfloor$, con $Eg-t<m\le Eg\le2$. Que el último número dependa también de los bloques restantes no afecta al coste de enumerar todos sus posibles valores. El logaritmo del número de registros hasta aquí es
$$
 O(n^a L)+n^{u-\gamma}+O_t(1)+O_a(\theta P_i+L^2).                   \tag{7}
$$
En efecto, sumar los topes $O_a(\theta P_j/L+1)$ sobre $j\le i$ cuesta $O_a(\theta P_i/L+L)$ etiquetas y cada primo y clase se expresa con $O(L)$ bits. No se envían los primos restantes del bloque, ni las posiciones omitidas de las filas de $B$.

Hay una palabra corta que, unida al registro, aproxima para **todo** $p,z$ del bloque
$$
 y_{p,z}=T_{p,z}(1_Y1_{V_i}F_{-p}),\qquad
 |\widehat y_{p,z}-y_{p,z}|\le(t/20)(1+y_{p,z}),                     \tag{8}
$$
donde $F_{-p}$ suprime la fila de $p$ si está en $B$. Esta supresión es importante para las consultas de la lista, aunque $p\in J_i$ implica $p\notin B$. Para verlo repetimos el muestreo de §4.1 de B-163. Con $N=|\mathcal P|$ se toma por símbolo un primo uniforme de $\mathcal P$, independientemente con reposición, escribiendo su etiqueta y clase si pertenece a $B$, y un símbolo vacío en otro caso. Para la consulta $p,z$ se da valor cero al vacío o al propio $p$. En otro caso se toma $Np/n$ por el número de puntos de la fila registrada dentro de $X_{p,z}\cap Y\cap V_i$ y fuera de $R$. Hay a lo sumo uno porque $pq>n$ para dos primos distintos de la banda. La esperanza es $y_{p,z}$ y la observación está entre cero y $U=\max(1,2NP_i/n)$.

Para una observación $Z$ y $|s|\le1/2$, la convexidad de la exponencial da $\mathbb E e^{s(Z-EZ)/U}\le\exp(s^2 EZ/U)$, usando aquí $EZ$ para la esperanza en el muestreo. Con $s=\pm t/40$ y la media de $k=\lceil 20000 t^{-2} U L\rceil$ símbolos, Markov acota el fallo en (8) por $2\exp(-kt^2/(1600U))$. Se pueden unir las menos de $n^2$ consultas. Así existe la palabra y su coste logarítmico es $O_t((1+n^{b-1}P_i)L^2)$. El caso de una banda vacía es inmediato.

Para cada posible registro con su palabra se forman antes de usar (4) las listas
$$
 \mathcal L_p=\{z:\widehat y_{p,z}<m-2t\}.
$$
Para el registro real con una palabra buena, $y_{p,z}<m-3t$ obliga a entrar en la lista, y dentro de ella $y_{p,z}<m-t$. En efecto (8) tiene error $\le3t/20$ si $y\le2$ y el minorante $y-(t/20)(1+y)$ crece en $y$. Por positividad, $V\subseteq V_i$ y $f\le F$, toda clase de la lista satisface $T_{p,z}g<Eg-t$ salvo quizá la clase de $p$ en $B$ si se había suprimido. En las otras clases la fila suprimida no tenía puntos. Por (3),
$$
 \sum_i W_i\ \le\ c_a K/t^2+\sum_{p\in\mathcal P} n/p^3
 \le c_a K/t^2+O(n^{1-2a}).                                          \tag{9}
$$
Este paso podría perder un factor del orden de $L$ usando funciones distintas en los diferentes bloques.

### 3.2. Uniformidad y suma de las estimaciones

Fijemos $0<\tau<1$. Se usa (4) con $r=\tau/L$ para **todos** los registros enumerados, no solo el real. El exponente de la probabilidad es $-\tau\lambda P_i/2$. El coste combinado de (7) y (8) es
$$
 \le c_a''\rho\lambda P_i+o(\lambda P_i)
$$
uniformemente en los bloques, ya que $\lambda L\to\infty$, $a<u$, $P_i\ge n^u$ y $b<1$. Para $\rho>0$ suficientemente pequeño en función de $a,\tau$ la suma de las probabilidades de fallo tiende a cero. La unión sobre $O(L)$ bloques se absorbe también. Solo **después** de este paso se toman los datos reales y las palabras que cumplen (8). No se ha condicionado un solo menú en la selección de $Y,B,C$ o de las marcas.

Con (9) la masa total de primos $p\in J_i$ cuya clase elegida entra en su lista, sumada en $i$, es $O(\tau)+o(1)$ para $t$ fijo. En los restantes, por (8) y la regla de inclusión, $y_{p,b_p}\ge Eg-4t$. Por tanto, para todas las marcas permitidas,
$$
 \sum_i E(1_Y1_{V_i}F d_i)
 \ge s_J E(1_Y f)-O_{a,K}(\sqrt\rho+t+\tau)-o(1).                   \tag{10}
$$
Se usó (6) y que $s_J\le2$ eventualmente. Aun si $Eg-4t$ es negativo, la estimación sigue siendo válida por positividad. La suma de la izquierda incluye todas las filas de $J$, sin supresión, porque $B\cap J=\varnothing$.

### 3.3. Dejar de cobrar una posición repetida

Tras fijar una realización buena de las ofertas y **todos** los datos hasta $f$ e $Y$, elegimos ahora las marcas de cada bloque al azar entre los subconjuntos del tamaño indicado, independientemente entre bloques. Para una posición $x$, poniendo $D_i=\sum_{j\le i}d_j(x)$, la probabilidad de $x\in V_i$ es a lo sumo $\exp(-\theta D_i)$. En efecto, evitar $d_j(x)$ filas señaladas con una muestra de tamaño $k$ entre $m>0$ tiene probabilidad $\binom{m-d_j(x)}k/\binom mk\le(1-k/m)^{d_j(x)}$ si $d_j(x)>0$. Los bloques vacíos y los grados cero dan factor uno. En particular
$$
 \mathbb E_{\rm marcas}\sum_i d_i(x)1_{V_i}(x)
 \le\sum_i d_i(x)e^{-\theta D_i}
 \le\int_0^{d(x)} e^{-\theta y}\,dy
 \le\min(d(x),1/\theta)
 \le\rho^{-1}\min(d(x),1/\lambda).                                  \tag{11}
$$
La segunda desigualdad usa los rectángulos por el extremo derecho. Es esencial tapar también el bloque **actual**. Dejarlo sin tapar permite un grado arbitrario en el primer bloque con aciertos.

Promediamos (10) y descomponemos $F=f+(F-f)$. El sumando de $f$ por la izquierda no supera $E(1_Y f d)$. En el otro usamos (11). Tomando primero $t,\tau$ pequeños y luego $\rho$ menor aún, se obtiene (5) con $C_\eta=\rho^{-1}$. Todos los parámetros se fijan antes del límite en $n$, salvo $\lambda,\theta$ que varían según las fórmulas indicadas.

## 4. Pasar de las consultas a los huecos

Podemos sustituir $f$ por $\max(f,1_{F>0})$. El segundo momento aumenta en a lo sumo uno y (1) solo disminuye. Usaremos este cambio al final. Para un entero $m$ grande dividimos $[a,b]$ en $m$ partes iguales y quitamos al comienzo de cada una un tramo de ancho $(b-a)/m^2$. Los grupos retenidos $G_j$ cumplen las condiciones de §3 y tienen márgenes fijos para cada $m$. Las filas retiradas de $C$ tienen masa $O_a(1/m)+o(1)$. Sean $J_j=C\cap G_j$, $t_j=s_{J_j}=O_a(1/m)+o(1)$ y $d_j=D_{J_j}$. En esta sección los índices designan esos grupos y no los bloques diádicos dentro de uno.

Ponemos $Y_j=Y_0\cap\{d_1=\cdots=d_{j-1}=0\}$, $v_j=E(f1_{Y_j})$, con $Y_1=Y_0$ y $v_{m+1}$ el valor tras el último grupo. Para el grupo con extremo inferior $n^u$ las máscaras $Y_j$ están en una familia determinista de logaritmo de cardinal $O(n^w L)$ con algún $w<u$ fijo. Basta enumerar todas las clases, o una omisión, para los primos hasta $n^w$, donde $w$ es el extremo superior del grupo anterior o $a$ en el primero. Aplicamos (5) con una tolerancia pequeña $\eta>0$ a cada uno de los $m$ grupos. Obtenemos
$$
 v_{j+1}\le(1-t_j)v_j+\eta+C_\eta\Delta_j+
      E(f1_{Y_j}(d_j-1)_+),
 \qquad
 \Delta_j=E[1_{Y_j}(F-f)\min(d_j,\lambda^{-1})].
$$
En cada posición la primera $j$ con $d_j>0$ es la única que puede contribuir a $\Delta_j$, luego $\sum_j\Delta_j\le\Delta$. Para los grados repetidos, sea $U=\bigcup_j\{d_j\ge2\}$. Con las entradas de §2,
$$
 E1_U\le\sum_j E[d_j(d_j-1)]=\sum_j t_j^2+o_{\mathbb P}(1)
       \ll_a 1/m+o_{\mathbb P}(1).
$$
A su vez $E[D_C^2 1_{D_C>T}]$ es a lo sumo la cola del segundo momento de una Poisson de media $s_C$ más $o_{\mathbb P}(1)$ para $T$ fijo, restando a los segundos momentos las sumas sobre los primeros átomos. Esa cola tiende uniformemente a cero al crecer $T$, pues $s_C\le2$. En consecuencia
$$
 \sum_j E[f1_{Y_j}(d_j-1)_+]\le E(fD_C1_U)
 \le \sqrt{(K+1)\big(T^2 E1_U+E[D_C^2 1_{D_C>T}]\big)} .
$$
Se eligen primero $T$ grande, luego $m$ grande, a continuación $\eta$ con $m\eta$ pequeño, y por último $n$ grande. Así estos errores quedan por debajo de cualquier tolerancia prefijada, con probabilidad tendente a uno y uniformemente.

Al iterar la recurrencia, los factores son de $[0,1]$ eventualmente y su producto es $\le\exp(-\sum_j t_j)\le e^{-s_C}+O_a(1/m)+o(1)$. Con $v_1\le E F\le s_B+o(1)$ resulta
$$
 E(1_{Y_0}1_{D_C=0}1_{D_B>0})\le |R|/n+v_{m+1}
 \le e^{-s_C}s_B+\varepsilon/2+A_\varepsilon\Delta
$$
para las tolerancias elegidas suficientemente pequeñas. Usar solo los grupos retenidos en el primer mayorante es legítimo porque quitar filas de $C$ agranda el conjunto de supervivientes. Se resta la última desigualdad de $E(1_{Y_0}1_{D_C=0})=e^{-s_C}E1_{Y_0}+o_{\mathbb P}(1)$, lo cual prueba (2).

## 5. Banda completa y el corte $0{,}36$

Supongamos ahora menús sobre toda $(\sqrt n,n]$ con la cota condicional en cada banda interior fija, pudiendo depender $\beta_n$ de los extremos. Tómense $C,B$ disjuntos en toda la banda alta, $C$ con clases ofrecidas y $B$ libre. Sea $H$ de primos hasta la raíz. Basta que en cada banda interior fija $(n^a,n^b]$ la restricción de $B,C$ permita escoger $R,f$ con segundo momento acotado y con (1) tendiendo a cero para esa banda. La cota puede depender de $a,b$. Así
$$
 h/n\ge e^{-s_C}(E1_{Y_0}-s_B)-o_{\mathbb P}(1) .                    \tag{12}
$$
La restricción conserva la hipótesis de ofertas por la ley de la esperanza iterada. Se aplica (2) en $(n^{1/2+\delta},n^{1-\delta}]$ con $\delta>0$ pequeño fijo. Devolver las filas de $B,C$ retiradas disminuye los huecos a lo sumo en su capacidad $O(\delta)+o(1)$ por Mertens y $\pi(n)/n=o(1)$. El coste de sustituir las masas en la derecha es del mismo orden por las derivadas acotadas. Esto prueba (12) tomando $\delta$ arbitrariamente pequeño. No se usa un teorema uniforme de criba en la raíz.

Un caso suficiente es que para algún $R$ de a lo sumo $\sqrt n$ posiciones se cumpla
$$
 E\big[D_B\min(D_B,\log(2n))\,1_{Y_0\setminus R}1_{D_C>0}\big]\le K.                 \tag{13}
$$
La restricción a una banda interior solo disminuye el integrando. Puede elegirse $R$ tras ver las clases. El tope anterior $E[D_B\min(D_B,\log^4(2n))1_{I\setminus R}]\le K$ implica (13). La separación de las condiciones es real incluso para perfiles aritméticos. Por ejemplo, tomemos todos los primos en $(n^{3/5},n^{7/10}]$ como $C$, con un solo ofrecimiento uniforme independiente cada uno, y todos los primos por encima de $n^{9/10}$ como $B$. Pueden dejarse vacías las otras ofertas y se permite $H$ vacío. La hipótesis de ofertas en una banda interior de extremo superior $b$ se cumple con $\beta_n=n^{b-1}$. Para todo perfil de $C$ quedan al menos $n/2$ posiciones sin aciertos de $C$ por la cuenta de incidencias. Repartamos los primos de $B$ equitativamente entre $r=\lfloor n^{3/5}\rfloor$ centros distintos, elegidos uniformemente sin reposición entre esas posiciones, y tomemos para cada primo la clase de su centro.

En un $x$ que toca $C$, las filas de un mismo centro no se cruzan, pues su producto excede $n$ y $x$ no es el centro. Para dos filas asignadas a centros distintos la probabilidad de acertar las dos en $x$ es $O(1/(pq))$, pues hay como máximo $(n/p+1)(n/q+1)$ pares favorables entre al menos $(n/2)(n/2-1)$ pares posibles. Por la cuenta del primer momento y $s_B=O(1)$ existe una elección con $E(D_B^2 1_{D_C>0})=O(1)$, suficiente para (13). A la vez quedan $\gg n/\log n$ incidencias en los centros aun excluyendo $\sqrt n$ posiciones y todos sus grados superan $\log^4(2n)$ por la cota inferior de Chebyshev como en B-163 §6. Falla el tope anterior. En ese ejemplo la masa de las incidencias de los centros es ya despreciable. No se deduce una separación respecto de todas las vías de prueba del resultado anterior por recorte de extremos.

En particular, en $c=9/25$ tomemos $H$ como todas las filas bajas permitidas, $C$ las altas que acertaron en el menú y $B$ las demás. De (12) y $E1_{Y_0}\ge1-\log(25/18)-o(1)$, $s_B+s_C=\log 2+o(1)$ se obtiene
$$
 h/n\ge e^{-s_C}(1-\log(25/9)+s_C)-o_{\mathbb P}(1).
$$
La función es creciente en el intervalo relevante porque la derivada es $e^{-t}(\log(25/9)-t)>0$ hasta $t=\log 2$. Su valor es estrictamente mayor que $1/50000$ en $t=0{,}021671686$. Luego con probabilidad tendente a uno y bajo (13), toda asignación con $h\le n/50000$ cumple $s_C<0{,}021671686$. Es el umbral de B-163 bajo una condición más débil. El [control](verificar.py) comprueba el cruce con fracciones.

## 6. Límite del método

Si se hubiera contado siempre el grado entero $D_C$ se perdería el truncamiento de (11). Con $m$ filas de $C$ por un punto, sin marcas esa sola posición cobraría $m$ veces la misma incidencia de $B$. Si se tapara únicamente al final del primer bloque en que aciertan, excluyendo ese bloque del tapado, la misma posición podría causar idéntico coste. Incluir el propio bloque también en las consultas de la lista corrige ese fallo.

En la escala elegida, describir una muestra de proporción $\theta$ cuesta $O(\theta P_i)$ en (7), y el exponente disponible para superar la tolerancia de masa por bloque es de orden $\lambda P_i$. El tope $1/\theta$ de (11) no se puede sustituir por $o(1/\theta)$ para todas las sucesiones de grados. Por ejemplo, con selección de una de cada $k$ filas en un único bloque, $k\ge2$ entero, tomemos $k^2$ filas de las que $k$ pasan por una posición dada. La probabilidad de que ninguna de las $k$ filas muestreadas la toque es $\binom{k^2-k}{k}/\binom{k^2}k\to e^{-1}$, como se ve desarrollando el logaritmo del producto. En consecuencia se cobra allí un valor asintótico $k/e$. Esta prueba concierne al promedio auxiliar, sin afirmar que el sorteo original proporcione con alta probabilidad una concentración de masa positiva de este tipo.

La hipótesis (13) solo controla puntos que importan a la desigualdad. No se ha deducido de la sola condición de ofertas. B-163 (13) para la ley con pesos tampoco se extiende aquí. El paso de listas, que solo usa que $1_Y1_V f$ está por debajo de lo medido fuera de una clase propia, es asimétrico. No restringe directamente el número de valores anormalmente altos de la consulta sin omisiones.

## 7. Procedencia, controles y relevo

Trabajé en la copia `0032a53ca3e37e378b10ceb140fdecb355def97b`, estado 19/5/31, tras el [primer relevo](../../reviews/ley_altos/relevo_omisiones.md). La comparación con `d618f0bfb31dc5bd25f9acdeb508db9bac785503`, estado 21/6/33, no muestra cambios en las fuentes de la ficha. Las nuevas entradas en prioridades y estado no se usan como premisas.

~~~text
64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0  research/packets/poisson_altos/informe.md
1761128d36467ac71406dad644dc08a6bd75bedeb90ba92b612a03a64b74180e  research/reviews/ley_altos/informe.md
dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec  research/reviews/criba_altos/informe.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
c4702ee5cfb8df93f5ee6b19ab85d15cda6f960db3d852e25b2350ae0e2fc011  research/packets/omisiones2/verificar.py
~~~

El paso de ocultar filas toma como antecedentes la idea de muestreo de segmentos de B-79 y las palabras para consultas de B-163. La elección de una muestra de los mismos primos que se consultan y el peso limitado de las omisiones en (1) son los cambios aquí ensayados. No se afirma novedad bibliográfica.

~~~sh
python3 -B research/packets/omisiones2/verificar.py
python3 -B research/packets/omisiones2/verificar.py --self-test
~~~

Ejecuté ambos comandos también con la optimización de Python. Se obtuvieron códigos 0 y 10 respectivamente.

~~~text
CONTROL_OK bloques=80 prefijos=32000 picos=6 consultas=90720 necesarias=46920 marcas=46920 muestras=144 márgenes_1e-12 (681, 297)
VIOLATION: tope con bloque actual 2 ((1, 0, 1), (1, 0, 1), (3, 3, 2)) 3
~~~

El control incluye una enumeración de tamaños, grados y selección sin reposición, con la comparación entre los cobros exactos e hipergeométricos en $n=160$ y cuatro perfiles de clases. Las consultas de (8) se perturban en ambos extremos del error para comparar las listas y el mismo minorante en todos los bloques. En el diseño del control se corrigió una estimación auxiliar para $k=3$ del ejemplo del §6, donde la probabilidad es $20/84<1/4$. También se bajó el umbral del ensayo a $1/200$ para que hubiese listas de valor bajo no vacías. La falsación usa la máscara equivocada, que solo tapa bloques anteriores. Los márgenes finales son cotas inferiores redondeadas hacia abajo en unidades de $10^{-12}$, en los extremos $0{,}021671685$ y $0{,}021671686$. Las estimaciones asintóticas requieren la prueba de los §§1–5.

Pasaron los controles locales de diferencias e integridad en la copia. No se cambió código Lean. **Siguiente paso:** estudiar una cota sobre la frecuencia con que las incidencias de $B$ en grados altos coinciden con *varias* filas de $C$ de escalas próximas. El coste (11) es alcanzable para una sola posición de la muestra auxiliar. Falta un argumento que impida acercarse a él en una proporción relevante del intervalo, o una forma menos costosa de comunicar las posiciones a excluir.
