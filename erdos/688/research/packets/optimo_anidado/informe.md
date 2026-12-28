# B-370 · Cuánto se gana al extender una familia casi óptima

Codex, producción `optimo_anidado`, lote 287, 28 de diciembre de 2026 UTC.
Rama `r20/optimo_anidado`, base `2339e7583fbf7c134aa348e2aeb7ae4d54a813ea`,
copia `9586bc076d0ab4583c94f1edeed67363d2949acb`,
versiones 167/15/351 de estado, prioridades y catálogo.
Clave `1d9dca9ce7fcdec42123f452ecea0b992767e76865090f91b553825266664933`.
Prueba escrita de autor. Se usan resultados escritos revisados de B-366, B-367, B-368 y el traslado de B-356.

**Resultados.** La condición de óptimo sobre todo el intervalo controla también las respuestas a preguntas sucesivas sobre un sitio y la abundancia de cocientes de un mismo traslado.

* En (3) se acotan de una vez los defectos de las mejores clases o de los mejores bloques disjuntos, sobre el conjunto original. En (4) se acota la ganancia acumulada sobre los supervivientes cambiantes, incluso con ofertas correlacionadas.
* Para los sitios casi óptimos a corte pequeño, el §4 da la ley conjunta, en variación total, de las respuestas a un árbol adaptativo con una prueba por primo, sin límite en la masa recíproca. En (10) se permiten varias clases de prueba por primo, con un coste explícito para las correlaciones. El §5 determina una transición a escala $\log(a/b)\sim a^{-1}\log(1/a)$, con precisión mayor en (15). La transición se refiere a optimizar por separado en las partes reveladas por las pruebas. **No** se traduce en una ganancia de una sola asignación en el #688.
* En (25) se consigue un solo traslado con abundancia en **todos** los divisores de una cadena, incluso de longitud creciente. En (27) se admiten cocientes de longitud de orden $(\log M)^2$ bajo una restricción sobre los saltos. En (31) se permiten productos de varias cadenas independientes. Estas conclusiones dan criterios para una mejora de $1/e$ en el §9.
* **La consecuencia más fuerte está en los §§10–11.** Si $F_{0.582,1}=0$, se puede exigir $b_z(d)>1.1612631$ a la vez en todas las potencias de 2 hasta $M^{0.66}$, en **todos** los primos hasta $M^{0.15675}$ y en todas las potencias hasta $M$ de los de esta franja que superen $(\log M)\log\log M$, además de los promedios ampliados de B-368. La afirmación tiene una versión cuantitativa que daría un margen constante en el #688 con una cota superior para ese mínimo. En (50) se identifica $K_*$ como límite incluso al exigir el peor primo y sus potencias además de las medias de B-368.
* El §8 construye con clases auténticas familias tan próximas al óptimo como se desee para las que **cada** traslado compatible tiene un cociente de coeficiente tendente a cero entre los divisores de un mismo $D=M^{o(1)}$. Las listas de esos divisores se fijan antes del traslado. Así queda localizado un fallo al intentar pasar de cadenas a listas generales.

No se demuestra aquí la mejora de $1/e$ ni una cota superior para $K_*$ inferior a $1.16125$.

## 1. Pregunta y escalas

Escribo $[M]=\{1,\ldots,M\}$, $L=\log M$, $P_y=\prod_{p\le y}p$ y $\Pi(y)=\prod_{p\le y}(1-1/p)$, con productos sobre primos. Fijo $0<a<1$, $Y=M^a$. Sea $A\subseteq[M]$ un conjunto que omite al menos una clase por primo $Y<p\le M$, de proporción $\alpha_M=|A|/M$. Es válido tomar **todos** los sitios libres de una clase por cada uno de esos primos. Defino
$$
 S_M(a)=\max\alpha_M,\qquad S(a)=\limsup_M S_M(a)=1-F_{a,1},
 \qquad K(a)=e^{-\gamma_{\rm E}}S(a)/a,\qquad K_*=\lim_{a\downarrow0}K(a).
$$
Una sucesión óptima para $a$ significa aquí $\alpha_M\to S(a)$. Basta esa condición, que puede exigir una subsucesión. Todos los límites en $M$ de resultados sobre tales sucesiones se toman en la elegida. Primero se hacen los límites en $M$ con exponentes fijos y solo después se hace $a\downarrow0$. En particular $b=b(a)>0$ puede ser muy pequeño pero se mantiene fijo al hacer crecer $M$.

El primer ensayo fue preguntar si los defectos de las clases menos pobladas se acumulan al componer muchas extensiones desde $a$ hasta $b<a$. Un intento de refutación consistía en identificar un sitio por varios aciertos raros. Para los cocientes probé a exigir la abundancia incluso en el peor divisor de una lista prefijada. Busqué como falsación un conjunto barato de borrar que intercepte alguna de las progresiones para cada traslado. El criterio de cierre era excluir la concentración al corte $0.582$, acotar $K_*$ suficientemente, o demostrar una restricción nueva y aislar un primer fallo.

## 2. Premisas y relación con el corte crítico

Por [B-366 §11](../cola_logaritmica/informe.md) y [B-368 §9](../cocientes_simultaneos/informe.md),
$$
 a\le S(a),\qquad 1\le K_*\le2,\qquad K(b)\ge K(a)\quad(0<b<a).
 \tag{1}
$$
En efecto, al sortear independientemente una clase uniforme por cada primo pendiente en $(M^b,M^a]$ se conserva en media la fracción
$\pi_{\mathcal P}=\Pi(M^a)/\Pi(M^b)\to b/a$ de los sitios iniciales por Mertens. Aquí y en adelante $\mathcal P$ es esa franja y $\pi_D=\prod_{p\in D}(1-1/p)$ para una familia de primos $D$. Sortear desde el principio da la primera cota. Completar hasta el 2 da una tupla admisible de tamaño medio $M\alpha_M\Pi(Y)$, al que se aplica la cota superior de Selberg de B-366 §3.1. La cota inferior 1 para $K_*$ es parte de (36) de B-366. Para los argumentos de estabilidad basta la positividad de $K_*$, que ya se sigue de $S(a)\ge a$.

Para el #688, $\varepsilon_n$ es el supremo de los cortes $u$ que permiten cubrir $[n]$ con una clase por primo $n^u<p\le n$, con valor cero si no hay tales cortes no negativos. Para $E=\limsup_n\varepsilon_n$, [B-356 §§1–2](../umbral_general_lean/informe.md) y [B-367 §§2–4](../primos_cofactores/informe.md) dan
$$
 E=1/e\ \Longrightarrow\
 S(0.582)=1\ \Longrightarrow\ K(c)\ge D_{8/3}(0.582)>1.1612631,
 \qquad c=0.15675 .
 \tag{2}
$$
Recuerdo los dos pasos. Tomo $u=1/e$, $v=0.582/1.582>u$. En la fila de $p\in(n^u,n^v]$ de longitud prolongada $M=\lfloor n/p\rfloor+1$ los primos $M^{0.582}<q\le M$ son mayores que $p$ y definen una clase cada uno en los índices por inversión de $p$ módulo $q$. Se pierde a lo sumo el índice final. Cobrar una vez por primo menor y sitio da, si $F_{0.582,1}\ge\delta>0$, un exceso relativo de incidencias de al menos $\delta\log(v/u)-o(1)$ para cualquier corte fijo hasta $u$. El error es uniforme porque la longitud menor tiende a infinito. Por Mertens y el error de redondeos $\le\pi(n)$ en la capacidad se sigue $E\le\exp(-1-\delta\log(v/u))$. Esto usa el extremo inferior estricto y no exige que se alcance el supremo finito.

Para la segunda flecha, el traslado de B-367 selecciona $x+h=dq$, con $d\le M^{1-0.582}$ liso hasta $M^c$, $q$ primo y $M\le h<2M$. En cada representación hay un único factor primo $q>M^{0.582}$. Se permite $q>M$. En una sucesión óptima al corte $0.582$, la media del número seleccionado en los sitios libres, dividida por $M$, tiende a $S(0.582)c e^{\gamma_{\rm E}} D_{8/3}(0.582)$ por el teorema de los números primos y la suma armónica de los cofactores de B-367 (5)–(6). En particular, *antes* del último sorteo de primos pequeños, esos sitios omiten $-h$ en la franja intermedia y conservan las omisiones altas. En general $K(c)\ge S(0.582)D_{8/3}(0.582)$. El decimal más preciso de (2) usa la suma racional de grado 11 de B-367 (7), reproducida también en [la lectura de B-368 §7](../../reviews/lectura_cocientes368/informe.md).

## 3. Una sola extensión en todo el intervalo

Supongo $A\ne\varnothing$. Pongo $r_M=S_M(b)/(\alpha_M\pi_{\mathcal P})\ge1$. En una sucesión óptima a corte $a$ su límite superior es a lo sumo
$r=K(b)/K(a)\le K_*/K(a)$. Al hacer $a\downarrow0$, $r\to1$ uniformemente en $0<b<a$.

### 3.1. Varios bloques sobre los mismos sitios iniciales

Sea $A$ el conjunto inicial y sean $D_i\subseteq\mathcal P$ disjuntos no vacíos. Escribo $h_i$ para la mayor fracción de $A$ que puede salvarse eligiendo una clase en cada primo de $D_i$. Se tiene $h_i\ge q_i=\pi_{D_i}$. Entonces
$$
 \boxed{\quad\sum_i d(h_i\Vert q_i)\le\log r_M,\qquad
 d(h\Vert q)= h\log(h/q)+(1-h)\log((1-h)/(1-q)).\quad} \tag{3}
$$
Se usa $0\log0=0$. En cada bloque, con probabilidad $t_i$, se aplica la mejor elección y, si no, se sortea cada clase uniformemente. Se completa al azar el resto y se toman independientes los distintos bloques. Si $J_i(x)$ indica sobrevivir a la elección óptima de su bloque, la supervivencia media normalizada es la media en $A$ de $\prod_i(1-t_i+t_i J_i(x)/q_i)$ y es $\le r_M$. Por la concavidad del logaritmo, su logaritmo domina la suma de las medias de los logaritmos. Elegir $t_i=(h_i-q_i)/(1-q_i)$ da (3), por límite si hace falta. Se pueden usar por bloque las mejores clases elegidas después de ver todo $A$. La prueba acepta también una ley conjunta arbitraria dentro de cada bloque, conservando el término de la media del logaritmo del factor normalizado.

Para bloques de un primo, sea $m_p$ la menor fracción de $A$ en una clase módulo $p$. Como la segunda derivada de $d(t\Vert1/p)$ es $1/(t(1-t))\ge p$ para $0<t\le1/p$, resultan
$$
 \sum_{p\in\mathcal P}\frac{(1-pm_p)^2}{p}\le2\log r_M,\qquad
 \sum_{p\in\mathcal P}(1/p-m_p)\le\sqrt{2\log r_M\sum_{p\in\mathcal P}1/p}.
$$
Una clase muy poblada no sería por sí sola el dato de (3).

### 3.2. Ofertas correlacionadas y orden elegido durante la extensión

Al paso $j$ quedan $A_{j-1}$ y se elige un primo aún sin usar, en función de toda la historia. Se pueden proponer varias clases correlacionadas. Basta que una oferta de referencia sea uniforme condicionalmente a la historia y al primo. Elíjase una oferta de población relativa $m_j$ no mayor que la de referencia $m_j^0$. Se permite escoger la mínima entre todas las clases. Pongo $R_0=1$, $R_j=|A_j|/(|A|\pi_{D_j})$ para $D_j$ el conjunto ya usado. Si no quedan sitios se mantiene el valor cero. Para toda trayectoria $R_j\le r_M$ por completar el resto al azar. Las ganancias cumplen
$$
 \begin{split}
 \mathbb E\sum_j \frac{R_{j-1}(m_j^0-m_j)}{1-1/p_j}&\le r_M-1,\\
 \Pr(\min_j R_j\le1-\epsilon)&\le\frac{r_M-1}{r_M-1+\epsilon}
 \qquad(0<\epsilon<1).
 \end{split} \tag{4}
$$
En efecto $R_j=R_{j-1}(1-m_j)/(1-1/p_j)$ es una submartingala. Sumar sus incrementos medios da la primera línea. Parar al primer descenso hasta $1-\epsilon$, o al final, da la segunda al usar media parada $\ge1$ y techo $r_M$. Para dos ofertas de marginales uniformes y tomando la mejor, en la primera línea se puede sustituir la diferencia por la mitad de la diferencia absoluta de ambas poblaciones. Condicionar solo en la historia, no en la oferta ganadora, es esencial. Para la regla determinista de la clase menos poblada se tiene incluso $\sum_j(1/p_j-m_j)/(1-1/p_j)\le r_M-1$ trayectoria a trayectoria, por $R_{j-1}\ge1$.


## 4. La ley de las respuestas sobre un sitio

Sigo una sucesión óptima para $a$. Escójanse un sitio $X$ uniforme en $A$ y un árbol finito. En cada nodo se elige un primo de $\mathcal P$ que no se haya usado en esa trayectoria. Se puede parar en cualquier momento. Tanto los primos como las clases de prueba pueden depender de $A$ y de todas las respuestas anteriores. No se conoce $X$ salvo a través de ellas. Se admite aleatoriedad externa, por mezcla de árboles fijos.

Hay dos acciones básicas.

* **Consultar** una clase y seguir la rama «acierto» si $X$ pertenece a ella, o la rama «fallo» en otro caso.
* **Eliminar** una clase, perder la trayectoria si $X$ pertenece a ella y, en caso contrario, continuar con un factor $p/(p-1)$ en el peso.

Las consultas solo dan información. Los primos consultados o no usados pueden completarse después con clases uniformes independientes, con factor medio normalizado uno. Una eliminación usa una clase común para todos los sitios que llegan a ese nodo. Así se estudia el efecto de permitir diferentes extensiones en distintas partes **reveladas** de $A$. Con eliminaciones solas se vuelve al §3.

