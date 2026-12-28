# A. Qué etiquetas se pierden al desplazar una progresión

**B-380, Codex, 28 de diciembre de 2026. Argumento de autor.** La condición (L) de [B-379, D](../../contactos_consecutivos/d/informe.md) sigue abierta. En la alternativa de multiplicidades altas obtengo una separación simultánea entre las progresiones originales y las desplazadas. En el §4 también trato grados lentos mediante el coste $1+W_0/(n\sigma)$. La sustitución de etiquetas en el destino queda libre.

## 1. Las seis cuentas de parejas

En $[1,n]$ sean $P,T,S$ los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$. Elegir una clase $X_v$ de residuo $a_v$ por primo. Para cada familia $A$ escribir $D_A$ para su grado, $G_A=(D_A-1)_+$, $s_A=\sum_{v\in A}1/v$ y $g_A=G_A/s_A$. Pongo $\sigma=s_S$. Por Mertens y el teorema de los números primos, $s_P,s_T$ tienden a $\log(369/368),\log(493/490)$ respectivamente y $\sigma\sim(\log 2)/(.4975\log n)$.

Para $A,B\in\{P,T,S\}$ sea $J_{AB}=D_AD_B-1_{A=B}D_A$. Sorteamos uniformemente las ternas $(p,r,x)$ con $p\in P,r\in S,x\in X_p\cap X_r$, en total $V=\sum J_{PS}$. Escribo $\mu$ para esta ley, $\mathbb E$ para la media uniforme en el intervalo y $W_0=\sum G_{P\cup T}$. El resto chino da

$$
 \mathbb E J_{AB}=s_A s_B+O(n^{-.005}),\qquad
 \mathbb E g_A^2\le 1+O(n^{-.005}\log^2 n).
$$

Cada par distinto cuesta a lo sumo un redondeo, hay $O(n^{.995})$ pares y la diagonal excluida cuesta $\sum_{p\in A}p^{-2}=O(n^{-.368})$ en la media. Además $G_A^2\le J_{AA}$.

La meta (L) pide constantes $K\ge2$ entero y $\tau,c_0>0$ tales que, en toda potencia de cinco suficientemente grande y para todas las clases, $W_0\le \tau n$ implique $\sum_{D_T\le K} J_{PS}\ge c_0 n/\log n$. Si falla (L), se pueden escoger $n=5^j\to\infty$ con $W_0=o(n)$ y $D_T\to\infty$ en probabilidad $\mu$, tomando sucesivamente $K=i,\tau=c_0=1/i$ para $i\ge2$. También $D_P\to\infty$ en esa ley, pues para cada $h$ fijo

$$
 \mu(D_P\le h,\ D_T>i)\le\frac{h\sum J_{TS}}{(i+1)V}.
$$

Poner $m=\mu(D_P>n^{.009})$. Uniformemente,

$$
 \mu(D_P>n^{.009},D_S\le n^{.008})\ll n^{-.001}/\sigma,\qquad
 \mathbb E(g_P-g_S)^2\le 2(1-m)+O(n^{-.001}/\sigma).
 \tag{1}
$$

Para la primera cota se mayoran las visitas indicadas por $n^{-.001}\sum D_P^2$. En los sitios donde ambos grados exceden esos umbrales, $G_PG_S\ge (1-O(n^{-.008}))J_{PS}$. Esto acota por abajo $\mathbb E g_Pg_S$ y da la segunda cota.

**Alternativa alta.** Si $m\to1$ y $W_0=o(n)$, las seis funciones $J_{AB}/(s_As_B)$ difieren en $L^1$ en $o(1)$ entre sí y de $g_P^2$. En efecto, $0\le D_PD_T-G_PG_T\le G_{P\cup T}$, luego $\mathbb E g_Pg_T\to1$. Por (1) y Cauchy, los tres $g_A$ tienen normas cuadráticas tendentes a uno y distancias mutuas $o(1)$. Así $g_Ag_B$ difiere de $g_P^2$ en $o(1)$ en $L^1$. La diferencia $J_{AB}/(s_As_B)-g_Ag_B$ es no negativa y de media $o(1)$.

