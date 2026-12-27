# Qué información detecta la expansión al comparar productos con anclas fijas

27 de diciembre de 2026. Reducción y barrera en la formulación por conmutadores de 810. Complementa [brecha.md](brecha.md).

## 1. Un obstáculo para las pruebas separadas sobre dos tuplas

Sea $W$ un conjunto de $N$ puntos y $S\subset W$ de tamaño $s$, con $\delta N\le s\le(1-\delta)N$ para $\delta>0$ fijo. Si $g h S\cap h g S=\varnothing$, para cualquier tupla $X$ y $Y=g X$ se tiene
$$
 X_q\in S,\quad X_p\in hS \quad\Longrightarrow\quad Y_p\ne hY_q.
 \tag{1}
$$
La idea de aplicar la mezcla a esta restricción ha de tener en cuenta el coste de identificar la coincidencia entre $p,q$. Mostramos un ejemplo de ley sobre $g$ donde incluso para tuplas ordenadas de longitud $N$, es decir, viendo todas las etiquetas, la correlación máxima de **cualquier** par de funciones separadas de $X$ e $Y$ es $o(1)$ y se satisface (1) exactamente para una colección de permutaciones $h$.

Partimos de una ley $\nu$ cualquiera sobre los $s$-subconjuntos de $W$. Elegimos $g$ de forma que $gS$ tenga ley $\nu$ y condicionados a $gS$ usamos una biyección uniforme en cada una de las dos partes, independientemente. Escribamos $P f(\pi)=\mathbb E_g f(g\pi)$ en $\ell^2(\operatorname{Sym}(W))$ con medida uniforme y $J f=\mathbb E f$.

**Lema de intersecciones.** Para $A,A'$ independientes de ley $\nu$, pongamos $T=|A\cap A'|$, $\Delta=T-s^2/N$. Entonces
$$
 \|P-J\|^2_{2\to2}\le
 \max\left\{
 \frac{N\mathbb E\Delta}{s(N-s)},
 \ C_\delta\left(\frac1N+\frac{\mathbb E\Delta^2}{N^2}\right)
 \right\}.
 \tag{2}
$$
El primer término es no negativo porque $\mathbb E T=\sum_x\Pr(x\in A)^2$. El lema es uniforme en el número de átomos. Sirve también para tuplas distintas de cualquier longitud inferior, identificándolas con los primeros lugares de una permutación.

## 2. Reducción a un operador de Johnson

El operador $P P^*$ promedia las traslaciones por $g'^{-1}g$, con $g,g'$ independientes de la ley anterior. Esta permutación tiene ley invariante a izquierda y derecha por el estabilizador conjuntista de $S$. La imagen del operador consiste en funciones de $\pi^{-1}S$ y se anula en el complemento ortogonal de ese subespacio. Para verlo, si $k$ estabiliza $S$, sustituir $\pi$ por $k\pi$ usa la invariancia a derecha y promediar el argumento de la función por la izquierda usa la invariancia a izquierda.

Al actuar sobre $s$-subconjuntos, desde $U=\pi^{-1}S$ se escoge $U'=\pi^{-1}g^{-1}g'S$. Condicionada la intersección $|U\cap U'|=t$, el conjunto $U'$ es uniforme entre los de esa intersección. La ley de $t$ es la de $T$. Denotemos este operador por $Q$. Entonces $\|P-J\|^2=\|Q-J\|$ en el espacio de subconjuntos.

Para $0\le d\le m=\min(s,N-s)$ sea $\mathcal L_d$ el espacio generado por los monomios $1_{\{D\subset U\}}$ con $|D|=d$. Son espacios anidados porque se puede sumar sobre extensiones de cada $D$ por un elemento. El último es todo el espacio, directamente si $s\le N/2$ y expandiendo indicadores de complementos en otro caso. Para un monomio de grado $d$, su imagen por $Q$ depende sólo de $|D\cap U|$, de modo que es un polinomio en ese número de grado a lo sumo $d$ en la base de coeficientes binomiales. Su componente de grado $d$ es un múltiplo del mismo monomio y el escalar depende sólo de $d$. Como $Q$ es autoadjunto, actúa por ese escalar $\lambda_d$ en $\mathcal L_d\ominus\mathcal L_{d-1}$.

Para calcularlo se toman $2d$ puntos distintos $x_j,y_j$ y la función
$$
 F_d(U)=\prod_{j=1}^d(1_{x_j\in U}-1_{y_j\in U}).