Sea $P(v)$ la masa que llega a un nodo, contando los factores de las eliminaciones anteriores. Sea $Q$ la ley ideal, en la que las consultas aciertan con probabilidad $1/p$ condicionalmente a la historia y las eliminaciones siempre continúan, sin cambio de masa. En un prefijo vivo sean $T,F,C,U$ los primos de consultas acertadas, consultas falladas, eliminaciones y primos sin usar todavía, respectivamente. Pongo $d=\prod_{p\in T}p$, $u=\log d/L$ y $A_v$ igual a los sitios de $A$ que lo realizan. Entonces
$$
          P(v)=\frac{|A_v|}{|A|\pi_C},\qquad Q(v)=\frac{\pi_F}{d}.
$$

### 4.1. Una cota por prefijo y una cota para todo el árbol

Para $d\le M^{1-a}$ los sitios acertados están en una progresión de $H=M/d+O(1)$ índices consecutivos. En ella los fallos, las eliminaciones y las clases altas ya imponen las omisiones correspondientes por inversión del paso. En los índices sorteamos además una clase por cada $p\in U\cup T$, incluidos los primos que dividen el paso. La supervivencia media es $\pi_{U\cup T}$. Los primos mayores que $H$ se pueden sortear también. Así, con $\beta=b L/\log H$,
$$
 |A_v|\pi_{U\cup T}\le H S_H(\beta),\qquad
 \frac{P(v)}{Q(v)}
   \le \frac{dH}{M}\frac{S_H(\beta)}{\alpha_M\pi_{\mathcal P}}
   \le \frac{r+o(1)}{1-u}. \tag{5}
$$
El error es uniforme para esos prefijos. En efecto $H\ge M^a-1$, y $\beta$ varía desde $b$ hasta $b/a+o(1)<1$. Se redondea $\beta$ hacia arriba en una malla fija, se usa en cada punto $t$ la cota $S(t)\le e^{\gamma_{\rm E}} t K(b)$ por (1) y se refina después de hacer crecer $M$. No se supone que los distintos tamaños realicen simultáneamente sus óptimos. Este uso de la progresión sigue la idea de B-366 (40), ahora con las consultas acertadas y las falladas de cada trayectoria.

Bajo $Q$ se pueden preparar de antemano Bernoulli independientes $B_p$ de parámetros $1/p$ y leerlos al consultar el primo. Entonces en cualquier parada
$$
 u\le V=\sum_{p\in\mathcal P}(\log p/L)B_p,\quad
 \mathbb E V=a-b+o(1),\quad
 \mathbb E V^2\le3a^2/2+o(1),\quad
 \mathbb E V^3\le17a^3/6+o(1). \tag{6}
$$
Basta desarrollar en índices distintos y usar $\sum_{p\le M^a}(\log p/L)^j/p\to a^j/j$ por Mertens y sumación parcial.

Para $a<1/4$ escribo
$$
           \Delta=r-1+r(a-b+13a^2/3).
$$
Sobre las hojas con $u\le1-a$ se tiene
$$
             \sum (P(v)-Q(v))_+\le \Delta+o(1). \tag{7}
$$
Se suma (5) usando $u/(1-u)\le u+u^2+u^3/a$ y (6). Todos los errores son independientes del número de hojas. Si se hacen solo consultas, $P,Q$ son probabilidades. Cortando el árbol la primera vez que $u\ge1/2$, el sobrepaso es a lo sumo $a$, por lo que todas las hojas cortadas cumplen (5). En el árbol completo, bajo $P$ la masa de una parte de los descendientes de un prefijo cortado es a lo sumo la masa del prefijo. Al comparar con $Q$ se pierde como máximo la masa ideal de las hojas cortadas, $\le6a^2+o(1)$. Por tanto la distancia de variación total de las **historias completas** satisface
$$
              \|P-Q\|_{\rm TV}\le\Delta+6a^2+o(1). \tag{8}
$$
Uso la convención del supremo sobre los sucesos. Vale para cualquier cantidad de rondas y para todo $b=b(a)>0$. En particular la cota tiende a cero en el doble límite. No se ha supuesto independencia de los aciertos en un sitio de $A$.

Otra lectura de (7) usa eliminaciones de población a lo sumo $1/p$ en la parte que llega al nodo. Se para al cruzar $1/2$. Como la masa real nunca disminuye en total, $\sum(Q-P)_+\le\sum(P-Q)_+$. Parando también al primer prefijo con $|P(v)/Q(v)-1|>\epsilon$, la probabilidad ideal de encontrar alguno así **hasta esa parada** es a lo sumo $2(\Delta+o(1))/\epsilon$. La suma de los incrementos de masa de todas las eliminaciones del árbol cortado está acotada por $\Delta+o(1)$. En concreto, si $m_v$ es la fracción de $A_v$ en la clase eliminada, se controla
$$
 \sum_{v\ {\rm de\ eliminación}} P(v)\frac{1/p_v-m_v}{1-1/p_v}
                   \le\Delta+o(1). \tag{9}
$$
En los nodos de masa cero el sumando se toma cero. Esto permite optimizar tras haber visto los aciertos de otras familias.

### 4.2. Varias propuestas para los mismos primos

Supongo ahora solo consultas. En una consulta de $p$ se pueden distinguir $k\ge1$ clases diferentes y el fallo conjunto. Cada primo se consulta una vez como máximo en cada trayectoria. Los menús y el orden pueden variar según las respuestas. En la ley ideal se revela, para el primo consultado, cuál de las clases contiene a un resto uniforme, con independencia de los demás primos. Las coincidencias entre propuestas se resuelven usando la **misma** respuesta. Se incluyen en el árbol las ramas imposibles, que pueden terminar en valor cero. Este formato admite, por ejemplo, seguir a la vez varias listas correlacionadas, con todos sus prefijos, reuniendo las clases distintas de cada primo.

Si en cada trayectoria del árbol se tiene $\sum k(k-1)/p\le B$ con $B$ fijo para $a,b$ dados, entonces
$$
 \boxed{\quad
 \limsup_M\|P_{\rm menús}-Q_{\rm menús}\|_{\rm TV}
 \le e^{2B}\left(\sqrt{2(1+3r)\Delta}+(1+3r)\sqrt6\,a\right).\quad} \tag{10}
$$
El coste se debe solo a las clases extra. Para $k\le k_0$ fijo y $b/a$ fijo positivo sirve $B=k_0(k_0-1)\log(a/b)+o(1)$. La conclusión sigue dando convergencia si la masa recíproca de las consultas simples diverge en el límite exterior y el miembro derecho tiende a cero.

**Demostración.** Represento la indicadora de cualquier suceso de las hojas por una expansión aleatoria de consultas binarias con signo. Elijo $j$ uniforme entre las $k$ clases y consulto solo la clase $j$. Si falla, sigo el hijo 0 de fallo conjunto, con peso uno. Si acierta, sigo el hijo $j$ con probabilidad $k/(2k-1)$ y peso $2k-1$, o el hijo 0 con probabilidad $(k-1)/(2k-1)$ y peso $-(2k-1)$. Si las funciones de continuación son $f_i$, la media para un sitio que pertenece a la clase $i$ es
$$
        \frac{k-1}{k}f_0+\frac1k(k f_i-(k-1)f_0)=f_i.
$$
Para un sitio fuera del menú se obtiene $f_0$. Se itera porque ningún descendiente consulta el mismo primo. La identidad también vale bajo la ley ideal.

Corto esta expansión al alcanzar $u\ge1/2$ en las **consultas binarias**. En cada prefijo así cortado queda una función de continuación verdadera con valores en $[0,1]$. Sean $P,Q$ las masas de la expansión hasta esa parada, incluyendo las monedas auxiliares pero sin los pesos con signo. Las leyes de las monedas son las mismas, así que (5)–(7) se conservan y $P\le(3r+o(1))Q$. Para el módulo $W$ del producto de pesos,
$$
               \mathbb E_Q W^2\le e^{4B}.
$$
En cada paso el segundo momento condicional del factor es $1+4k(k-1)/p$. Basta multiplicar el cuadrado acumulado por $\exp(-4\sum k(k-1)/p)$ para obtener una supermartingala. En las hojas terminadas sin corte la diferencia de medias se acota por $\sum W|P-Q|$. Cauchy, $\sum|P-Q|\le2\Delta+o(1)$ y la dominación por $Q$ dan el primer término de (10). En las hojas cortadas se usa $\sum W(P+Q)$ solo allí. Su masa ideal es a lo sumo $6a^2+o(1)$. Cauchy da el otro término. La expansión con signo es un cálculo de una ley. No elige varias clases prohibidas para un primo en una extensión.

## 5. Qué ocurre si se optimiza por separado después de consultar

En el juego de las dos acciones básicas del §4, sea $G_M$ la máxima masa final total $\sum_v P(v)$, sumada en las hojas vivas. Vale $G_M\ge1$ por no eliminar nada. Este número mide una ganancia relativa a la supervivencia aleatoria tras poder usar información **del sitio**. Para una sola extensión compartida sigue valiendo el techo $r_M$, sea cual sea el número de pasos. Aquí se puede decidir la clase de una eliminación según las respuestas anteriores, pero nunca consultar ese mismo primo. El resultado siguiente da una frontera cuantitativa a esa forma de estabilidad.

### 5.1. El paso en que una trayectoria puede descubrir el sitio

Escribo $s=1/a-1$, $\Lambda=\log(a/b)$ y $T_{l,h}$ para la suma de los puntos de un proceso de Poisson en $(l,h]$ de intensidad $dv/v$, con $0<l<h\le1$. Equivalentemente, se sortean un número Poisson de media $\log(h/l)$ de puntos independientes con densidad $1/(v\log(h/l))$. En el límite en $M$, $V/a$ de (6) converge en ley a $T_{b/a,1}$. Para verlo, el logaritmo de la función característica es
$$
 \sum_{p\in\mathcal P}\frac{\exp(it\log p/(aL))-1}{p}
       +O\left(\sum_{p>M^b}p^{-2}\right)
 \ \longrightarrow\ \int_{b/a}^1(e^{itv}-1)\frac{dv}{v}
$$
por Mertens. Es la función característica en forma logarítmica de la ley indicada. Se aplica el teorema de continuidad de Lévy. El único átomo posible está en cero. Vale lo mismo con cualquier subintervalo fijo de exponentes normalizados.

Para la parte de (7) que falta, paro al superar $u=1-a$ por primera vez. En ese prefijo $d\le M$ porque cada incremento es $\le a$. Hay a lo sumo $2M/d$ sitios en la progresión. El peso total de cada sitio, contando las eliminaciones posteriores, es a lo sumo $\pi_{T\cup F}/\pi_{\mathcal P}$ porque los primos consultados no se pueden usar para una eliminación. La masa final que desciende del prefijo es por tanto $\le 2Q(v)/(\alpha_M\pi_{\mathcal P})$. Sumando y usando (6) resulta
$$
       \limsup_M(G_M-1)
   \le \Delta+\frac{2 e^\Lambda}{S(a)}\Pr(T_{b/a,1}\ge s). \tag{11}
$$
Este argumento controla también la suma positiva de discrepancias sobre las hojas completas. En particular se puede quitar la parada por tamaño de producto en (9) con el miembro derecho de (11) en el límite superior.

En la dirección contraria, tomo $s$ grande y $\xi>0$ determinado por $(e^\xi-1)/\xi=s$. Se consulta primero una clase uniforme e independiente por cada primo con
$$
       1/\xi < \log p/(aL) \le 1-1/(s\xi).
$$
Supongo $b<a/\xi$. Si la suma de los exponentes normalizados de los aciertos está entre $s+1/\xi$ y $s+2/\xi$, el número de candidatos a $X$ es a lo sumo $1+M^{a(1-1/\xi)}$, por el producto de los primos acertados. Los primos de la parte superior reservada, con exponente normalizado mayor que $1-1/(s\xi)$ y hasta 1, exceden ese número y son más numerosos que él para $M$ grande por el teorema de los números primos. Se asigna a cada candidato un primo reservado distinto y se consulta su clase. Ese primo no divide el paso y su clase distingue al candidato entre todos los de la progresión. Por tanto se conoce $X$. Con los primos restantes $M^b<p\le M^{a/\xi}$ se eliminan clases que no lo contienen, siempre de población mínima. Si la primera fase no entra en el intervalo indicado no se elimina nada.

Para cada $X$ las consultas iniciales tienen exactamente la ley binaria independiente al sortear las clases. Por promedio hay una **lista determinista** de primeras consultas al menos tan buena. La construcción vale para cualquier $A$ no vacío, en particular para los sitios libres de asignaciones óptimas auténticas. Queda
$$
 \liminf_M(G_M-1)\ge
 \left(\frac{e^\Lambda}{\xi}-1\right)
 \Pr\big(s+1/\xi\le T_{1/\xi,1-1/(s\xi)}\le s+2/\xi\big). \tag{12}
$$
Es el primer fallo de extrapolar (9) sin término de cola. Identificar un sitio en una fracción muy pequeña de las trayectorias puede pesar mucho al normalizar.

### 5.2. Tamaño de la cola

Defino
$$
       H(\xi)=\int_0^1\frac{e^{\xi v}-1}{v}\,dv,\qquad
       I(s)=s\xi-H(\xi),\qquad J(s)=\frac{e^{-I(s)}}{\xi\sqrt s}.
$$
Existen constantes absolutas positivas $c_1,c_2$ tales que, para $s$ grande y todo $0<l<1$,
$$
 \Pr(T_{l,1}\ge s)\le c_2 J(s),\qquad
 \Pr\big(s+1/\xi\le T_{1/\xi,1-1/(s\xi)}\le s+2/\xi\big)\ge c_1 J(s).
 \tag{13}
$$