Por tanto, el conjunto

$$
 E=\{D_P>n^{.009},\ D_T>n^{.009},\ D_S>n^{.008}\}
$$

recibe proporción $1-o(1)$ en cada una de las seis cuentas. Para el corte de $T$ se usa $s_T/s_P\to\log(493/490)/\log(369/368)>1$ y $g_T/g_P\to1$ en probabilidad con peso $g_P^2$, pues el segundo momento ponderado del error del cociente, donde $g_P>0$, es a lo sumo $\mathbb E(g_P-g_T)^2$.

## 2. Qué pareja de primos de $P$ se observa

Tras la primera visita, escoger $q$ uniformemente entre los primos de $P\setminus\{p\}$ que aciertan en $x$. Se omite la muestra si no los hay. En la alternativa alta, la ley resultante de $(p,q,x)$ difiere en masa absoluta $o(1)$ de la ley uniforme de parejas ordenadas en $P$ en sus aciertos. En efecto, sus marginales en $x$ lo hacen por §1 y en cada sitio admitido ambas eligen una pareja uniforme.

En particular, sea $d_{p,q}(c)$ la proporción de $E$ entre los puntos de $X_p$ congruentes con $c$ módulo $q$. En la alternativa alta, con probabilidad $1-o(1)$ sobre $(p,r,x)$, una proporción $1-o(1)$ de los $q$ disponibles verifica $d_{p,q}(a_q)=1-o(1)$. Basta observar que la media del defecto $1-d_{p,q}(a_q)$ en la ley de parejas es la fracción de $J_{PP}$ fuera de $E$. Transferirla y aplicar Markov dos veces da el aserto.

Como complemento al argumento de D con listas, para cualquier suceso $B$ en ternas $(p,q,x)$ de masa $\xi$ bajo parejas ordenadas en $P$ y para $H\ge2$,

$$
 \Pr(B,\ D_P\ge H)\ll \frac{\xi}{H\sigma}+\sqrt{\xi}. \tag{2}
$$

Esta versión no exige la alternativa alta. Cada terna admitida con $D_P\ge2$ tiene peso $D_S(x)/(V(D_P(x)-1))$. Para el numerador usar $D_S\le1+G_S$. El uno cuesta a lo sumo $\xi\sum J_{PP}/((H-1)V)$. Para el exceso aplicar Cauchy, ya que la suma de $(G_S/(D_P-1))^2$ en las ternas consideradas es a lo sumo $2\sum G_S^2=O(n\sigma^2)$. La prueba también sirve para un peso entre cero y uno en lugar del indicador de $B$, con $\xi$ su media bajo parejas de $P$, por Cauchy ponderada.

## 3. Qué ocurre al cambiar la clase de $q$

La cuenta sirve incluso con cualquier conjunto fijo $E\subseteq\{D_P\ge U\}$ para $2\le U\le n^{.009}$. En el §1 se toma $U=n^{.009}$. Tras $(p,r,x)$, tomar $y$ uniforme en $(X_p\cap X_r)\setminus\{x\}$. Para cada pareja de primos distintos $p,q\in P$ prefijar hasta $\lfloor n^{.013}\rfloor$ permutaciones de residuos módulo $q$. Se eligen tras conocer todas las clases, antes del sorteo. Para cualquier asignación, salvo probabilidad $O(n^{-.0045}\log n)$, **simultáneamente para cada** $q\ne p$ de $P$ que acierta en $x$ y cada una de sus permutaciones $\pi$,

$$
 d_{p,q}(\pi(y\bmod q))\ll 1/U. \tag{3}
$$

En particular se permite trasladar la clase de $q$ por $k(y-x)$ para todos los enteros $1\le k\le n^{.013}$, usando $\pi(v)=a_q+k(v-a_q)$. Se considera la clase completa en $[1,n]$ y se mantiene fijo el conjunto original $E$.

