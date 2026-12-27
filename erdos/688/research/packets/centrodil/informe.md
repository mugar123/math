# B-139 · Reparación mediante centros comunes y dilataciones

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. El resultado depende del lema de distribución (U) del §2, externo a este argumento. La reducción a (U) y los cálculos de densidad se dan completos.

## 1. De una asignación arbitraria a otra

Sean $0<b<a<1$ fijos, $Q=n/\log n$. Una asignación elige una clase módulo cada primo del tramo indicado. Llamemos $h_n(a)$ al mínimo número de puntos de $[1,n]$ que quedan fuera de todas las clases para $n^a<p\le n$. La [regla de reparación UR](../reparar/informe.md) usa un factor de supervivencia $\alpha=b/a$ y la función $\Phi(s)=1/s-1+\log s$.

Elegimos un número finito de conjuntos $B_i\subseteq(b,a]$ disjuntos, cada uno unión finita de intervalos de la forma $(u,v]$. Elegimos una altura $C_i\ge1$ fija por conjunto. Definimos
$$
 \lambda(B)=\int_B\frac{du}{u},\qquad
 S(B,C)=\sum_{j\ge0}\frac{(-1)^j}{j!}
 \int_{\substack{(u_1,\ldots,u_j)\in B^j\\u_1+\cdots+u_j<C}}
 \frac{du_1\cdots du_j}{u_1\cdots u_j}.                                  \tag{1}
$$
El término de orden cero vale uno y todos salvo un número finito se anulan. Sea
$$
 s=\frac ba\prod_i e^{\lambda(B_i)} S(B_i,C_i).
$$

**Teorema bajo (U).** Se tiene $0<s<1$ y, para cualquier asignación inicial con $h$ huecos al corte $n^a$,
$$
 h_n(b)\ \le\ \big[(s+o(1))h-(1-s+s\log s+o(1))Q\big]_+ .                    \tag{2}
$$
Los errores son uniformes en la asignación. Con $h\le c Q$ y $c<\Phi(s)$ hay cobertura completa para todos los tamaños suficientemente grandes que cumplan esa hipótesis. No se pide que los huecos tengan una distribución particular.

**Mejora estricta.** Para cualesquiera $0<b<a<1$ existen parámetros que dan $s<b/a$. En efecto, tomamos $k$ par suficientemente grande, $b<u<v<a$ con $ku>1$ y $(k-1)v<ku$, y una sola banda $B=(u,v]$ con $\max\{1,(k-1)v\}<C<ku$. Entonces
$$
 S(B,C)=\sum_{j=0}^{k-1}\frac{(-\log(v/u))^j}{j!}<u/v,
$$
por el resto de Taylor de la exponencial. Se puede imponer $\log(v/u)<1$ tomando $v$ suficientemente próximo a $u$. Al ser $\Phi$ decreciente en $(0,1)$, la constante suficiente de la regla mejora estrictamente respecto de UR.

Una elección sencilla para $a=0{,}36$, $b=0{,}18$ es $B=(1/4,1/3]$, $C=1$, $k=4$. Los posibles empates de las fronteras de integración tienen medida nula. Con $\lambda=\log(4/3)$,
$$
 s=\tfrac23(1-\lambda+\lambda^2/2-\lambda^3/6).
$$
Este caso se cuantifica al final. Se mejora la capacidad de reparación de una asignación dada. La existencia de una asignación con $O(Q)$ huecos para algún $a$ fijo positivo y tamaños arbitrariamente grandes sigue siendo una pregunta abierta aquí.

## 2. El insumo analítico

Para cada entero fijo $r\ge2$ usamos la norma $U^r$ de Gowers sobre un intervalo de enteros $J$, definida extendiendo por cero a $\mathbb Z$ y dividiendo por la norma de $1_J$ en $\mathbb Z$. Equivalentemente su potencia $2^r$ es el promedio de los productos con conjugación alternada sobre los cubos de dimensión $r$ completamente contenidos en $J$. Se trabaja con intervalos en la parte positiva.