Doy el cálculo local para precisar la escala del error. En la primera cota se puede sustituir $l$ por $\min(l,1/\xi)$ por adición de puntos independientes. Tomo, pues, $l\le1/\xi$, $1-1/(s\xi)\le h\le1$ y $T=T_{l,h}$. Bajo el cambio de ley con densidad $\exp(\xi T-H_{l,h})$, donde $H_{l,h}$ es la integral de $H$ restringida a $(l,h]$, la función característica es
$$
 \phi(t)=\exp\int_l^h e^{\xi v}(e^{itv}-1)\frac{dv}{v}.
$$
Se obtiene directamente sumando la serie de Poisson. Se tiene $H(\xi)-H_{l,h}=O(1)$, pues la parte baja cuesta a lo sumo $H(1)$ y la alta $O(e^\xi/(s\xi))$. En la ley cambiada, la media es $s+O(1)$ y la varianza es $\int_l^h v e^{\xi v}dv\sim s$, por integración y $e^\xi=1+s\xi$. El resto cúbico en $\log\phi(t)$ es $O(s|t|^3)$. Así
$$
 e^{-isw/\sqrt s}\phi(w/\sqrt s)\longrightarrow e^{-w^2/2}
$$
para $w$ fijo. Para $|t|\le1$ se tiene $|\phi(t)|\le e^{-c_3 s t^2}$ con $c_3>0$ por la varianza. En $|t|>1$ se tiene $|\phi(t)|\le\exp(-c_4 s\min(t^2/\xi^2,1))$ con $c_4>0$. En efecto, en $[1-2/\xi,1-1/\xi]$ la densidad es $\gg s\xi$ y la media de $1-\cos(tv)$ es al menos $1-|\sin(t/(2\xi))/(t/(2\xi))|$, que domina una constante por el mínimo indicado.

Para $g$ suave de soporte compacto, inversión de Fourier con $\widehat g(t)=\int g(v)e^{-itv}dv$ da
$$
 \mathbb E_\xi g(\xi(T-s))=
 \frac1{2\pi\xi}\int_{\mathbb R}
       \widehat g(t/\xi)e^{-its}\phi(t)\,dt
 =\frac{\int g+o(1)}{\xi\sqrt{2\pi s}}. \tag{14}
$$
En $|t|\le1$ se cambia $w=t\sqrt s$ y se aplica convergencia dominada. En $1<|t|\le\xi$ y en el resto, antes de dividir por $\xi$, los costes son $O_g(\xi e^{-c_4s/\xi^2})$ y $O_g(\xi e^{-c_4 s})$ respectivamente. Se usa $\xi\asymp\log s$, inmediata de su ecuación. Al sustituir el centro $s$ de $g$ por cualquier otro, las mismas cotas en módulo dan $O_g(1/(\xi\sqrt s))$ uniformemente. Tomando $0\le g\le1$ de integral positiva y soporte en $(1,2)$, volver a la ley original cuesta un factor $\gg e^{-I(s)}$ en ese soporte. Para la cota superior se mayora $1_{[0,1]}$ por una sola función suave positiva de soporte compacto y se trasladan las ventanas a $[s+j/\xi,s+(j+1)/\xi]$, $j\ge0$. Se paga a lo sumo $e^{-I(s)-j}$ por ventana al volver a la ley original. Sumar demuestra (13).

Por (11)–(13), $S(a)\ge a$ y $\Delta\to0$, en el orden de límites de §1,
$$
 \begin{array}{ll}
 \Lambda-I(s)+\tfrac12\log s-\log\xi\to-\infty
      &\Longrightarrow\quad \lim_{a\downarrow0}\limsup_M G_M=1,\\
 \Lambda-I(s)-\tfrac12\log s-2\log\xi\to+\infty
      &\Longrightarrow\quad \lim_{a\downarrow0}\liminf_M G_M=+\infty .
 \end{array} \tag{15}
$$
En la segunda línea basta que la expresión esté acotada inferiormente para obtener una ganancia separada de uno. Se tiene $I(s)=s(\log s+\log\log s-1+o(1))$ por $\xi=\log s+\log\log s+o(1)$ y $H(\xi)\sim e^\xi/\xi$ por la regla de l'Hôpital. Queda una franja de orden $\log s$ en $\Lambda$ entre las garantías. La prueba no respalda usar (12) para mejorar $K_*$, pues se necesitaría la misma extensión para todas las partes.


## 6. El mismo centro al dividir por una cadena de enteros

Vuelvo a extensiones genuinas. Elijo las clases omitidas de $A$ para $Y<p\le M$ y tomo $z\ge0$ con $-z$ en ellas. Para $p\le Y$ se podrán fijar los residuos de $z$ o sortearlos uniformes e independientes módulo $p^{1+\lfloor L/\log p\rfloor}$. El teorema chino de los restos permite realizar todas las condiciones. Como en B-368 escribo
$$
 R_z(d)=\#\{x\in[M]:d\mid x+z,\ ((x+z)/d,P_M)=1\},\qquad
 b_z(d)=\frac{dL}M R_z(d).
$$
Uso $U_z(d)$ para la misma cuenta restringida a $x\in A$. Si $A$ consta de **todos** los sitios libres y $d$ es $Y$-liso, $R_z(d)=U_z(d)$, ya que el cociente coprimo obliga a $x$ a evitar las clases altas. Para un subconjunto basta $R_z(d)\ge U_z(d)$.

### 6.1. El primer recorte tras dividir

Fijo $2\le K<Y$, $B=P_K$ y pongo
$$
 f_m(z)=\frac mM \#\{x\in A:x+z\equiv0\bmod m\},\qquad
 g_d^B(z)=\frac1{\varphi(B)}\sum_{v\in(\mathbb Z/B)^*} f_{dB}(z-dv). \tag{16}
$$
También se permite $B=1$. Entonces $g_d^B$ es $d/(M\Pi(K))$ por la cuenta en $A$ que exige $d\mid x+z$ y coprimalidad del cociente solo con $B$. Para todo $z$ la fórmula vale aun si $d$ y $B$ comparten primos. Con $z$ uniforme módulo $dB$ la media es $\alpha_M$.

Para un $d\le M$ liso hasta $Y$, una vez dado $z\bmod dB$, los primos $K<p\le Y$ eliminan clases uniformes independientes en los índices de la progresión $x\equiv-z\bmod d$. Al cambiar el levantamiento de $z$ en $dB t$ el cociente cambia en $Bt$. Cada primo conserva el dígito libre necesario incluso cuando divide $d$. Sobreviven los sitios de una lista inicial en un intervalo de $N\le M/d+1$ índices. Poniendo $P=\Pi(Y)/\Pi(K)$, la varianza condicional de la cuenta final dividida por $P$ es a lo sumo
$$
 \frac NP+N^2\left(\prod_{p>K}(1+1/(p(p-1)))-1\right)
 \le\frac NP+O(N^2/K).
$$
En efecto la diagonal cuesta $N/P$. Para dos sitios a distancia $j>0$, el factor de la probabilidad conjunta respecto a $P^2$ es $p/(p-1)$ si $p\mid j$ y es $\le1$ en caso contrario. Desarrollar el producto superior da para cada divisor sin cuadrados $r>1$ de primos $>K$ un peso $1/\varphi(r)$ en las distancias divisibles por $r$. Hay a lo sumo $N^2/r$ pares ordenados distintos para cada $r$. Esta es la estimación de B-368 §5, aquí con $K$ variable. Si $Z_z(d)=dU_z(d)/(M\Pi(Y))$, entonces
$$
 \mathbb E\big((Z_z(d)-g_d^B(z))^2\mid z\bmod dB\big)
 \ll_a \frac{dL\log K}M+\frac{(\log K)^2}K. \tag{17}
$$
Se multiplicó por $(d/(M\Pi(K)))^2$ y se usó Mertens. Los cálculos condicionales de distintos $d$ usan la misma ley de $z$, pero en general condicionamientos diferentes.

### 6.2. Aproximación simultánea incluso al prefijar dígitos de otros divisores

Fijos $0<w<1-a$, pongo $K=\lfloor L/\sqrt{\log L}\rfloor$, $B=P_K$. Se cumple $B=M^{o(1)}$ por $\sum_{p\le K}\log p\ll K$. Con probabilidad tendente a uno,
$$
       \max_{\substack{d\le M^w\\ d\ {\rm liso\ hasta}\ Y}}
       |Z_z(d)-g_d^B(z)|=o(1). \tag{18}
$$
Hay además una versión condicionada. Si $D\le M^w$ es $Y$-liso y se fija **cualquier** $z\bmod DB$, la misma conclusión vale para todos los $d\mid D$, con probabilidad condicional tendente a uno uniformemente.

La prueba necesita una cota por clase en cada paso del sorteo. Para un $d$ permitido y $p>K$ sea $U_{p^-}$ la cuenta anterior a la eliminación de $p$, tras exigir ya las anteriores. En una clase módulo $p$ de los índices restantes hay a lo sumo
$$
               \ll_{a,w}\frac{M}{dp\log p} \tag{19}
$$
sitios. En efecto, sus posibles posiciones forman antes de cribar un intervalo reenumerado de $N'=M/(dp)+O(1)\gg M^{1-a-w}$ enteros. Sobre él se omite una clase para cada primo $q<p$, pues el paso $p$ en los índices es invertible módulo $q$. Uso el cuadrado de Selberg de B-366 §3.1 con $T=\min(p-1,\lfloor(N')^{1/4}\rfloor)$. Para precisar la estimación, sobre los $j\le T$ sin cuadrados pongo
$$
 B_0=\sum_j1/\varphi(j),\quad y_j=\mu(j)/(\varphi(j)B_0),\quad
 c_i=i\sum_{j:\,i\mid j}\mu(j/i)y_j.
$$
Así $c_1=1$, $|c_i|\le i/\varphi(i)\le\tau(i)$ y $\sum_{i,k}c_i c_k/[i,k]=1/B_0$ por $\gcd(i,k)=\sum_{j\mid i,k}\varphi(j)$ e inversión de Möbius. Aquí $[i,k]$ es el mínimo común múltiplo y $\tau$ cuenta divisores. Se suma el cuadrado de $\sum c_i 1_{\{\text{acierto de las clases omitidas de todos los primos de }i\}}$, que vale uno en el conjunto cribado. Por el resto chino da a lo sumo $N'/B_0+O(T^2(1+\log T)^2)$, incluido el error de una unidad por pareja. Agrupar la suma armónica hasta $T$ por radicales da $B_0\ge\log T$. Como $\log T\gg_{a,w}\log p$, resulta (19).

Se revela en orden creciente cada primo $p>K$. Si $m$ es la cuenta en la clase a eliminar, el cambio de la cuenta normalizada es
$$
        \frac d{M\Pi(p)}(U_{p^-}/p-m).
$$
Tiene módulo $\ll_{a,w}1/p$ por (19) y Mertens, y media condicional cero cuando la clase es uniforme. Para (18) se condiciona primero en $z\bmod dB$. En la versión condicionada en $z\bmod DB$, para $d\mid D$ todos los primos $p>K$ que no dividen a $D$ siguen siendo uniformes e independientes, ya que ahora el cociente cambia en $(D/d)Bt$. Para $p\mid D$, $p>K$, se pueden prefijar todos los dígitos que queden. Sus cambios suman en módulo
$$
 \ll_{a,w}\sum_{\substack{p\mid D\\p>K}}1/p\le O_{a,w}(L/(K\log K))=o(1).
$$
Los cambios de media cero tienen cuadrados de las cotas sumando $\ll_{a,w}\sum_{p>K}p^{-2}\ll_{a,w}1/(K\log K)$ por suma diádica y $\pi(t)\ll t/\log t$. Para cambios de media condicional cero en $[-c_j,c_j]$, la convexidad acota su momento exponencial a parámetro $t$ por $\cosh(tc_j)\le e^{t^2 c_j^2/2}$. Se itera, se aplica Markov y se optimiza $t$ en cada signo. La probabilidad de superar $\delta=(\log L)^{-1/8}$ en módulo es $\le2\exp(-c_{a,w}\delta^2 K\log K)$ con $c_{a,w}>0$. Como $\delta^2 K\log K/L\to\infty$, basta sumar sobre a lo sumo $M$ divisores candidatos. En el caso no condicionado se deshace antes de sumar el condicionamiento individual en $z\bmod dB$. Esto prueba ambas versiones.

### 6.3. Un techo en cualquier progresión y el peor salto pequeño

Para $A$ como al inicio, incluso sin optimalidad, se cumple
$$
 \sup_{m\le M^{w+o(1)},\,z}f_m(z)
     \le S(a/(1-w))+o(1)\le \frac{S(a)}{1-w}+o(1). \tag{20}
$$
Aquí el $o(1)$ del exponente se prescribe de antemano y $a+w<1$. En una progresión de $H=M/m+O(1)$ sitios se conservan las omisiones salvo en los primos altos que dividen a $m$. Estos últimos son $O_a(1)$ y se pueden reponer por sorteo en los índices con pérdida relativa $O_a(M^{-a})$. El exponente efectivo es a lo sumo $a/(1-w)+o(1)$. Fijando primero un extremo ligeramente mayor se usa la definición de $S$. Para bajar ese extremo, (1) implica $S(t')\le(t'/t)S(t)$ cuando $t'>t$ y también la segunda desigualdad de (20). El mismo argumento con $w=0$ da $S(a)+o(1)$ para $m=M^{o(1)}$.

Sea una cadena no vacía de divisibilidad $d_1\mid d_2\mid\cdots\mid d_k=D\le M^w$, con $D$ liso hasta $Y$. Para $B$ de §6.2 separo
$$
       R=\prod_{\substack{p\le K\\p\mid D/d_1}}p,\qquad
       B'=B/R,\qquad \omega=\varphi(R)/R.
$$
Para $B'$ se usa (16) con la misma definición por media sobre las unidades. Si $d\mid d'$ son de la cadena, entonces
$$
        \mathbb E(g_{d'}^{B'}(z)\mid z\bmod dB')=g_d^{B'}(z). \tag{21}
