# B-340 · Caminos con extremos comunes y clases determinadas por tres primos

**Resultado escrito, pendiente de revisión independiente.** El apéndice B de [lectura_septima](../../reviews/lectura_septima/informe.md) es correcto. Obtengo a la vez las dos propiedades que allí se garantizaban por separado y una condición adicional sobre los orígenes. Falta excluir las configuraciones que describo. No se mejora aquí la cota $1/e$ del #688.

* Si falla la séptima parte en cubos con margen $\eta>0$, hay más de $0.0024665 M$ ciclos disjuntos en incidencias, cada uno de **ocho primos distintos** con coeficientes de módulo $<M^{1/5-\eta/32}$. Proceden de grupos de $\lfloor M^{\eta/32}\rfloor$ caminos entre las mismas dos filas. Cualquier pareja de caminos del grupo da uno de estos ciclos antes de imponer la disjunción entre ciclos.
* En $(M^{0.583},M^{0.590}]$, una unión de tamaño $o(M)$ exige ciclos de cuatro u ocho primos distintos en los que **uno de cada dos saltos es el paso primo**, con signo. Los otros coeficientes tienen módulo $<M^{0.320}$. Se pueden prescribir también múltiplos cortos. En una sola selección de ciclos disjuntos se usan todas las incidencias salvo $o(M)$. Con cuatro selecciones se alcanzan casi todos los pares consecutivos en las filas.
* Con los datos de qué tres primos intervienen en cada salto unitario dirigido, bastan las clases de $O(M^{0.18})$ de ellos para reconstruir las clases de una familia de masa recíproca $\log(590/583)-o(1)$. Esta reconstrucción usa la información de todas las ternas, incluidas las que quedan fuera de los ciclos. Con clases independientes también hay reconstrucción y una cantidad lineal de ciclos, pero falla la cuota de incidencias.

## 1. Escala y punto de partida

Codex, producción matemática de `ciclos_cubos`, lote 231, 27 de diciembre de 2026 UTC. La pregunta inicial fue si $|U|\le (1/7-\eta)M$ fuerza una contradicción en los ciclos de hasta ocho saltos. Ensayé primero la repetición de primos dentro de los ciclos cortos, luego la compatibilidad de las posiciones en los ciclos distintos. El contraste adverso es una elección uniforme de clases y dos familias con índices disjuntos que no admiten una traslación compatible. Si no se lograba la contradicción, el criterio de parada era obtener una condición nueva de simultaneidad y localizar el primer paso que falla para la exclusión.

En $I=[1,M]\cap\mathbb Z$, $M$ entero, escribo
$$
 X_q=\{c_q+i q\in I:i\ge0\},\qquad 1\le c_q\le q,\quad i\in\mathbb Z .
$$
Hay un único $c_q$ por primo de la franja. Un sitio es un entero $x$, una incidencia es $(q,x)$ con $x\in X_q$. Llamo $U$ a la unión de las filas indicadas en cada aplicación, $D(x)$ al grado y $E=\sum |X_q|$. Para exponentes fijos $0<a<b\le1$ y $M^a<q\le M^b$ se tienen
$$
 \pi(z)\ll z/\log z,\qquad
 \sum_q1/q=s+o(1),\qquad E=(s+o(1))M,\qquad s=\log(b/a).       \tag{1}
$$
Cuando $a>1/2$, dos primos distintos se encuentran en a lo sumo un sitio, por $q q'>M$. Los errores de (1) son uniformes en las clases. En efecto el producto de los primos en $(u,2u]$ para $u$ natural divide $\binom{2u}u\le4^u$. Sumando en potencias de dos da $\sum_{p\le z}\log p\ll z$ y se separa en $\sqrt z$ para la cuenta de primos. En $\log(\lfloor z\rfloor!)$ los pisos de las primeras potencias cuestan $O(z)$ y las superiores $O(z\sum_{j\ge2}\log(j)/(j(j-1)))$. La comparación con la integral da $\sum_{p\le z}\log(p)/p=\log z+O(1)$, y por sumación parcial el error en los recíprocos es $O_a(1/\log M)$. Se añade $O(\pi(M))$ en $E$.

Como en [B-336 §§1 y 5](../umbral_filas/informe.md), $f_M(a)$ es el mínimo de la fracción de $I$ ocupada en la franja completa $M^a<q\le M$ y $f(a)=\liminf_M f_M(a)$. Para pasar a $M=2^{3j}$ se toma, en un tamaño arbitrario $L$, el último de esos $M$ con $M\le L/\log L$. Así $\log M\sim\log L$ y $M=o(L)$. En los bloques de $M$ consecutivos los primos que faltan en $(M^a,M]$ cuestan a lo sumo $\log(\log L/\log M)+o(1)=o(1)$ de fracción al completarlos. Las clases presentes se trasladan sin modificarlas entre bloques salvo el cambio de origen. Se pierde un resto $<M$, de donde $f_L(a)\ge f_M(a)-o(1)$ y se conserva el límite inferior. Así un fallo de $f(2/3)\ge1/7$ da la sucesión del §2. El [alcance revisado](../umbral_filas/alcance.md) precisa la implicación de esa cota, si se prueba, para $0.35999$.