**(U).** Sean $N\to\infty$ entero, $\delta>0$ fija, $J$ un intervalo de longitud y extremos positivos comparables a $N$, $A>0$ y $r\ge2$ fijos. Supóngase
$$
 F(z)=\sum_{d\mid z}c_d,\quad |c_d|\le1,\qquad
 c_d=0\text{ salvo si }d\le N^{1-\delta}
 \text{ y todo primo que divide }d\text{ es mayor que }N^\delta.
$$
Con $|F|$ acotada por una constante fija en los enteros positivos del rango de trabajo, se pide
$$
 \left\|F-\sum_d c_d/d\right\|_{U^r(J)}\ll(\log N)^{-A}.
$$
Basta esta afirmación para los coeficientes del §3 y para cada intervalo fijo a escala $N$. El ahorro de una potencia arbitraria del logaritmo permite usar pesos de tamaño logarítmico para las diferencias. Aquí no se supone la distribución de los huecos ni una conjetura de correlación entre varios primos.

## 3. Densidad y tratamiento de la frontera

Fijemos $B,C$, $N=\lfloor n^C\rfloor$, $\mathcal B=\{p\text{ primo}:\log p/\log n\in B\}$ y
$$
 f(z)=1_{\text{ningún }p\in\mathcal B\text{ divide }z}.
$$
En cualquier intervalo $J$ como en (U) se tiene
$$
 |J|^{-1}\sum_{z\in J} f(z)=S(B,C)+o(1).                                \tag{3}
$$
Más precisamente, para $0<\delta<b/(2C)$ fijo usamos
$$
 F_\delta(z)=\sum_{\substack{d\le N^{1-\delta},\ d\mid z\\
              d\ \text{libre de cuadrados},\ p\mid d\Rightarrow p\in\mathcal B}}\mu(d),
 \qquad s_\delta=\sum_d c_d/d
$$
con los coeficientes así indicados. El valor absoluto de $F_\delta$ está uniformemente acotado, incluso respecto a $\delta$, porque un entero $z\asymp N$ solo tiene $O_{b,C}(1)$ factores primos mayores que $n^b$. Las condiciones de soporte de (U) se cumplen. Por Mertens las medidas $\sum_{p\in\mathcal B}p^{-1}\delta_{\log p/\log n}$ convergen débilmente a $1_B(u)\,du/u$, al probarlo en intervalos y usar aproximación por escalones. Para cada potencia cartesiana fija se tienen las correspondientes medidas producto. Las diagonales de primos repetidos cuestan $O_{b,C}(\sum_{p>n^b}1/p^2)=o(1)$. Todas las fronteras de sumas de exponentes positivas tienen medida límite cero. Por tanto
$$
 s_\delta=S(B,(1-\delta)C)+o(1).
$$
El recuento de divisores en $J$ tiene un error total $O(N^{1-\delta})$ para $F_\delta$. Para comparar con $f$ se usa inclusión y exclusión exacta. La parte omitida se mayoriza sumando los divisores de la misma clase en $(N^{1-\delta},\max J]$. Cada divisor $d$ aparece como máximo $\max J/d$ veces. Por el mismo argumento de medidas producto, la suma de $1/d$ de la parte omitida tiene límite superior $O_{b,C}(\delta)$, al integrar sobre una banda de espesor $\delta C$ con densidades acotadas y un número fijo de factores. Así
$$
 \frac1{|J|}\sum_{z\in J}|f(z)-F_\delta(z)|\ll_{b,C,J/N}\delta+o(1),
 \qquad |s_\delta-S(B,C)|\ll_{b,C}\delta+o(1).                          \tag{4}
$$
Se deduce (3) haciendo primero $n\to\infty$ y después $\delta\downarrow0$.