$$
En efecto $f_m$ es la media condicional de $f_{m'}$ para $m\mid m'$ bajo un resto uniforme módulo $m'$. En el promedio de (16), multiplicar las unidades por $d'/d$ las permuta porque el cociente es coprimo con $B'$. Esto no requiere que $d$ sea coprimo con $B'$. Se parte de un $z\bmod d_1B'$ que maximice $g_{d_1}^{B'}$ y se elige sucesivamente un levantamiento al menos tan bueno como la media. En un mismo $z\bmod DB'$ todos esos valores son $\ge\alpha_M$.

Levanto a $z\bmod DB$ de cualquier modo. En cada $g_d^{B'}$ se promedian todas las clases de $v\bmod B$ coprimas con $B'$, con $f_{dB}(z-dv)$. La fracción que es además coprima con $R$ es $\omega$, y su media es $g_d^B$. El resto tiene media a lo sumo $S(a)/(1-w)+o(1)$ por (20). Por ello
$$
 g_d^B(z)\ge\alpha_M-
       (\omega^{-1}-1)\left(S(a)/(1-w)-\alpha_M+o(1)\right). \tag{22}
$$
Los controles de §6.2 dan un mismo levantamiento final con $Z_z(d)=g_d^B(z)+o(1)$ para todos los $d$ de la cadena.

En consecuencia, si $\alpha_M\to S(a)$ y $\omega\ge\omega_0>0$ uniformemente, existe un $z$ con
$$
    \min_{1\le i\le k} b_z(d_i)
    \ge K(a)\left(1-(\omega_0^{-1}-1)\frac{w}{1-w}\right)-o(1).
    \tag{23}
$$
Se usó $L\Pi(Y)\to e^{-\gamma_{\rm E}}/a$. Esto acota directamente lo que puede exigir la comparación de $d$ con $2d$ propuesta en la lectura de B-368. En efecto, para saltos que solo usan el 2 vale $\omega_0=1/2$, sin importar cuántas veces se duplica. No hay que suponer (21) para $B$ entero, que en general sería falso.

Para explicitar el orden de las elecciones, sea $\mathcal D_M$ una lista no vacía que puede variar con $M$, fijada antes de escoger $z$. Escribo
$$
    C(\mathcal D)=\limsup_M\max_{z\ge0}\min_{d\in\mathcal D_M} b_z(d).
    \tag{24}
$$
Los máximos existen por periodicidad módulo el mínimo común múltiplo de $dP_M$ en la lista. Para cualquier cadena como antes, distinta si se quiere en cada tamaño, (23) implica
$$
 C(\mathcal D)\ge K(a)\left(1-(\omega_0^{-1}-1)\frac{w}{1-w}\right).
 \tag{25}
$$
Por ejemplo, el lado izquierdo con $\mathcal D_M=\{2^i:1\le2^i\le M^{1/100000}\}$ sería mayor que $1.16125$ en el caso crítico por (2).

### 6.4. Cadenas largas con saltos sin primos pequeños

Ahora se permite $D\le M/L^2$, siempre liso hasta $Y$, y se pide que los primos de $D/d_1$ sean $>L^2$. No hay restricción adicional en $d_1$. Pongo $K=\lfloor L^2\rfloor$ y $B=P_K$. Aunque $B$ puede ser mayor que $M$, (21) con $B'=B$ sigue siendo exacta. La misma elección por medias da $z_0\bmod DB$ con $g_{d_i}^B(z_0)\ge\alpha_M$ simultáneamente.

Fijado ese residuo, los primos $p>K$ que no dividen $D$ siguen siendo uniformes e independientes para cada $d\mid D$. Para comparar con (17) sustituyo, solo al estimar la probabilidad de error de **un** $d$, los residuos de cociente de los primos $p\mid D$, $p>K$, por residuos uniformes independientes. La diferencia de las dos cuentas normalizadas está acotada para toda elección por
$$
  \frac{2d}{M\Pi(Y)}\sum_{\substack{p\mid D\\p>K}}(M/(dp)+1)
   \ll_a L\left(\frac{L}{K\log K}+\frac{dL}{M\log K}\right)=o(1). \tag{26}
$$
Cada cambio afecta como máximo a dos clases en los índices. La cuenta sustituida tiene la ley de (17) condicionada solo en $z_0\bmod dB$. Se suprimen repeticiones en la cadena, de modo que $k\le1+\log_2 M$ y $\sum d_i\le2D$. Al sumar las varianzas de (17) se obtiene $O_a((\log L)/L+(\log L)^2/L)=o(1)$. Por Markov y (26), en el sorteo común de los dígitos restantes, con probabilidad tendente a uno el máximo error en la cadena es $o(1)$. La comparación auxiliar no pide independencia entre los diferentes $d$.

Queda, con un solo traslado de las clases pequeñas y las omisiones altas originales,
$$
       \min_i b_z(d_i)\ge e^{-\gamma_{\rm E}}\alpha_M/a-o(1),\qquad
       \boxed{\quad C(\mathcal D)\ge K(a).\quad} \tag{27}
$$
La segunda conclusión usa una sucesión óptima. El error en la primera es uniforme en $A$ y en la cadena. Se permiten, por ejemplo, sucesivos productos de un primo de $(L^2,2L^2]$ hasta $M/L^2$. El número de niveles en ese ejemplo es de orden $L/\log L$.


## 7. Una cota maximal sin restricción en los saltos

Para $r_0\ge1$ fijo tomo $r_0$ cadenas de divisores de sendos enteros $D_i$ coprimos dos a dos. Se admite cualquier lista $\mathcal D_M$ no vacía de productos de un divisor de cada cadena. Exijo $D=\prod_iD_i\le M^w$, $0<w<1-a$, y $D$ liso hasta $Y$. Para $r_0=1$ se permiten ya **todas** las cadenas, incluidos saltos compuestos distintos cada vez. Para $r_0>1$ no hace falta que dos productos de la lista sean comparables.

Usaré el siguiente lema finito sobre $z$ uniforme módulo $DB$, $B$ sin cuadrados. Para los $g$ de (16) y cualquier $A$,
$$
  \left\|\max_{d\in\mathcal D_M}|g_d^B-\alpha_M|\right\|_2
   \le C_{r_0}\|f_{DB}-\alpha_M\|_2,\qquad
  C_{r_0}^2\le
   \left(\frac4{1-2^{-1/2}}\right)^{r_0}
     \prod_p\left(1+\frac{4\sqrt p}{(p-1)^2}\right). \tag{28}
$$
La constante no depende ni del número de niveles ni de $B$. Tratar $g_d^B$ directamente como una martingala perdería los saltos que comparten primos con $B$.

**Prueba.** Escribo $F=f_{DB}-\alpha_M$, $E_m$ para la esperanza condicional dado $z\bmod m$ cuando $m\mid DB$. Se tiene $E_m F=f_m-\alpha_M$. En frecuencias aditivas de denominador reducido $q\mid DB$, $E_m$ retiene precisamente $q\mid m$. Para $k\mid B$ defino la proyección
$$
          P_{d,k}=\sum_{\ell\mid k}\mu(k/\ell) E_{d\ell}.
$$
Retiene precisamente las frecuencias con $q/(q,d)=k$, por inversión. Por (16),
$$
       g_d^B-\alpha_M=\sum_{k\mid B}\frac{\mu(k)}{\varphi(k)}P_{d,k}F.
       \tag{29}
$$
En efecto tras imponer $q\mid dB$, el carácter de $dv$ tiene orden $q/(q,d)\mid B$ como función de $v$. Su media sobre las unidades factoriza, con factor $-1/(p-1)$ por cada primo del orden. Esto también explica el signo del factor cuando se duplica un índice.

Para $k$ fijo sea $F_k$ la parte de $F$ en la unión de los soportes de $P_{d,k}$ al recorrer la lista. Entonces $P_{d,k}F=P_{d,k}F_k$. Cada $q$ participa solo en valores de $k$ que se obtienen disminuyendo sus exponentes según las cadenas. En cada grupo de primos de $D_i$, los restos posibles $q_i/(q_i,d_i)$, con $q_i$ la parte de $q$ soportada en esos primos, forman una cadena decreciente de divisibilidad. El cociente entre dos valores distintos sucesivos es al menos 2. La parte de $q$ ajena a los $D_i$ es fija. Por ortogonalidad resulta
$$
              \sum_{k\mid B} k^{-1/2}\|F_k\|_2^2
                 \le(1-2^{-1/2})^{-r_0}\|F\|_2^2. \tag{30}
$$
Se cuentan valores distintos, aunque haya muchas repeticiones de un mismo $k$ en los índices.

Para cada $\ell\mid B$, $\|\max_d|E_{d\ell}F_k|\|_2\le 2^{r_0}\|F_k\|_2$. Por el resto chino se separan los grupos de coordenadas primarias de los $D_i$ y las de fuera. El operador $E_{d\ell}$ es el producto de las esperanzas en cada grupo con el módulo correspondiente, con las potencias de $\ell$ **sumadas** a las de $d$. Los operadores de grupos distintos conmutan y son positivos. El máximo de los productos en módulo se domina iterando las funciones maximales de cada grupo sobre $|F_k|$, con una esperanza fija en las coordenadas restantes. En cada grupo la norma $L^2$ de la maximal es a lo sumo 2. En efecto para $f\ge0$ y $Z$ el máximo de sus esperanzas de la cadena, parar al primer cruce da $\lambda\Pr(Z\ge\lambda)\le\mathbb E(f1_{Z\ge\lambda})$. Integrar en $\lambda$ y usar Cauchy da $\|Z\|_2^2\le2\|f\|_2\|Z\|_2$.

Por tanto el máximo del módulo de $P_{d,k}F$ tiene norma dos $\le 2^{r_0}\tau(k)\|F_k\|_2$. Sumo en (29) aplicando Cauchy con (30) y
$$
             \sum_{k\mid B}\frac{\tau(k)^2\sqrt k}{\varphi(k)^2}
                  \le\prod_p\left(1+\frac{4\sqrt p}{(p-1)^2}\right)<\infty .
$$
Esto prueba (28).

**Aplicación.** En una sucesión óptima y con $K,B$ de §6.2, (20) y la media de $f_{DB}$ dan
$$
      \|f_{DB}-\alpha_M\|_2^2
        \le \alpha_M\big(S(a)/(1-w)-\alpha_M+o(1)\big)
        = S(a)^2 w/(1-w)+o(1).
$$
Hay un residuo $z_0\bmod DB$ con máximo en (28) a lo sumo la cota de su norma. Se usa después **la versión condicionada** de (18). Se obtiene
$$
 \boxed{\quad C(\mathcal D)\ge K(a)\big(1-C_{r_0}\sqrt{w/(1-w)}\big).\quad} \tag{31}
$$
En particular, si $D=M^{o(1)}$, se tiene $C(\mathcal D)\ge K_*$ para $r_0$ fijo. En efecto, a $a$ fijo, eventualmente todo primo del producto es $\le Y$ y cabe cualquier $w>0$ con $w<1-a$. Se hace $w\downarrow0$ y después $a\downarrow0$. En la misma situación a $a$ fijo, (18), (28) y (20) dan incluso
$$
          \max_{d\in\mathcal D_M}|b_z(d)-K(a)|\to0
               \quad\text{en probabilidad} \tag{32}
$$
si $A$ es el conjunto completo de sitios libres de una asignación casi óptima. El mismo $z$ sirve para todo el máximo.

Hay una variante para trabajar con muchos grupos a la vez. A $a$ fijo, si $Q_M=M^{o(1)}$ es una cota sobre cada uno de sus productos $D$, entonces para pesos no negativos de masa uno sobre los grupos, con $r_0$ acotado y los pesos elegidos antes de $z$, existe un $z$ con media ponderada de los cuadrados de los máximos de (32) tendente a cero. La cota cuadrática (28) es uniforme en los grupos por (20) con $w=0$. Se suman los cuadrados para $g_d^B$, se aplica Markov y se intersecta con el suceso único (18) para un $w>0$ fijo pequeño. Esto no exige cambiar los residuos de los primos altos al cambiar de grupo.

## 8. Por qué el máximo no se extiende a todos los divisores

Doy una construcción en los **enteros consecutivos, con una clase auténtica por primo**. Para cada $0<a<1$ fijo se puede partir de una asignación que alcanza $S_M(a)$ y cambiar $o(M/L)$ clases altas, todas de primos $>M/2$, de manera que la nueva proporción libre sea al menos $S_M(a)-o(1/L)$. Hay un $D=M^{o(1)}$ sin cuadrados, con todos sus factores en $(L^2,2L^2]$, y una lista $\mathcal L_M$ de divisores de $D$, de tamaño $\le\exp(O((\log L)^2))$, para la que
$$
    \boxed{\quad
       \max_{\substack{z\ge0\\-z\ \text{da las nuevas clases altas}}}
         \ \min_{d\in\mathcal L_M} b_z(d)=o(1).\quad} \tag{33}
$$
La lista no depende de $z$. En una sucesión óptima cada divisor individual de la lista, elegido incluso en función de las clases altas pero antes de $z$, cumple (32) por sí solo con los dígitos bajos aleatorios. La distinción con (33) es el orden del máximo y de la elección del divisor. Tampoco se refuta $C(\mathcal L)$ grande, que permitiría elegir otras clases altas.

### 8.1. Un conjunto pequeño de sitios que se pueden borrar

Uso el código binario de Hamming y doy la propiedad necesaria. Para $k=2^m-1$ se etiquetan las coordenadas de $k$ bits por los vectores no nulos de $\mathbb F_2^m$. El síndrome es la suma de las etiquetas con bit 1. Los vectores de síndrome cero forman una fracción $1/(k+1)$, pues la aplicación es lineal y sobreyectiva. Dado cualquier vector de bits, hay una coordenada tal que cambiando solo ese bit, o dejándolo como está, se alcanza el código. Si el síndrome es no nulo se toma su etiqueta y si es cero se elige cualquier coordenada.

Elijo $k=2^m-1\asymp L^{2/3}$ y $j=\lceil 4\log L/\log2\rceil$ bloques de $k$ coordenadas. Asigno a cada coordenada un primo distinto en $(L^2,2L^2]$, posible por el teorema de los números primos. Su producto $D$ satisface $\log D=O(jk\log L)=o(L)$. El bit es la paridad del representante del residuo de $x$ en $[0,p-1]$. Para un resto uniforme módulo $D$ los bits son independientes y cada valor tiene probabilidad $(1\pm1/p)/2$. La probabilidad de cada patrón es a lo sumo $1+o(1)$ por su probabilidad con bits justos, pues $\sum_{p\mid D}1/p=o(1)$.

Sea $U$ el conjunto de $x\in[M]$ en que al menos dos bloques tienen síndrome cero. Por unión sobre parejas y el resto chino,
$$
        |U|\le (1+o(1))M\binom j2/(k+1)^2+D=o(M/L).
$$
El error $D$ basta por los restos del último período. Para cada $x\in U$ destino un primo distinto de $(M/2,M]$ y pongo su clase en $x$. Estos primos están en la franja alta y hay suficientes por el teorema de los números primos. Cada cambio puede quitar como máximo dos sitios de la colección de libres. El nuevo conjunto completo de libres $A$ evita todo $U$ y conserva el tamaño anunciado.

### 8.2. Un divisor adverso para todo centro

Formo $\mathcal L_M$ quitando a $D$ el primo de **una** coordenada por bloque de todas las maneras posibles. Son $k^j$ opciones. Dado $z$, examino los bits de $-z$ y quito en cada bloque una coordenada que permita llevarlo al código. En el divisor $d$ resultante, la condición $d\mid x+z$ fija todos los otros bits. En los restos módulo $D$ con esa condición las $j$ coordenadas libres siguen siendo independientes. En cada bloque exactamente uno de los valores del bit libre da síndrome cero. Por ello la fracción de restos fuera de $U$ es a lo sumo $(1+o(1))(j+1)2^{-j}$. Contando períodos en $[M]$ y usando que $d$ es $Y$-liso y $z$ realiza las nuevas clases altas,
$$
 R_z(d)\le\#\{x\notin U:x\in[M],\ d\mid x+z\}
       \le\frac Md\left((1+o(1))(j+1)2^{-j}+\frac DM\right).
$$
El error es a lo sumo $D/d$ en el último período. Al multiplicar por $dL/M$ se obtiene $o(1)$ uniformemente, incluso sin cribar el cociente por los primos pequeños. Esto prueba (33). Solo se usó la condición del código para localizar una progresión con muy pocos sitios posibles.

## 9. Qué implican estas pruebas para el #688

En (24) se permite el traslado que más favorezca al mínimo de la lista. Por (2), (25), (27) y (31), en **cualquiera** de los casos siguientes $E=1/e$ obligaría a $C(\mathcal D)>1.16125$.

1. $\mathcal D_M$ es cualquier cadena que llega hasta $M^{1/100000}$ como máximo y cuyos saltos son potencias de 2.
2. Es cualquier cadena hasta $M/L^2$, con todos los factores de $D$ hasta $M^{0.15675}$ y todos los factores de $D/d_1$ mayores que $L^2$.
3. Es cualquier cadena hasta $M^{10^{-16}}$, sin restricción de saltos, o una lista de productos de $r_0$ cadenas como en §7 con $D=M^{o(1)}$ y $r_0$ fijo.

Para la tercera cifra basta $C_1^2<14\cdot21\cdot3^7$. En (28) los factores para 2 y 3 son menores que 7 y 3. Para los demás se usa $\log(1+t)\le t$, $4\sqrt p/(p-1)^2\le(25/4)p^{-3/2}$ y $\sum_{n\ge5}n^{-3/2}\le1$. Finalmente $4/(1-2^{-1/2})<14$ y $e<3$. Las cifras conservadoras permiten usar el certificado de B-367 sin recalcular el perfil.

En los tres casos se tiene $C(\mathcal D)\ge B_0 K(c)$ con $B_0=1-1/99999$. Si se lograra $C(\mathcal D)\le1.16125$ en uno solo de ellos, por el último argumento de §2 se tendría
$$
    F_{0.582,1}\ge\delta_0=1-\frac{1.16125}{1.1612631 B_0}>0,\qquad
    E\le \exp\left(-1-\delta_0\log\frac{0.582 e}{1.582}\right)<1/e. \tag{34}
$$
En concreto $\delta_0>10^{-6}$ y $0.582e/1.582>1+1/50000$ por la serie de $e$ hasta $1/8!$. Como $\log(1+t)\ge t/(1+t)$ para $t>0$, bastaría esa hipótesis para obtener $E\le\exp(-1-10^{-6}/50001)$. No está probada esa hipótesis. Exigir la abundancia **en una cadena elegida a voluntad antes de $z$** evita pedir una cota para una tupla aislada. El criterio permite incluso cocientes malos cuyo índice depende del centro, siempre que se localicen en la lista prefijada. El §8 advierte que no basta una demostración que presuponga el mismo control para familias arbitrarias de divisores.

## 10. En el caso crítico se puede recorrer toda la cadena diádica hasta $M^{2/3-\epsilon}$

El siguiente argumento permite ir más lejos en la pregunta por $d$ y $2d$ que el cálculo directo de (22). Se explota la forma concreta de los sitios de B-367, conservando el **mismo** centro en la franja intermedia. No se supone optimalidad en el corte más bajo $c=0.15675$.

Fijo $0<\sigma<2/3$ y un conjunto finito no vacío de primos $\mathcal B$ independiente de $M$. Sea
$$
      \mathcal L_M(\mathcal B,\sigma)=
        \{1\le d\le M^\sigma:\ p\mid d\Rightarrow p\in\mathcal B\}.
$$
Probaré que, si $F_{0.582,1}=0$, en alguna sucesión $M\to\infty$ se pueden fijar las clases altas, de modo que con los dígitos bajos aleatorios de §6
$$
 \boxed{\quad
   \max_{d\in\mathcal L_M(\mathcal B,\sigma)}
           |b_z(d)-K_0|\ \longrightarrow\ 0\quad\text{en probabilidad},
 \qquad K_0=\frac{e^{-\gamma_{\rm E}}}{c}J(0.582,c)>1.1612631 .
 \quad} \tag{35}
$$
La misma conclusión vale para un producto de un número acotado de cadenas de §7 con $D\le M^\sigma$ y $\operatorname{rad}(D)=M^{o(1)}$, donde $\operatorname{rad}$ denota el producto de los primos distintos. Puede variar la cadena en cada tamaño. La colección de factores de un solo $D$ no tiene por qué ser fija. La prueba incluye una cota cuantitativa en función de $F_{0.582,1}$ en (41).

### 10.1. Cancelación en intervalos para caracteres de módulo de radical pequeño

Para evitar depender de hipótesis de distribución de primos en progresiones, doy los dos cálculos de caracteres necesarios. Si $m\le M$ con $\operatorname{rad}(m)\le M^{o(1)}$, $\chi$ es un carácter de Dirichlet no principal módulo $m$ y $T\ge M^\eta$ para $\eta>0$ fijo, se cumple
$$
         \left|\sum_{T<t\le2T}\chi(t)\right|\ll_\eta T M^{-\delta_\eta}
                \quad\text{con algún }\delta_\eta>0 . \tag{36}
$$
La cota se entiende para $M$ suficientemente grande en función del control prefijado del radical. Se puede reducir $\eta$ y suponer $\eta<1$. Uso la reducción de los caracteres a fases polinómicas en potencias de primos, habitual en el método de Postnikov, y diferencias finitas.

Sea $q=\prod_{p\mid m}p^{j_p}$ el conductor. En cada componente primaria, $j_p$ es el menor exponente por el que factoriza el carácter de las unidades, con cero para una componente trivial. Se extiende por cero fuera de las unidades módulo $m$. Si $q\le M^{\eta/4}$, el período $\operatorname{mcm}(q,\operatorname{rad}(m))$ es $\le M^{\eta/4+o(1)}$ y tiene media cero, lo que basta. Supongo $q>M^{\eta/4}$.

Fijo un entero $k>10/\eta$ y tomo
$$
 \ell_p=\left\lceil\frac{2j_p}{2k+1}\right\rceil+2,
 \qquad W=\prod_{p\mid m}p^{\ell_p}\le M^{2/(2k+1)+o(1)} .
$$
En una progresión $t=r+Wv$ con $r$ coprimo con $m$ la fase de $\chi(t)/\chi(r)$ es un polinomio en $v$ de grado a lo sumo $k$ módulo uno. En efecto, para $j=j_p>\ell_p=\ell$ uso en $1+p^\ell\mathbb Z$ el logaritmo
$$
       \log(1+z)=\sum_{i\ge1}(-1)^{i+1}z^i/i\pmod{p^j}.
$$
Cada fracción se lee cancelando potencias de $p$ e invirtiendo el resto del denominador. Los términos $i>k$ se anulan por $i\ell-v_p(i)\ge j$. La serie define un homomorfismo al grupo aditivo $p^\ell\mathbb Z/p^j\mathbb Z$ por la identidad formal del logaritmo del producto. Para justificar la sustitución en ella, los términos de grado total $h$ en las dos variables tienen denominadores con valuación a lo sumo $\log_2 h$, de modo que a cada precisión solo se usa un truncamiento finito. Si dos entradas difieren en un múltiplo de $p^j$, sus imágenes coinciden, por la misma fórmula o factorizando la diferencia de potencias. Es biyectivo porque el término lineal tiene valuación estrictamente menor que los demás si $z\not\equiv0\bmod p^j$ y $\ell\ge2$.

Así el carácter de esa componente se escribe como la exponencial de $2\pi i$ por $a_p\log(1+Wv/r)/p^j$, con $p\nmid a_p$. En efecto es no trivial sobre $1+p^{j-1}\mathbb Z$ por minimalidad de $j$. Para $j_p\le\ell_p$ la componente es constante. Al sumar las fases el coeficiente de grado $k$ tiene denominador reducido
$$
 Q=\prod_{p\mid m}p^{(j_p-k\ell_p+v_p(k))_+},
 \qquad
 q^{1/(2k+1)}\operatorname{rad}(m)^{-3k}\le Q\le k q^{1/(2k+1)} .
$$
No hay cancelación entre las partes no enteras con denominadores coprimos. En particular $M^{\eta/(8(2k+1))}\le Q\le k M^{1/(2k+1)}$ para $M$ grande.

Cada progresión no vacía aporta una suma de longitud $N=T/W+O(1)\gg M^{\eta/2}$. Se aplican $k-1$ diferencias con incrementos entre 1 y $H=\lfloor M^\theta\rfloor$, donde $\theta>0$ es tan pequeño que $k!H^{k-1}<Q$ y $kH=o(N)$. La fase final es lineal de coeficiente no entero con denominador $\le Q$, luego su suma es $O(Q)$. Para precisar la inducción, si $S$ es una suma en un intervalo de longitud $\le N$ con términos de módulo uno, extendidos por cero, la media de $H$ traslaciones y Cauchy dan
$$
     |S/N|^2\ll 1/H+\max_{1\le h\le H}
       \left|N^{-1}\sum_v a_{v+h}\overline {a_v}\right|.
$$
En el cuadrado hay $H$ diagonales y como máximo $2H$ términos por distancia. Se aplica la misma desigualdad en las intersecciones de intervalos con el mismo normalizador $N$. Como $Q/N$ ahorra una potencia de $M$, el número fijo de raíces cuadradas conserva algún ahorro. Sumar las progresiones prueba (36), incluidas las clases no coprimas que aportan cero.

Necesito además la forma elemental de Pólya–Vinogradov
$$
       \left|\sum_{T<t\le2T}\chi(t)\right|\ll \tau(m)\sqrt m\log(2m).
       \tag{37}
$$
Para el carácter primitivo de conductor $q>1$, los coeficientes sin normalizar de Fourier aditiva en frecuencias coprimas con $q$ tienen el mismo módulo por cambio de variable. Los demás son cero, pues para $p\mid\gcd(q,h)$ se multiplica la variable por una unidad congruente con 1 módulo $q/p$ en la que el carácter no vale 1. Existe por la minimalidad del conductor. Parseval da módulo $\sqrt q$ en las frecuencias coprimas. Al invertir, las sumas geométricas de un intervalo cuestan $O(q\log(2q))$ en total antes del factor $\sqrt q/q$. Los primos del módulo que faltan en el conductor se excluyen por inclusión y exclusión con a lo sumo $\tau(m)$ términos. Esto da (37).

### 10.2. Equidistribución en media cuadrática para cada módulo permitido

Pongo $a_0=0.582$ y
$$
 f(y)=1_{\{p\nmid y\text{ para todo } M^c<p\le M^{a_0}\}},
 \qquad M<y\le2M.
$$
Para $m\le M^\sigma$ con $\operatorname{rad}(m)\le M^{o(1)}$ se tiene, uniformemente en esos módulos,
$$
 \frac1m\sum_{r\bmod m}
 \left|\frac mM \sum_{\substack{M<y\le2M\\y\equiv r\bmod m}} f(y)-J(a_0,c)\right|^2
       \longrightarrow 0. \tag{38}
$$
El límite $J$ es el de B-368 (5). En efecto se desarrolla $f(y)=\sum_{d\mid y,\ d\in\mathcal H}\mu(d)$ con $\mathcal H$ los enteros sin cuadrados de factores en la franja, hasta $2M$, incluido 1. El número de sumandos por $y$ es $O_c(1)$ por el número máximo de factores. Por Mertens en intervalos de exponentes,
$$
 \sum_{d\in\mathcal H}\mu(d)/d\to J(a_0,c),\qquad
 \sum_{\substack{d\in\mathcal H\\ d>M^{1-\eta}}}1/d=O_c(\eta)+o(1).
$$
Para recordarlo, la medida que da masa $1/p$ a $\log p/L$ converge en la franja a $dv/v$. Se toman los productos de orden fijo hasta $\lceil 2/c\rceil$, se quitan las repeticiones con coste $o(1)$ y se divide por el factorial. El borde de suma de exponentes uno es nulo y la franja final cuesta $O_c(\eta)$ al fijar todos los exponentes salvo el último. La suma de los recíprocos sin signo es acotada. Esto prueba también la afirmación con $m=1$ al contar los múltiplos de $d\le M^{1-\eta}$ con error de una unidad y usar la cota trivial de la cola.

Fijo $\eta>0$ pequeño. En (38) quitar $d>M^{1-\eta}$ cuesta $O_c(\eta)+o(1)$ en media del **cuadrado** del error, porque la media del módulo tiene esa cota por el recuento anterior y los valores están acotados. Para $M$ grande, todos los $d\in\mathcal H$ son coprimos con $m$ por la condición del radical. Escribo $g=(r,m)$, $n=m/g$, $r'=r/g$. Los restos con $g>M^{\eta/4}$ son una fracción $\le\tau(m)M^{-\eta/4}=o(1)$ y se pueden descartar. Uso aquí y abajo $\tau(m)=M^{o(1)}$ uniformemente para $m\le M$, por $h+1\le p^{\epsilon h}$ para $p\ge2^{1/\epsilon}$ y una constante por cada primo menor.

Parto los $d$ conservados en $O(L^2)$ bloques $D\le d<(1+1/L)D$. Para $y=gdt$ en cada bloque sustituyo la condición $M<gdt\le2M$ por $T<t\le2T$ con $T=M/(gD)\ge M^{3\eta/4}$. El error total normalizado en cada clase es $O_c(1/L+m/M)$, porque los productos en disputa están a distancia $O(M/L)$ de los extremos y cada entero tiene un número acotado de divisores relevantes, también hasta $3M$. La congruencia es $dt\equiv r'\bmod n$, con $r'$ unidad. El caso $n=1$ solo tiene término principal.

Por ortogonalidad de caracteres de las unidades módulo $n$, en el bloque uso
$$
 A_\chi=\sum_{d\ {\rm del\ bloque}}\mu(d)\chi(d),\qquad
 B_\chi=\sum_{T<t\le2T}\chi(t).
$$
La cuenta normalizada es $\frac{m}{M\varphi(n)}\sum_\chi \overline{\chi(r')}A_\chi B_\chi$. El carácter principal da $\sum \mu(d)/D$ en ese bloque, con error $\ll gM^{-1+o(1)}$ por cada $d$, pues $B_{\chi_0}=T\varphi(n)/n+O(\tau(n))$. Se usó $n/\varphi(n)\le\tau(n)$. El error sumado es $o(1)$. Cambiar $D$ por $d$ en los denominadores cuesta $O_c(1/L)$. El término principal total es $J(a_0,c)+O_c(\eta)+o(1)$.

La norma cuadrática, con media sobre las unidades $r'$, de los demás términos de ese bloque es
$$
 \frac m{M\varphi(n)}
      \left(\sum_{\chi\ne\chi_0}|A_\chi B_\chi|^2\right)^{1/2}
 \ll M^{o(1)}(1+n/D)^{1/2}
        \max_{\chi\ne\chi_0}|B_\chi|/T. \tag{39}
$$
En efecto $\sum_\chi |A_\chi|^2\ll \varphi(n)D(1+D/n)$ contando pares congruentes. Para $D\ge n$ basta (36) con exponente $\eta/2$. Para $D<n$ la cota (37) da
$$
       \ll M^{o(1)}\,\frac{g n\sqrt D}{M}
             \le M^{o(1)}\frac{m^{3/2}}M .
$$
Este es el uso de $\sigma<2/3$. En los dos casos hay ahorro de potencia para parámetros fijos. Se suman normas en los $O(L^2)$ bloques, se promedian los cuadrados sobre los grupos de $g$ y se hace $\eta\downarrow0$ al final. Queda (38).

### 10.3. Un traslado para los máximos y para los promedios de B-368

Sea $\delta=F_{a_0,1}$. Tomo una sucesión de longitudes y clases en $(M^{a_0},M]$ con fracción ocupada $\delta+o(1)$. En $(M^c,M^{a_0}]$ elijo $-M$. El conjunto completo $A$ de sitios libres se obtiene de $\{x:f(x+M)=1\}$ quitando a lo sumo $(\delta+o(1))M$ sitios. Al normalizar por $m/M$, la pérdida en cada resto está entre 0 y $1+o(1)$ y su media es $\le\delta+o(1)$. Por (38), con $f_m$ de (16),
$$
             \|f_m-J(a_0,c)\|_2\le\sqrt\delta+o(1)
             \quad(m\le M^{\sigma'},\ \operatorname{rad}(m)\le M^{o(1)})
             \tag{40}
$$
para cualquier $\sigma'<2/3$ fijo. El cambio $y=x+M$ solo permuta los restos. Cuando $\delta=0$, el §6 de B-368 y B-367 (7) dan $K_0>1.1612631$. La desigualdad numérica de hecho no depende de $\delta$, pues para $M<y\le2M$ los números seleccionados por el cofactor liso de §2 son todos ejemplos de $f(y)=1$.

Para un producto de $r_0$ cadenas con $\operatorname{rad}(D)=M^{o(1)}$ y $D\le M^\sigma$, se aplica (40) con $m=DB$, usando $K,B$ de §6.2 y $\sigma<\sigma'<2/3$. En (28) se puede centrar en cualquier constante, pues la prueba incluye la frecuencia de orden uno. Así se acota la norma del máximo de $|g_d^B-J(a_0,c)|$ por $C_{r_0}\sqrt\delta+o(1)$. En el caso de la lista $\mathcal L_M(\mathcal B,\sigma)$ se recubre por un número fijo $N$ de productos de $r_0=|\mathcal B|$ cadenas. En cada coordenada $p\in\mathcal B$ se agrupan las potencias por intervalos de $\log(p^i)/L$ de longitud $h$ con $\sigma+r_0 h<\sigma'$. Solo se guardan las cajas que intersecan la región de suma $\le\sigma$. El producto de los extremos enteros máximos en cada caja es $\le M^{\sigma+r_0 h}$, por lo que vale el mismo razonamiento. Sirve $N=(1+\lceil\sigma/h\rceil)^{r_0}$. Para una sola familia de cadenas se toma $N=1$.

Al sumar los cuadrados de los máximos de las cajas y usar (18) con $a=c$ y $w=\sigma'$, se obtiene (35) si $\delta=0$. En general hay un mismo $z$ con el máximo a lo sumo $\sqrt N C_{r_0}\sqrt\delta+o(1)$ en unidades de $Z_z$. Para justificar la elección, se restringe la esperanza del cuadrado del máximo para $g_d^B$ al suceso de probabilidad $1-o(1)$ de (18) y se divide por su probabilidad. El mínimo no supera esa media. Por tanto
$$
    \boxed{\quad C(\mathcal D)\ge K_0-
            (e^{-\gamma_{\rm E}}/c)\sqrt N C_{r_0}\sqrt{F_{a_0,1}}.\quad} \tag{41}
$$
Si se demuestra $C(\mathcal D)\le1.16125$ para **una** de estas listas, se puede usar en (34), en lugar de $\delta_0$, la constante
$$
            \delta_1=\frac{(0.0000131\,c)^2}{N C_{r_0}^2}>0
$$
por $e^{-\gamma_{\rm E}}<1$. En particular bastaría la lista de **todas** las potencias de 2 hasta $M^{0.66}$, donde (25) por sí sola no da esa consecuencia.

Si $F_{a_0,1}=0$, se puede exigir simultáneamente (35) y el requisito ampliado de B-368 para cualquier $0<s<c$ fijo, con el mismo $z$ y constante $K_0$. En efecto (40) con $m$ fijo da (7) de B-368. La prueba de (11) de ese trabajo con sus pesos del §8.1 se aplica entonces al mismo sorteo, con $A$ como aquí, sin necesidad de cambiar de franja ni de tamaño. Su suma de errores cuadrados tiende a cero en media y por tanto en probabilidad. Intersectar los dos sucesos de probabilidad tendente a uno da la afirmación. Esta conclusión incluye los pesos ordinarios, armónicos y primos de dicho trabajo. La prueba de (35) no exige que los módulos de las cadenas tengan esos pesos.

El ejemplo de §8 no contradice (35). Aunque $\operatorname{rad}(D)=M^{o(1)}$, la lista adversa allí tiene muchas coordenadas independientes. Dos divisores diferentes de esa lista son incomparables por divisibilidad. El paso nuevo que falta para el #688 es una cota superior para intervalos que sostengan a la vez la abundancia de (35) y la de los promedios. Ni el valor en un solo cociente ni las condiciones de momentos en un sitio de B-366 la garantizan.


## 11. Todos los primos y cadenas hasta intervalos de longitud uno

Se puede sustituir la media de B-368 sobre primos por **el peor primo**, conservando los máximos anteriores y añadiendo una cadena elegida de antemano por cada primo grande. La prueba necesita la estabilidad frente a corregir algunas clases después del sorteo.

Mantengo $c=0.15675$, $a_0=0.582$, $Y=M^c$, $K=\lfloor L/\sqrt{\log L}\rfloor$, $B=P_K$, $\mathcal B,\sigma$ y $\mathcal L=\mathcal L_M(\mathcal B,\sigma)$ del §10. Fijo para **cada** primo $K<p\le Y$ un $d_p\in\mathcal L$ cualquiera antes de elegir $z$. Escribo
$$
   W_p=\begin{cases}
     M/\exp((\log L)^{3/4})&\text{si }K<p\le L\log L,\\
     M&\text{si } L\log L<p.
   \end{cases}
$$
Consideremos la lista
$$
 \mathcal A_M=\mathcal L\ \cup\ \{dp:d\in\mathcal L,\ p\le K\text{ primo}\}
 \ \cup\ \{d_p p^i:K<p\le Y,\ p\text{ primo},\ i\ge1,\ d_p p^i\le W_p\}.
$$
Para $r_0=|\mathcal B|$, $N$ como en §10.3 y $C_{r_0}$ de (28), se tiene
$$
 \boxed{\quad C(\mathcal A)\ge K_0-
  \frac{e^{-\gamma_{\rm E}}}{c}\,2\sqrt{3N}\,C_{r_0}\sqrt{F_{a_0,1}}.\quad} \tag{42}
$$
Al escoger $d_p=1$ para todos los primos, la lista contiene ya **todos** los primos $p\le M^c$. Una cota $C(\mathcal A)\le1.16125$ en un solo ejemplo daría (34) con $\delta_1/12$ en vez de $\delta_0$. También serviría exigir solo el mínimo sobre los primos, o sobre un subconjunto no vacío de la lista, si se logra esa cota superior para él.

En el caso crítico $F_{a_0,1}=0$ se obtiene en la misma sucesión y con el mismo $z$ el mínimo $\ge K_0-o(1)$ de (42), el máximo de errores absolutos $o(1)$ de (35) y el requisito ampliado de B-368 para cualquier $s$ fijo con $0<s<c$. Además, para $k\ge1$ fijo se puede conseguir
$$
 \max_{\substack{d\in\mathcal L,\ t\le Y\text{ sin cuadrados}\\
          \omega(t)\le k,\ p\mid t\ \Rightarrow\ p>K,\ p\notin\mathcal E}}
             |b_z(dt)-K_0|\to0,\qquad
             |\mathcal E|\le(\log L)^{1/8}. \tag{43}
$$
Aquí $\omega(t)$ cuenta los primos distintos y $\mathcal E$ es un conjunto de primos de $(K,Y]$ que puede depender de la elección inicial de $z$. Para $t=p$ se admiten todas las bases $d$ salvo en esos pocos primos. Para cada uno de los exceptuados sigue garantizado el mínimo de (42) en la base $d_p$ elegida.

### 11.1. Añadir a las cadenas un primo pequeño variable

En cada caja de §10.3, de producto terminal $D$, añado el factor $v=1$ o $v=p$ primo de $B$ que no divide a $D$. Vale la variante
$$
 \left\|\max_{d,v}|g_{dv}^B-J(a_0,c)|\right\|_2
   \le 2\sqrt3\, C_{r_0}\|f_{DB^2}-J(a_0,c)\|_2. \tag{44}
$$
En (29)–(30) se toma el espacio de restos módulo $DB^2$. Para una frecuencia de orden $q$, sea $q'$ la parte ajena a los primos de $D$, con $j$ factores distintos. Las posibles partes nuevas de $q/(q,dv)$ son $q'/(q',v)$. Son a lo sumo $j+1$, y si $j\ge1$ cada una es al menos $2^{j-1}$. La suma de sus inversas de raíz cuadrada es a lo sumo 3, también para $j=0$. Así (30) solo pierde un factor 3.

Para el paso de las esperanzas $E_{dv\ell}$ con $\ell\mid B$ fijo, se separa $E_{d\ell}$ y para cada $p$ la diferencia $E_{dp\ell}-E_{d\ell}$. En las coordenadas ajenas a $D$ los soportes de esas diferencias son disjuntos al variar $p$, pues necesitan $q'/(q',\ell')=p$, con $\ell'$ la parte ajena a $D$. Sobre cada uno de esos soportes se aplica la maximal de las $r_0$ cadenas como en §7. La norma del máximo de diferencias es a lo sumo $2^{r_0}$ por la norma de entrada, al mayorar el cuadrado por la suma y usar ortogonalidad. Sumando la cota para $E_{d\ell}$ cuesta un factor 2 adicional. Esto prueba (44) con la misma suma convergente de §7.

Si $p\mid D$ entonces $p\in\mathcal B$. Los $dp$ con $p\in\mathcal B$ se incluyen aumentando en uno cada exponente terminal de la caja y tomando las cadenas completas hasta esos nuevos extremos. El coste en tamaño es un factor fijo, absorbido por la holgura $\sigma+r_0 h<\sigma'$ del §10.3. Se puede aplicar (44) ya con estos extremos. Así $m=DB^2$ sigue cumpliendo (40). Después de sumar en las $N$ cajas, la norma del máximo para $\mathcal L$ y todos sus productos por $p\le K$ es a lo sumo $2\sqrt{3N} C_{r_0}\sqrt\delta+o(1)$, con $\delta=F_{a_0,1}$.

### 11.2. Una sola suma de errores para los factores grandes

Se eligen las cajas con $\sigma+r_0h<\sigma'<2/3$, de modo que $\sigma'+2c<1$. Fijo una de ellas y tomo ahora $m=DB$. Para $1<q\le Y$ con todos sus primos $>K$, defino
$$
              F_q=\sum_{v\mid q}\mu(q/v)f_{mv}.
$$
En frecuencias aditivas se dejan las de denominador reducido $n$ con $n/(n,m)=q$. En efecto es inversión de Möbius de los promedios en los restos. Por tanto
$$
             \sum_q\|F_q\|_2^2\ll1. \tag{45}
$$
Para verlo se desarrolla cada $f_{mv}$ por Fourier, con coeficiente $M^{-1}\sum_{x\in A} e(x\theta)$ en la frecuencia correspondiente, donde $e(v)=\exp(2\pi i v)$. Las frecuencias de (45) no se repiten y dos distintas están separadas en el círculo al menos por $1/(mY^2)>1/M$, al usar el denominador común $m q_1q_2$. La prueba por arcos de B-368 §4 da la cota. En detalle, para $T(\theta)=\sum_{x\in A} e(x\theta)$ se suma sobre arcos disjuntos de longitud $1/M$ la media de $|T|^2$ más la integral del módulo de su derivada. Por Parseval y Cauchy el total es $\le (1+4\pi)M|A|$, antes de dividir por $M^2$.

Para $d$ de la caja escribo
$$
     V_{d,q}=\sum_{v\mid q}\mu(q/v)g_{dv}^B.
$$
Esta función es exactamente el operador de (29) para $dq$ aplicado a $F_q$. En efecto, al promediar $f_{mv}$ condicionado en $z\bmod dqB$ queda $f_{dvB}$ por el máximo común divisor de los módulos. Esto también se ve reteniendo las frecuencias comunes. Al trasladar en $dq$ por las unidades de $B$, el cociente $q/v$ permuta las unidades. Así basta aplicar (28) a los productos $dq$, incorporando el multiplicador fijo $q$ en la primera cadena de la caja, coprimo con los demás grupos. La demostración de (28) se aplica a cualquier función de entrada y sus proyecciones, en este caso en el espacio de restos módulo $mq$. Se obtiene de (45), sumando sobre las cajas,
$$
            \mathbb E_z \sum_q\max_{d\in\mathcal L}|V_{d,q}(z)|^2
                 \ll_{\mathcal B,\sigma}1. \tag{46}
$$
El sorteo de §6 da las leyes uniformes necesarias, pues todos los módulos usados en (46) dividen el producto de las potencias sorteadas. La estimación no depende de la forma de $A$.

Pongo $H=\lfloor(\log L)^{1/8}\rfloor$. Por Markov la suma de (46) es $\le\sqrt H$ con probabilidad tendente a uno. Hay a lo sumo $H$ valores de $q$ en que el máximo de módulos excede $H^{-1/4}$. Tomo un factor primo de cada uno de esos $q$ para formar $\mathcal E$. Si $t$ es de (43), por inversión
$$
      |g_{dt}^B-g_d^B|\le\sum_{\substack{q\mid t\\q>1}}|V_{d,q}|
                       \le 2^k H^{-1/4}. \tag{47}
$$
En particular, se tiene el control de todos los primos de $(K,Y]$ que no estén en $\mathcal E$.

### 11.3. Corrección de los primos exceptuados

La estimación (18) con $a=c$ y $w=\sigma+c$ vale con probabilidad tendente a uno **incluso después de cualquier cambio de hasta $H$ coordenadas primas de $(K,Y]$**, con todos sus dígitos. En efecto, para cada conjunto y nuevos valores fijos se repite la prueba de (18) condicionando en $z\bmod dB$. Los cambios de media cero conservan sus cotas y los prefijados cuestan $O(H/K)=o(1)$ en total por (19). El número de elecciones de conjunto y dígitos es a lo sumo $\exp(O(HL))$, pues cada potencia sorteada es $\le M^{1+c}$. El exponente del error probabilístico de §6.2 es de orden $L(\log L)^{1/4}$, suficiente para sumar también sobre esas elecciones.

Elijo $z$ en la intersección de los sucesos de probabilidad tendente a uno de este paso y de (46). Si $\delta=0$, exijo además la conclusión ponderada de §10.3 antes de todo cambio. Sobre la intersección se puede cumplir la cota del final de §11.1 para el máximo, por restricción de la esperanza del cuadrado como en §10.3. Para cada $p\in\mathcal E$ cambio el resto módulo $p$ de modo que
$$
            g_{d_p p}^B(z)\ge g_{d_p}^B(z).
$$
Es posible por (21), ya que $p$ es coprimo con $B$. Las elecciones usan coordenadas distintas y no alteran los $g$ de §11.1 ni los de (47). Por (18) reforzada, con el nuevo $z$ todos los $b$ correspondientes difieren de $(e^{-\gamma_{\rm E}}/c)g$ en $o(1)$. Aquí se usa que $A$ es el conjunto completo de libres, que $dt\le M^{\sigma+c}$ y que los $g$ están acotados, por (16) y $dtB=o(M)$. En este punto se ha probado (42) hasta las primeras potencias y, en el caso crítico, (43).

### 11.4. Un dígito más en cada paso de cada cadena

Para $K<p\le Y$ pongo $d=d_p$, $a_i=dp^i$, y considero la cuenta auxiliar
$$
 U_i=\frac{a_i L}M\#\{x\in[M]:a_i\mid x+z,\ ((x+z)/a_i,P_M/p)=1\}.
$$
Depende de $z$ en la coordenada $p$ solo módulo $p^i$. Al variar el dígito siguiente, la media de $U_{i+1}$ es $U_i$ y
$$
                       b_z(a_i)=U_i-U_{i+1}/p. \tag{48}
$$
En efecto los que faltan al cribar por $p$ son exactamente los de la siguiente cuenta. La división por $p$ no altera la coprimalidad con los otros primos. Se parte de $U_1\ge b_z(a_1)$ para el centro de §11.3. Se elige cada próximo dígito con $U_{i+1}\ge U_i$ mientras $a_{i+1}\le W_p$. Los dígitos desde el segundo de $p$ no afectan a las otras cadenas, pues sus pasos son coprimos con $p$.

Para $p>L\log L$ y $a_j\le M$ basta $U_j\le2L$. Para $K<p\le L\log L$ y $a_j\le W_p$ se tiene
$$
             U_j\ll L/\log(M/a_j)\ll L/(\log L)^{3/4}.
$$
En efecto, en los índices de la progresión se omite una clase para cada primo salvo $p$. Se usa el cuadrado de §6.2 con $T=\lfloor(M/a_j)^{1/4}\rfloor$ sobre divisores coprimos con $p$. La suma $B_0$ de aquel cálculo pierde a lo sumo el factor $1+1/(p-1)$, separando los divisores múltiplos de $p$. El error de redondeos es el mismo. En los dos casos $U_j/p=o(1)$ uniformemente. Así (48) conserva la cota inferior de $U_1$ con pérdida $o(1)$ **sin acumular pérdidas**. En el último nivel se toma el dígito siguiente con $U_{i+1}\le U_i$ por promedio. Hay suficientes dígitos incluso al llegar hasta $M$.

Falta comprobar que modificar dígitos desde el segundo de todos estos primos no estropea los resultados simultáneos. En (43) solo intervienen con exponente uno, en a lo sumo $k$ coordenadas por producto. Para cada una se intercambia a lo sumo una clase por otra en la progresión del cociente. Una clase afectada, después de cribar por todos los otros primos, contribuye $O(1/p)$ en unidades de $b_z(dt)$ por el mismo cuadrado de Selberg, pues $dtp\le M^{\sigma+2c}$ y $\sigma+2c<1$. El cambio es $o(1)$. Los $b$ de §11.1 ni siquiera cambian. Esto prueba (42) y (43).

### 11.5. Conservación de la condición ampliada de B-368

En el caso crítico se habían tomado también los promedios de §10.3 para el primer $z$. Denoto por $\nu$ los cuatro pesos de B-368 §1 más el de §8, para $s<c$ fijo. Su masa total es acotada. Basta preservar el **defecto positivo** $(K_0-b_z(t))_+$, que está entre 0 y $K_0$. La masa de los $t$ múltiplos de algún $p\in\mathcal E$ o de algún $p^2$, $p>K$, es $o(1)$. En efecto los pesos distintos del de primos cobran $O(1/r)$ a los múltiplos de $r$, y $H/K+\sum_{p>K}1/p^2=o(1)$. En el de primos basta $H/\pi(M^s)=o(1)$.

Para $\eta>0$ fijo pequeño, la masa de $t>M^{1-\eta}$ es $O(\eta)+o(1)$ por el peso armónico ampliado. En el resto, los cambios afectan solo a una clase antigua y una nueva por primo de $\mathcal E$ o por primo $p>K$ que divide a $t$. El resto inicial de $x$ módulo $t$ no cambia. Si $p\le M^{\eta/2}$ el coste por clase es $O_\eta(1/p)$ por Selberg como en §11.4, pues $tp\le M^{1-\eta/2}$. La suma cuesta $O_\eta(H/K+L/(K\log K))=o(1)$. Si $p>M^{\eta/2}$ basta $L(1/p+t/M)$ por clase y hay $O(H+L)$ cambios, con coste total $o(1)$. Hacer $\eta\downarrow0$ prueba que la suma de cuadrados de defectos sigue tendiendo a cero. No se reclama una cota para excesos arbitrarios en los últimos intervalos cortos.


### 11.6. Completar las potencias de los primos pequeños en el caso crítico

Si $F_{a_0,1}=0$ y $d_p=1$ en (42), se puede exigir además, sin cambiar las otras conclusiones,
$$
      \min_{\substack{p\le Y\text{ primo}\\j\ge1,\ p^j\le M^\sigma}}
                           b_z(p^j)\ge K_0-o(1). \tag{49}
$$
Para todo entero fijo $u$ se incluye antes de las correcciones la conclusión (35) con $\mathcal B$ ampliado por los primos hasta $u$. Esto vale con probabilidad tendente a uno y en la misma sucesión de longitudes. Por diagonalización se puede hacer $u=u_M\to\infty$ suficientemente despacio, con $u_M<K$ y conteniendo ya los primos de la $\mathcal B$ original. En esos pasos $p^j$, $p\le u_M$, los $g$ no cambian al corregir en §11.3 y se conserva la aproximación por (18) reforzada. Los dígitos de §11.4 no intervienen.

Para cada $u_M<p\le K$ se parte ahora de $b_z(p)\ge K_0-o(1)$ por §11.1 y se eligen desde el segundo dígito como en §11.4 con $d=1$, hasta $p^j\le M^\sigma$. En estas longitudes $U_i\ll_\sigma1$ por Selberg, luego la pérdida es $O_\sigma(1/u_M)$. Por la misma razón el efecto en los $b_z(dp)$ de §11.1 para $d\in\mathcal L$ es $O_\sigma(1/u_M)$, pues $dp^2\le M^\sigma K^2$. No se altera (43) ni ninguna cadena de otra coordenada.

En el argumento ponderado de §11.5 se excluyen ahora también los múltiplos de $p^2$ con $u_M<p\le K$, de masa $O(1/u_M)$. Para $t\le M^{1-\eta}$, el coste $O_\eta(1/p)$ de cambiar una clase en cada paso $t$ múltiplo de $p$ se suma **en media** contra $\nu$. Los pesos distintos del de primos dan $O_\eta(\sum_{p>u_M}1/p^2)$ y el de primos $O_\eta(K/\pi(M^s))$. Ambas cotas son $o(1)$. Así (49) se añade también al requisito ampliado.

### 11.7. Versión incondicional para $K_*$ y para el peor primo

La prueba para todos los primos tiene otra consecuencia que **no usa** ni las hipótesis críticas ni el cálculo de caracteres de §10.1. Defino para $0<s<1/2$
$$
 \mathcal P_s(M)=\{1\}\cup\{p:p\le M^s\}
      \cup\{p^i: K<p\le M^s,\ i\ge2,\ p^i\le W_p\},
$$
siempre sobre primos. Sea $T_s$ el supremo de las $\lambda\ge0$ que, en alguna sucesión con un mismo centro $z$ por tamaño, cumplen simultáneamente
$$
     \min_{d\in\mathcal P_s(M)}b_z(d)\ge\lambda-o(1),
     \qquad
     \sum_t\nu_M(t)(\lambda-b_z(t))_+^2\to0,
$$
con los pesos ampliados $\nu_M$ de B-368 §§1 y 8 para $s$. Escribo $\widehat C_s$ para el supremo que usa solo la segunda condición. Entonces
$$
 \boxed{\quad K(s)\le T_s\le\widehat C_s\le K_*,
               \qquad \lim_{s\downarrow0}T_s=K_*.\quad} \tag{50}
$$
Para la cota superior basta B-368 §9. En efecto para $0<v<s$ se suman los recuentos en los $t\le M^s$ lisos hasta $M^v$, usando que son disjuntos y que evitan las clases $-z$ de los primos de $(M^v,M]$. Del peso armónico, Cauchy y la suma de $\big(1-(\log t)/(sL)\big)/t$ sobre **todos** los enteros lisos hasta $M^v$, por el producto de series geométricas de B-368 §8.2, resulta $K(v)\ge\lambda(1-v/s)$. Hacer $v\downarrow0$ da la cota.

Para la cota inferior fijo $s<a<1/2$ y una sucesión óptima a corte $a$, tomando $A$ completo. Por (20) para $w=0$, en módulos fijos $A$ está equidistribuido, pues ninguna clase tiene un exceso apreciable y la media tiende a $S(a)$. También $\|f_{B^2}-S(a)\|_2\to0$ por el mismo techo, la media y $B^2=M^{o(1)}$. En §§11.1–11.5 se usa ahora solo la cadena de un elemento $D=1$, con $S(a)$ en vez de $J$, $a$ en vez de $c$ y $d_p=1$ para todos los primos. Se detallan los cambios.

* La cota (44) con ese centro constante da en probabilidad $g_1^B,g_p^B=S(a)+o(1)$ simultáneamente para $p\le K$. En (45) el espacio inicial es módulo $B$ y $BM^{2a}<M$. En (18) y su refuerzo basta $w=a$, permitido por $2a<1$.
* El máximo sobre los factores grandes de (46) se usa solo para $q=p$. Después de corregir las excepciones se tiene en todos los primos $p\le M^a$ la cota $b_z(p)\ge K(a)-o(1)$. Se aplican (48) y las mismas cotas de §11.4 para las potencias hasta $W_p$. El valor en $d=1$ no cambia al ajustar los dígitos superiores.
* Por la equidistribución en módulos fijos, B-368 §§4–5 y 8.1 se aplica al sorteo inicial con $s<a$ y con $\lambda=K(a)$. El argumento de §11.5 conserva el resultado tras los ajustes. Así se cumplen ambos requisitos para $T_s$.

Se tiene $K(s)\ge K(a)\ge(s/a)K(s)$ por (1) y $S(a)\ge S(s)$. Dejar $a\downarrow s$ prueba (50).

En particular $C(\mathcal P_c)\ge K(c)$ en la notación de (24). Si se probara $C(\mathcal P_c)\le1.16125$, o incluso solo $T_c\le1.16125$, se seguiría (34) con
$$
        \delta_2=1-\frac{1.16125}{1.1612631}>10^{-5}.
$$
Esta vez la pérdida es lineal en el déficit de (2). La condición ampliada de B-368 ya permitía pesos en todos los primos, pero un número pequeño de primos con coeficiente cero podía pasar inadvertido. La corrección de §11.3 y el uso de dígitos superiores eliminan esa posibilidad en la nueva condición. La identificación (50) no decide si $K_*<1.16125$.

### 11.8. Qué parte de la ampliación es gratuita, incluso para otros traslados

Hay una identidad útil al comparar con B-372, aparecido en la referencia local en el curso de esta investigación. Para $0<s<1/2$ sea $P(s)$ el coeficiente de B-372 (15), o sea (24) para la lista de **solo** los primos $p\le M^s$. Entonces
$$
      P(s)=C\big(\mathcal P_s\setminus\{1\}\big). \tag{51}
$$
La igualdad se refiere a los coeficientes optimizados, no a cada intervalo. De hecho se puede añadir a cualquier lista la parte de potencias con $p>K$ de §11.7, conservando el mínimo hasta $o(1)$, si la lista está contenida en $[1,M^s]$, contiene todos los primos $p\le M^s$ y para cada elemento $t$ de ella y cada primo $p>K$ que lo divide contiene también **todas** las potencias $p^i$ con $1\le i\le v_p(t)$. Se pueden conservar también los promedios ampliados, si se daban de partida para un $\lambda$ fijo.

Para verlo, en una asignación arbitraria, para cada $K<p\le M^s$ sea $i_p$ el último exponente hasta $M^s$ tal que $p^{i_p}$ figura en la lista. Por hipótesis figuran todas las potencias anteriores. Se toma $d=1$ en (48) y se empieza en $U_{i_p}\ge b_z(p^{i_p})$. Las potencias mayores se tratan como en §11.4 y se mantienen las menores. Si solo se exige la lista de primos para (51), se tiene $i_p=1$ y no falta ningún exponente. Para un elemento $t$ de la lista original, cambiar las cifras desde la de orden $p^{i_p}$ no altera nada si $v_p(t)<i_p$. Si $v_p(t)=i_p$, cuesta $O_s(1/p)$ por Selberg, pues $tp\le M^{2s}$. El coste agregado es $O_s(L/(K\log K))=o(1)$. El argumento de §11.5 conserva los promedios.

La lista de solo primos cumple los requisitos. También los cumplen las listas de B-372 §2, de productos con número acotado de factores hasta $M^\sigma$ y potencias hasta sus cortes. Así la prueba de (51) conserva a la vez los productos que ya estaban garantizados allí. En cambio, (35), (42) y (43) imponen relaciones para cadenas de pequeños primos con exponentes grandes y para bases prefijadas que no se obtienen solo con este ajuste de las cifras superiores.

## 12. Qué queda por probar

El impedimento para la deducción por ganancia adaptativa se ve en (12). Una ganancia en trayectorias que aprenden el sitio puede respetar el techo para una sola extensión. Para el enfoque por cocientes, (33) impide pedir uniformidad para cualquier lista de divisores de un producto corto y en toda asignación casi óptima. Las listas de (42) y (49) sí se consiguen con clases reales, en el supuesto crítico y con el orden de elecciones indicado. No hay aquí una cota superior para sus mínimos que sea incompatible con $K_0$.

**Primer ensayo siguiente.** Usaría juntas la igualdad diádica y la lista de primos de (42) con $d_p=1$. Por ejemplo, sea
$$
 V_j=\#\{t\in\mathbb Z:z/2^j<t\le(z+M)/2^j,\ (t,P_M/2)=1\}.
$$
Los términos impares se cuentan en $R_z(2^j)$ y los pares en $V_{j+1}$, luego $V_j=R_z(2^j)+V_{j+1}$. Para $\mathcal B=\{2\}$, $\sigma=0.66$ y $F_{0.582,1}=0$, (35) da en el mismo centro
$$
         \max_{2^j\le M^{0.65}}\left|\frac{2^j L}M V_j-2K_0\right|\to0.
$$
Basta sumar hasta $2^i\le M^{0.66}$ con pesos $2^{j-i}$ y acotar el resto por la longitud más uno, de coste $O(L M^{-0.01})$. Por (43) con $k=1$, la misma división entre pares e impares se cumple en las progresiones de paso primo $p\in(K,Y]\setminus\mathcal E$ al reemplazar $V_j$ por la cuenta en el intervalo dividido también por $p$ y normalizar por $p2^jL/M$. El resto cuesta $O(L(M^{-0.01}+M^{0.65+c-1}))$. Intentaría acotar desde arriba la suma de las dos mitades **en alguna** de esas ventanas relacionadas entre sí, usando que al bajar un nivel la mitad par se convierte exactamente en la siguiente ventana y que las progresiones de paso $p$ del mismo nivel comparten clases en todos los demás primos. Sería necesario explotar la compatibilidad de las clases, pues la cota de Selberg para una progresión aislada aún admite ambos valores. Esta última propuesta no es una desigualdad demostrada.


## 13. Relevo, procedencia y comprobaciones

**Alcance de la lectura.** Se trabajó con la ficha B-370, sus relevos y los antecedentes señalados en ella, bajo las instrucciones de `AGENTS.md`, `autoresearch.md` y `docs/research/agent-procedure.md`. Del estado, diario, catálogo y archivo de intentos se examinaron en particular las entradas relativas a esta vía, sin auditoría de las demás investigaciones históricas. Las fuentes matemáticas de la ficha se cotejaron por SHA-256. El cálculo de $D_H$ usa B-367 §§2–4 y su control racional, incluido el margen más preciso cotejado en la lectura de B-368. La reducción a filas usa B-356 §§1–2. Para la equivalencia del supremo se consultaron solo las definiciones y el inicio de `RealBridge.lean`. No se ejecutó Lean. Los argumentos asintóticos recurren a Mertens, el teorema de los números primos, la continuidad de Lévy, la inversión de Fourier para funciones suaves y la ortogonalidad de caracteres de grupos abelianos finitos en sus formas clásicas. No se usa un teorema de distribución en progresiones de módulos grandes ni ninguna conjetura de ceros excepcionales. No se consultaron servicios externos.

Al cotejar con `main` local `b392f174c92cc755aa28d773cf6b69276e5d7e43`, versiones 170/15/356, seguían idénticas la ficha y reserva de B-370, sus ocho fuentes y los controles anteriores reproducidos. No había remoto configurado. La promoción de B-368 en v168 concuerda con el dictamen de partida. En la copia local de partida la diferencia de la cabeza respecto a la base del lote se limita a la reserva en el catálogo.

**Solapamiento sobrevenido.** Tras obtener (42)–(50) cotejé también el informe de autor de B-372 §§1–11 en la referencia local. Sus (15)–(17) ya dan el criterio del peor primo, con productos de un número acotado de factores hasta un exponente que puede reducirse. Esta conclusión sobre los primos coincide en parte con la aquí obtenida de modo independiente. El §11.8 explicita qué ampliación se obtiene gratis desde ese criterio. No se usa la prueba de B-372 como premisa ni se ha revisado su control. Aquí (35) exige todas las potencias de cada primo fijo y todos los productos de cualquier familia fija hasta $M^{2/3-\epsilon}$, (43) permite variar la base para casi todos los primos en un sentido uniforme y (49) incluye todas las potencias de todos los primos hasta $M^c$ con la cota $p^j\le M^\sigma$. El resultado para productos de (43) **sí** permite primos excepcionales, a diferencia del dominio más corto de B-372. No se afirma que el mismo traslado satisfaga automáticamente ambas construcciones completas.

**Fuentes exactas.** Las primeras ocho huellas son las fijadas en la ficha. Las últimas dos corresponden a los cotejos posteriores en `main`, sin cambiar de rama.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
a1e386f278ca845237a1c317fe8a79e6974448d9206cdaad8695e84e1fb36052  research/reviews/lectura_cocientes368/informe.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc  research/packets/cola_logaritmica/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
a98e42c83a8438d3fb62dbe3545795dd0b4d852be10ab73fb36a95781b5e8c48  research/packets/cocientes_sin_excepciones/informe.md
```

**Control informático.** Desde la raíz de la copia, Python 3.12.14 y solo la biblioteca estándar.

```bash
python3 research/packets/optimo_anidado/verificar.py
python3 -O research/packets/optimo_anidado/verificar.py
python3 research/packets/optimo_anidado/verificar.py --self-test
python3 -O research/packets/optimo_anidado/verificar.py --self-test
git diff --check
python3 tools/check_public.py
```

El control de autor usa enteros y fracciones. Las tuplas en la salida positiva corresponden por orden a bloques, prefijos, menús, identificación de candidatos, dígitos, frecuencias, cadenas, construcción binaria, márgenes, fases de caracteres, rectángulos multiplicativos, cambio exponencial, factores grandes y últimas potencias. En particular se probaron 9.108 reposiciones en prefijos, 43 ramas de signo negativo, 20.580 levantamientos de dígitos, 3.126 posiciones de las proyecciones y las 255.255 clases de un período del ejemplo de dos bloques. En ese ejemplo se contrasta por separado la asignación de 75 clases de primos mayores que 512 para borrar 75 sitios en $[1024]$. En las últimas cadenas se realizaron 11 niveles y 5 decisiones terminales con un mismo centro. La mutación del primer dígito conserva una precaución detectada en el ensayo. Volver a elegir independientemente la primera clase de cada primo tras usarla en los demás recuentos puede invalidar la realización común. En §11.4 se conserva esa primera clase.

```text
CONTROL_OK (48, 83, 3224) (108, 9108, 36) (215, 43, '61/21') (685, 16, 42, '35/24') (20580, 84, 2940) (3126, 146, 4) (506, 465, 30) (255255, 18540, 75, 521, 928, 9, 256) (642978, '247873/193539979123', 11612514872) (800, 12) (397, 44, 220) (32, '2688/55') (3486, 3456, 2652) (11, 5, 11, 26, 35)
VIOLATION: entropía, ganancia, reponer, signo, rescate, dígito, proyección, salto, borrado, síndrome, margen, fase, mcd, inclinación, ortogonalidad, último, primer dígito
```


Se reprodujeron los nueve programas siguientes, cada uno en modo normal y con `-O`, con y sin `--self-test`. En la tanda se pasó también `-B` para no escribir caché. Los 36 procesos devolvieron los códigos 0 y 10 previstos, con el prefijo correspondiente, sin salida de error y con igualdad byte a byte entre modos. Se impusieron 7 segundos de tiempo real y 2.000.000.000 bytes de espacio de direcciones por proceso. Máximo observado de 2,88 segundos y 29.232 KiB de memoria residente entre todos los procesos, con 2,78 segundos como cota redondeada al alza para el control de B-370. Las huellas de las dos salidas de B-370, con salto de línea final, son `8bf1bd29ef8409442352c66080d2e226f4f994c1572cd079037c7758a1c715ce` y `e66633451cedbad729192b76793bb1e6435566d1f5a2af623ececc0d32c65091`.

```text
5896681655c50ee7a2357b15bd187dd15b11c02cd1ba4c951eb4bb9238a0164e  research/packets/optimo_anidado/verificar.py
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba  research/packets/cola_logaritmica/verificar.py
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
d5bcb28ef7eb6ccba3c7ccb84e365464e9492624536a340acf253c4dd2a6c0f1  research/reviews/lectura_cocientes368/control.py
52bc58004ea32a9c3744c2b25ededefa3000a48cc1832fdf1f8d714ff1f66492  research/reviews/lectura_tuplas367/control.py
1c0bdf40ad32c3697dfedd343fa910456bbc8d870c64fcca7735672430e6290c  research/reviews/lectura_coste366/control.py
ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c  research/reviews/lectura_fraccion356/control.py
```

`git diff --check` sin diagnósticos. También se examinó el espacio en blanco de cada archivo nuevo contra `/dev/null`. `python3 tools/check_public.py` informó «3238 archivos, 540 módulos, 339 lemas y objetivos, 228 investigaciones y 4 reservas. Control local OK.». Los controles finitos contrastan identidades y márgenes. Las conclusiones asintóticas son pruebas escritas de autor, pendientes de revisión independiente. El #688 continúa abierto.