Para apreciar la otra escala, supóngase $f(a)\ge d>0$, $a>1/(e-1)$. Elíjanse $1/e<u<v<a/(1+a)$. En el intervalo original $[1,n]$ se recorren los primos por orden decreciente. Para $n^u<p\le n^v$ la fila tiene $M=n/p+O(1)$ índices consecutivos, $M^a>n^v$ eventualmente y todos los primos de $(M^a,M]$ han intervenido ya. Cada uno ocupa en los índices una clase entera porque $p$ es invertible en ese módulo. Se pagan por tanto al menos $(d-o(1))M$ sitios ya ocupados, uniformemente por el límite inferior. Sumando con (1) se tiene $W/n\ge d\log(v/u)-o(1)$, donde $W=\sum_x(D_{\rm total}(x)-1)_+$ paga cada acierto salvo el primero. En el corte $c=\exp(-1-d\log(v/u)/2)$ la proporción de huecos es $1+\log c+W/n+o(1)>0$ eventualmente. Cualquier cobertura a corte mayor permitiría cubrir también a ese corte. Ello daría $\limsup\varepsilon_n\le c<1/e$. La banda de §4 cumple el requisito sobre $a$, ya con la suma de $1/j!$ hasta $j=8$. Minorizar su unión basta pues se incluye en la franja completa.

## 2. Reconstrucción del apéndice B

Supongo $M=N^3$ y unión de tamaño $\le (1/7-\eta)M$ en $N^2<q\le M$, con $0<\eta<1/7$ fijo y $M$ tendiendo a infinito. Conservo $q\le M^{4/5}$, de masa $s_0=\log(6/5)$. En el grafo bipartito de filas y sitios se puede opcionalmente separar cada fila en bloques de $K=\lceil5 M^{1/5}\rceil$ índices salvo el último. Quedan $B$ vértices del lado de las filas, $v$ del lado de los sitios y $e$ aristas. Al comenzar
$$
 B\le\pi(M^{4/5})\quad\text{o bien}\quad
 B\le\pi(M^{4/5})+E/K\le (s_0/5+o(1))M^{4/5}.
$$
Con $d=M^{1/5}/2$ el potencial $e-v-dB$ supera respectivamente $16\cdot0.00246M$ y $16\cdot0.00132M$ porque $s_0-1/7>0.03946$ y $0.9s_0-1/7>0.02112$. Borrar un sitio de grado menor que dos o una fila o bloque de grado menor que $d$ no baja el potencial. Si sigue positivo, tras los borrados queda un grafo no vacío. Sin ciclo simple de longitud $\le16$, los recorridos de ocho aristas sin retroceso inmediato desde una fila terminarían todos en bloques diferentes, pues una repetición daría tal ciclo. Hay al menos $d(d-1)^3$ recorridos, más que $B$ por $s_0/5<1/16$. Se retiran las aristas de un ciclo con coste a lo sumo 16 y se itera.

Cada ciclo tiene de tres a ocho filas o bloques, una pareja de etiquetas adyacentes determina su único sitio y no se reutiliza ninguna de esas parejas. En el caso de bloques, si cada una de las $r$ etiquetas se repitiese, con $k$ saltos valdría $2r\le k\le\binom r2$ y $r\le4$, imposible. El coeficiente de una etiqueta única no desaparece de la relación. El ejemplo con $N=101$ del lector es válido, con $K=80$ y seis bloques de cinco etiquetas. Cada salto se expresa como $x_i-x_{i-1}=h_i q_i$ con $0<|h_i|\le K-1<5M^{1/5}$ cuando se usan bloques, y los saltos suman cero, $\sum_{i=1}^k h_i q_i=0$. La repetición de 11003 impide deducir la distinción de etiquetas de la mera simplicidad en los bloques. No impide elegir otros ciclos.

## 3. Ocho primos distintos, con numerosos caminos simultáneos

### 3.1. Lema de grafos

Sea $G$ simple no vacío con $B$ vértices y grado mínimo $d\ge1$. Los vértices tienen etiquetas. Los vecinos de cada vértice llevan etiquetas distintas entre sí y ninguna arista une etiquetas iguales. Las aristas tienen marcas, distintas en cada estrella. Afirmo que, para entero $t\ge2$, si
$$
                    112t(B/d^4)^{1/3}<1,                              \tag{2}
$$
hay dos vértices de etiquetas distintas unidos por $t$ caminos de cuatro aristas tales que todas las marcas son distintas y las únicas repeticiones de etiqueta son las dos etiquetas de los extremos comunes.

**Prueba.** Sean $A$ la matriz de adyacencia, $D$ la diagonal de grados, $P=D^{-1/2}AD^{-1/2}$ y $W_j=\operatorname{tr}(P^j)$. Un recorrido cerrado de ocho pasos pesa el producto de sus entradas de $P$, con vértice inicial y sentido fijados en la suma. Las posiciones del ciclo se numeran módulo ocho. El peso total es $W_8\ge1$, pues $P$ tiene valor propio uno. Además $(P^2)_{vv}=\sum_{u\sim v}1/(D_{uu}D_{vv})\le1/d$, así que $W_2\le B/d$.