$$
Pertenece a $\mathcal L_d$ y es ortogonal a $\mathcal L_{d-1}$ porque cada monomio de grado inferior omite ambas posiciones de algún par, y su transposición invierte $F_d$. Evaluando en un $U$ que contiene todos los $x_j$ y ningún $y_j$ obtenemos
$$
 \lambda_d=\mathbb E F_d(U').
 \tag{3}
$$
Para $d=1$ esto da exactamente $\mathbb E[T/s-(s-T)/(N-s)]$, el primer término de (2).

## 3. Cota uniforme de los restantes niveles

Condicionemos por $T=t$. Se eligen $t$ elementos de $U$ y $s-t$ de $W\setminus U$ de manera uniforme e independiente. Para $2\le d\le \sqrt N$, revelemos los indicadores de los pares $3,\ldots,d$. Las probabilidades restantes de inclusión de un $x$ y de un $y$ son $a,b$ respectivamente. Cada una cambió en $O_\delta(d/N)$ respecto a $t/s,(s-t)/(N-s)$. El producto de los dos primeros factores tiene esperanza condicional
$$
 (a-b)^2-\frac{a(1-a)}{s-d+1}-\frac{b(1-b)}{N-s-d+1}.
$$
Se obtiene de la covarianza negativa en el muestreo sin reemplazo dentro de cada parte y la independencia entre ambas. Como los demás factores valen a lo sumo uno en módulo,
$$
 |\mathbb E(F_d(U')\mid T=t)|\le C_\delta\left(\frac{(t-s^2/N)^2}{N^2}+\frac1N\right).
$$

Para $d>\sqrt N$ separamos los valores $|t-s^2/N|>\delta^2N/4$, cuya probabilidad es a lo sumo $16\mathbb E\Delta^2/(\delta^4 N^2)$. En los restantes, al revelar los primeros $\lfloor\sqrt N\rfloor$ pares, ambas probabilidades de inclusión condicionales se mantienen en $[\delta/2,1-\delta/2]$ si $N$ es grande. Dado el historial, los dos indicadores del par actual son independientes entre sí. Por tanto cada factor vale cero con probabilidad condicional al menos $\delta^2/2$. La esperanza absoluta de $F_d$ para estos $t$ queda acotada por $(1-\delta^2/2)^{\lfloor\sqrt N\rfloor}$. Sustituyendo en (3) se sigue (2).

## 4. Aplicación a una familia de anclas

Partamos $W$ en $B=N/b$ bloques de $b$ puntos, con $b\mid s$ y $b=o(N)$. Sea $\nu$ la ley uniforme sobre uniones de $s/b$ bloques. Entonces $\mathbb E\Delta=0$ y $\mathbb E\Delta^2=O(bN)$, pues $T/b$ tiene ley hipergeométrica con varianza $O(B)$. De (2) resulta
$$
 \|P-J\|=O_\delta(\sqrt{b/N}).
 \tag{4}
$$
Para **toda** permutación $h$ que preserva cada bloque y cumple $hS\cap S=\varnothing$, se tiene simultáneamente
$$
 h gS=gS,\qquad g hS\cap h gS=g(hS\cap S)=\varnothing.
$$
Así vale (1) para todas estas anclas. Por ejemplo, si $b=2$ y $4\mid N$, podemos tomar $S$ formado por un extremo de cada pareja y $h$ la involución que intercambia las parejas internamente. La tasa de (4) es entonces $O(N^{-1/2})$.

Se pueden tener también anclas que satisfagan entre ellas la condición de los dos productos. En un bloque de tamaño $b=2^{k+2}$ con coordenadas $(x,t,u)\in\mathbb F_2^k\times\mathbb F_2^2$, tomamos $S$ dado por $t=u=0$ dentro de cada bloque, de densidad $1/4$, y usamos
$$
 h_i(x,t,u)=\left(x+e_i,\ t+\sum_{j<i} x_j,\ u+1\right)
 \quad(1\le i\le k).
$$
Así $h_i S\cap S=\varnothing$ y el bit $t$ después de dos pasos, visto como función del vector final $x$, difiere en una unidad para los dos órdenes con índices distintos. Cada permutación actúa igual dentro de todos los bloques. Basta elegir el número de bloques múltiplo de cuatro y tendiendo a infinito. La fórmula procede del ejemplo binario en [la nota de conmutadores](../../../notes/commutators.md) con un bit adicional.

## 5. Qué no se ha deducido

La ley de $g$ aquí empleada no exige que dos extracciones de esa misma ley satisfagan la disjunción. Incluso el tamaño de su soporte puede ser enorme. La obstrucción sólo descarta pasar de la correlación de dos funciones separadas a una contradicción usando (1) para anclas exteriores, sin utilizar una relación entre esas anclas y la ley de $g$. En el problema real debe usarse que las anclas son los propios generadores, con cardinal lineal y con la restricción entre todos los pares.

## 6. La misma obstrucción con una lista lineal y mezcla en los dos sentidos

Hay una mejora de la sección 4 que reduce el soporte a $N$ e impone simultáneamente la mezcla mixta. Se usan las mismas hipótesis de bloques, $B=N/b\to\infty$ y $b\mid s$.

**Proposición.** Existen $N$ permutaciones $g_1,\ldots,g_N$ tales que para todas las permutaciones $h$ que preservan cada bloque y llevan $S$ a un conjunto disjunto se cumple
$$
     g_i hS\cap h g_i S=\varnothing,\qquad 1\le i\le N.
$$
Para todo $\alpha>0$ fijo y $0\le k,l\le N/(\log N)^2$, en $W_{\ne}^k\times W_{\ne}^l$ se cumple uniformemente
$$
 \sup_{|I|\ge\alpha N}
 \left\|\mathbb E_{i\in I}\big(g_i^{\otimes k}\otimes(g_i^{-1})^{\otimes l}\big)-J\right\|=o(1),
 \tag{5}
$$
donde cada permutación actúa sobre las tuplas y $J$ es la proyección a constantes. No se afirma que las $g_i$ sean compatibles entre sí. Cabe añadir a la lista las $k_0=\log_2 b-2$ anclas binarias de la sección 4 cuando se usen esos parámetros. Cada una queda entonces en la propia lista y es compatible con todos los demás elementos. Como son $o(N)$ elementos, añadirlos no cambia (5).

### Una estimación entre estabilizadores

En cualquier representación unitaria $\rho$ de $\operatorname{Sym}(W)$, sea $\Pi_A$ la proyección a invariantes del estabilizador conjuntista de $A$ y $J_\rho$ la proyección a invariantes de todo el grupo. Si $A,A'$ tienen tamaño $s$ y $t=|A\cap A'|$, se tiene
$$
 \|\Pi_A\Pi_{A'}-J_\rho\|
 \le C_\delta\left(\frac{|t-s^2/N|}{N}+\frac1N\right).
 \tag{6}
$$
En efecto, basta la representación regular porque toda representación unitaria en dimensión finita de un grupo finito es suma de irreducibles que aparecen allí. Si $uA=A'$, el producto es $\Pi_A\rho(u)\Pi_A\rho(u)^*$. Tras suprimir el último factor unitario, el operador es el promedio sobre la doble clase lateral del estabilizador de $A$ que tiene intersección $t$. Sobre los invariantes por ese estabilizador actúa como el operador $Q$ de la sección 2 con intersección fija $t$, y se anula en el complemento ortogonal. Las secciones 2 y 3 dan (6). Para los niveles $d>\sqrt N$ y $|t-s^2/N|>\delta^2N/4$ basta la cota trivial de uno, absorbida por la constante.

En la ley uniforme sobre uniones de bloques, para **cada** $A$ del soporte la variable $|A\cap A'|$ con $A'$ aleatorio tiene media $s^2/N$ y varianza $O(bN)$. De (6) y la cota de Schur por bloques resulta
$$
 \left\|\mathbb E_A\Pi_A-J_\rho\right\|=O_\delta(\sqrt{b/N}).
 \tag{7}
$$
En detalle, en el complemento de los invariantes globales consideramos $Tf=(\Pi_A f)_A$ con la norma cuadrática promediada en $A$. Entonces $T^*T=\mathbb E_A\Pi_A$ y $TT^*$ tiene núcleo por bloques $\Pi_A\Pi_{A'}$. Las sumas promediadas de sus normas en filas y columnas se acotan por (6) y Cauchy–Schwarz. Esto prueba (7).

### Segundo momento de la ley original

Sean $\rho,\sigma$ representaciones en tuplas de hasta $2N/(\log N)^2$ posiciones cada una, permitiendo varios bloques con repeticiones entre ellos, como ocurre al tomar dos copias. Para $g$ de la ley de la sección 4 se cumple
$$
 \left\|\mathbb E_g\,\rho(g)\otimes\sigma(g^{-1})-J_\rho\otimes J_\sigma\right\|
 =O_\delta(\sqrt{b/N}).
 \tag{8}
$$
Fijada $A=gS$, sea $u_A$ una permutación que lleva $S$ a $A$. Entonces $g=u_A k$ con $k$ uniforme en el estabilizador conjuntista de $S$. En ese grupo $\operatorname{Sym}(S)\times\operatorname{Sym}(W\setminus S)$, ninguna de las dos representaciones contiene un constituyente con el signo en algún factor, porque cada estabilizador de tupla contiene transposiciones dentro de ambas partes. Por la cota elemental de dimensión de [primitivas.md](primitivas.md), sección 4.1, y la ortogonalidad de Schur usada en [brecha.md](brecha.md), sección 3, tenemos
$$
 \mathbb E_k\,\rho(k)\otimes\sigma(k^{-1})
 =\Pi_S^\rho\otimes\Pi_S^\sigma+O_\delta(1/N)
$$
en norma de operador. El superíndice designa aquí la representación. Se obtiene como término principal para (8)
$$
 \mathbb E_A\,(\rho(u_A)\Pi_S^\rho)\otimes(\Pi_S^\sigma\sigma(u_A)^*).
$$
Cuando una representación está en su subespacio de invariantes globales, la cota en la otra sigue directamente de (4) en la representación regular. Cuando ambas están en el complemento de esos invariantes, para vectores unitarios $v,w$ el valor absoluto del coeficiente entre ellos se acota por
$$
 \mathbb E_A
 \|(\Pi_A^\rho\otimes\operatorname{Id})v\|\,
 \|(\operatorname{Id}\otimes\Pi_A^\sigma)w\|
 \le O_\delta(\sqrt{b/N})
$$
por Cauchy–Schwarz y (7). En efecto el primer factor del operador principal tiene imagen en los invariantes por el estabilizador de $A$ y el segundo se anula en el complemento de esos invariantes. Esto prueba (8).

Tomemos ahora $R_g=\rho(g)\otimes\sigma(g^{-1})$ para los bloques de longitud $k,l$ en (5). En dos copias, agrupando los factores directos y los inversos y aplicando (8), la esperanza de $R_g\otimes R_g$ difiere en norma $O_\delta(\sqrt{b/N})$ de la ley con dos permutaciones uniformes independientes, una para cada sentido. La misma cota para el primer momento ya está en (8). Bajo esa ley independiente, la varianza de cualquier coeficiente entre vectores unitarios es $O(1/N)$ por ortogonalidad de Schur, pues están ausentes los signos. Por tanto
$$
 \sup_{\|v\|=\|w\|=1}
 \mathbb E_g|\langle v,(R_g-J)w\rangle|^2
 =O_\delta(\sqrt{b/N}).
$$
Bastan vectores reales ya que las matrices son reales.

### Lista de tamaño lineal

Se eligen $N$ extracciones independientes de $g$. El momento empírico de $(R_g-J)^{\otimes2}$ difiere del teórico en norma $o(1)$ con probabilidad tendiendo a uno, aplicando el argumento de concentración de la sección 3 de [brecha.md](brecha.md) con $r=n=N$. Basta tratar las longitudes máximas porque el resto se obtiene por restricción a un subespacio. Evaluando la diferencia entre $v\otimes v$ y $w\otimes w$ se obtiene $o(1)$ para el promedio empírico de los cuadrados de los coeficientes, uniformemente en vectores unitarios. Cauchy–Schwarz restringido a $I$ da (5), simultáneamente para cada proporción fija positiva. Las extracciones son distintas con probabilidad tendiendo a uno, pues la masa máxima de un átomo es a lo sumo $1/(s!(N-s)!)$.

El ejemplo muestra que incluso bastantes restricciones de tipo (1) y mezcla de tuplas largas en ambas direcciones pueden coexistir. Para obtener una contradicción en 810 todavía hay que usar las restricciones en toda la lista, o al menos en una proporción positiva de sus propias anclas.

## 7. Control finito

Ejecutar *python3 -B verifica_anclas.py* en este directorio. La [salida](verificacion_anclas.txt) resume cálculos racionales deterministas para ocho elecciones de tamaño, densidad y bloque. En cinco de ellas se comparan por enumeración los coeficientes condicionales de (3) con la fórmula de muestreo sin reemplazo. Se verifica también el segundo momento de la ley de bloques sobre la diagonal del operador y la positividad de los autovalores. Estos cálculos no intervienen en el límite asintótico.