**Prueba.** Adapto la inyección de diferencias de [B-99, (3)](../../paseos/informe.md) al primer salto de $S$ y al segundo módulo de $P$. Fijar $p$, $L=|X_p|\asymp n/p$, $Q=n^{.369}$, $R=2n^{.4975}$. Numerar $X_p$ consecutivamente por $j=0,\ldots,L-1$. Sea $f_j=1_E$ en esa fila y $\bar f=L^{-1}\sum f_j$. Por el resto chino,

$$
 (U-1)L\bar f\le\sum_{q\in P\setminus\{p\}}|X_p\cap X_q|
 \le Ls_P+\#P,\qquad \bar f\ll 1/U.
$$

Sean $\Delta_q(c)=(q/L)\#\{z\in E\cap X_p:z\equiv c\bmod q\}-\bar f$ y $F(t)=\sum_j f_j\exp(2\pi ijt)$. Entonces

$$
 \sum_{q\in P\setminus\{p\}}\sum_{c\bmod q}\frac{L^2}q|\Delta_q(c)|^2
 =\sum_q\sum_{h=1}^{q-1}|F(h/q)|^2
 \le (Q^2+13L)L\bar f. \tag{4}
$$

La igualdad es ortogonalidad finita, pues los residuos de fila permutan las clases de índices. Las frecuencias están separadas por $Q^{-2}$ en el círculo. En cada arco centrado de esa longitud, el valor de $|F|^2$ en el centro no supera su media más la integral de $2|FF'|$ en el arco. Sumar en arcos disjuntos y usar Parseval y Cauchy da (4), pues $\|F'\|_2\le2\pi L\|F\|_2$.

Para $p,q$ fijos recuperar la rama $(r,x,y)$ mediante la diferencia no nula $h=(y-x)/p$. Como $|h|<L<(\min S)^2$ y $r\mid h$, se recupera $r$. El sitio $x$ lo fijan las etiquetas $p,q,r$ porque $pqr>n$. Queda determinado $y$. Para un valor de $\pi(y\bmod q)$ se fija la clase de $h$ módulo $q$, ya que $y\equiv a_q+ph\bmod q$. Hay a lo sumo $3L/q$ diferencias posibles y el peso condicional de $y$ no supera $3R/L$ al tener $L/r\ge2$ y $|X_p\cap X_r|-1\ge L/(3r)$.

Con una permutación por pareja, sumar $|\Delta_q(\pi(y\bmod q))|^2$ en todos los $q$ disponibles, sobre todas las ramas de $p$ y con ese peso condicional. Por (4) se obtiene a lo sumo

$$
 \frac{9R}{L^2}(Q^2+13L)L\bar f .
$$

Al sumar en $p$ y dividir por $V\asymp n/\log n$, usar $\sum_p L=O(n)$ y $R(Q^2+13L)/L^2\ll n^{.4975+2\cdot.369-2\cdot.631}=n^{-.0265}$. Resulta $O(n^{-.0265}(\log n)/U)$. Al multiplicar por $n^{.013}$ y aplicar Markov al cuadrado con umbral $U^{-2}$ la probabilidad de fallo es $O(n^{-.0135}U\log n)$. Esto prueba (3), pues el número de puntos de la clase es $L/q+O(1)$.

## 4. Un corte que depende del desperdicio

Bajo la sucesión del §1 que negaría (L), poner $w=W_0/n$, $B_0=1+w/\sigma$. Si $D_P/B_0\to\infty$ en probabilidad $\mu$, se conserva el contraste de §§2–3 con $E'=\{\min(D_P,D_T)\ge U\}$ para algún $U\to\infty$. Esto incluye $W_0=O(n/\log n)$, aun sin suponer $m\to1$.