Para una matriz real simétrica $T$ y entero par positivo $l$, el término
$$
 \operatorname{tr}(T P^j T P^{l-j})
   =\sum_{a,b} ({T'}_{ab})^2\lambda_a^j\lambda_b^{l-j}
$$
se escribe en una base ortonormal de vectores propios de $P$, con entradas de $T$ en esa base denotadas por $T'$, y valores propios de $P$ denotados por $\lambda$. Para $0\le j\le l$ la expresión se acota superiormente por el valor en $j=0$. Basta tomar módulos y acotar la media geométrica ponderada por la aritmética entre los dos extremos, iguales tras sumar. Por el mismo argumento, entre $j=2$ y $j=l-2$ se acota por el valor en $2$ si $l\ge6$.

Tómese primero $l=8$ y súmese en los proyectores diagonales $T$ de las etiquetas. Resulta el peso de recorridos con igualdad de etiqueta en dos posiciones a distancia $j$. Para $j=1,7$ es cero. En $j=2$ dos vértices con esa igualdad unidos por dos pasos coinciden, por la condición en los vecinos. El peso es $\sum_v(P^2)_{vv}(P^6)_{vv}\le W_6/d$, que acota también las demás distancias. Para las marcas de arista, $T$ es la matriz $P$ restringida a una marca y se suma en ellas con $l=6$ y exponente $j-1$ para aristas a distancia $1\le j\le7$. Cada $T$ es un emparejamiento ponderado y $\sum T^2$ es diagonal de entradas $(P^2)_{vv}\le1/d$. La cota es de nuevo $W_6/d$. No se supone un máximo de aristas de una misma marca en todo el grafo.

Por unión sobre dos veces $\binom82$ parejas y Hölder en los valores propios,
$$
 \frac{\text{peso con alguna repetición}}{W_8}
 \le\frac{56W_6}{d W_8}\le
 \frac{56W_2^{1/3}}{d W_8^{1/3}}\le 56(B/d^4)^{1/3}.                \tag{3}
$$
Condicionando en los vértices opuestos, un recorrido es la ida y la vuelta por dos caminos independientes con igual ley proporcional a sus pesos, invirtiendo el segundo. Esto se sigue de la simetría y de $W_8=\sum_{u,v}(P^4)_{uv}^2$. Hay extremos para los que la probabilidad condicional de alguna repetición no supera (3). Tomo $2t$ recorridos de ida independientes con esos extremos. Por (2) el número esperado de parejas defectuosas es menor que $t$. En una realización así, elimino un miembro de cada pareja defectuosa todavía presente. Cualesquiera dos de los restantes forman un ciclo de ocho sin repetición, lo que prueba la afirmación.

### 3.2. Aplicación local y cuenta

Escribo
$$
 \delta=\eta/4,\quad \beta=4/5-\delta,\quad
 \gamma=1/5-\delta/8,\quad t=\lfloor M^{\delta/8}\rfloor.
$$
Conservo $M^{2/3}<q\le M^\beta$. En cada sitio emparejo arbitrariamente tantas incidencias como se pueda, sin reutilizarlas. Hay al menos $(E-|U|)/2$ parejas. Divido $I$ en ventanas de longitud $\lceil M^{\beta+\gamma}\rceil$ y, dentro de cada una, cada fila en bloques de $\lceil M^\gamma\rceil$ índices consecutivos, admitiendo restos. En cada ventana trazo una arista por pareja entre sus dos bloques, con marca el sitio y etiqueta de vértice el primo. Es un grafo del lema por la unicidad del encuentro entre dos primos y el emparejamiento. El número de vértices por ventana es $O(M^\beta)$, pues se cuentan a lo sumo $\pi(M^\beta)$ restos más el número de incidencias dividido por el tamaño de bloque. Las incidencias en ella son $O(M^{\beta+\gamma})$ por (1).

En cada ventana elimino vértices de grado menor que $d=M^{\gamma-\delta/100}$, y cuando es posible extraigo el grupo del lema, retirando sus $4t$ aristas. En todo grafo restante no vacío después de podar vale (2) para $M$ grande, pues
$$
 4(\gamma-\delta/100)-\beta=0.46\delta>3\delta/8 .
$$
La poda cuesta en total $O(M^{1-\delta/100})$ aristas, cargando una vez por vértice. Al emparejar los caminos de cada grupo se pierde a lo sumo $1/t$ de sus aristas. Un paso en un bloque es ahora un salto entre dos sitios distintos de su fila $q$, de diferencia $h q$ con $0<|h|<M^\gamma$, también en los dos bloques extremos. Cada ciclo usa ocho aristas del grafo y 16 incidencias originales. No se repite ninguna pareja no ordenada de primos vecinos entre los ciclos elegidos. El número de ciclos es al menos
$$
 \frac{M}{16}\left(\log\frac{\beta}{2/3}-\frac17+\eta-o(1)\right)
 >0.0024665 M .                                                     \tag{4}
$$
En efecto $-\log(1-5\delta/4)\le(5\delta/4)/(1-5\delta/4)<3\delta/2$, y $s_0-1/7>0.03946441$. La conclusión usa los dos extremos de cada camino y los índices efectivos de todos los bloques. Cada grupo da $t-1$ relaciones linealmente independientes en variables formales por primo al comparar un camino fijo con los restantes, por las etiquetas interiores exclusivas de cada camino. La independencia se afirma dentro del grupo.

## 4. Fijar uno de cada dos saltos

Cambio de franja para conservar un número suficiente de caminos incluso al imponer diferencias. En lo que sigue
$$
 a=0.583,\quad b=0.590,\quad M^a<q\le M^b,\quad
 s=\log(590/583),\quad t=\lfloor M^{0.010}\rfloor .
$$
Supongo $|U|=o(M)$ en esta franja a lo largo de una sucesión. Esto se tendría si $f(a)=0$ al restringir las clases de una sucesión de mínimos. Se fijan enteros $1\le d_q\le t$ arbitrarios por fila, incluso después de elegir todas las clases. El caso principal es $d_q=1$.

### 4.1. Un emparejamiento bueno en todas las filas que se conservan

Hay una subfamilia que pierde $o(M)$ incidencias, una partición de sus etiquetas en dos partes y, en cada sitio, un emparejamiento entre las partes que deja sin emparejar solo $o(|X_q|)$ incidencias **en cada fila** de la subfamilia, uniformemente.

En efecto, como en [B-330 §2.1](../vecinos_fijos/informe.md), tomo $T\to\infty$ con $\rho=(T+1)|U|/M\to0$. Retiro una fila si más de $\sqrt\rho |X_q|$ de sus sitios tienen grado actual $\le T$. Cada sitio solo puede justificar $T$ retiros, así que las incidencias perdidas suman como máximo $\sqrt\rho M$. Quedan filas en las que casi todos los sitios tienen grado $>T$.

Asigno a cada fila restante un lado al azar con probabilidades iguales e independencia. En cada sitio elijo un emparejamiento uniforme de tamaño máximo entre los dos lados, con sorteos independientes dados los lados. Para una fila fija $q$, condicionalmente a su lado, en un sitio de grado $m$ su probabilidad de quedar suelta es a lo sumo $m^{-1/2}$. Por simetría es la misma que sin condicionar, igual al número esperado de etiquetas sobrantes dividido por $m$. Este número se acota por $\sqrt m$ por el segundo momento de la suma de signos. En los distintos sitios de $X_q$ estos sucesos son independientes al fijar su lado, porque ninguna otra etiqueta interviene en dos sitios de la fila. Si $Z$ cuenta sus fallos en los sitios de grado $>T$, se tiene
$$
 \mathbb E e^Z\le \exp((e-1)|X_q|/\sqrt T).
$$
Por Markov y unión se pueden exigir a la vez $Z\le (2/\sqrt T+M^{-0.1})|X_q|$ en todas las filas, pues $\min |X_q|\ge M^{0.41}-1$. Con los sitios de grado menor esto da la afirmación.

### 4.2. Ternas dirigidas de clases reales

Llamo $Q$ a uno de los lados y $P$ al otro. En cada $q\in Q$ separo los índices por su resto módulo $d_q$ y emparejo consecutivos en cada lista empezando por el primero. También se puede empezar por el segundo. Quedan $\le 2d_q$ sueltos. Si ambos sitios $x,x+d_q q$ tienen compañero en $P$, anoto la terna dirigida
$$
                    p\ \xrightarrow{\ q\ }\ r,\qquad
             x\in X_p\cap X_q,\quad x+d_q q\in X_q\cap X_r.             \tag{5}
$$
Se tiene $p\ne r$. Para cada centro $q$ los pares $\{p,r\}$ son disjuntos en etiquetas por la unicidad de la intersección. Se retienen $(1/2-o(1))|X_q|$ ternas en cada $q$. En una selección con $Q$ como centros se utilizan todas las incidencias salvo $o(M)$, pues cada una de las emparejadas del lado $P$ acompaña a una del lado $Q$. Cada terna usa cuatro incidencias y hay $(s/4+o(1))M$ ternas. No se repiten ni las incidencias ni las parejas de primos enlazadas en un sitio.

### 4.3. De las ternas a ciclos de cuatro u ocho primos

Afirmo que, perdiendo solo $o(M)$ ternas de (5), se pueden distribuir en grupos de $t$ caminos con los mismos extremos $p,r$ en $P$. Dentro de cada grupo todos los caminos tienen **una** terna o todos tienen **dos** enlazadas en un bloque de una fila $s'\in P$ propia de ese camino. Pueden recorrerse en cualquiera de los dos sentidos. Los únicos primos repetidos entre caminos del grupo son los extremos. Todos los sitios del grupo son distintos. Los saltos en $P$, incluidos los cierres entre dos caminos, tienen coeficientes de módulo $<M^{0.320}$. La afirmación de extracción se aplica a cualquier lista disjunta como en §4.2, aunque tenga menos ternas.

**Prueba.** Divido el intervalo en ventanas de longitud $\lceil M^{0.910}\rceil$ y las filas de $P$ en bloques de $\lceil M^{0.320}\rceil$ índices dentro de la ventana, con sus restos. Pierdo las ternas que cruzan el borde de una ventana. En cada borde y cada $q$ son a lo sumo $O(t)$ pues sus primeros sitios están en los últimos $d_q$ índices antes del borde. El coste total es $O(M^{0.090+0.590+0.010})$. En una ventana hay $V=O(M^{0.590})$ bloques de $P$ por (1), como en §3.2, y en una fila dada hay a lo sumo $O(M^{0.910-a-0.320}+1)=O(M^{0.007})$ bloques.

Construyo un multigrafo no orientado de los bloques de $P$, guardando como datos de cada arista la terna original, su orientación y sus dos sitios. Un bloque no repite centro $q$ y no repite sitio en su extremo. Si entre dos bloques quedan $\ge t+2$ aristas, extraigo $t$ de ellas con sitios todos distintos. Para ello basta evitar el posible sitio común de las dos filas extremas, que quita a lo sumo dos aristas. Al acabar este paso la multiplicidad es $\le t+1$.

En el resto extraigo, mientras existan, grupos de $t$ caminos de dos aristas que cumplan lo exigido. Acoto las $e$ aristas sobrantes en la ventana. Desde un bloque medio, a una misma etiqueta extrema van $O(M^{0.007}t)$ aristas, contando todos sus bloques. Por consiguiente, sumando las parejas de aristas incidentes en cada bloque medio y restando las de extremos de igual etiqueta, quedan al menos
$$
                2e^2/V-O(e M^{0.017})                                 \tag{6}
$$
caminos sin orientar de dos aristas con etiquetas extremas distintas, por Cauchy. Si $V=0$ no queda nada.

Fijo los dos bloques extremos de etiquetas $p,r$ distintas. Un camino se lee como
$$
             p,\ u,\ s',\ v,\ r,\qquad
             x_1,\ x_2,\ x_3,\ x_4                                    \tag{7}
$$
con $u,v\in Q$, $s'\in P$, y cada sitio une sus dos etiquetas consecutivas. $u\ne v$ por el bloque medio, $s'\notin\{p,r\}$ por (5). Los sitios consecutivos son distintos. Si $x_1=x_3$, entonces $u,s'$ se encontrarían allí y en $x_2$. Si $x_2=x_4$, se repetiría la pareja $s',v$. Queda la posibilidad $x_1=x_4$, en el único sitio común de $p,r$. Por la unicidad de arista en ese extremo y la multiplicidad al continuar se pierden $O(t)$ caminos por pareja de bloques extremos.

En un conjunto maximal de caminos compatibles para esos dos bloques hay menos de $t$. Cada camino elegido impide los siguientes números de candidatos, siempre con esos extremos fijos.

* Por repetir $s'$ hay $O(M^{0.007}t^2)$, contando los bloques posibles de esa fila y las dos multiplicidades.
* Por repetir $u$ o $v$ hay $O(t)$, pues cada extremo usa una vez como máximo un centro fijado.
* Por repetir un sitio hay $O(M^{0.017}t)$. En una arista desde un extremo fijo, si el sitio prohibido está al otro lado de la terna, el sitio del extremo dista a lo sumo $t M^b$ de él. En la fila extrema caben $O(1+t M^{b-a})$ posibilidades, cada una identifica la arista. Si el sitio está en el propio extremo hay a lo sumo una. Se paga la multiplicidad de la continuación. Se hace la cuenta desde ambos extremos.

Así cada pareja de bloques extremos da $O(M^{0.037})$ caminos incluyendo los defectuosos. Por (6)
$$
 e\ll V M^{0.017}+V^{3/2}M^{0.037/2}\ll M^{0.9035}.
$$
Las $O(M^{0.090})$ ventanas cuestan $O(M^{0.9935})=o(M)$. Esto prueba la extracción.

Dos caminos de un grupo cierran un ciclo simple de cuatro u ocho primos distintos. A lo largo de los primos de $Q$ los coeficientes son exactamente $\pm d_q$ y en los de $P$ valen las cotas por bloque. Emparejando caminos en cada grupo y descartando a lo sumo uno queda una lista disjunta en incidencias que usa $(s-o(1))M$ incidencias de la franja. Alternando las funciones de $P,Q$ y los dos comienzos de §4.2 se obtienen cuatro listas. **Entre las cuatro**, salvo $o(M)$ excepciones, todo par $x,x+d_q q$ de una fila está en una de ellas como salto. La disjunción es propia de cada lista. Para cada uno de esos saltos hay además al menos $t-1$ elecciones de segundo camino en su grupo, con los mismos orígenes verdaderos. La partición y el emparejamiento de §4.1 se conservan para todas las elecciones de los $d_q$. Las listas extraídas sí pueden variar con ellas.

## 5. Qué se puede recuperar sin conocer los sitios

### 5.1. Dentro de un grupo y al cruzar grupos

En cualquiera de §§3 y 4, oriento los caminos de $p$ a $r$. Para el camino $i$ basta conocer la sucesión de primos y las diferencias con signo en sus filas interiores. Sea $D_i$ la suma de estas diferencias. Sus sitios primero y último son $x_i$ y $x_i+D_i$. Fijo el camino 0. Se tiene
$$
 z_i=x_i-x_0\equiv0\bmod p,\qquad z_i\equiv D_0-D_i\bmod r,\qquad
                              |z_i|<M .                                \tag{8}
$$
Como $p r>2M$ eventualmente, hay a lo sumo una solución. Todos los sitios del grupo se recuperan salvo la traslación $x_0$. Con esto se calculan también los coeficientes de las dos filas extremas de cualquier ciclo. Para dos grupos $A,B$, si $w_{A,q},w_{B,q}$ son posiciones de una misma etiqueta medidas desde sus orígenes de grupo, se requiere
$$
             x_{0,B}-x_{0,A}\equiv w_{A,q}-w_{B,q}\pmod q .             \tag{9}
$$
Dos etiquetas compartidas fijan esa diferencia si existe, por $q q'>4M$ eventualmente. Se han de respetar además los intervalos de traslaciones permitidas y todos los demás residuos. Aun si los desplazamientos cumplen estos requisitos, para comprobar disjunción habrá que rechazar índices duplicados. Una vez verificada también la congruencia interna de cada etiqueta en cada grupo, con las traslaciones y estas comprobaciones se recuperan los $c_q$ únicos en las etiquetas usadas y las clases completas pueden extenderse a los demás primos.

**Falsación concreta.** Tomo $M=32^3$, $p=1031,\ r=1033$, $K=8$. En dos grupos uso (7) con ternas interiores $(u,s',v)$ de la lista siguiente, tres caminos por grupo. En cada fila el primer sitio es $x=1+i p$ y los otros tres se obtienen sumando sucesivamente los tres primos interiores.
$$
\begin{array}{c|r|rrr}
 &i&u&s'&v\\\hline
 A&3&1601&1759&1811\\
  &4&1607&1777&1789\\
  &5&1609&1867&1699\\\hline
 B&8&1613&1861&1907\\
  &9&1619&1753&2011\\
  &10&1627&2017&1741
\end{array}
$$
Todos los primos están en $(M^{2/3},M^{4/5}]$. Los caminos de cada grupo cumplen (8), los índices de cada fila están en un mismo bloque dentro del grupo y entre grupos no se reutilizan índices ni parejas vecinas. Cada pareja de caminos de un grupo da una relación de ocho términos. Sin embargo, los últimos sitios son $1+(i+5)r$ en $A$ y $201+(i+5)r$ en $B$. Si se trasladan los grupos completos en $a_0,b_0$, haría falta
$$
 b_0-a_0\equiv0\bmod1031,\qquad b_0-a_0\equiv-200\bmod1033 .
$$
La solución es $103100\bmod (1031\cdot1033)$, sin representante en $[-30685,20165]$, el intervalo factible por los extremos de los sitios. No hay realización ni reajustando las dos traslaciones. El control incluye una segunda lista para $B$ con los dos orígenes compatibles. Este ejemplo aísla la información que se pierde al verificar los ciclos uno a uno.

### 5.2. Recuperar las clases de casi toda la masa a partir de las ternas

Reúno las ternas de (5) para las dos orientaciones de la partición de §4.1, con el primer comienzo de §4.2 y $d_q=1$. Conservo las ternas anteriores al recorte de §4.3. De cada una conservo **solo las tres etiquetas en orden**. No doy ninguna posición ni coeficiente de los saltos en las demás filas. Con esas ternas y las clases de a lo sumo $O(M^{0.18})$ etiquetas elegidas según la lista, se determinan las clases de todas las filas restantes de §4.1, de masa recíproca $s-o(1)$.

La propiedad local es que **cualesquiera dos clases determinan la tercera**. Si conocemos $c_p,c_r$, el sitio $x$ satisface $x\equiv c_p\bmod p$ y $x\equiv c_r-q\bmod r$, con $1\le x\le M-q$. Hay a lo sumo una solución, de la que se obtiene $c_q$. Con $c_p,c_q$ se recupera directamente el cruce $x$, y con $c_q,c_r$ el cruce $x+q$. Funciona asimismo para $d_q$ conocidos dando el desplazamiento $d_q q$. Aquí es esencial el dato de cuál de los dos extremos está a la izquierda.

**Lema de propagación.** En $n'$ etiquetas con reglas de tres en las que dos determinan la restante, supóngase que para cada etiqueta hay al menos $k\ge1$ pares que la recuperan, disjuntos dos a dos para esa etiqueta. Bastan
$$
                  O\big((n'/k)\log(2n')\big)                           \tag{10}
$$
valores iniciales para recuperar todos. La lista de reglas queda fija.

Después de añadir un valor inicial se cierra el conjunto conocido por todas las reglas aplicables. Con las etiquetas desconocidas formo un grafo. Enlazo dos de ellas si hay una terna con ambas y una tercera ya conocida. Una componente se determina entera si se conoce uno de sus valores. Al añadir datos, cada componente anterior se recupera entera o queda incluida en una componente nueva. Sea $m$ la cantidad de componentes. Si $m\le4n'/k$, termino dando un valor por componente. Si $m>4n'/k$, al menos $m/2$ componentes tienen tamaño $\le k/2$. En cada una de estas elijo un representante. Al menos $k/2$ de sus pares de recuperación tienen ambas entradas fuera de la componente. Ambas son desconocidas, pues una conocida haría que la otra ya estuviese en la componente o que se conociese al representante.

Doy el valor de una etiqueta uniforme entre las $n'$ como ensayo. Con probabilidad $\ge k/n'$ se toca una de esas parejas de un representante dado, por disjunción. En ese caso su componente se recupera o se fusiona con otra, porque el representante y la otra entrada quedan conectados si siguen desconocidos. La bajada de $m$ es al menos la mitad del número de componentes así tocadas, incluso si se juntan muchas a la vez. En efecto al fundir $j\ge2$ componentes se eliminan $j-1\ge j/2$. Luego existe una elección que reduce $m$ en al menos $mk/(4n')$. Iterando hasta el umbral se obtiene (10). Las elecciones se pueden hacer mirando las ternas, sin usar los valores.

En §4.2 cada fila sirve de centro en uno de los dos sentidos, con $k=\lfloor M^{0.41}/3\rfloor$ disponible para $M$ grande. El número de etiquetas es $O(M^{0.590}/\log M)$ por (1). Esto prueba el exponente $0.590-0.410=0.180$. No se deduce un recuento pequeño de asignaciones sin pagar también el número de listas posibles de ternas. Las ternas, igual que las clases iniciales, pueden depender de la asignación.

## 6. Comparación adversa y frontera aritmética

### 6.1. Los ciclos de los cubos y la paridad

Con clases uniformes independientes en la subfranja $(M^{2/3},M^{4/5}]$, el número máximo de incidencias que se pueden emparejar por sitio es $\sum_x 2\lfloor D(x)/2\rfloor$. Su esperanza dividida por $M$ es
$$
 s_0-\frac{1-e^{-2s_0}}{2}+o(1)=s_0-11/72+o(1)<0.02955+o(1),
$$
pues $\mathbb E(-1)^{D(x)}=\prod_q(1-2/q)$ y se usa (1). Al cambiar la clase de $q$ esa cuenta varía en $O(M/q)$, y la suma de los cuadrados de esas cotas es $O(M^{2-2/3})$. La varianza queda acotada por esa suma, revelando las clases sucesivamente y sumando las varianzas de las diferencias de esperanzas condicionales, que son ortogonales. Por tanto con probabilidad tendente a uno no se alcanza la cuota $16\cdot0.0024665 M$ de (4). Este contraste también acota toda selección disjunta de ciclos de longitud ocho en esa subfranja.

### 6.2. Muchas ternas simultáneas y reconstrucción incluso al azar

Vuelvo a §4 con $d_q=1$. Bajo clases uniformes independientes y lados independientes equiprobables, tomo la regla de retener un par de la primera partición de índices de $q$ si en **cada** sitio hay exactamente otra etiqueta y es del lado opuesto al de $q$. Así todos los emparejamientos usados son obligados. Escribo $L_q=|X_q|$. Para cada $\epsilon>0$ fijado, con probabilidad tendente a uno, a la vez en todas las filas el número de pares retenidos difiere de
$$
                       \frac{s^2 e^{-2s}}8 L_q                         \tag{11}
$$
en a lo sumo $\epsilon L_q$. En particular son posibles a la vez (10) con exponente $0.18$ y una cantidad lineal de ciclos de §4.3 para clases de unión positiva.

Para ver (11) fijo la clase y lado de $q$. Cada otro primo $p$ tiene probabilidad $L_q/p$ de encontrar la fila y entonces escoge uno de sus sitios uniformemente, dado que sus residuos módulo $p$ son distintos. Los experimentos son independientes. El número $H$ de visitantes tiene media $(s+o(1))L_q$. Para cualquier tolerancia fija positiva, $H/L_q$ sale de esa tolerancia respecto a $s$ con probabilidad $\le 2\exp(-c L_q)$ para alguna $c>0$. En efecto $\mathbb E e^{\lambda H}\le\exp((e^\lambda-1)\mathbb E H)$ y se aplica Markov con los dos signos de $\lambda$ suficientemente pequeño.

Dados los visitantes, las posiciones y los lados siguen siendo independientes. En un par de sitios la probabilidad condicional de éxito para $H\ge2$ es
$$
        \frac{H(H-1)}{4 L_q^2}(1-2/L_q)^{H-2}.
$$
Hay $\lfloor L_q/2\rfloor$ pares. Cambiar un visitante altera la cuenta en a lo sumo dos. Al revelar los $H$ experimentos, cada diferencia de esperanzas condicionales tiene media condicional cero y está en $[-2,2]$, luego su momento exponencial condicional es a lo sumo $\cosh(2\lambda)\le e^{2\lambda^2}$ por convexidad y por la serie. Iterar y aplicar Markov en ambos signos da probabilidad $\le 2\exp(-z^2/(8H))$ de desviación mayor que $z$. Tomando suficientemente pequeña la tolerancia de $H/L_q$, y $z=\epsilon L_q/2$, las probabilidades permiten unión en todos los primos. Esto prueba (11).

Con centros en un solo lado, la esperanza inicial de ternas retenidas es $(s^3 e^{-2s}/16+o(1))M$ por (1), o directamente sumando las probabilidades de dos visitantes distintos y ninguno más. El coeficiente supera $10^{-7}$. La masa de incidencias del lado elegido se concentra en $(s/2+o(1))M$ por la misma cuenta de varianza del §6.1 con $a=0.583$. Combinado con (11), también vale esa asintótica de ternas en probabilidad. El recorte de §4.3 pierde $o(M)$ aun empezando solo con esas ternas. En las dos orientaciones conjuntamente se tienen $\gg M^{0.41}$ pares de recuperación en cada centro, suficientes para (10).

Pero la unión aleatoria tiene densidad $1-e^{-s}+o(1)$ en probabilidad por el producto de los complementos y la cota de varianza. En cualquier asignación, las incidencias en sitios múltiples son a lo sumo $2(E-|U|)$. En el ejemplo aleatorio solo pueden usarse $(2(s-1+e^{-s})+o(1))M\le(s^2+o(1))M$ incidencias en ciclos. Falla por tanto la cuota de casi toda la masa en §4.3. Este argumento separa el número lineal sin constante prescrita y la recuperación del requisito de que sobrevivan casi todos los índices.

### 6.3. Paso que sigue abierto

Ni (8) por separado ni la recuperación para una lista dada excluyen la concentración. El ejemplo de §5.1 falla ya en (9). El de §6.2 respeta (9) y todos los restos verdaderos, incluso con muchos compañeros en cada grupo y con recuperación desde pocas clases. El salto todavía pendiente es excluir una **proporción suficiente** de los caminos compatibles. En particular, el umbral de (4) no se ha probado imposible.

Como siguiente ensayo, para $d_q=1$ propongo maximizar el menor de los números de ternas agrupables en los dos sentidos de §4.3. Dadas las tres etiquetas en cada terna, se puede ensayar el mismo conjunto de clases iniciales en los dos sentidos de (10), propagar y cobrar solo posiciones comprobadas en (5), con coincidencia de todas las reconstrucciones cuando se reusa una etiqueta. Para la aplicación se pueden exigir las dos listas completas con al menos $\lfloor M^{0.41}/3\rfloor$ pares por centro en su sentido, sin exigir que cada terna esté agrupada. Se mantiene la disjunción en cada sentido. Bastaría que en cada asignación admisible en una subfamilia cualquiera de la franja al menos uno de los dos sentidos tuviese $\le(s/4-\xi)M$ ternas agrupadas para alguna $\xi>0$ fija, uniformemente en todas las listas y semillas y para todo $M$ grande. La unidad de la cuota es una terna de (5). La lista se elige con libertad global, y (10) por sí sola no limita ese máximo.

Esta última condición tendría una consecuencia cuantitativa. Reduzco si es preciso a $0<\xi<s/4$, pongo $T=\lceil16/\xi^2\rceil$ y supongo $|U|\le(\xi^2/T)M$. En §4.1 borro una fila si más de $\xi|X_q|$ de sus sitios tienen grado actual $\le T$. Pierdo $\le T|U|/\xi\le\xi M$ incidencias. En las filas restantes la fracción no emparejada es $\le\xi+2/\sqrt T+M^{-0.1}\le 2\xi$ eventualmente. Esto todavía da el mínimo de $\lfloor M^{0.41}/3\rfloor$ pares por centro de §5.2. Si $E'$ es la masa de incidencias restante y $A_P,A_Q$ los números de incidencias sin emparejar en los dos lados, el lado $Q$ tiene al menos $(E'-A_P)/2$ incidencias. De ahí salen al menos
$$
 E'/4-A_P/4-A_Q-o(M)\ \ge\ (s/4-\xi/4-2\xi s-o(1))M
$$
ternas de (5), descontando los restos de las filas y a lo sumo una terna por incidencia suelta en $Q$. Lo mismo vale en el otro sentido. La pérdida de §4.3 es uniforme y $1/4+2s<1$. Así la condición implicaría $f(0.583)\ge\xi^2/T$ y se aplicaría §1. El máximo con las listas libres es el punto pendiente.

## 7. Fuentes, comprobaciones y relevo

Base de reserva `2c0f06aebf0199fe683c93b1bad84403481529a9`, copia `65e366fbcbff81f2dd18c87bf556552adfe642e7` en la rama `r20/ciclos_cubos`, versiones de estado, prioridad y catálogo 138/15/289. La diferencia entre ambas era la reserva. En el cotejo posterior con la referencia local `main` en `7c12a441e003e5af0c2786759815662de8c68717`, versiones 138/15/291, no habían cambiado la ficha, la reserva, las instrucciones ni las fuentes y verificadores de la ficha. Sin remoto configurado en la copia al cotejar.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, la ficha, sus antecedentes y los relevos pertinentes. En B-336 y en el dictamen reconstruí en particular el paso a cubos, la cuenta por filas y la prueba del apéndice B. En B-330 usé el borrado inicial de §2.1, reproducido en §4.1 aquí. Los contrastes con elecciones independientes y con muchas visitas a etiquetas señaladas en B-330 motivan §6. La aritmética que aquí se exige concierne a las propias filas visitantes. Como contexto consulté también el alcance de B-333 y, parcialmente, su informe sobre rigidez, la nota sobre Kakeya de ronda 6, el diario y los intentos previos. No usé sus conclusiones como premisas ni hice una revisión de las demás investigaciones. Las cotas de grafo y de propagación se demuestran en este informe. No reivindico prioridad bibliográfica.

| Fuente de la ficha | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/reviews/lectura_septima/informe.md` | `3f6a753e355caf52d77edd5fd763ef8a8e8b134e045fb27b66b0f7219fc98314` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| `research/packets/umbral_filas/informe.md` | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |

**Ejecución.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz ejecuté en serie para cada programa `p` de la tabla

~~~sh
python3 -B "$p"
python3 -B -O "$p"
python3 -B "$p" --self-test
python3 -B -O "$p" --self-test
~~~

Con un límite por llamada de 7 segundos de espera, 7 de CPU y 2 000 000 000 bytes de espacio de direcciones, las 16 ejecuciones dieron salida ordinaria `CONTROL_OK` y código 0, o diagnóstico de prueba adversa `VIOLATION:` y código 10 en salida estándar. En cada pareja hubo igualdad byte a byte con y sin optimización y salida de error vacía. El máximo observado en la reproducción de antecedentes fue 2.457 segundos por llamada y 52 752 KiB de memoria residente de los hijos. En la repetición del control propio fueron 0.262 segundos y 13 852 KiB. Las dos últimas columnas son prefijos SHA-256 de la salida estándar.

| Programa | SHA-256 | Ordinaria | Adversa |
|---|---|---|---|
| `research/reviews/lectura_septima/control.py` | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` | `53158865d07588b3` | `7f4d12f62f7dde80` |
| `research/packets/umbral_filas/verificar.py` | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` | `5e9399b39b74ef81` | `179a8d123499e3ee` |
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `research/packets/ciclos_cubos/verificar.py` | `d8d0bf170906191395a8f275c1b39ebd8f5f11ce09a9b4f2cc6fce9a9e7b8970` | `6c8958432698508f` | `a5d6f2db3dd596c0` |

El [control propio](verificar.py) usa racionales, los términos 24 y 25 de las sumas parciales alternadas del logaritmo y comparaciones enteras de potencias. En un grafo irregular de diez vértices compara los recorridos con trazas por multiplicación de matrices. Usa la matriz de transición, semejante a la simétrica y con el mismo peso en recorridos cerrados. Hay peso $25/2592$ sumado sobre repeticiones de etiqueta en bloques distintos desde el vértice inicial y peso $1/108$ de recorridos limpios. En las plantillas prueba la reconstrucción desde cada pareja, el cambio de orígenes, los bloques, las relaciones y la disjunción. Comprueba también un par de caminos de una sola terna. El ensayo adverso exige una traslación en el ejemplo imposible. Para (10) comprueba el descenso medio de componentes con las ternas de suma nula en los 63 vectores no nulos del espacio de dimensión seis sobre el cuerpo de dos elementos. Este último ensayo es solo de propagación. Para §6 contrasta la paridad y la probabilidad en dos sitios con el recuento por residuos.

~~~text
CONTROL_OK (39464413, 11935350, 1807) (80, 6, 5) ('31919809/13436928', '29033/26244', '29033/26244', '25/2592', '1/108') (6, 1, 103100) ('41/4862', '1492/17017') [63, 31, 15, 7, 3, 1]
VIOLATION: orígenes incompatibles 103100 -30685 20165
~~~

Ejecuté además, con la caché de código de Python desactivada,

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/ciclos_cubos/informe.md
git diff --no-index --check /dev/null research/packets/ciclos_cubos/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/ciclos_cubos --allow-no-receipt --strict-warnings
~~~

Sin diagnósticos de espacios. Los cotejos de los ficheros nuevos contra el fichero vacío dan 1 por la diferencia. El control local dio `2996 archivos, 515 módulos, 310 lemas y objetivos, 198 investigaciones y 4 reservas. Control local OK.` La compuerta del verificador dio `RESULT: PASS (0 error(s), 0 warning(s))` sin recibo ni manifiesto de constantes. Los cuantificadores y las pruebas asintóticas requieren revisión matemática independiente. No ejecuté Lean ni modifiqué el estado.