Para ver que $S(B,C)>0$ basta encontrar una proporción positiva de enteros hasta $N$ con todos los factores primos menores que $n^b$. Damos un argumento que servirá también para elegir el multiplicador. Para cualquier exponente fijo $D>0$ y $X\sim n^D$, elegimos un entero $l$ grande con $D/l<b$ y números $0<e<f<\min(b,D/l)$ tales que $le>D-b$. Formamos $d=p_1\cdots p_l$ con $p_i$ distintos en $(n^e,n^f]$. Cada múltiplo $dm$ en $(X/2,X]$ cumple $m<n^b$, y hay $\gg X/d$ tales múltiplos uniformemente porque $lf<D$. La suma de los recíprocos de esos $d$ tiende a $(\log(f/e))^l/l!>0$, y ningún entero se cuenta más de una constante de veces, al tener $O_{D,e}(1)$ factores primos mayores que $n^e$. Aplicando (3) a $(N/2,N]$ se obtiene la positividad buscada. Para $\lambda(B)>0$ se tiene también $S(B,C)<1$: los múltiplos de los primos de la banda tienen densidad positiva por Mertens, recuento de múltiplos con error $O(n^a)=o(N)$ y multiplicidad acotada. El resto de los primos nuevos fuera de las bandas tiene masa recíproca $\log(a/b)-\sum_i\lambda(B_i)+o(1)$. Esto justifica $0<s<1$.

## 4. Elección aleatoria con una sola clase por primo

Fijamos $A\ge2$ entero y $T=\lfloor n^{C-1}\rfloor$. Elegimos uniformemente
$$
 t\in\mathcal T=\{1\le t\le T:\gcd(t,\prod_{p\in\mathcal B}p)=1\},\qquad
 z\in I=(AN,2AN]\cap\mathbb Z,
$$
de forma independiente. Para $C=1$ se tiene $t=1$. Para $C>1$, el argumento del §3 con $D=C-1$ da $|\mathcal T|\gg_{b,C}T$. Para cada $p$ de la banda elegimos la clase $-z t^{-1}\pmod p$. La condición de supervivencia de $x$ es exactamente $f(z+tx)=1$. No se elige una clase nueva al cambiar $x$. El algoritmo usa elecciones independientes para bandas distintas.

Para cada $x\in[1,n]$ la probabilidad de sobrevivir es $S(B,C)+O(1/A)+o(1)$ uniformemente, por (3) y porque $nt\le N$. De hecho puede omitirse $O(1/A)$ usando la uniformidad en traslaciones de (3), pero bastará la primera cota.

El punto que requiere más cuidado es la probabilidad de que una clase antigua quede libre. Para $k\ge1$ fijo consideremos los primos
$$
 \mathcal Q_k=\{q:n/(k+1)<q\le n/k\}.
$$
Son antiguos para $n$ suficientemente grande. Escribamos $1\le x_q\le q$ para su representante. Elijamos cualquier subconjunto $J_0\subseteq\{0,\ldots,k\}$, incluso con elementos correspondientes a puntos exteriores a $[1,n]$. Demostraremos que
$$
 \frac1Q\sum_{q\in\mathcal Q_k}
 \left|\mathbb E_{t,z}\prod_{j\in J_0} f\big(z+t(x_q+jq)\big)
                   -S(B,C)^{|J_0|}\right|
 \le O_k(1/A)+o(1).                                                     \tag{5}
$$
La estimación es uniforme en todos los $x_q$. Para $J_0$ vacío es inmediata. En otro caso trasladar el intervalo de $z$ en $t x_q$ cuesta a lo sumo $2/A$ en cada esperanza, y $|\mathcal Q_k|\ll Q$ por el teorema de los números primos. Fijaremos $A$ hasta terminar la prueba de (5).

### 4.1. El paso a diferencias enteras

Para el producto ya sin $x_q$, podemos sustituir cada $f$ por $F_\delta$ con coste $O_{b,C,A,k}(\delta)+o(1)$ en cada promedio sobre $z$, por (4) en $(AN,(2A+k+1)N]$ y el acotamiento uniforme de los factores. Aquí es importante hacer esta sustitución antes de usar una cota por el máximo del peso de las diferencias. También podemos reemplazar $S(B,C)$ por $s_\delta$ con el mismo error. Tomemos signos arbitrarios $|\eta_q|\le1$. Basta probar
$$
 \frac{1}{Q|\mathcal T||I|}
 \sum_{d\le N}\omega(d)\sum_{z\in I}
 \left(\prod_{j\in J_0}F_\delta(z+jd)-s_\delta^{|J_0|}\right)=o(1),
 \qquad
 \omega(d)=\sum_{\substack{t\in\mathcal T,\ q\in\mathcal Q_k\\tq=d}}\eta_q.  \tag{6}