En efecto, tomar $R_0\to\infty$ tan lento que $H=R_0B_0$ satisfaga $\mu(D_P<H)=o(1)$, y $U\le n^{.009}$ creciendo con $U=o(R_0)$ y $Uw=o(1)$. La fracción $\xi$ de $J_{PP}$ fuera de $E'$ es $O(Uw+n^{-.005})$. Donde $D_P<U$ usar $J_{PP}\le U G_P$. Donde $D_T<U$ usar $J_{PP}=G_P^2+G_P$, $G_T^2\le U G_T$ y $\mathbb E(g_P-g_T)^2\ll w+n^{-.005}$ por las cuentas de §1 para $P,T$. Aplicar (2) al defecto $1-d_{p,q}(a_q)$ para $E'$, cuya media bajo parejas es $\xi$. Como $\xi/(H\sigma)\ll U/R_0+n^{-.005}/\sigma=o(1)$, el defecto medio de las clases originales tiende a cero. La proporción trasladada queda en $O(1/U)$.

En el caso restante hay una subsucesión y $C$ fijo en la que $D_P\le C B_0$ recibe masa $\mu$ separada de cero. Necesariamente $B_0\to\infty$ allí porque $D_P\to\infty$ en probabilidad. En esa parte $D_S=1$ salvo masa $o(1)$, pues

$$
 \mu(D_P\le C B_0,\ D_S\ge2)\le C B_0\sum J_{SS}/V\ll B_0\sigma=o(1).
$$

Esta posibilidad de grados crecientes pero $o(\log n)$ escapa a la transferencia anterior.

**Límite del contraste.**

En los regímenes con contraste, la clase genuina de $q$ que acierta en $x$ no puede acertar en $y$. En efecto $pqr>n$. La progresión trasladada con $k=1$ sí pasa por $y$ y (3) le deja muy poca densidad del conjunto considerado. Una progresión genuina por $y$ con otro primo $q'\in P\setminus\{p,q\}$ solo tiene en común ese punto con la trasladada, pues $pqq'>n$. Así, incluso si ambas son largas, la cota pequeña de la trasladada permite una gran densidad en la genuina. Por simetría de $x,y$ el §2 exige esto último para casi todas las nuevas etiquetas en la alternativa alta. No se ha impedido la reposición ni se ha probado que el fallo de (L) obligue a $m\to1$. Cierro esta vía sin ahorro en la cota.

## 5. Control y base

La prueba de (4) y la inyección adaptan el trabajo de Codex en B-99. Se leyeron la prueba y su alcance. Las observaciones de B y D sobre Cauchy y los perfiles se contrastaron durante la sesión. Las tres huellas de las fuentes directas se conservan en `fuentes.sha256` de la copia de trabajo. Base `c1621ccf0ad643e8bd4fd43069f14e6a1e86197a`, versiones 179/16/370. Las fuentes permanecían idénticas en `f3bd24f376a167c43ddcf30b71b60054d5637a16`, versiones 179/16/371. En la copia inicial pasaron `git diff --check` y `python3 -B tools/check_public.py` con 3372 archivos, 550 módulos, 351 lemas y objetivos y 237 investigaciones. Esta nota externa a esa copia no tiene verificación en Lean.

El control `control.py`, SHA-256 `99a38becb1bb6ba65a18ad8783136968fa22364830690bfbbf061416258b512d`, recorre clases de primos pequeños en $n=19361$. Usa para $E$ tres grados al menos dos y comprueba la cuenta de parejas, la inyección, (4) y el traslado de los cuadrados para $k=1,2,-1$. El ejemplo respeta las desigualdades de productos necesarias para la inyección, fuera de las franjas asintóticas. Los dos centros dan 435 registros de rama y desplazamiento, 390 con origen en $E$ y 15 con algún punto de $E$ en la clase trasladada. En Python 3.12.14, `python3 -B control.py` dio `CONTROL_OK 2 435 390 15` y código cero. Añadir `--self-test` permite $y=x$ y da `VIOLATION diferencia repetida`, código 10. Ambas salidas coincidieron byte a byte con `-O`.