$$
En efecto, se pueden tomar los signos de las diferencias de los promedios en $q$. Al ser $q>n/(k+1)$, cada $d\le N$ tiene $O_{C,k}(1)$ divisores primos posibles, y cada uno determina $t$. Por tanto $\|\omega\|_\infty=O_{C,k}(1)$. Esta cota es independiente de los signos.

### 4.2. Aplicación de (U)

Restamos los productos en (6) cambiando un factor cada vez. En cada sumando queda un factor distinguido $F_\delta-s_\delta$ en cierta posición $j_*$. Trabajamos en un grupo cíclico de orden primo $P$ entre $10(2A+k+2)N$ y $20(2A+k+2)N$, que existe para $n$ suficientemente grande. El peso de $d$ se extiende por cero fuera de $[1,N]$. Se impone $z\in I$ con un factor en la forma $z$, combinado con el factor existente si $0\in J_0$. Las formas restantes son $z+jd$ con $j>0$, y sus funciones se extienden por cero fuera del intervalo $(AN,(2A+k+1)N]$. No hay retornos por el extremo del grupo. Si $j_*=0$ el factor distinguido está restringido exactamente a $I$.

Todas las formas que intervienen, incluida $d$, son dos a dos no proporcionales. Recordamos la desigualdad que se usa. Para $r+1$ formas lineales de dos variables en $\mathbb F_P$ de ese tipo, el módulo del promedio del producto es a lo sumo la norma $U^r(\mathbb F_P)$ de una función distinguida multiplicada por el producto de las normas supremas de las otras. En efecto se acotan primero las otras normas por uno. Para cada otra forma se toma un vector que la anule y en el que la forma distinguida valga uno. Se promedia a lo largo de los cosets de esa dirección, se quita la función constante en cada coset por Cauchy–Schwarz y se desarrolla el cuadrado con una nueva diferencia uniforme en la dirección. En el siguiente paso se hace lo mismo para todas las copias trasladadas de la función que corresponda, manteniendo fijas las diferencias anteriores. Tras $r$ pasos queda el promedio cúbico de la función distinguida, pues la forma distinguida inicial es uniforme. Si $r=1$, basta usar $U^2$ por monotonía, que también se deduce de Cauchy–Schwarz.

La norma de la función distinguida es $\ll(\log N)^{-3}$ por (U). Para justificar el cambio de dominio, en un cubo del grupo contenido en uno de esos intervalos la relación de paralelogramo en cada cara coincide con la relación entera al tener longitud menor que $P/4$. Así todos esos cubos son cubos de enteros. Al pasar al promedio en el grupo solo se multiplica la potencia de la norma relativa por la proporción de cubos contenidos en el intervalo, que es a lo sumo uno. Las otras funciones son acotadas por constantes. Finalmente
$$
 \frac{P^2}{Q|\mathcal T||I|}\ll_{A,b,C,k}\log n .
$$
Esto prueba (6) para todo $\delta$ fijo suficientemente pequeño. Hacemos $n\to\infty$ y luego $\delta\downarrow0$, obteniendo (5). Como los subconjuntos de índices posibles son un número fijo, se permite también elegir $J_0$ de manera distinta para cada $q$ tomando la suma de las cotas correspondientes.

## 5. Liberación y cambio de escala

En cada grupo $B_i$ procedemos de modo independiente como en el §4. Los demás primos nuevos eligen cada uno una clase uniforme e independiente. Para los primos fuera de los grupos, si fijamos $r$ posiciones de una progresión de paso primo $q\in\mathcal Q_k$ e índices de $0$ a $k$, sus residuos son distintos módulo cada primo nuevo $p$ para $n$ grande, pues $p>k$ y $p<q$. La probabilidad de que sobrevivan todas a dichos primos es el producto correspondiente de $1-r/p$. Por Mertens y $\sum_{p>n^b}1/p^2=o(1)$ es
$$
 \left(\frac ba \exp\left(\sum_i\lambda(B_i)\right)\right)^r+o(1).
$$
Multiplicamos esta probabilidad por las de los distintos grupos en (5). La desviación absoluta de un producto de números de $[0,1]$ respecto de otro es a lo sumo la suma de las desviaciones de sus factores. En particular las probabilidades de supervivencia simultánea a **todos** los primos nuevos se pueden sustituir por $s^r$ con error medio $O(1/A)+o(1)$ en unidades de $Q$. Para un solo punto es un error uniforme.

Para cada primo antiguo con $q\in\mathcal Q_k$, la probabilidad de que los $k+1$ puntos $x_q+jq$ sean todos cubiertos por clases nuevas se obtiene por inclusión y exclusión de los sucesos de supervivencia de cada punto. Usando las estimaciones precedentes, la suma sobre $q$ de esas probabilidades vale
$$
 (1-s)^{k+1}|\mathcal Q_k|+O_k(Q/A)+o(Q).
$$
Todos los puntos de la clase antigua en $[1,n]$ figuran en la lista, lo que basta para poder moverla en caso de éxito. Si sobra algún punto exterior, exigir su cobertura solo hace más fuerte la prueba de libertad. El coste implícito puede depender de las bandas y sus alturas.

Para $K$ fijo usamos las reservas $1\le k\le K$. En esperanza los $h$ huecos iniciales dejan a lo sumo $(s+O(1/A)+o(1))h$ supervivientes, y el número de primos liberados es al menos
$$
 Q\left(\sum_{k=1}^K\frac{(1-s)^{k+1}}{k(k+1)}-O_K(1/A)-o(1)\right).
$$
La cuenta usa el teorema de los números primos en cada intervalo de razón fija. Hay una elección para la que la diferencia entre supervivientes y primos libres no supera su esperanza. Aplicamos entonces un primo libre por hueco aún descubierto, hasta agotar los huecos o la reserva. No aparecen nuevos huecos porque solo se mueven clases cuyos puntos ya están cubiertos por primos nuevos, los cuales se mantienen fijos. Los errores fueron independientes de la asignación inicial. El orden de elección para una tolerancia dada es $K$ grande, $A$ grande en función de $K$, parámetros de aproximación en (4) suficientemente pequeños y finalmente $n$ grande. La suma infinita vale $1-s+s\log s$ por el desarrollo del logaritmo. Esto demuestra (2), tomando la parte positiva **después** de seleccionar la realización.

## 6. Certificado y comprobaciones

Para $a=0{,}36$, $b=0{,}18$ y la elección sencilla del §1, el [programa](verificar.py) usa aritmética racional y la serie de $\log x$ en potencias de $(x-1)/(x+1)$ con resto geométrico. Se obtiene
$$
 0{,}49982018<s<0{,}49982019,\qquad
 0{,}30721264<\Phi(s)<0{,}30721266.
$$
La mejora sobre $1-\log 2$ excede $0{,}00035982$. Para asegurar la transferencia de $0{,}307212Q$ huecos bastan las dieciocho primeras reservas con margen estricto en el límite. A diferencia del ejemplo del §1, la fórmula general (1) admite incluso franjas que cruzan varias fronteras de productos. Aquí no se afirma que la franja sencilla sea óptima.

El control finito considera $n=72$, los primos nuevos 5, 7 y 11 y dos franjas antiguas de dos primos cada una. Compara 82 944 ensayos de libertad de una fila con sus recuentos por inclusión y exclusión, y comprueba la reagrupación de la suma con signos por diferencias y el efecto de trasladar el representante. En la franja de filas de cuatro puntos no hay ninguna liberación en este ejemplo. Solo intervienen tres primos nuevos y cada uno alcanza a lo sumo un punto de la fila. El control adversario altera una clase de la transformación afín. La prueba finita no certifica el insumo (U) ni la aproximación asintótica de las probabilidades.

## 7. Alcance de las referencias

El argumento de reparación y la serie proceden de [UR](../reparar/informe.md) y [sus precisiones](../reparar/alcance.md). La estimación que queda por verificar externamente dentro de la vía es (U), para la cual [B-140](../franjadiv/informe.md) propone una demostración mediante resultados de J. Teräväinen. Los demás resultados aritméticos usados son Mertens para los recíprocos de los primos, el teorema de los números primos y la existencia de un primo entre $m$ y $2m$ para $m>1$. La única aplicación del teorema de los números primos en las filas superiores es la cardinalidad de intervalos de razón fija.
